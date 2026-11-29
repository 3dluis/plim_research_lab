"""Corpus pipeline: ingest -> normalize -> split -> features -> classify -> profiles.

Every stage reads the manifest, applies the copyright gate, and writes derived artifacts
next to (never over) the originals.
"""

from __future__ import annotations

import csv
import json
import re
from collections import Counter, defaultdict
from dataclasses import asdict
from pathlib import Path

import yaml

from plim.copyright.policy import can_process_locally
from plim.evaluation.attribution import Sample, lowo_evaluate, permuted_labels
from plim.linguistics.features import LinguisticFeatureExtractor
from plim.paths import CONFIGS, DIPLOMATIC, NORMALIZED, RESULTS, ROOT, SPLIT_MANIFEST
from plim.preprocessing.split import leakage_check, split_by_work
from plim.preprocessing.text import chunk_by_tokens, near_duplicates, to_diplomatic, to_normalized, tokens
from plim.profiles.builder import build_profile
from plim.provenance.manifest import load_manifest, sha256_text
from plim.schemas import DocumentRecord

VERSE_GENRES = {"poesia", "poesia_lirica", "poesia_patriotica", "himno"}
GUTENBERG_START = re.compile(r"\*\*\* ?START OF (THE|THIS) PROJECT GUTENBERG.*?\*\*\*", re.S | re.I)
GUTENBERG_END = re.compile(r"\*\*\* ?END OF (THE|THIS) PROJECT GUTENBERG", re.I)
# Google Books usage notice prepended to scans ("This is a digital copy of a book ... books.google.com/").
GOOGLE_NOTICE = re.compile(r"This is a digital copy of a book.*?books\.google\.com/?", re.S)


def is_verse(rec: DocumentRecord) -> bool:
    return rec.genre in VERSE_GENRES or rec.genre.startswith("poesia")


def load_cleaning_rules() -> dict:
    p = CONFIGS / "corpus_cleaning.yaml"
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("documents", {}) if p.exists() else {}


def author_span(text: str, rule: dict | None) -> str:
    """Keep only the author's text: strip Gutenberg boilerplate, then apply the rules declared
    in configs/corpus_cleaning.yaml (line range, start/end markers, regex removals)."""
    return "\n\n".join(t for _, t in author_units(text, rule))


def author_units(text: str, rule: dict | None) -> list[tuple[str, str]]:
    """Like ``author_span`` but returns (unit_id, text) pairs when the rule declares ``units``
    (chapters or blocks of a single work). Without units a single ("", text) pair is returned."""
    rule = rule or {}
    lines = text.split("\n")
    if rule.get("keep_lines"):
        a, b = rule["keep_lines"]
        offset = a
        lines = lines[a - 1 : b]
    else:
        offset = 1
    units = rule.get("units") or []
    if units:
        starts = [u["start_line"] - offset for u in units] + [len(lines)]
        pieces = [(u["id"], "\n".join(lines[max(0, starts[i]) : starts[i + 1]])) for i, u in enumerate(units)]
    else:
        pieces = [("", "\n".join(lines))]
    out = []
    for uid, t in pieces:
        m = GUTENBERG_START.search(t)
        if m:
            t = t[m.end() :]
        m2 = GUTENBERG_END.search(t)
        if m2:
            t = t[: m2.start()]
        t = GOOGLE_NOTICE.sub("", t, count=1)
        if rule.get("start_after") and rule["start_after"] in t:
            t = t.split(rule["start_after"], 1)[1]
        if rule.get("end_before") and rule["end_before"] in t:
            t = t.split(rule["end_before"], 1)[0]
        for pat in rule.get("remove_regex", []):
            t = re.sub(pat, "", t, flags=re.M)
        out.append((uid, t))
    return out


PRIMARY: tuple[str, ...] = ("primary",)
ALL_ROLES: tuple[str, ...] = ("primary", "complementary", "control")


