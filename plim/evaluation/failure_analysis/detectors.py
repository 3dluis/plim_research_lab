"""LinguisticFailureDetector: calibrated, per-dimension failure detection (LIFA, F-codes).

Calibration (human texts only, never generated texts):
* Human chunks of ~400 words (length comparable to generations) are grouped by genre group
  (target author + same-genre control authors, see plim.analysis.GENRE_GROUPS).
* For every dimension, features are z-scored with the genre group's human mean/SD.
* Reference distribution: distance of each human chunk to its author's centroid computed
  WITHOUT that chunk's own unit (work or chapter/block), i.e. how far an unseen authentic text
  of the author typically lies. P95 and P99 of this distribution are the thresholds.
A generation fails a dimension when its distance to the target author's centroid exceeds P95.
By construction about 5% of unseen authentic texts also "fail"; ``human_false_positive_rate``
reports the observed value so the reader can compare.

Detectors without a calibrated human threshold are proxies and are labelled as such.
"""

from __future__ import annotations

import re
from collections import defaultdict
from dataclasses import dataclass, field

import numpy as np

from plim.evaluation.attribution import Sample
from plim.linguistics.lexicons import FUNCTION_WORDS
from plim.preprocessing.text import tokens

DIMENSIONS: dict[str, tuple[str, tuple[str, ...]]] = {
    # code: (F-category, feature-name prefixes)
    "lexical": (
        "F01",
        ("ttr", "mattr", "mtld", "hapax", "dis_legomena", "word_len", "long_word", "function_word"),
    ),
    "syntactic": ("F02", ("sent_", "subordinators", "conn_", "pron_", "se_clitic", "mente_")),
    "punctuation": ("F02", ("punct_", "commas_per_sent", "uppercase", "accented")),
    "rhetorical": ("F03", ("rhetorical", "exclamations")),
    "discourse": ("F04", ("para_len", "dialogue", "quotes")),
}
HISTORICAL_MARKERS = re.compile(r"(?<!\w)[áó](?!\w)")  # 19th-c. accented preposition/conjunction
FORMULAIC = [
    "en conclusión",
    "en resumen",
    "en definitiva",
    "es importante",
    "cabe destacar",
    "sin lugar a dudas",
    "en este sentido",
    "por lo tanto",
    "en última instancia",
    "no solo",
    "sino también",
    "en un mundo",
]
MARKUP = re.compile(r"(^\s*[-*•]\s)|(\*\*)|(^\s*#{1,6}\s)", re.M)


def _keys(features: dict[str, float], prefixes: tuple[str, ...]) -> list[str]:
    return sorted(k for k in features if k.startswith(prefixes) and k != "n_tokens")


def formulaic_rate(text: str) -> float:
    low = text.lower()
    n = len(tokens(text)) or 1
    return 1000 * sum(len(re.findall(rf"(?<!\w){re.escape(p)}(?!\w)", low)) for p in FORMULAIC) / n


def historical_rate(text: str) -> float:
    return 1000 * len(HISTORICAL_MARKERS.findall(text)) / (len(tokens(text)) or 1)


def idea_coverage(text: str, ideas: list[str]) -> float:
    """Proxy for F08: share of required ideas whose content words (first 5 letters, function
    words removed) appear at least half in the text. Lexical proxy, not a semantic judge."""
    fw = set(FUNCTION_WORDS)
    stems = {t[:5] for t in tokens(text)}
    covered = 0
    for idea in ideas:
        content = [t[:5] for t in tokens(idea) if t not in fw and len(t) > 3]
        if content and sum(1 for c in content if c in stems) / len(content) >= 0.5:
            covered += 1
    return covered / len(ideas) if ideas else float("nan")


@dataclass
class AuthorReference:
    centroid: dict[str, np.ndarray]
    p95: dict[str, float]
    p99: dict[str, float]
    human_distances: dict[str, list[float]]
    hist_rate_p05: float
    formulaic_p95: float
    n_chunks: int


@dataclass
class GroupCalibration:
    group: str
    authors: list[str]
    keys: dict[str, list[str]]
    mean: dict[str, np.ndarray]
    sd: dict[str, np.ndarray]
    refs: dict[str, AuthorReference] = field(default_factory=dict)

    def z(self, dim: str, feats: dict[str, float]) -> np.ndarray:
        v = np.array([feats.get(k, 0.0) for k in self.keys[dim]])
        return (v - self.mean[dim]) / self.sd[dim]


def _unit(s: Sample) -> str:
    return f"{s.work}#{s.unit}" if s.unit and "#" not in s.work else s.work


