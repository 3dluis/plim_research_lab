"""Linguistic Identity Profile builder.

Profiles are computed only from measured features of train-split chunks. Each scalar
feature carries mean, SD and a work-grouped bootstrap 95% CI. Nothing in the profile is
written from general knowledge about the author.
"""

from __future__ import annotations

import datetime as dt
from collections import defaultdict

import numpy as np

from plim.statistics.bootstrap import grouped_bootstrap_ci

PROFILE_VERSION = "0.1.0"

GROUPS = {
    "lexical_features": (
        "ttr",
        "mattr",
        "mtld",
        "hapax",
        "dis_legomena",
        "word_len",
        "long_word",
        "function_word",
    ),
    "syntactic_features": ("sent_", "subordinators", "conn_", "pron_", "se_clitic", "mente_"),
    "punctuation_features": ("punct_", "commas_per_sent", "uppercase", "accented"),
    "discursive_features": ("para_len", "rhetorical", "exclamations", "dialogue", "quotes", "numbers"),
    "poetic_features": ("verse_", "stanza", "rhyme", "enjambment"),
}


def _group_of(feature: str) -> str | None:
    for g, prefixes in GROUPS.items():
        if feature.startswith(prefixes):
            return g
    return None


def build_profile(
    author_id: str,
    chunks: list[dict[str, float]],
    works: list[str],
    genres: list[str],
    document_ids: list[str],
    historical_period: str,
    limitations: list[str] | None = None,
) -> dict:
    groups: dict[str, dict[str, dict[str, object]]] = defaultdict(dict)
    keys = sorted({k for c in chunks for k in c})
    for k in keys:
        g = _group_of(k)
        if g is None:
            continue
        vals = [c.get(k, 0.0) for c in chunks]
        point, lo, hi = grouped_bootstrap_ci(vals, works, n_boot=1000)
        groups[g][k] = {
            "mean": round(point, 4),
            "sd": round(float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0, 4),
            "ci95": None if np.isnan(lo) else [round(lo, 4), round(hi, 4)],
        }
    n_works = len(set(works))
    lim = list(limitations or [])
    if n_works < 3:
        lim.append(f"only {n_works} independent works: confidence intervals are unstable or undefined")
    if len(set(genres)) == 1:
        lim.append(f"single genre ({genres[0]}): profile may encode genre rather than author")
    return {
        "author_id": author_id,
        "profile_version": PROFILE_VERSION,
        "created_at": dt.date.today().isoformat(),
        "language": "es",
        "historical_period": historical_period,
        "genres": sorted(set(genres)),
        **{g: dict(groups.get(g, {})) for g in GROUPS},
        "rhetorical_features": {},
        "style_embeddings": {},
        "genre_profiles": {},
        "representative_documents": sorted(set(document_ids)),
        "n_chunks": len(chunks),
        "n_works": n_works,
        "confidence_note": "ci95 = work-grouped bootstrap (1000 resamples); null when fewer than 2 works",
        "limitations": lim,
        "evidence": [f"computed from {len(chunks)} train chunks of {n_works} works"],
    }
