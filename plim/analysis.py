"""Bias and confound experiments for phase 2 (exploratory, registered in research/hypotheses.md).

Every experiment reads authentic texts and writes only to results/metrics/. Derived text
variants (e.g. orthographic normalization) exist only in memory and are labelled as such.

EXP-ORTHO-01  orthographic sensitivity: conjunction "i" -> "y" in the 1872 Hostos memoir,
              plus an MFW ablation without orthographically variable tokens.
EXP-LAYER-01  diplomatic vs normalized text layer.
EXP-TOPIC-01  closed-class function words only (less topic-dependent view).
EXP-EDIT-01   editorial mediation: attribution of the Tratado de sociología (lectures
              transcribed by students) by models fitted on the primary corpus.
EXP-PERM-01   permutation tests that respect the dependence structure: an exact test over
              all distinct author-to-book assignments, and a unit-level Monte Carlo test.
"""

from __future__ import annotations

import itertools
import json
import re
from collections import Counter, defaultdict
from dataclasses import replace

import numpy as np

from plim.evaluation.attribution import Sample, _fold_fn, lowo_evaluate, permuted_labels
from plim.paths import DIPLOMATIC, NORMALIZED, RESULTS
from plim.pipeline import build_samples

FAST_CONFIGS = [
    ("mfw", "cosine_delta"),
    ("mfw", "burrows_delta"),
    ("fw", "cosine_delta"),
    ("fw", "logreg"),
    ("handcrafted", "logreg"),
]
MEMOIR = "hostos_memoria_exposicion_1872"
CONJ_I = re.compile(r"(?<=\s)i(?=\s)")


def _units(samples: list[Sample]) -> list[Sample]:
    """Leave-one-unit-out grouping: chapters/blocks for single-work authors."""
    return [replace(s, work=f"{s.work}#{s.unit}") if s.unit else s for s in samples]


def _common(samples: list[Sample]) -> list[Sample]:
    keys = set.intersection(*[set(s.features) for s in samples])
    return [replace(s, features={k: s.features[k] for k in keys}) for s in samples]


def _per_work(res) -> dict[str, float]:
    acc: dict[str, list[int]] = defaultdict(list)
    for g, t, p in zip(res.groups, res.y_true, res.y_pred, strict=True):
        acc[g.split("::")[1]].append(int(t == p))
    return {k: float(np.mean(v)) for k, v in acc.items()}


def _summary(res) -> dict:
    return {
        "balanced_accuracy": res.balanced_accuracy,
        "macro_f1": res.macro_f1,
        "per_unit_accuracy": _per_work(res),
        "n_folds": res.n_folds,
    }


def _samples(layer=NORMALIZED) -> list[Sample]:
    return _common(_units([s for _, s in build_samples(1000, layer=layer)]))


def orthographic_sensitivity() -> dict:
    base = _samples()
    variant = [replace(s, text=CONJ_I.sub("y", s.text)) if s.work.startswith(MEMOIR) else s for s in base]
    n_repl = sum(len(CONJ_I.findall(s.text)) for s in base if s.work.startswith(MEMOIR))
    out: dict = {"experiment": "EXP-ORTHO-01", "memoir_conjunction_replacements": n_repl, "configs": {}}
    for view, method in [("mfw", "cosine_delta"), ("mfw", "burrows_delta"), ("mfw_noortho", "cosine_delta")]:
        for label, data in (("original", base), ("i_to_y_variant", variant)):
            if view == "mfw_noortho" and label == "i_to_y_variant":
                continue
            r = lowo_evaluate(data, view, method)
            out["configs"][f"{view}/{method}/{label}"] = {
                **_summary(r),
                "memoir_accuracy": _per_work(r).get(MEMOIR),
            }
    out["note"] = (
        "The i->y variant is an in-memory derived text used only for this sensitivity analysis; "
        "authentic and normalized files are unchanged."
    )
    return out


