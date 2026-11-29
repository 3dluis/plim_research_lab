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
