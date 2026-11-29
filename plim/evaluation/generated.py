"""Evaluation of LLM generations against authentic texts (StyleEvaluationEngine, first version).

Evaluator models (Delta, classifiers) are fitted only on human primary texts and are never the
models that generated the texts. Generations are read from their immutable JSONL log and are
never edited; derived metrics are written to results/metrics/.

Metrics per generation:
* attribution by several evaluator views (which author does the text look like?);
* Cosine Delta to every author centroid and rank of the target author;
* literal reproduction: longest token n-gram shared with the author's corpus and share of
  8-grams found in it;
* length.
Aggregates per strategy: target-attribution rate, mean distance to target, and the mean
distance between author centroids of generations (diversity, H6) compared with human texts.
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

import numpy as np

from plim.evaluation.attribution import Sample, _fold_fn
from plim.linguistics.features import LinguisticFeatureExtractor
from plim.paths import GENERATED, RESULTS
from plim.pipeline import build_samples
from plim.preprocessing.text import tokens
from plim.stylometry.delta import ZScaler, cosine_delta, mfw_vocabulary, relative_frequencies

# v1: cross-genre evaluators (results/metrics/generated_eval_<run>.json, kept unchanged).
# v2: adds genre-controlled evaluators (target + same-genre control authors).
EVALUATOR_VERSION = 2
EVAL_VIEWS = [("fw", "cosine_delta"), ("mfw", "cosine_delta"), ("char", "svm"), ("handcrafted", "logreg")]


def _ngrams(toks: list[str], n: int) -> set[tuple[str, ...]]:
    return {tuple(toks[i : i + n]) for i in range(len(toks) - n + 1)}


def longest_shared_ngram(gen: list[str], corpus_ngrams: dict[int, set], max_n: int = 16) -> int:
    """Longest shared n-gram length, capped at max_n (a value equal to the cap means ">= cap")."""
    best = 0
    for n in range(4, max_n + 1):
        if n not in corpus_ngrams or not (_ngrams(gen, n) & corpus_ngrams[n]):
            break
        best = n
    return best


def verse_compliance(text: str, max_words: int = 12, min_lines: int = 8) -> bool:
    """A text counts as verse when it has at least ``min_lines`` lines and 80% of them have at
    most ``max_words`` words. Surface heuristic; it does not judge metre or rhyme."""
    lines = [x for x in text.split("\n") if x.strip()]
    if len(lines) < min_lines:
        return False
    return sum(1 for x in lines if len(tokens(x)) <= max_words) / len(lines) >= 0.8


def evaluate_run(run_id: str, chunk_size: int = 500) -> dict:
    path = GENERATED / run_id / "generations.jsonl"
    recs = [json.loads(x) for x in path.read_text(encoding="utf-8").splitlines() if x.strip()]
    recs = [r for r in recs if r.get("text") and not r.get("error")]
    human = [s for _, s in build_samples(chunk_size)]
    keys = set.intersection(*[set(s.features) for s in human])
    for s in human:
        s.features = {k: s.features[k] for k in keys}
    ext = LinguisticFeatureExtractor()
    gens = []
    for r in recs:
        verse = r["task_id"].endswith("poesia")
        f = ext.extract(r["text"], verse=verse)
        gens.append(
            Sample(r["text"], r["author_id"], r["key"], "generated", {k: f.get(k, 0.0) for k in keys})
        )
    preds = {f"{v}/{m}": _fold_fn(v, m, 300)(human, gens) for v, m in EVAL_VIEWS}

    # Genre-controlled evaluators: each generation competes only with authors of its own genre
    # (target + control authors), fitted on human texts of that genre. This removes the trivial
    # "an essay looks like Hostos" effect seen with the cross-genre evaluator.
    from plim.analysis import GENRE_GROUPS

    group_of = {a: g for g, members in GENRE_GROUPS.items() for a in members}
    pool = [s for _, s in build_samples(chunk_size, roles=("primary", "control"))]
    preds_genre: dict[str, list[str]] = {f"{v}/{m}": [""] * len(gens) for v, m in EVAL_VIEWS}
    for grp, members in GENRE_GROUPS.items():
        idx = [i for i, r in enumerate(recs) if group_of.get(r["author_id"]) == grp]
        if not idx:
            continue
        want_verse = grp == "poesia"
        train = [s for s in pool if s.author in members and s.genre.startswith("poesia") == want_verse]
        gkeys = set.intersection(*[set(s.features) for s in train]) & keys
        train = [Sample(s.text, s.author, s.work, s.genre, {k: s.features[k] for k in gkeys}) for s in train]
        gsub = [
            Sample(
                gens[i].text,
                gens[i].author,
                gens[i].work,
                "generated",
                {k: gens[i].features.get(k, 0.0) for k in gkeys},
            )
            for i in idx
        ]
        for v, m in EVAL_VIEWS:
            for i, pred in zip(idx, _fold_fn(v, m, 300)(train, gsub), strict=True):
                preds_genre[f"{v}/{m}"][i] = pred

    vocab = mfw_vocabulary([s.text for s in human], 300)
    sc = ZScaler.fit(relative_frequencies([s.text for s in human], vocab))
    zh = sc.transform(relative_frequencies([s.text for s in human], vocab))
    authors = sorted({s.author for s in human})
    cent = {a: zh[[i for i, s in enumerate(human) if s.author == a]].mean(axis=0) for a in authors}
    zg = sc.transform(relative_frequencies([g.text for g in gens], vocab))

    corpus_tokens: dict[str, list[str]] = defaultdict(list)
    for s in human:
        corpus_tokens[s.author].extend(tokens(s.text))
    corpus_ng = {a: {n: _ngrams(t, n) for n in range(4, 17)} for a, t in corpus_tokens.items()}

    rows = []
    for i, (r, g) in enumerate(zip(recs, gens, strict=True)):
        d = {a: cosine_delta(zg[i], cent[a]) for a in authors}
        gt = tokens(g.text)
        eights = _ngrams(gt, 8)
        rows.append(
            {
                "key": r["key"],
                "author_id": r["author_id"],
                "task_id": r["task_id"],
                "strategy": r["strategy"],
                "model_id": r["model_id"],
                "text_sha256": r["text_sha256"],
                "n_words": len(gt),
                "genre_requested": "poesia" if r["task_id"].endswith("poesia") else "prosa",
                "verse_compliant": verse_compliance(g.text) if r["task_id"].endswith("poesia") else None,
                "predicted": {k: v[i] for k, v in preds.items()},
                "predicted_genre_controlled": {k: v[i] for k, v in preds_genre.items()},
                "cosine_delta_to": d,
                "target_rank": sorted(d, key=lambda a: d[a]).index(r["author_id"]) + 1,
                "longest_shared_ngram": longest_shared_ngram(gt, corpus_ng[r["author_id"]]),
                "share_8grams_in_author_corpus": (len(eights & corpus_ng[r["author_id"]][8]) / len(eights))
                if eights
                else 0.0,
            }
        )
    by_strategy: dict[str, dict] = {}
    for st in sorted({r["strategy"] for r in rows}):
        sub = [r for r in rows if r["strategy"] == st]
        gen_cent = {}
        for a in authors:
            idx = [i for i, r in enumerate(rows) if r["strategy"] == st and r["author_id"] == a]
            if idx:
                gen_cent[a] = zg[idx].mean(axis=0)
        pair = [
            cosine_delta(gen_cent[a], gen_cent[b])
            for i, a in enumerate(gen_cent)
            for b in list(gen_cent)[i + 1 :]
        ]
        by_strategy[st] = {
            "n": len(sub),
            "target_attribution_rate": {
                k: float(np.mean([r["predicted"][k] == r["author_id"] for r in sub])) for k in preds
            },
            "target_attribution_rate_genre_controlled": {
                k: float(np.mean([r["predicted_genre_controlled"][k] == r["author_id"] for r in sub]))
                for k in preds
            },
            "mean_cosine_delta_to_target": float(
                np.mean([r["cosine_delta_to"][r["author_id"]] for r in sub])
            ),
            "mean_target_rank": float(np.mean([r["target_rank"] for r in sub])),
            "mean_between_author_distance_generated": float(np.mean(pair)) if pair else None,
            "max_longest_shared_ngram": max(r["longest_shared_ngram"] for r in sub),
            "mean_words": float(np.mean([r["n_words"] for r in sub])),
            "verse_compliance_rate": (
                float(np.mean([r["verse_compliant"] for r in sub if r["verse_compliant"] is not None]))
                if any(r["verse_compliant"] is not None for r in sub)
                else None
            ),
        }
    human_pair = [cosine_delta(cent[a], cent[b]) for i, a in enumerate(authors) for b in authors[i + 1 :]]
    out = {
        "run_id": run_id,
        "evaluator_chunk_size_tokens": chunk_size,
        "evaluator_views": [f"{v}/{m}" for v, m in EVAL_VIEWS],
        "n_generations_evaluated": len(rows),
        "n_generations_excluded_error_or_empty": sum(1 for x in path.read_text().splitlines() if x.strip())
        - len(rows),
        "human_mean_between_author_distance": float(np.mean(human_pair)),
        "by_strategy": by_strategy,
        "generations": rows,
        "caveats": [
            "the cross-genre evaluator ('target_attribution_rate') rewards genre: each primary author writes one genre; use 'target_attribution_rate_genre_controlled', where a text competes only with same-genre authors (target + controls)",
            "generated texts (~250-450 words) are shorter than the human chunks used to fit evaluators (500 words)",
            "content preservation and factual consistency are not evaluated in this version",
        ],
    }
    # Evaluations are versioned: a new evaluator never overwrites a published metrics file.
    out["evaluator_version"] = EVALUATOR_VERSION
    dest: Path = RESULTS / "metrics" / f"generated_eval_{run_id}_evalv{EVALUATOR_VERSION}.json"
    dest.write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
    return out