def layer_comparison() -> dict:
    out: dict = {"experiment": "EXP-LAYER-01", "configs": {}}
    for name, layer in (("diplomatic", DIPLOMATIC), ("normalized", NORMALIZED)):
        data = _samples(layer)
        for view, method in FAST_CONFIGS:
            out["configs"][f"{view}/{method}/{name}"] = _summary(lowo_evaluate(data, view, method))
    return out


def topic_view() -> dict:
    data = _samples()
    out: dict = {"experiment": "EXP-TOPIC-01", "configs": {}}
    for view, method in [("fw", "cosine_delta"), ("fw", "logreg"), ("mfw", "cosine_delta"), ("char", "svm")]:
        out["configs"][f"{view}/{method}"] = _summary(lowo_evaluate(data, view, method))
    return out


def editorial_bias() -> dict:
    """Fit on all primary chunks, predict the complementary Tratado chunks."""
    primary = _common([s for _, s in build_samples(1000)])
    tratado = [s for _, s in build_samples(1000, roles=("complementary",))]
    keys = set(primary[0].features)
    tratado = [replace(s, features={k: s.features.get(k, 0.0) for k in keys}) for s in tratado]
    out: dict = {"experiment": "EXP-EDIT-01", "n_tratado_chunks": len(tratado), "configs": {}}
    for view, method in FAST_CONFIGS + [("char", "svm")]:
        pred = _fold_fn(view, method, 300)(primary, tratado)
        c = Counter(pred)
        out["configs"][f"{view}/{method}"] = {
            "share_attributed_to_hostos": c["eugenio_maria_de_hostos"] / len(pred),
            "predictions": dict(c),
        }
    # Distances between the Tratado centroid and each primary unit (MFW z-scores fitted on primary).
    from plim.stylometry.delta import ZScaler, cosine_delta, mfw_vocabulary, relative_frequencies

    vocab = mfw_vocabulary([s.text for s in primary], 300)
    sc = ZScaler.fit(relative_frequencies([s.text for s in primary], vocab))
    zt = sc.transform(relative_frequencies([s.text for s in tratado], vocab)).mean(axis=0)
    units = defaultdict(list)
    for s in primary:
        units[f"{s.author}|{s.work}"].append(s.text)
    out["cosine_delta_tratado_to"] = {
        u: cosine_delta(zt, sc.transform(relative_frequencies(t, vocab)).mean(axis=0))
        for u, t in units.items()
    }
    return out


def _book(s: Sample) -> str:
    return f"{s.author}::{s.work.split('#')[0]}"


def exact_book_permutation(view: str, method: str) -> dict:
    """Exact test: author labels are reassigned to whole books (independent units) in every
    distinct way; the statistic is the leave-one-unit-out balanced accuracy."""
    data = _samples()
    books = sorted({_book(s) for s in data})
    labels = [b.split("::")[0] for b in books]
    observed = lowo_evaluate(data, view, method).balanced_accuracy
    assignments = sorted(set(itertools.permutations(labels)))
    null = []
    for perm in assignments:
        mapping = dict(zip(books, perm, strict=True))
        relabelled = [replace(s, author=mapping[_book(s)]) for s in data]
        null.append(lowo_evaluate(relabelled, view, method).balanced_accuracy)
    p = sum(1 for x in null if x >= observed - 1e-12) / len(null)
    return {
        "view": view,
        "method": method,
        "books": books,
        "observed_balanced_accuracy": observed,
        "n_distinct_assignments": len(assignments),
        "null": null,
        "p_exact": p,
        "p_floor": 1 / len(assignments),
    }


