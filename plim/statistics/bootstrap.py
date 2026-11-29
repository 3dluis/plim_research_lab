"""Cluster (grouped) bootstrap and permutation tests.

Chunks of the same work are not independent observations. Resampling is therefore done
at the group level (work), and a statistic is recomputed on all chunks of the resampled
works. This widens intervals honestly when an author has few works.
"""

from __future__ import annotations

from collections.abc import Callable, Sequence

import numpy as np


def grouped_bootstrap_ci(
    values: Sequence[float],
    groups: Sequence[str],
    stat: Callable[[np.ndarray], float] = np.mean,
    n_boot: int = 2000,
    alpha: float = 0.05,
    seed: int = 0,
) -> tuple[float, float, float]:
    vals = np.asarray(values, dtype=float)
    grp = np.asarray(groups)
    uniq = np.unique(grp)
    rng = np.random.default_rng(seed)
    point = float(stat(vals))
    if len(uniq) < 2:
        return point, float("nan"), float("nan")
    by_group = {g: vals[grp == g] for g in uniq}
    boots = np.empty(n_boot)
    for i in range(n_boot):
        pick = rng.choice(uniq, size=len(uniq), replace=True)
        boots[i] = stat(np.concatenate([by_group[g] for g in pick]))
    lo, hi = np.quantile(boots, [alpha / 2, 1 - alpha / 2])
    return point, float(lo), float(hi)


def permutation_pvalue(observed: float, null: Sequence[float], greater: bool = True) -> float:
    null_arr = np.asarray(null, dtype=float)
    hits = np.sum(null_arr >= observed) if greater else np.sum(null_arr <= observed)
    return float((hits + 1) / (len(null_arr) + 1))


def holm_correction(pvalues: dict[str, float]) -> dict[str, float]:
    items = sorted(pvalues.items(), key=lambda kv: kv[1])
    m = len(items)
    adjusted: dict[str, float] = {}
    running = 0.0
    for i, (k, p) in enumerate(items):
        running = max(running, min(1.0, (m - i) * p))
        adjusted[k] = running
    return adjusted


def cohens_d(a: Sequence[float], b: Sequence[float]) -> float:
    x, y = np.asarray(a, float), np.asarray(b, float)
    if len(x) < 2 or len(y) < 2:
        return float("nan")
    pooled = np.sqrt(((len(x) - 1) * x.var(ddof=1) + (len(y) - 1) * y.var(ddof=1)) / (len(x) + len(y) - 2))
    return float((x.mean() - y.mean()) / pooled) if pooled else float("nan")
