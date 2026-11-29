"""Expand an experiment config into generation jobs (G0-G5), with real example retrieval.

Examples for G2/G4/G5 come only from train-split documents of the target author:
* G2 (few-shot): k chunks drawn at random with a fixed seed (author named).
* G4 (Style RAG): k chunks closest to the author's stylistic centroid (author not named).
* G5 (PLIM): measured profile + the G4 examples (author not named).
Example candidates are the least OCR-noisy half of each document's train chunks, with spurious
OCR lines removed in the prompt view only. No strategy changes model weights.
"""

from __future__ import annotations

import hashlib
import json

from plim.generation.runner import Job
from plim.generation.strategies import ContentCard, StyleExample, build_prompt
from plim.linguistics.features import LinguisticFeatureExtractor
from plim.paths import NORMALIZED, ROOT, SPLIT_MANIFEST
from plim.pipeline import allowed_records, is_verse
from plim.preprocessing.text import chunk_by_tokens, tokens
from plim.providers.base import GenerationParams
from plim.retrieval.style_rag import IndexedChunk, StyleRAGIndex

SINGLE_LETTER_WORDS = {"a", "e", "o", "u", "y", "i"}


def ocr_noise(text: str) -> float:
    """Share of suspicious tokens: isolated letters that are not Spanish words, digits mixed
    with letters, and words broken by page breaks. A heuristic used only to pick readable
    prompt examples; it never edits the corpus."""
    toks = text.split()
    if not toks:
        return 1.0
    bad = sum(
        1
        for t in toks
        if (len(t) == 1 and t.isalpha() and t.lower() not in SINGLE_LETTER_WORDS)
        or (any(c.isdigit() for c in t) and any(c.isalpha() for c in t))
        or t.endswith("-")
    )
    return bad / len(toks)


def clean_example(text: str, verse: bool) -> str:
    """Prompt-only view of a corpus chunk: drops spurious short lines produced by OCR
    (e.g. "A a", "A Y a rr"). Verse keeps every line with at least two words."""
    if verse:
        lines = [ln for ln in text.split("\n") if len(tokens(ln)) >= 2 or not ln.strip()]
        return "\n".join(lines).strip()
    return "\n\n".join(p for p in text.split("\n\n") if len(tokens(p)) >= 5)


def build_train_index(example_words: int = 350, keep_fraction: float = 0.5) -> StyleRAGIndex:
    split = json.loads(SPLIT_MANIFEST.read_text(encoding="utf-8"))["documents"]
    ext = LinguisticFeatureExtractor()
    chunks: list[IndexedChunk] = []
    for r in allowed_records()[0]:
        if split.get(r.document_id) != "train":
            continue
        text = (NORMALIZED / r.author_id / f"{r.document_id}.txt").read_text(encoding="utf-8")
        verse = is_verse(r)
        parts = (
            ["\n\n".join(text.split("\n\n")[i : i + 6]) for i in range(0, len(text.split("\n\n")), 6)]
            if verse
            else chunk_by_tokens(text, example_words)
        )
        scored = []
        for i, part in enumerate(parts):
            part = clean_example(part, verse)
            if len(tokens(part)) < example_words // 3:
                continue
            scored.append((ocr_noise(part), i, part))
        scored.sort()
        for _, i, part in scored[: max(1, int(len(scored) * keep_fraction))]:
            chunks.append(
                IndexedChunk(
                    f"{r.document_id}#{i}",
                    r.author_id,
                    r.genre,
                    "train",
                    part,
                    ext.extract(part, verse=verse),
                )
            )
    common = set.intersection(*[set(c.features) for c in chunks])
    for c in chunks:
        c.features = {k: c.features[k] for k in common}
    return StyleRAGIndex(chunks)


def _seed(*parts: str) -> int:
    return int(hashlib.sha256("|".join(parts).encode()).hexdigest()[:8], 16)


def discriminant_features(n: int = 10) -> list[str]:
    """Features whose author means differ most relative to within-author SD, across the
    measured profiles of the primary authors (used by the compact-profile variant)."""
    from plim.generation.strategies import _flat_means

    profs = [
        json.loads(p.read_text(encoding="utf-8"))
        for p in sorted((ROOT / "profiles" / "historical_authors").glob("*.profile.json"))
    ]
    means = [_flat_means(p) for p in profs]
    sds = []
    for p in profs:
        d = {}
        for group, feats in p.items():
            if group.endswith("_features") and isinstance(feats, dict):
                d.update({k: v["sd"] for k, v in feats.items() if isinstance(v, dict) and "sd" in v})
        sds.append(d)
    common = set.intersection(*[set(m) for m in means])
    score = {}
    for k in common:
        vals = [m[k] for m in means]
        sd = sum(s.get(k, 0.0) for s in sds) / len(sds)
        if sd > 0:
            score[k] = float(__import__("numpy").std(vals)) / sd
    return [k for k, _ in sorted(score.items(), key=lambda kv: -kv[1])[:n]]


