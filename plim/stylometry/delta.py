"""Delta family distances over most-frequent-word (MFW) relative frequencies.

* Burrows' Delta (Burrows 2002): mean absolute difference of z-scores.
* Cosine Delta (Smith & Aldridge 2011; Evert et al. 2017): cosine distance of z-score vectors.
* Standardized Euclidean and Manhattan distances, Jensen-Shannon divergence on raw
  frequency distributions, and 1-D Wasserstein distance for scalar feature distributions.

The MFW vocabulary and the z-score parameters must be fitted on the reference (training)
corpus only and then applied to held-out or generated texts.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

import numpy as np
from scipy.spatial.distance import cosine, jensenshannon
from scipy.stats import wasserstein_distance

from plim.preprocessing.text import tokens


def mfw_vocabulary(texts: list[str], n: int = 300) -> list[str]:
    c: Counter[str] = Counter()
    for t in texts:
        c.update(tokens(t))
    return [w for w, _ in c.most_common(n)]


def relative_frequencies(texts: list[str], vocab: list[str]) -> np.ndarray:
    idx = {w: i for i, w in enumerate(vocab)}
    m = np.zeros((len(texts), len(vocab)))
    for r, t in enumerate(texts):
        toks = tokens(t)
        for w in toks:
            j = idx.get(w)
            if j is not None:
                m[r, j] += 1
        if toks:
            m[r] /= len(toks)
    return m


@dataclass
class ZScaler:
    mean: np.ndarray
    std: np.ndarray

    @classmethod
    def fit(cls, x: np.ndarray) -> ZScaler:
        std = x.std(axis=0, ddof=1) if len(x) > 1 else np.ones(x.shape[1])
        std[std == 0] = 1.0
        return cls(x.mean(axis=0), std)

    def transform(self, x: np.ndarray) -> np.ndarray:
        return (x - self.mean) / self.std


def burrows_delta(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.mean(np.abs(a - b)))


def cosine_delta(a: np.ndarray, b: np.ndarray) -> float:
    return float(cosine(a, b))


def std_euclidean(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.sqrt(np.sum((a - b) ** 2)))


def manhattan(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.sum(np.abs(a - b)))


def js_divergence(p: np.ndarray, q: np.ndarray) -> float:
    """Jensen-Shannon divergence (base 2, in [0, 1]) between two frequency vectors."""
    p = p + 1e-12
    q = q + 1e-12
    return float(jensenshannon(p / p.sum(), q / q.sum(), base=2) ** 2)


def wasserstein_1d(x: list[float], y: list[float]) -> float:
    return float(wasserstein_distance(x, y)) if x and y else float("nan")


DISTANCES = {
    "burrows_delta": burrows_delta,
    "cosine_delta": cosine_delta,
    "std_euclidean": std_euclidean,
    "manhattan": manhattan,
}


def author_centroids(z: np.ndarray, labels: list[str]) -> dict[str, np.ndarray]:
    labs = np.array(labels)
    return {a: z[labs == a].mean(axis=0) for a in sorted(set(labels))}


def nearest_centroid(
    z: np.ndarray, centroids: dict[str, np.ndarray], metric: str = "cosine_delta"
) -> list[str]:
    fn = DISTANCES[metric]
    return [min(centroids, key=lambda a: fn(row, centroids[a])) for row in z]
