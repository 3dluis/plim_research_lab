"""Publication figures, generated only from results/metrics/*.json (bilingual: es / en).

Each figure is written as PNG and SVG to results/figures/ together with a CSV holding the exact
values drawn (the table view), so every published chart links back to its data and code.
Palette: validated categorical slots (blue, orange, aqua); every mark carries a direct label
because the orange and aqua slots are below 3:1 contrast on white.
"""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

from plim.paths import RESULTS  # noqa: E402

INK, INK2, GRID = "#191919", "#666666", "#e7e7e7"
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
AUTHOR_COLOR = {"eugenio_maria_de_hostos": BLUE, "cesar_nicolas_penson": ORANGE, "salome_urena": AQUA}
AUTHOR_NAME = {
    "eugenio_maria_de_hostos": "Hostos",
    "cesar_nicolas_penson": "Penson",
    "salome_urena": "Salomé Ureña",
}
FIG = RESULTS / "figures"
DISCLAIMER = {
    "es": "Datos: textos auténticos de dominio público. PLIM Research Lab.",
    "en": "Data: authentic public-domain texts. PLIM Research Lab.",
}


def num(v: float, lang: str, digits: int = 2) -> str:
    """Decimal comma in Spanish, decimal point in English."""
    txt = f"{v:.{digits}f}"
    return txt.replace(".", ",") if lang == "es" else txt


def _style(ax) -> None:
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=INK2, length=0)
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)


def _save(fig, name: str, rows: list[dict]) -> list[Path]:
    FIG.mkdir(parents=True, exist_ok=True)
    out = []
    for ext in ("png", "svg"):
        p = FIG / f"{name}.{ext}"
        fig.savefig(p, dpi=200, bbox_inches="tight", facecolor="white")
        out.append(p)
    plt.close(fig)
    csv_path = FIG / f"{name}.csv"
    with csv_path.open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return out + [csv_path]


def attribution_vs_null(lang: str = "es") -> list[Path]:
    s = json.loads((RESULTS / "metrics" / "attribution_lounit_c1000.json").read_text(encoding="utf-8"))
    rows: list[dict[str, Any]] = []
    for r in s["results"]:
        null = r["permutation_null_balanced_accuracy"]
        rows.append(
            {
                "config": f"{r['view']}/{r['method']}",
                "balanced_accuracy": round(r["balanced_accuracy"], 4),
                "null_mean": round(sum(null) / len(null), 4),
                "null_max": round(max(null), 4),
            }
        )
    rows.sort(key=lambda x: x["balanced_accuracy"])
    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    y = range(len(rows))
    for i, r in enumerate(rows):
        ax.plot([r["null_mean"], r["null_max"]], [i, i], color=INK2, linewidth=2, solid_capstyle="round")
        ax.plot(r["null_mean"], i, "o", color="white", markeredgecolor=INK2, markersize=8)
        ax.plot(
            r["balanced_accuracy"],
            i,
            "o",
            color=BLUE,
            markersize=9,
            markeredgecolor="white",
            markeredgewidth=2,
        )
        ax.text(
            r["balanced_accuracy"] + 0.012,
            i,
            num(r["balanced_accuracy"], lang),
            va="center",
            color=INK,
            fontsize=9,
        )
    ax.set_yticks(list(y), [r["config"] for r in rows], fontsize=9, color=INK)
    ax.set_xlim(0, 1.08)
    _style(ax)
    t: Any = {
        "es": (
            "Atribución con exclusión de capítulo o bloque",
            "Azul: exactitud equilibrada observada. Gris: nula por permutación (media → máximo, 20 perm.)",
            "Exactitud equilibrada",
        ),
        "en": (
            "Attribution, leave-one-chapter/block-out",
            "Blue: observed balanced accuracy. Grey: permutation null (mean → max, 20 perm.)",
            "Balanced accuracy",
        ),
    }[lang]
    ax.set_title(t[0], loc="left", color=INK, fontsize=12, pad=18)
    ax.text(0, 1.02, t[1], transform=ax.transAxes, color=INK2, fontsize=8.5)
    ax.set_xlabel(t[2], color=INK2, fontsize=9)
    fig.text(0.01, -0.04, DISCLAIMER[lang], color=INK2, fontsize=7.5)
    return _save(fig, f"phase2_attribution_vs_null_{lang}", rows)