def allowed_records(roles: tuple[str, ...] = PRIMARY) -> tuple[list[DocumentRecord], list[tuple[str, str]]]:
    """Documents that pass the copyright gate and belong to one of ``roles``.

    The main identity evaluation uses only ``primary``; complementary and control documents
    enter only the experiments that ask for them explicitly."""
    ok: list[DocumentRecord] = []
    skipped: list[tuple[str, str]] = []
    for r in load_manifest():
        if r.corpus_role not in roles:
            continue
        d = can_process_locally(r)
        if d.allowed:
            ok.append(r)
        else:
            skipped.append((r.document_id, d.reason))
    return ok, skipped


def source_text_path(rec: DocumentRecord) -> Path:
    if not rec.file_path:
        raise ValueError(f"{rec.document_id}: no file_path")
    p = ROOT / rec.file_path
    if p.is_dir():
        return p / "extracted.txt"
    cand = p.parent / "extracted.txt"
    return cand if cand.exists() else p


def ingest_and_normalize() -> dict:
    recs, skipped = allowed_records(ALL_ROLES)
    rules = load_cleaning_rules()
    reports = []
    for r in recs:
        src = source_text_path(r)
        raw = src.read_text(encoding="utf-8", errors="replace")
        rule = rules.get(r.document_id)
        dipl = to_diplomatic(author_span(raw, rule))
        norm, rep = to_normalized(dipl)
        for base, txt in ((DIPLOMATIC, dipl), (NORMALIZED, norm)):
            out = base / r.author_id / f"{r.document_id}.txt"
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(txt, encoding="utf-8")
        units = author_units(raw, rule)
        if len(units) > 1:
            udir = NORMALIZED / r.author_id / r.document_id
            ddir = DIPLOMATIC / r.author_id / r.document_id
            udir.mkdir(parents=True, exist_ok=True)
            ddir.mkdir(parents=True, exist_ok=True)
            for i, (uid, utext) in enumerate(units):
                (ddir / f"{i:02d}_{uid}.txt").write_text(to_diplomatic(utext), encoding="utf-8")
                # Running headers repeat across the whole book, so they are detected on the full
                # text and removed from each unit with the same header list.
                unorm, _ = to_normalized(
                    to_diplomatic(utext), headers=set(rep.removed_header_strings), head_keys=rep.head_keys
                )
                (udir / f"{i:02d}_{uid}.txt").write_text(unorm, encoding="utf-8")
        reports.append(
            {
                "document_id": r.document_id,
                "source": str(src.relative_to(ROOT)),
                "diplomatic_sha256": sha256_text(dipl),
                "normalized_sha256": sha256_text(norm),
                "words_diplomatic": len(tokens(dipl)),
                "words_normalized": len(tokens(norm)),
                **{k: v for k, v in asdict(rep).items() if k != "head_keys"},
            }
        )
    out = RESULTS / "reports" / "normalization_report.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in reports) + "\n", encoding="utf-8")
    texts = {
        r["document_id"]: (NORMALIZED / rr.author_id / f"{rr.document_id}.txt").read_text(encoding="utf-8")
        for r, rr in zip(reports, recs, strict=True)
    }
    dups = near_duplicates(texts, threshold=0.3)
    return {"processed": len(recs), "skipped": skipped, "near_duplicates": dups}


def _verse_chunks(text: str, size: int) -> list[str]:
    stanzas = [s.strip() for s in re.split(r"\n\s*\n", text) if s.strip()]
    chunks, cur, n = [], [], 0
    for s in stanzas:
        cur.append(s)
        n += len(tokens(s))
        if n >= size:
            chunks.append("\n\n".join(cur))
            cur, n = [], 0
    if cur:
        if chunks and n < size // 2:
            chunks[-1] += "\n\n" + "\n\n".join(cur)
        else:
            chunks.append("\n\n".join(cur))
    return chunks


def run_split(seed: int = 20261129) -> dict:
    recs, _ = allowed_records()
    res = split_by_work(recs, seed=seed)
    leaks = leakage_check(recs, res)
    data = {
        "seed": seed,
        "unit": "work_id",
        "ratios": [0.6, 0.2, 0.2],
        "assignment": res.assignment,
        "documents": {r.document_id: res.split_of(r) for r in recs},
        "warnings": res.warnings,
        "leakage": leaks,
    }
    SPLIT_MANIFEST.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    return data