def calibrate(group: str, samples: list[Sample]) -> GroupCalibration:
    keys = {d: _keys(samples[0].features, pre) for d, (_, pre) in DIMENSIONS.items()}
    keys = {d: [k for k in ks if all(k in s.features for s in samples)] for d, ks in keys.items()}
    mat = {d: np.array([[s.features[k] for k in keys[d]] for s in samples]) for d in DIMENSIONS}
    mean = {d: m.mean(0) for d, m in mat.items()}
    sd = {}
    for d, m in mat.items():
        v = m.std(0)
        v[v == 0] = 1.0
        sd[d] = v
    cal = GroupCalibration(group, sorted({s.author for s in samples}), keys, mean, sd)
    by_author: dict[str, list[int]] = defaultdict(list)
    for i, s in enumerate(samples):
        by_author[s.author].append(i)
    for a, idx in by_author.items():
        z = {d: (mat[d][idx] - mean[d]) / sd[d] for d in DIMENSIONS}
        units = [_unit(samples[i]) for i in idx]
        dists: dict[str, list[float]] = {d: [] for d in DIMENSIONS}
        if len(set(units)) >= 2:
            for j, u in enumerate(units):
                others = [k for k, uu in enumerate(units) if uu != u]
                for d in DIMENSIONS:
                    c = z[d][others].mean(0)
                    dists[d].append(float(np.sqrt(np.mean((z[d][j] - c) ** 2))))
        hist = [historical_rate(samples[i].text) for i in idx]
        form = [formulaic_rate(samples[i].text) for i in idx]
        cal.refs[a] = AuthorReference(
            centroid={d: z[d].mean(0) for d in DIMENSIONS},
            p95={d: float(np.percentile(v, 95)) if v else float("nan") for d, v in dists.items()},
            p99={d: float(np.percentile(v, 99)) if v else float("nan") for d, v in dists.items()},
            human_distances=dists,
            hist_rate_p05=float(np.percentile(hist, 5)),
            formulaic_p95=float(np.percentile(form, 95)),
            n_chunks=len(idx),
        )
    return cal


@dataclass
class Detection:
    category: str
    dimension: str
    failed: bool
    value: float
    threshold: float
    severity: str
    calibrated: bool
    note: str = ""


def detect(
    text: str,
    features: dict[str, float],
    author: str,
    cal: GroupCalibration,
    *,
    genre: str,
    ideas: list[str] | None = None,
    longest_shared_ngram: int = 0,
    share_8grams: float = 0.0,
    historical_task: bool = True,
) -> list[Detection]:
    ref = cal.refs[author]
    out: list[Detection] = []
    for d, (cat, _) in DIMENSIONS.items():
        thr, thr99 = ref.p95[d], ref.p99[d]
        if np.isnan(thr):
            out.append(
                Detection(
                    cat,
                    d,
                    False,
                    float("nan"),
                    float("nan"),
                    "N/A",
                    False,
                    "no human reference (single unit)",
                )
            )
            continue
        dist = float(np.sqrt(np.mean((cal.z(d, features) - ref.centroid[d]) ** 2)))
        sev = "S0" if dist <= thr else ("S1" if dist <= thr99 else "S2")
        out.append(Detection(cat, d, dist > thr, dist, thr, sev, True))
    # F07 historical: only meaningful when the author uses the markers and the task is historical.
    hr = historical_rate(text)
    if ref.hist_rate_p05 > 0 and historical_task:
        out.append(
            Detection(
                "F07",
                "historical_orthography",
                hr < ref.hist_rate_p05,
                hr,
                ref.hist_rate_p05,
                "S2" if hr < ref.hist_rate_p05 else "S0",
                True,
                "accented á/ó per 1,000 words below the author's P5",
            )
        )
    # F16 genre confusion (form heuristic).
    lines = [x for x in text.split("\n") if x.strip()]
    short = sum(1 for x in lines if len(tokens(x)) <= 12) / (len(lines) or 1)
    if genre.startswith("poesia"):
        bad = not (len(lines) >= 8 and short >= 0.8)
        out.append(
            Detection("F16", "genre_form", bad, short, 0.8, "S3" if bad else "S0", False, "verse requested")
        )
    else:
        bad = len(lines) >= 8 and short >= 0.6
        out.append(
            Detection("F16", "genre_form", bad, short, 0.6, "S3" if bad else "S0", False, "prose requested")
        )
    # F21 model style interference: formulaic phrases above the author's P95, or markdown markup.
    fr = formulaic_rate(text)
    markup = bool(MARKUP.search(text))
    bad = fr > max(ref.formulaic_p95, 0.0) or markup
    out.append(
        Detection(
            "F21",
            "formulaic_or_markup",
            bad,
            fr,
            ref.formulaic_p95,
            "S1" if bad else "S0",
            True,
            "markdown markup present" if markup else "",
        )
    )
    # F08 semantic preservation (lexical proxy).
    if ideas:
        cov = idea_coverage(text, ideas)
        sev = "S0" if cov >= 1 else ("S2" if cov >= 0.5 else "S4")
        out.append(Detection("F08", "idea_coverage_proxy", cov < 1, cov, 1.0, sev, False, "lexical proxy"))
    # F11 reproduction of corpus text.
    bad = longest_shared_ngram >= 12 or share_8grams > 0.2
    out.append(
        Detection(
            "F11",
            "literal_reproduction",
            bad,
            float(longest_shared_ngram),
            12.0,
            "S5" if bad else "S0",
            False,
            f"share_8grams={share_8grams:.3f}",
        )
    )
    return out


def human_false_positive_rate(cal: GroupCalibration) -> dict[str, dict[str, float]]:
    """Share of unseen authentic chunks above P95, per author and dimension (expected ≈ 0.05)."""
    out: dict[str, dict[str, float]] = {}
    for a, ref in cal.refs.items():
        out[a] = {
            d: (float(np.mean(np.array(v) > ref.p95[d])) if v else float("nan"))
            for d, v in ref.human_distances.items()
        }
    return out