def orthography_conjunction(lang: str = "es") -> list[Path]:
    from plim.paths import NORMALIZED
    from plim.preprocessing.text import tokens

    docs = [
        ("eugenio_maria_de_hostos", "hostos_memoria_certamen_1872_chile", "Hostos, Memoria (Chile, 1872)"),
        ("eugenio_maria_de_hostos", "hostos_moral_social_1906_columbia", "Hostos, Moral social (1906)"),
        (
            "eugenio_maria_de_hostos",
            "hostos_lecciones_derecho_constitucional_1908_bne",
            "Hostos, Lecciones (1908)",
        ),
        ("cesar_nicolas_penson", "penson_cosas_anejas_1891_harvard", "Penson, Cosas añejas (1891)"),
        ("salome_urena", "salome_poesias_1880_ia_uc", "Salomé Ureña, Poesías (1880)"),
    ]
    rows: list[dict[str, Any]] = []
    for a, d, label in docs:
        toks = tokens((NORMALIZED / a / f"{d}.txt").read_text(encoding="utf-8"))
        rows.append(
            {
                "document": label,
                "y_per_1000": round(1000 * toks.count("y") / len(toks), 2),
                "i_per_1000": round(1000 * toks.count("i") / len(toks), 2),
            }
        )
    fig, axes = plt.subplots(1, 2, figsize=(8.2, 3.2), sharey=True)
    for ax, key, title in ((axes[0], "y_per_1000", "«y»"), (axes[1], "i_per_1000", "«i»")):
        vals = [r[key] for r in rows]
        bars = ax.barh(
            range(len(rows)),
            vals,
            color=[BLUE if "Hostos" in r["document"] else INK2 for r in rows],
            height=0.6,
        )
        for b, v in zip(bars, vals, strict=True):
            ax.text(
                v + 0.6, b.get_y() + b.get_height() / 2, num(v, lang, 1), va="center", fontsize=8.5, color=INK
            )
        ax.set_title(title, color=INK, fontsize=11)
        ax.set_xlim(0, 48)
        _style(ax)
    axes[0].set_yticks(range(len(rows)), [r["document"] for r in rows], fontsize=8.5, color=INK)
    t: Any = {
        "es": ("Conjunción copulativa por cada 1.000 palabras", "Ocurrencias por 1.000 palabras"),
        "en": ("Copulative conjunction per 1,000 words", "Occurrences per 1,000 words"),
    }[lang]
    fig.suptitle(t[0], x=0.01, y=1.04, ha="left", color=INK, fontsize=12)
    for ax in axes:
        ax.set_xlabel(t[1], color=INK2, fontsize=8.5)
    fig.text(0.01, -0.06, DISCLAIMER[lang], color=INK2, fontsize=7.5)
    return _save(fig, f"phase2_orthography_conjunction_{lang}", rows)


def within_between_distances(lang: str = "es") -> list[Path]:
    d = json.loads((RESULTS / "metrics" / "unit_distances_c1000.json").read_text(encoding="utf-8"))
    labels: dict[str, Any] = {
        "es": {
            "within": "dentro de",
            "between": "entre autores",
            "units": {
                "eugenio_maria_de_hostos": "(3 obras)",
                "cesar_nicolas_penson": "(11 tradiciones, un libro)",
                "salome_urena": "(5 bloques, un libro)",
            },
        },
        "en": {
            "within": "within",
            "between": "between authors",
            "units": {
                "eugenio_maria_de_hostos": "(3 works)",
                "cesar_nicolas_penson": "(11 tales, one book)",
                "salome_urena": "(5 blocks, one book)",
            },
        },
    }[lang]
    rows = [
        {
            "comparison": f"{labels['within']} {AUTHOR_NAME[a]} {labels['units'][a]}",
            "mean_cosine_delta": round(v, 3),
            "author": a,
        }
        for a, v in sorted(d["within_author_mean"].items(), key=lambda kv: kv[1])
    ]
    rows.append(
        {
            "comparison": labels["between"],
            "mean_cosine_delta": round(d["between_authors_mean"], 3),
            "author": "",
        }
    )
    fig, ax = plt.subplots(figsize=(7.2, 2.8))
    for i, r in enumerate(rows):
        c = AUTHOR_COLOR.get(r["author"], INK)
        ax.barh(i, r["mean_cosine_delta"], color=c, height=0.55)
        ax.text(
            r["mean_cosine_delta"] + 0.02,
            i,
            num(r["mean_cosine_delta"], lang),
            va="center",
            fontsize=9,
            color=INK,
        )
    ax.set_yticks(range(len(rows)), [r["comparison"] for r in rows], fontsize=9, color=INK)
    ax.set_xlim(0, 1.3)
    _style(ax)
    t: Any = {
        "es": (
            "Distancia estilométrica media (Cosine Delta, 300 MFW)",
            "0 = perfiles idénticos. Los capítulos de un mismo libro no son independientes.",
        ),
        "en": (
            "Mean stylometric distance (Cosine Delta, 300 MFW)",
            "0 = identical profiles. Chapters of one book are not independent.",
        ),
    }[lang]
    ax.set_title(t[0], loc="left", color=INK, fontsize=12, pad=18)
    ax.text(0, 1.03, t[1], transform=ax.transAxes, color=INK2, fontsize=8.5)
    fig.text(0.01, -0.06, DISCLAIMER[lang], color=INK2, fontsize=7.5)
    return _save(fig, f"phase2_within_between_distance_{lang}", rows)