def build_samples(
    chunk_size: int = 1000, roles: tuple[str, ...] = PRIMARY, layer: Path = NORMALIZED
) -> list[tuple[DocumentRecord, Sample]]:
    """Chunk documents of the given corpus roles from a text layer (normalized by default;
    the diplomatic layer is used to measure the effect of normalization)."""
    recs, _ = allowed_records(roles)
    ext = LinguisticFeatureExtractor()
    out = []
    for r in recs:
        p = layer / r.author_id / f"{r.document_id}.txt"
        if not p.exists():
            continue
        verse = is_verse(r)
        size = chunk_size // 2 if verse else chunk_size
        udir = layer / r.author_id / r.document_id
        if udir.is_dir():
            sources = [
                (f.stem.split("_", 1)[1], f.read_text(encoding="utf-8")) for f in sorted(udir.glob("*.txt"))
            ]
        else:
            sources = [("", p.read_text(encoding="utf-8"))]
        for unit, text in sources:
            parts = _verse_chunks(text, size) if verse else chunk_by_tokens(text, size)
            for part in parts:
                if len(tokens(part)) < size // 2:
                    continue
                feats = ext.extract(part, verse=verse)
                out.append((r, Sample(part, r.author_id, r.work_id, r.genre, feats, unit)))
    return out


def extract_features(chunk_size: int = 1000) -> Path:
    pairs = build_samples(chunk_size)
    out = RESULTS / "metrics" / "features_chunks.csv"
    out.parent.mkdir(parents=True, exist_ok=True)
    keys = sorted({k for _, s in pairs for k in s.features})
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["document_id", "author_id", "work_id", "genre", "chunk_index", *keys])
        idx: Counter[str] = Counter()
        for r, s in pairs:
            w.writerow(
                [
                    r.document_id,
                    s.author,
                    s.work,
                    s.genre,
                    idx[r.document_id],
                    *[s.features.get(k, "") for k in keys],
                ]
            )
            idx[r.document_id] += 1
    return out


def classify(
    chunk_size: int = 1000, n_perm: int = 20, prose_only: bool = False, unit_level: bool = False
) -> dict:
    """Leave-one-work-out attribution. With ``unit_level`` the held-out unit is the chapter/block
    for single-work authors (dependent units: same book, edition and OCR) and the work otherwise."""
    pairs = build_samples(chunk_size)
    samples = [s for r, s in pairs if not (prose_only and is_verse(r))]
    if unit_level:
        for s in samples:
            if s.unit:
                s.work = f"{s.work}#{s.unit}"
    common = sorted(set.intersection(*[set(s.features) for s in samples])) if samples else []
    for s in samples:
        s.features = {k: s.features[k] for k in common}
    configs = [
        ("mfw", "burrows_delta"),
        ("mfw", "cosine_delta"),
        ("mfw", "logreg"),
        ("char", "svm"),
        ("char", "logreg"),
        ("handcrafted", "logreg"),
        ("handcrafted", "random_forest"),
    ]
    results = []
    for view, method in configs:
        res = lowo_evaluate(samples, view, method)
        null = (
            [
                lowo_evaluate(permuted_labels(samples, seed=i), view, method).balanced_accuracy
                for i in range(n_perm)
            ]
            if n_perm
            else []
        )
        d = asdict(res)
        d.pop("y_true"), d.pop("y_pred"), d.pop("groups")
        d["permutation_null_balanced_accuracy"] = null
        d["permutation_p"] = (
            (sum(1 for x in null if x >= res.balanced_accuracy) + 1) / (len(null) + 1) if null else None
        )
        # Per-work accuracy, the honest unit of analysis.
        per_work: dict[str, list[int]] = defaultdict(list)
        for g, t, p in zip(res.groups, res.y_true, res.y_pred, strict=True):
            per_work[g].append(int(t == p))
        d["per_work_accuracy"] = {g: sum(v) / len(v) for g, v in per_work.items()}
        results.append(d)
    authors = Counter(s.author for s in samples)
    works = defaultdict(set)
    genres = defaultdict(set)
    for s in samples:
        works[s.author].add(s.work)
        genres[s.author].add(s.genre)
    summary = {
        "design": "leave-one-work-out; authors with <2 works excluded from evaluation folds but kept in training",
        "chunk_size_tokens": chunk_size,
        "prose_only": prose_only,
        "n_chunks": len(samples),
        "chunks_per_author": dict(authors),
        "works_per_author": {a: sorted(w) for a, w in works.items()},
        "genres_per_author": {a: sorted(g) for a, g in genres.items()},
        "n_permutations": n_perm,
        "results": results,
    }
    summary["unit_level"] = unit_level
    if unit_level:
        summary["design"] = (
            "leave-one-unit-out: works for multi-work authors, chapters/blocks for single-work authors. "
            "WARNING: chapter/block units of one book share edition, OCR, topic and characters; "
            "accuracy for those authors is an upper bound, not evidence of generalisation to new works."
        )
    name = (
        "attribution_"
        + ("lounit" if unit_level else "lowo")
        + ("_prose" if prose_only else "")
        + f"_c{chunk_size}.json"
    )
    out = RESULTS / "metrics" / name
    out.write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    return summary