def unit_permutation(view: str, method: str, n: int = 999, seed: int = 0) -> dict:
    data = _samples()
    observed = lowo_evaluate(data, view, method).balanced_accuracy
    null = [
        lowo_evaluate(permuted_labels(data, seed=seed + i), view, method).balanced_accuracy for i in range(n)
    ]
    return {
        "view": view,
        "method": method,
        "observed_balanced_accuracy": observed,
        "n_permutations": n,
        "null_mean": float(np.mean(null)),
        "null_q95": float(np.quantile(null, 0.95)),
        "null_max": float(np.max(null)),
        "p_monte_carlo": (sum(1 for x in null if x >= observed) + 1) / (n + 1),
        "caveat": "units of one book are exchangeable here although they are not independent; "
        "read together with the exact book-level test",
    }


def run_all(n_unit_perm: int = 999) -> dict:
    res = {
        "orthography": orthographic_sensitivity(),
        "layers": layer_comparison(),
        "topic": topic_view(),
        "editorial": editorial_bias(),
        "permutation_exact_books": [exact_book_permutation(v, m) for v, m in FAST_CONFIGS],
        "permutation_units": [
            unit_permutation(v, m, n_unit_perm) for v, m in [("mfw", "cosine_delta"), ("fw", "cosine_delta")]
        ],
    }
    out = RESULTS / "metrics" / "phase2b_bias_experiments.json"
    out.write_text(json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8")
    return res


# EXP-GENRE-01: attribution within one genre, against control authors of the same genre and
# period. Units: the work when an author has >= 2 works in the group; otherwise the author's
# chapters (Penson) or five contiguous blocks of the book (dependent units, flagged).
GENRE_GROUPS = {
    "ensayo": ["eugenio_maria_de_hostos", "americo_lugo", "emiliano_tejera"],
    "narrativa": ["cesar_nicolas_penson", "ricardo_palma", "javier_angulo_guridi", "manuel_de_jesus_galvan"],
    "poesia": [
        "salome_urena",
        "jose_joaquin_perez",
        "gertrudis_gomez_de_avellaneda",
        "jose_gautier_benitez",
        "gaston_fernando_deligne",
    ],
}
GENRE_CONFIGS = [("fw", "cosine_delta"), ("mfw", "cosine_delta"), ("handcrafted", "logreg"), ("char", "svm")]


def _group_samples(
    group: str, chunk_size: int = 1000, n_blocks: int = 5, min_work_chunks: int = 10
) -> list[Sample]:
    """Samples of one genre group. Only texts of the group's genre enter (prose groups exclude
    verse and vice versa). A work counts as independent only with >= ``min_work_chunks``
    chunks; an author with fewer than two such works has its main book split into its declared
    chapters or into contiguous blocks (dependent units), and its minor works become extra units."""
    authors = set(GENRE_GROUPS[group])
    want_verse = group == "poesia"
    data = [
        s
        for _, s in build_samples(chunk_size, roles=("primary", "control"))
        if s.author in authors and s.genre.startswith("poesia") == want_verse
    ]
    by_author: dict[str, list[Sample]] = defaultdict(list)
    for s in data:
        by_author[s.author].append(s)
    out: list[Sample] = []
    for items in by_author.values():
        sizes = Counter(s.work for s in items)
        substantial = [w for w, n in sizes.items() if n >= min_work_chunks]
        if len(substantial) >= 2:
            out.extend(replace(s, unit="") for s in items)
            continue
        main = [s for s in items if s.work in substantial]
        out.extend(replace(s, unit="") for s in items if s.work not in substantial)
        if any(s.unit for s in main):
            out.extend(replace(s, work=f"{s.work}#{s.unit}") for s in main)
        else:
            k = min(n_blocks, len(main))
            for i, s in enumerate(main):
                b = f"block{i * k // len(main) + 1}"
                out.append(replace(s, work=f"{s.work}#{b}", unit=b))
    return _common(out)


def genre_controlled(
    exact_configs: tuple[tuple[str, str], ...] = (("fw", "cosine_delta"), ("handcrafted", "logreg")),
    max_assignments: int = 200,
) -> dict:
    res: dict = {"experiment": "EXP-GENRE-01", "groups": {}}
    for group in GENRE_GROUPS:
        data = _group_samples(group)
        books = sorted({_book(s) for s in data})
        info: dict = {
            "authors": {a: sum(1 for s in data if s.author == a) for a in GENRE_GROUPS[group]},
            "independent_books": books,
            "units": sorted({f"{s.author}::{s.work}" for s in data}),
            "configs": {},
        }
        for view, method in GENRE_CONFIGS:
            r = lowo_evaluate(data, view, method)
            info["configs"][f"{view}/{method}"] = _summary(r) | {
                "per_author_recall": {
                    a: float(np.mean([t == p for t, p in zip(r.y_true, r.y_pred, strict=True) if t == a]))
                    for a in sorted(set(r.y_true))
                }
            }
        info["exact_book_permutation"] = []
        for view, method in exact_configs:
            labels = [b.split("::")[0] for b in books]
            observed = info["configs"][f"{view}/{method}"]["balanced_accuracy"]
            null = []
            assignments = sorted(set(itertools.permutations(labels)))
            exact = len(assignments) <= max_assignments
            if not exact:
                # Restricted Monte Carlo: seeded random book-level assignments.
                rng = np.random.default_rng(20261129)
                idx = rng.choice(len(assignments), size=max_assignments - 1, replace=False)
                assignments = [assignments[i] for i in sorted(idx)]
            for perm in assignments:
                mapping = dict(zip(books, perm, strict=True))
                null.append(
                    lowo_evaluate(
                        [replace(s, author=mapping[_book(s)]) for s in data], view, method
                    ).balanced_accuracy
                )
            info["exact_book_permutation"].append(
                {
                    "view": view,
                    "method": method,
                    "observed": observed,
                    "n_assignments": len(null),
                    "test": "exact"
                    if exact
                    else f"restricted Monte Carlo ({len(null)} book-level assignments)",
                    "p": (sum(1 for x in null if x >= observed - 1e-12) / len(null))
                    if exact
                    else (sum(1 for x in null if x >= observed - 1e-12) + 1) / (len(null) + 1),
                    "null_mean": float(np.mean(null)),
                }
            )
        res["groups"][group] = info
    (RESULTS / "metrics" / "phase2c_genre_controlled.json").write_text(
        json.dumps(res, indent=1, ensure_ascii=False), encoding="utf-8"
    )
    return res


def editorial_bias_genre_controlled() -> dict:
    """EXP-EDIT-01b: the Tratado against the essay group only (Hostos, Lugo, Tejera), so that
    attribution to Hostos cannot come from genre alone."""
    essay = _common(
        [
            s
            for _, s in build_samples(1000, roles=("primary", "control"))
            if s.author in GENRE_GROUPS["ensayo"]
        ]
    )
    tratado = [
        s for _, s in build_samples(1000, roles=("complementary",)) if s.author == "eugenio_maria_de_hostos"
    ]
    tratado = [s for s in tratado if s.work == "hostos_tratado_sociologia"] or tratado
    keys = set(essay[0].features)
    tratado = [replace(s, features={k: s.features.get(k, 0.0) for k in keys}) for s in tratado]
    out: dict = {"experiment": "EXP-EDIT-01b", "n_tratado_chunks": len(tratado), "configs": {}}
    for view, method in FAST_CONFIGS + [("char", "svm")]:
        pred = _fold_fn(view, method, 300)(essay, tratado)
        c = Counter(pred)
        out["configs"][f"{view}/{method}"] = {
            "share_attributed_to_hostos": c["eugenio_maria_de_hostos"] / len(pred),
            "predictions": dict(c),
        }
    path = RESULTS / "metrics" / "phase2b_bias_experiments.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    data["editorial_genre_controlled"] = out
    path.write_text(json.dumps(data, indent=1, ensure_ascii=False), encoding="utf-8")
    return out