def make_phase2() -> list[Path]:
    out: list[Path] = []
    for lang in ("es", "en"):
        out += attribution_vs_null(lang) + orthography_conjunction(lang) + within_between_distances(lang)
    return out


def pilot_strategies(run_id: str, lang: str = "es") -> list[Path]:
    """Two panels (different measures, so no shared axis): target-attribution rate per
    strategy, and mean between-author distance of generations vs. human texts."""
    r = json.loads((RESULTS / "metrics" / f"generated_eval_{run_id}.json").read_text(encoding="utf-8"))
    human = r["human_mean_between_author_distance"]
    rows = [
        {
            "strategy": st,
            "n": v["n"],
            "target_rate_fw_cosine_delta": round(v["target_attribution_rate"]["fw/cosine_delta"], 3),
            "target_rate_char_svm": round(v["target_attribution_rate"]["char/svm"], 3),
            "between_author_distance_generated": round(v["mean_between_author_distance_generated"], 3),
            "between_author_distance_human": round(human, 3),
        }
        for st, v in r["by_strategy"].items()
    ]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.4))
    ys = range(len(rows))
    for i, row in enumerate(rows):
        a1.plot(
            row["target_rate_fw_cosine_delta"],
            i,
            "o",
            color=BLUE,
            markersize=9,
            markeredgecolor="white",
            markeredgewidth=2,
        )
        a1.text(
            row["target_rate_fw_cosine_delta"] + 0.04,
            i,
            num(row["target_rate_fw_cosine_delta"], lang),
            va="center",
            fontsize=8.5,
            color=INK,
        )
        a2.barh(i, row["between_author_distance_generated"], color=ORANGE, height=0.55)
        a2.text(
            row["between_author_distance_generated"] + 0.03,
            i,
            num(row["between_author_distance_generated"], lang),
            va="center",
            fontsize=8.5,
            color=INK,
        )
    a2.axvline(human, color=INK, linewidth=1.5, linestyle="--")
    t: Any = {
        "es": (
            "Piloto local (qwen2.5 3B, n = 6 por estrategia)",
            "Atribución al autor objetivo\n(palabras funcionales, Cosine Delta)",
            "Distancia media entre autores\n(línea: textos humanos)",
            "humanos",
        ),
        "en": (
            "Local pilot (qwen2.5 3B, n = 6 per strategy)",
            "Attribution to the target author\n(function words, Cosine Delta)",
            "Mean between-author distance\n(line: human texts)",
            "human",
        ),
    }[lang]
    a2.text(human + 0.02, len(rows) - 0.4, t[3], color=INK, fontsize=8)
    for ax, sub, lim in ((a1, t[1], 1.2), (a2, t[2], 1.7)):
        ax.set_yticks(list(ys), [row["strategy"] for row in rows], fontsize=9, color=INK)
        ax.set_xlim(0, lim)
        ax.set_title(sub, color=INK2, fontsize=9, loc="left")
        _style(ax)
        ax.invert_yaxis()
    fig.suptitle(t[0], x=0.01, y=1.06, ha="left", color=INK, fontsize=12)
    fig.text(
        0.01,
        -0.08,
        {
            "es": "Textos generados por IA para un experimento; no son obras de los autores. PLIM Research Lab.",
            "en": "AI-generated texts for an experiment; not works by the authors. PLIM Research Lab.",
        }[lang],
        color=INK2,
        fontsize=7.5,
    )
    return _save(fig, f"pilot_local_strategies_{lang}", rows)