def plan_variant_jobs(cfg: dict) -> list[Job]:
    """Diagnostic plans (LIFA): each variant = base strategy + prompt options + example source.
    Keys: author|task|variant|model|rep, so variants never collide with main-study keys."""
    names = [v.get("name") for v in cfg["variants"]]
    if any(not isinstance(n, str) for n in names) or len(set(names)) != len(names):
        raise ValueError(f"every variant needs a unique string 'name'; got {names}")
    run = cfg["run"]
    base = GenerationParams(**run.get("params", {}))
    cards = [ContentCard(**{**c, "required_ideas": tuple(c["required_ideas"])}) for c in cfg["content_cards"]]
    index = build_train_index()
    compact = discriminant_features()
    jobs: list[Job] = []
    for author in cfg["authors"]:
        aid, name = author["author_id"], author["display_name"]
        profile = json.loads(
            (ROOT / "profiles" / "historical_authors" / f"{aid}.profile.json").read_text(encoding="utf-8")
        )
        for card in cards:
            if card.genre not in author.get("genres", [card.genre]):
                continue
            for v in cfg["variants"]:
                if v.get("composite"):
                    jobs.extend(_composite_jobs(v, aid, name, card, cfg, index, compact, run, base))
                    continue
                strategy, opts = v["strategy"], dict(v.get("options", {}))
                if opts.get("profile_format") in ("compact", "natural"):
                    opts["compact_keys"] = compact
                examples: list[StyleExample] = []
                if strategy in ("G2", "G4", "G5"):
                    mode = v.get("examples", "random" if strategy == "G2" else "style")
                    hits = index.search(
                        k=v.get("k", 3), mode=mode, author_id=aid, seed=_seed(aid, card.task_id)
                    )
                    examples = [StyleExample(h.chunk_id, h.split, h.text) for h in hits]
                bundle = build_prompt(
                    strategy, card, author_name=name, examples=examples, profile=profile, options=opts
                )
                bundle.variant = v["name"]
                for model in run["models"]:
                    for rep in range(run.get("repetitions", 1)):
                        params = GenerationParams(
                            base.temperature, base.top_p, base.max_tokens, (base.seed or 0) + rep
                        )
                        key = f"{aid}|{card.task_id}|{v['name']}|{model}|{rep}"
                        jobs.append(Job(key, aid, card.task_id, model, rep, bundle, params))
    return jobs


def _composite_jobs(
    v: dict,
    aid: str,
    name: str,
    card: ContentCard,
    cfg: dict,
    index: StyleRAGIndex,
    compact: list[str],
    run: dict,
    base: GenerationParams,
) -> list[Job]:
    """Composite condition: each component can come from the target author or, for
    counterfactuals, from another author ("other" = next author in the config, cyclic)."""
    from plim.generation.strategies import build_composite_prompt

    ids = [a["author_id"] for a in cfg["authors"]]
    other = ids[(ids.index(aid) + 1) % len(ids)]

    def who(spec: str | None) -> str | None:
        return None if spec in (None, "none") else (aid if spec == "target" else other)

    prof_author = who(v.get("profile"))
    profile = None
    if prof_author:
        profile = json.loads(
            (ROOT / "profiles" / "historical_authors" / f"{prof_author}.profile.json").read_text(
                encoding="utf-8"
            )
        )
    examples: list[StyleExample] = []
    ex_author = who(v.get("examples_author", "target" if v.get("examples") else None))
    for src in [v["examples"]] if isinstance(v.get("examples"), str) else v.get("examples") or []:
        mode = {"random": "random", "rag": "style"}[src]
        hits = index.search(
            k=v.get("k", 3), mode=mode, author_id=ex_author, seed=_seed(str(ex_author), card.task_id, src)
        )
        examples += [StyleExample(h.chunk_id, h.split, h.text) for h in hits]
    bundle = build_composite_prompt(
        card,
        author_name=name if v.get("include_name") else None,
        profile=profile,
        profile_format=v.get("profile_format", "json"),
        compact_keys=compact,
        examples=examples,
        label=v.get("label", "CX"),
    )
    bundle.variant = v["name"]
    out = []
    for model in run["models"]:
        for rep in range(run.get("repetitions", 1)):
            params = GenerationParams(base.temperature, base.top_p, base.max_tokens, (base.seed or 0) + rep)
            out.append(
                Job(
                    f"{aid}|{card.task_id}|{v['name']}|{model}|{rep}",
                    aid,
                    card.task_id,
                    model,
                    rep,
                    bundle,
                    params,
                )
            )
    return out


def plan_jobs(cfg: dict) -> list[Job]:
    if "variants" in cfg:
        return plan_variant_jobs(cfg)
    run = cfg["run"]
    params = GenerationParams(**run.get("params", {}))
    k = run.get("n_examples", 3)
    cards = [ContentCard(**{**c, "required_ideas": tuple(c["required_ideas"])}) for c in cfg["content_cards"]]
    index = build_train_index() if any(s in cfg["strategies"] for s in ("G2", "G4", "G5")) else None
    jobs: list[Job] = []
    for author in cfg["authors"]:
        aid, name = author["author_id"], author["display_name"]
        prof_path = ROOT / "profiles" / "historical_authors" / f"{aid}.profile.json"
        profile = json.loads(prof_path.read_text(encoding="utf-8")) if prof_path.exists() else None
        for card in cards:
            if card.genre not in author.get("genres", [card.genre]):
                continue
            for strategy in cfg["strategies"]:
                examples: list[StyleExample] = []
                if index is not None and strategy in ("G2", "G4", "G5"):
                    mode = "random" if strategy == "G2" else "style"
                    hits = index.search(k=k, mode=mode, author_id=aid, seed=_seed(aid, card.task_id))
                    examples = [StyleExample(h.chunk_id, h.split, h.text) for h in hits]
                if strategy in ("G3", "G5") and profile is None:
                    continue
                bundle = build_prompt(strategy, card, author_name=name, examples=examples, profile=profile)
                for model in run["models"]:
                    for rep in range(run.get("repetitions", 1)):
                        key = f"{aid}|{card.task_id}|{strategy}|{model}|{rep}"
                        jobs.append(Job(key, aid, card.task_id, model, rep, bundle, params))
    return jobs