def build_profiles(chunk_size: int = 1000) -> list[Path]:
    split = json.loads(SPLIT_MANIFEST.read_text(encoding="utf-8")) if SPLIT_MANIFEST.exists() else run_split()
    authors_cfg = yaml.safe_load((CONFIGS / "authors.yaml").read_text(encoding="utf-8"))["authors"]
    period = {a["author_id"]: a["historical_period"] for a in authors_cfg}
    by_author: dict[str, list[tuple[DocumentRecord, Sample]]] = defaultdict(list)
    for r, s in build_samples(chunk_size):
        if split["documents"].get(r.document_id) == "train":
            by_author[r.author_id].append((r, s))
    paths = []
    for author, items in sorted(by_author.items()):
        prof = build_profile(
            author,
            [s.features for _, s in items],
            [s.work for _, s in items],
            [s.genre for _, s in items],
            [r.document_id for r, _ in items],
            period.get(author, "unknown"),
        )
        p = ROOT / "profiles" / "historical_authors" / f"{author}.profile.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(prof, indent=1, ensure_ascii=False), encoding="utf-8")
        paths.append(p)
    return paths


def unit_distances(chunk_size: int = 1000, mfw_n: int = 300) -> dict:
    """Cosine Delta between unit centroids (works, or chapters/blocks of single-work authors).

    Descriptive baseline for H1/H9 and, later, for the homogenization hypothesis (H6): it
    contrasts distances within an author (between its works or chapters) with distances
    between authors. Vocabulary and z-scores are fitted on all human chunks.
    """
    import numpy as np

    from plim.stylometry.delta import ZScaler, cosine_delta, mfw_vocabulary, relative_frequencies

    pairs = build_samples(chunk_size)
    texts = [s.text for _, s in pairs]
    vocab = mfw_vocabulary(texts, mfw_n)
    z = ZScaler.fit(relative_frequencies(texts, vocab)).transform(relative_frequencies(texts, vocab))
    keys = [f"{s.author}|{s.work}{'#' + s.unit if s.unit else ''}" for _, s in pairs]
    units = sorted(set(keys))
    cent = {u: z[[i for i, k in enumerate(keys) if k == u]].mean(axis=0) for u in units}
    within: dict[str, list[float]] = defaultdict(list)
    between: list[float] = []
    matrix = {}
    for i, a in enumerate(units):
        for b in units[i + 1 :]:
            d = cosine_delta(cent[a], cent[b])
            matrix[f"{a} :: {b}"] = d
            aa, ab = a.split("|")[0], b.split("|")[0]
            (within[aa] if aa == ab else between).append(d)
    summary = {
        "chunk_size_tokens": chunk_size,
        "mfw_n": mfw_n,
        "n_units": len(units),
        "within_author_mean": {a: float(np.mean(v)) for a, v in within.items()},
        "within_author_n_pairs": {a: len(v) for a, v in within.items()},
        "between_authors_mean": float(np.mean(between)) if between else None,
        "between_authors_min": float(np.min(between)) if between else None,
        "pairs": matrix,
        "note": "Cosine Delta in [0, 2]; 0 = identical z-score profile. Chapters of one book are not independent.",
    }
    (RESULTS / "metrics" / f"unit_distances_c{chunk_size}.json").write_text(
        json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8"
    )
    return summary