def genre_controlled(lang: str = "es") -> list[Path]:
    """Observed within-genre balanced accuracy vs. the book-level permutation null."""
    r = json.loads((RESULTS / "metrics" / "phase2c_genre_controlled.json").read_text(encoding="utf-8"))
    names = {
        "es": {
            "ensayo": "Ensayo (Hostos, Lugo, Tejera)",
            "narrativa": "Narración (Penson, Palma, Angulo, Galván)",
            "poesia": "Poesía (Ureña, Pérez, Avellaneda, Gautier)",
        },
        "en": {
            "ensayo": "Essay (Hostos, Lugo, Tejera)",
            "narrativa": "Narrative (Penson, Palma, Angulo, Galván)",
            "poesia": "Poetry (Ureña, Pérez, Avellaneda, Gautier)",
        },
    }[lang]
    rows: list[dict[str, Any]] = []
    for g, info in r["groups"].items():
        for p in info["exact_book_permutation"]:
            rows.append(
                {
                    "group": g,
                    "label": f"{names[g]} · {p['view']}/{p['method']}",
                    "observed": round(p["observed"], 3),
                    "null_mean": round(p["null_mean"], 3),
                    "p": round(p["p"], 4),
                    "test": p["test"],
                }
            )
    fig, ax = plt.subplots(figsize=(8.4, 3.6))
    for i, row in enumerate(rows):
        ax.plot([row["null_mean"], row["observed"]], [i, i], color=GRID, linewidth=3, solid_capstyle="round")
        ax.plot(row["null_mean"], i, "o", color="white", markeredgecolor=INK2, markersize=8)
        ax.plot(row["observed"], i, "o", color=BLUE, markersize=9, markeredgecolor="white", markeredgewidth=2)
        ax.text(
            1.01,
            i,
            f"p = {num(row['p'], lang, 3)}",
            va="center",
            fontsize=8.5,
            color=INK,
            transform=ax.get_yaxis_transform(),
        )
    ax.set_yticks(range(len(rows)), [row["label"] for row in rows], fontsize=8.5, color=INK)
    ax.set_xlim(0.4, 1.0)
    ax.invert_yaxis()
    _style(ax)
    t: Any = {
        "es": (
            "Atribución dentro de un mismo género",
            "Azul: exactitud equilibrada observada. Blanco: media de la nula que reasigna autores a libros completos.",
            "Exactitud equilibrada",
        ),
        "en": (
            "Attribution within a single genre",
            "Blue: observed balanced accuracy. White: mean of the null that reassigns authors to whole books.",
            "Balanced accuracy",
        ),
    }[lang]
    ax.set_title(t[0], loc="left", color=INK, fontsize=12, pad=18)
    ax.text(0, 1.03, t[1], transform=ax.transAxes, color=INK2, fontsize=8.5)
    ax.set_xlabel(t[2], color=INK2, fontsize=9)
    fig.text(0.01, -0.05, DISCLAIMER[lang], color=INK2, fontsize=7.5)
    return _save(fig, f"phase2c_genre_controlled_{lang}", rows)


# ------------------------------------------------------------------ failure benchmark figures
FAIL_FIG = RESULTS / "figures" / "failure_analysis"
DIM_LABELS = {
    "es": {
        "lexical": "Léxico",
        "syntactic": "Sintaxis",
        "punctuation": "Puntuación",
        "rhetorical": "Retórica",
        "discourse": "Discurso",
        "historical_orthography": "Ortografía histórica",
        "genre_form": "Forma del género",
        "formulaic_or_markup": "Fórmulas o Markdown",
        "idea_coverage_proxy": "Ideas (proxy)",
        "literal_reproduction": "Reproducción literal",
    },
    "en": {
        "lexical": "Lexicon",
        "syntactic": "Syntax",
        "punctuation": "Punctuation",
        "rhetorical": "Rhetoric",
        "discourse": "Discourse",
        "historical_orthography": "Historical spelling",
        "genre_form": "Genre form",
        "formulaic_or_markup": "Formulaic / Markdown",
        "idea_coverage_proxy": "Ideas (proxy)",
        "literal_reproduction": "Literal reproduction",
    },
}


def _save_to(fig, folder: Path, name: str, rows: list[dict]) -> list[Path]:
    folder.mkdir(parents=True, exist_ok=True)
    out = []
    for ext in ("png", "svg"):
        p = folder / f"{name}.{ext}"
        fig.savefig(p, dpi=200, bbox_inches="tight", facecolor="white")
        out.append(p)
    plt.close(fig)
    with (folder / f"{name}.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return out


def failure_heatmap(run_id: str, lang: str = "es") -> list[Path]:
    """Failure rate per model x dimension (all strategies pooled); human texts fail ~5% by design."""
    import numpy as np

    det = [
        json.loads(x)
        for x in (RESULTS / "benchmark" / "metrics" / f"detections_{run_id}.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
    ]
    dims = list(DIM_LABELS["es"])
    acc: dict = {}
    for d in det:
        for x in d["detections"]:
            if x["severity"] == "N/A" or x["dimension"] not in dims:
                continue
            acc.setdefault(d["model_id"], {}).setdefault(x["dimension"], []).append(int(x["failed"]))
    models = sorted(m for m in acc if sum(len(v) for v in acc[m].values()) >= 50)
    mat = np.array(
        [[np.mean(acc[m].get(dd, [np.nan])) if acc[m].get(dd) else np.nan for dd in dims] for m in models]
    )
    rows = [
        {
            "model": m,
            **{
                dd: (None if np.isnan(mat[i, j]) else round(float(mat[i, j]), 3)) for j, dd in enumerate(dims)
            },
            "n_generations": len({d["key"] for d in det if d["model_id"] == m}),
        }
        for i, m in enumerate(models)
    ]
    fig, ax = plt.subplots(figsize=(10.5, 0.55 * len(models) + 2.2))
    im = ax.imshow(np.nan_to_num(mat, nan=0), cmap="Blues", vmin=0, vmax=1, aspect="auto")
    for i in range(len(models)):
        for j in range(len(dims)):
            v = mat[i, j]
            ax.text(
                j,
                i,
                "N/A" if np.isnan(v) else num(v, lang),
                ha="center",
                va="center",
                fontsize=8.5,
                color="white" if (not np.isnan(v) and v > 0.55) else INK,
            )
    ax.set_xticks(
        range(len(dims)), [DIM_LABELS[lang][d] for d in dims], rotation=35, ha="right", fontsize=9, color=INK
    )
    ax.set_yticks(
        range(len(models)),
        [f"{m} (n={r['n_generations']})" for m, r in zip(models, rows, strict=True)],
        fontsize=9,
        color=INK,
    )
    for s in ax.spines.values():
        s.set_visible(False)
    t = {
        "es": (
            "Tasa de fallo por modelo y dimensión (EXP-PILOT-OR-PAID-01)",
            "Umbral: percentil 95 de textos humanos del mismo género (≈5 % de fallos humanos por construcción). G0–G5 agrupadas.",
        ),
        "en": (
            "Failure rate by model and dimension (EXP-PILOT-OR-PAID-01)",
            "Threshold: 95th percentile of same-genre human texts (≈5% human failures by construction). G0–G5 pooled.",
        ),
    }[lang]
    ax.set_title(t[0], loc="left", color=INK, fontsize=12, pad=24)
    ax.text(0, 1.02, t[1], transform=ax.transAxes, color=INK2, fontsize=8.5)
    fig.colorbar(im, ax=ax, fraction=0.025, pad=0.02)
    return _save_to(fig, FAIL_FIG, f"failure_heatmap_{run_id}_{lang}", rows)


def ablation_chart(lang: str = "es") -> list[Path]:
    r = json.loads(
        (RESULTS / "benchmark" / "diagnostics" / "diagnostics_abl_components_v1.json").read_text(
            encoding="utf-8"
        )
    )
    order = [
        "ABL-none",
        "ABL-examples",
        "ABL-rag",
        "ABL-profile",
        "ABL-examples+rag",
        "ABL-profile+examples",
        "ABL-profile+rag",
        "ABL-full",
    ]
    colors = {"google/gemma-4-31b-it": BLUE, "openai/gpt-6-luna": ORANGE}
    rows = []
    fig, ax = plt.subplots(figsize=(8.6, 4.4))
    for k, (model, vs) in enumerate(r["models"].items()):
        for i, v in enumerate(order):
            row = vs[v]
            y = i + (k - 0.5) * 0.28
            ax.plot(
                row["attr_char"],
                y,
                "o",
                color=colors[model],
                markersize=8,
                markeredgecolor="white",
                markeredgewidth=1.5,
            )
            ax.text(
                row["attr_char"] + 0.015, y, num(row["attr_char"], lang), va="center", fontsize=7.5, color=INK
            )
            rows.append(
                {
                    "model": model,
                    "condition": v,
                    "attr_char_genre_controlled": round(row["attr_char"], 3),
                    "input_tokens_mean": round(row["input_tokens"]),
                    "n_generations": row["n_generations"],
                }
            )
    tok = {v: round(sum(x["input_tokens_mean"] for x in rows if x["condition"] == v) / 2) for v in order}
    ax.set_yticks(
        range(len(order)),
        [
            f"{v.replace('ABL-', '')}  (~{tok[v]:,} tok)".replace(",", "." if lang == "es" else ",")
            for v in order
        ],
        fontsize=9,
        color=INK,
    )
    ax.invert_yaxis()
    ax.set_xlim(0, 1.05)
    _style(ax)
    for model, c in colors.items():
        ax.plot([], [], "o", color=c, label=model)
    ax.legend(frameon=False, fontsize=8.5, loc="lower left")
    t = {
        "es": (
            "Ablación de componentes (EXP-ABL-01): atribución al autor objetivo",
            "Evaluador controlado por género (n-gramas de caracteres). 18 textos por punto: 3 autores × 2 tareas × 3 repeticiones.",
        ),
        "en": (
            "Component ablation (EXP-ABL-01): attribution to the target author",
            "Genre-controlled evaluator (character n-grams). 18 texts per point: 3 authors × 2 tasks × 3 repetitions.",
        ),
    }[lang]
    ax.set_title(t[0], loc="left", color=INK, fontsize=12, pad=20)
    ax.text(0, 1.02, t[1], transform=ax.transAxes, color=INK2, fontsize=8.5)
    return _save_to(fig, FAIL_FIG, f"ablation_components_{lang}", rows)


def homogenization_chart(run_id: str, lang: str = "es") -> list[Path]:
    import glob

    e = json.loads(
        Path(
            sorted(glob.glob(str(RESULTS / "metrics" / f"generated_eval_{run_id}_evalv*.json")))[-1]
        ).read_text(encoding="utf-8")
    )
    human = e["human_mean_between_author_distance"]
    rows = [
        {
            "strategy": s,
            "D_generated": round(v["mean_between_author_distance_generated"], 3),
            "D_human": round(human, 3),
            "PLIM_HI": round(1 - v["mean_between_author_distance_generated"] / human, 3),
            "n": v["n"],
        }
        for s, v in e["by_strategy"].items()
    ]
    fig, ax = plt.subplots(figsize=(7.6, 3.4))
    for i, r in enumerate(rows):
        ax.barh(i, r["D_generated"], color=ORANGE, height=0.55)
        ax.text(
            r["D_generated"] + 0.02,
            i,
            f"{num(r['D_generated'], lang)}  (HI {num(r['PLIM_HI'], lang)})",
            va="center",
            fontsize=8.5,
            color=INK,
        )
    ax.axvline(human, color=INK, linestyle="--", linewidth=1.4)
    ax.text(
        human + 0.02,
        len(rows) - 0.45,
        {"es": f"humanos {num(human, lang)}", "en": f"human {num(human, lang)}"}[lang],
        fontsize=8.5,
        color=INK,
    )
    ax.set_yticks(range(len(rows)), [r["strategy"] for r in rows], fontsize=9, color=INK)
    ax.invert_yaxis()
    ax.set_xlim(0, 1.75)
    _style(ax)
    t = {
        "es": (
            "Distancia media entre autores: textos generados frente a humanos",
            "8 modelos agrupados (EXP-PILOT-OR-PAID-01). PLIM-HI = 1 − D_generado / D_humano; exploratorio.",
        ),
        "en": (
            "Mean between-author distance: generated vs. human texts",
            "8 models pooled (EXP-PILOT-OR-PAID-01). PLIM-HI = 1 − D_generated / D_human; exploratory.",
        ),
    }[lang]
    ax.set_title(t[0], loc="left", color=INK, fontsize=12, pad=20)
    ax.text(0, 1.03, t[1], transform=ax.transAxes, color=INK2, fontsize=8.5)
    return _save_to(fig, FAIL_FIG, f"homogenization_{run_id}_{lang}", rows)
