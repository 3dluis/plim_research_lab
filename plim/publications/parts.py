"""Figures for each part of the LinkedIn series. Data parts read results/metrics only."""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path
from typing import Any

import numpy as np
from matplotlib.figure import Figure
from matplotlib.patches import FancyBboxPatch
from matplotlib.ticker import FuncFormatter

from plim.paths import RESULTS, ROOT
from plim.publications.cards import (
    CYAN,
    GRAY,
    NAVY,
    SLATE,
    WHITE,
    CardMeta,
    head_commit,
    num,
    render_card,
    style_axes,
)

PUB = ROOT / "publications" / "linkedin"
SCRIPT = "plim/publications/parts.py"


def _box(
    fig: Figure, x: float, y: float, w: float, h: float, title: str, body: str, edge: str = SLATE
) -> None:
    ax = fig.add_axes((0, 0, 1, 1), facecolor="none")
    ax.set_axis_off()
    ax.add_patch(
        FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.008,rounding_size=0.015",
            fc="#111F36",
            ec=edge,
            lw=1.6,
            transform=fig.transFigure,
        )
    )
    fig.text(x + 0.02, y + h - 0.035, title, color=WHITE, fontsize=17, fontweight="bold", va="top")
    fig.text(x + 0.02, y + h - 0.085, body, color=GRAY, fontsize=13, va="top", linespacing=1.5)


# ---------------------------------------------------------------- Part 01 (conceptual)
P01: dict[str, dict[str, Any]] = {
    "es": {
        "title": "Las dimensiones de nuestra\nidentidad lingüística",
        "subtitle": "Lo que la estilometría puede medir de un texto, y lo que confunde la medida",
        "boxes": [
            ("Léxico", "Riqueza léxica (MATTR, MTLD)\nPalabras funcionales\nHapax legomena"),
            ("Sintaxis", "Longitud de las oraciones\nSubordinación\nConectores"),
            (
                "Puntuación",
                "Comas, punto y coma, dos puntos\nPreguntas y exclamaciones\npor cada 1.000 palabras",
            ),
            ("Discurso", "Longitud de los párrafos\nPreguntas retóricas\nDiálogo y citas"),
            ("Verso", "Longitud del verso\nRima consonante y asonante\nEncabalgamiento"),
            (
                "Confusores",
                "Género literario · época\nedición · ortografía · OCR\nNo son identidad del autor",
            ),
        ],
        "center": "IDIOLECTO",
        "center_sub": "la variedad lingüística\nde cada persona",
        "footer": "Rasgos implementados en plim/linguistics/features.py. Referencias: Coulthard (2004); Grieve (2007); Stamatatos (2009).",
    },
    "en": {
        "title": "The dimensions of our\nlinguistic identity",
        "subtitle": "What stylometry can measure in a text, and what confounds the measure",
        "boxes": [
            ("Lexicon", "Lexical richness (MATTR, MTLD)\nFunction words\nHapax legomena"),
            ("Syntax", "Sentence length\nSubordination\nConnectives"),
            ("Punctuation", "Commas, semicolons, colons\nQuestions and exclamations\nper 1,000 words"),
            ("Discourse", "Paragraph length\nRhetorical questions\nDialogue and quotations"),
            ("Verse", "Line length\nConsonant and assonant rhyme\nEnjambment"),
            ("Confounders", "Genre · period\nedition · spelling · OCR\nNot the author's identity"),
        ],
        "center": "IDIOLECT",
        "center_sub": "each person's own\nlinguistic variety",
        "footer": "Features implemented in plim/linguistics/features.py. References: Coulthard (2004); Grieve (2007); Stamatatos (2009).",
    },
}


def part01(lang: str) -> CardMeta:
    t = P01[lang]

    def draw(fig: Figure) -> None:
        xs, ys, w, h = (0.06, 0.53), (0.535, 0.355, 0.175), 0.41, 0.155
        for i, (title, body) in enumerate(t["boxes"]):
            edge = CYAN if i < 5 else GRAY
            _box(fig, xs[i % 2], ys[i // 2], w, h, title, body, edge)
        fig.text(
            0.5, 0.785, t["center"], color=CYAN, fontsize=30, fontweight="bold", ha="center", va="center"
        )
        fig.text(0.5, 0.735, t["center_sub"], color=WHITE, fontsize=14, ha="center", va="center")

    meta = CardMeta("P01-F1", 1, lang, "conceptual", script=SCRIPT, data_commit=head_commit())
    return render_card(
        PUB / "01-human-linguistic-identity",
        "infographic",
        lang,
        1,
        t["title"],
        t["subtitle"],
        draw,
        t["footer"],
        meta,
    )


# ---------------------------------------------------------------- Part 02 (conceptual)
P02: dict[str, dict[str, Any]] = {
    "es": {
        "title": "Cómo se condiciona el estilo\nsin modificar el modelo",
        "subtitle": "Los pesos no cambian: solo cambia lo que entra en el contexto",
        "steps": [
            "Prompt",
            "Tokens",
            "Embeddings",
            "Atención",
            "Probabilidad del\nsiguiente token",
            "Texto generado",
        ],
        "cond": ["G0 tema", "G1 nombre", "G2 ejemplos", "G3 perfil", "G4 Style RAG", "G5 PLIM"],
        "frozen": "Pesos del modelo fijos (sin fine-tuning ni LoRA)",
        "footer": "Esquema simplificado. Transformer: Vaswani et al. (2017), arXiv:1706.03762. Aprendizaje en contexto: Brown et al. (2020), arXiv:2005.14165.",
    },
    "en": {
        "title": "How style is conditioned\nwithout changing the model",
        "subtitle": "The weights stay the same: only the context changes",
        "steps": ["Prompt", "Tokens", "Embeddings", "Attention", "Next-token\nprobability", "Generated text"],
        "cond": ["G0 topic", "G1 name", "G2 examples", "G3 profile", "G4 Style RAG", "G5 PLIM"],
        "frozen": "Model weights frozen (no fine-tuning, no LoRA)",
        "footer": "Simplified schema. Transformer: Vaswani et al. (2017), arXiv:1706.03762. In-context learning: Brown et al. (2020), arXiv:2005.14165.",
    },
}


def part02(lang: str) -> CardMeta:
    t = P02[lang]

    def draw(fig: Figure) -> None:
        ax = fig.add_axes((0, 0, 1, 1), facecolor="none")
        ax.set_axis_off()
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        for i, c in enumerate(t["cond"]):
            y = 0.72 - i * 0.045
            ax.text(0.10, y, c, color=CYAN if i >= 3 else WHITE, fontsize=15, va="center")
        ax.annotate(
            "",
            xy=(0.395, 0.72),
            xytext=(0.30, 0.61),
            arrowprops={"arrowstyle": "-|>", "color": GRAY, "lw": 2},
        )
        y0 = 0.72
        for i, s in enumerate(t["steps"]):
            y = y0 - i * 0.095
            ax.add_patch(
                FancyBboxPatch(
                    (0.40, y - 0.03),
                    0.48,
                    0.06,
                    boxstyle="round,pad=0.006,rounding_size=0.012",
                    fc="#111F36",
                    ec=CYAN if i in (0, 5) else SLATE,
                    lw=1.6,
                )
            )
            ax.text(0.64, y, s, color=WHITE, fontsize=16, ha="center", va="center")
            if i < len(t["steps"]) - 1:
                ax.annotate(
                    "",
                    xy=(0.64, y - 0.04),
                    xytext=(0.64, y - 0.03 + 0.0),
                    arrowprops={"arrowstyle": "-|>", "color": GRAY, "lw": 1.6},
                )
        ax.add_patch(
            FancyBboxPatch(
                (0.38, 0.17),
                0.52,
                0.50,
                boxstyle="round,pad=0.01,rounding_size=0.02",
                fc="none",
                ec=SLATE,
                lw=1.2,
                ls="--",
            )
        )
        ax.text(0.64, 0.135, t["frozen"], color=GRAY, fontsize=13, ha="center")

    meta = CardMeta("P02-F1", 2, lang, "conceptual", script=SCRIPT, data_commit=head_commit())
    return render_card(
        PUB / "02-how-llms-learn-style",
        "infographic",
        lang,
        2,
        t["title"],
        t["subtitle"],
        draw,
        t["footer"],
        meta,
    )


# ---------------------------------------------------------------- Part 03 (data)
NAMES = {
    "eugenio_maria_de_hostos": "Hostos",
    "americo_lugo": "Lugo",
    "emiliano_tejera": "Tejera",
    "cesar_nicolas_penson": "Penson",
    "ricardo_palma": "Palma",
    "javier_angulo_guridi": "Angulo Guridi",
    "manuel_de_jesus_galvan": "Galván",
    "salome_urena": "Salomé Ureña",
    "jose_joaquin_perez": "J. J. Pérez",
    "gertrudis_gomez_de_avellaneda": "Avellaneda",
    "jose_gautier_benitez": "Gautier Benítez",
}
PRIMARY = {"eugenio_maria_de_hostos", "cesar_nicolas_penson", "salome_urena"}


def part03_data() -> dict:
    from plim.analysis import GENRE_GROUPS, _group_samples

    rows = []
    for g in GENRE_GROUPS:
        data = _group_samples(g)
        by = defaultdict(list)
        for s in data:
            by[s.author].append(s)
        for a, items in by.items():
            if a not in NAMES or len(items) < 10:
                continue
            rows.append(
                {
                    "group": g,
                    "author_id": a,
                    "n_chunks": len(items),
                    "sent_len_mean": float(np.mean([s.features["sent_len_mean"] for s in items])),
                    "punct_semicolon_per_k": float(
                        np.mean([s.features["punct_semicolon_per_k"] for s in items])
                    ),
                    "mattr": float(np.mean([s.features["mattr"] for s in items])),
                }
            )
    return {"rows": rows, "chunk_size_tokens": {"prose": 1000, "verse": 500}}


def part03(lang: str, data: dict) -> CardMeta:
    rows = data["rows"]
    order = {"ensayo": 0, "narrativa": 1, "poesia": 2}
    rows = sorted(rows, key=lambda r: (order[r["group"]], -r["sent_len_mean"]))
    gl: Any = {
        "es": {"ensayo": "Ensayo", "narrativa": "Narración", "poesia": "Poesía"},
        "en": {"ensayo": "Essay", "narrativa": "Narrative", "poesia": "Poetry"},
    }[lang]
    t: Any = {
        "es": (
            "Rasgos medidos en 11 autores",
            "Media por fragmento; color cian: autores principales, gris: autores de control",
            "Palabras por oración",
            "Punto y coma por 1.000 palabras",
        ),
        "en": (
            "Features measured in 11 authors",
            "Mean per chunk; cyan: primary authors, grey: control authors",
            "Words per sentence",
            "Semicolons per 1,000 words",
        ),
    }[lang]

    def draw(fig: Figure) -> None:
        for k, (key, label) in enumerate((("sent_len_mean", t[2]), ("punct_semicolon_per_k", t[3]))):
            ax = fig.add_axes((0.30, 0.47 - k * 0.37, 0.62, 0.30))
            style_axes(ax)
            labels = [f"{NAMES[r['author_id']]} · {gl[r['group']]}" for r in rows]
            vals = [r[key] for r in rows]
            colors = [CYAN if r["author_id"] in PRIMARY else SLATE for r in rows]
            ax.barh(range(len(rows)), vals, color=colors, height=0.62)
            for i, v in enumerate(vals):
                ax.text(v + max(vals) * 0.015, i, num(v, lang, 1), va="center", color=WHITE, fontsize=11.5)
            ax.set_yticks(range(len(rows)), labels, color=WHITE, fontsize=12)
            ax.invert_yaxis()
            ax.set_xlim(0, max(vals) * 1.15)
            ax.set_title(label, color=WHITE, fontsize=15, loc="left", pad=10)

    n = sum(r["n_chunks"] for r in rows)
    footer: Any = {
        "es": f"Fuente: 11 autores, {n} fragmentos de dominio público (1.000 palabras en prosa; 500 en verso). Cálculo: plim/linguistics/features.py. El verso fragmenta oraciones de otra forma: compárese dentro de cada género.",
        "en": f"Source: 11 authors, {n} public-domain chunks (1,000 words in prose; 500 in verse). Computed with plim/linguistics/features.py. Verse splits sentences differently: compare within each genre.",
    }[lang]
    meta = CardMeta(
        "P03-F1",
        3,
        lang,
        "data",
        experiment_id="EXP-GENRE-01 corpus (features)",
        data_source="datasets/manifests/documents.jsonl; plim.analysis._group_samples",
        data_commit=head_commit(),
        sample_size=f"{n} chunks, 11 authors",
        metric="mean words per sentence; semicolons per 1,000 words",
        unit="words; count per 1,000 words",
        method="per-chunk features averaged per author",
        limitations="raw OCR punctuation; verse vs prose not comparable",
        script=SCRIPT,
    )
    return render_card(
        PUB / "03-mathematics-of-writing", "infographic", lang, 3, t[0], t[1], draw, footer, meta
    )


# ---------------------------------------------------------------- Part 04 (data)
def part04_data() -> dict:
    b = json.loads((RESULTS / "metrics" / "phase2b_bias_experiments.json").read_text(encoding="utf-8"))
    g = json.loads((RESULTS / "metrics" / "phase2c_genre_controlled.json").read_text(encoding="utf-8"))
    first = next(
        p for p in b["permutation_exact_books"] if p["view"] == "fw" and p["method"] == "cosine_delta"
    )
    rows = [
        {
            "design": "phase2_three_genres",
            "observed": first["observed_balanced_accuracy"],
            "null_mean": float(np.mean(first["null"])),
            "p": first["p_exact"],
            "test": f"exact, {first['n_distinct_assignments']} book assignments",
        }
    ]
    for grp in ("ensayo", "narrativa", "poesia"):
        p = next(x for x in g["groups"][grp]["exact_book_permutation"] if x["view"] == "fw")
        rows.append(
            {
                "design": f"within_{grp}",
                "observed": p["observed"],
                "null_mean": p["null_mean"],
                "p": p["p"],
                "test": p["test"],
            }
        )
    return {"config": "function words / Cosine Delta", "rows": rows}


def part04(lang: str, data: dict) -> CardMeta:
    labels: Any = {
        "es": {
            "phase2_three_genres": "Fase 2: 3 autores, 3 géneros",
            "within_ensayo": "Solo ensayo + controles",
            "within_narrativa": "Solo narración + controles",
            "within_poesia": "Solo poesía + controles",
        },
        "en": {
            "phase2_three_genres": "Phase 2: 3 authors, 3 genres",
            "within_ensayo": "Essay only + controls",
            "within_narrativa": "Narrative only + controls",
            "within_poesia": "Poetry only + controls",
        },
    }[lang]
    t: Any = {
        "es": (
            "¿Escritor o género literario?",
            "Exactitud equilibrada (cian) frente a la nula que reasigna autores a libros completos (gris)",
        ),
        "en": (
            "Writer or literary genre?",
            "Balanced accuracy (cyan) vs. the null that reassigns authors to whole books (grey)",
        ),
    }[lang]
    rows = data["rows"]

    def draw(fig: Figure) -> None:
        ax = fig.add_axes((0.36, 0.2, 0.46, 0.55))
        style_axes(ax)
        for i, r in enumerate(rows):
            ax.plot([r["null_mean"], r["observed"]], [i, i], color=SLATE, lw=4, solid_capstyle="round")
            ax.plot(r["null_mean"], i, "o", color=NAVY, markeredgecolor=GRAY, markersize=14, mew=2.5)
            ax.plot(r["observed"], i, "o", color=CYAN, markersize=15)
            ax.text(r["observed"], i - 0.28, num(r["observed"], lang), color=WHITE, fontsize=13, ha="center")
            ax.text(
                1.02,
                i,
                f"p = {num(r['p'], lang, 3)}",
                color=WHITE,
                fontsize=14,
                va="center",
                transform=ax.get_yaxis_transform(),
            )
        ax.set_yticks(range(len(rows)), [labels[r["design"]] for r in rows], color=WHITE, fontsize=14)
        ax.set_ylim(len(rows) - 0.5, -0.7)
        ax.set_xlim(0.4, 1.0)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, lang, 1)))

    footer: Any = {
        "es": "Fuente: results/metrics/phase2b_bias_experiments.json y phase2c_genre_controlled.json. Palabras funcionales + Cosine Delta; exclusión de una unidad por pliegue. p exacta (Monte Carlo restringida en poesía). Exploratorio; ninguna p es significativa tras Holm.",
        "en": "Source: results/metrics/phase2b_bias_experiments.json and phase2c_genre_controlled.json. Function words + Cosine Delta; leave-one-unit-out. Exact p (restricted Monte Carlo for poetry). Exploratory; no p is significant after Holm.",
    }[lang]
    meta = CardMeta(
        "P04-F1",
        4,
        lang,
        "data",
        experiment_id="EXP-PERM-01, EXP-GENRE-01",
        data_source="results/metrics/phase2b_bias_experiments.json; results/metrics/phase2c_genre_controlled.json",
        data_commit=head_commit(),
        sample_size="3 primary + 8 control authors; 5-7 books per design",
        metric="balanced accuracy; book-level permutation p",
        unit="proportion",
        method="leave-one-unit-out attribution; null reassigning author labels to whole books",
        limitations="few independent books per author; exploratory",
        script=SCRIPT,
    )
    return render_card(PUB / "04-author-versus-genre", "infographic", lang, 4, t[0], t[1], draw, footer, meta)


# ---------------------------------------------------------------- Part 05 (data)
def part05_data() -> dict:
    b = json.loads((RESULTS / "metrics" / "phase2b_bias_experiments.json").read_text(encoding="utf-8"))
    o = b["orthography"]["configs"]
    tp = b["topic"]["configs"]
    memoir = [
        {"condition": "original_mfw", "memoir_accuracy": o["mfw/cosine_delta/original"]["memoir_accuracy"]},
        {
            "condition": "i_to_y_variant",
            "memoir_accuracy": o["mfw/cosine_delta/i_to_y_variant"]["memoir_accuracy"],
        },
        {
            "condition": "mfw_without_orthographic_variants",
            "memoir_accuracy": o["mfw_noortho/cosine_delta/original"]["memoir_accuracy"],
        },
        {
            "condition": "function_words_only",
            "memoir_accuracy": tp["fw/cosine_delta"]["per_unit_accuracy"]["hostos_memoria_exposicion_1872"],
        },
    ]
    layers = {k: v["balanced_accuracy"] for k, v in b["layers"]["configs"].items()}
    tratado = {
        k: v["share_attributed_to_hostos"] for k, v in b["editorial_genre_controlled"]["configs"].items()
    }
    return {
        "memoir": memoir,
        "layers": layers,
        "tratado_vs_essayists_share_hostos": tratado,
        "tratado_chunks": b["editorial_genre_controlled"]["n_tratado_chunks"],
    }


def part05(lang: str, data: dict) -> CardMeta:
    lab: Any = {
        "es": {
            "original_mfw": "Texto original (300 MFW)",
            "i_to_y_variant": "Variante «i» → «y»",
            "mfw_without_orthographic_variants": "Sin palabras de ortografía variable",
            "function_words_only": "Solo palabras funcionales",
        },
        "en": {
            "original_mfw": "Original text (300 MFW)",
            "i_to_y_variant": "Variant 'i' → 'y'",
            "mfw_without_orthographic_variants": "Without spelling-variable words",
            "function_words_only": "Function words only",
        },
    }[lang]
    t: Any = {
        "es": (
            "¿Cambia la identidad de un autor\nde una edición a otra?",
            "Hostos, memoria publicada en Chile (1872): fragmentos atribuidos a Hostos",
            "Diplomático frente a normalizado:\ndiferencia máxima de exactitud",
            "Tratado de sociología (lecciones\ntranscritas por discípulos) atribuido\na Hostos frente a otros ensayistas",
        ),
        "en": (
            "Does an author's identity change\nfrom one edition to another?",
            "Hostos, memoir printed in Chile (1872): chunks attributed to Hostos",
            "Diplomatic vs. normalised:\nlargest accuracy difference",
            "Tratado de sociología (lectures\ntranscribed by students) attributed\nto Hostos against other essayists",
        ),
    }[lang]
    layers = data["layers"]
    diffs = []
    for k, v in layers.items():
        if k.endswith("/diplomatic"):
            diffs.append(abs(v - layers[k.replace("/diplomatic", "/normalized")]))

    def draw(fig: Figure) -> None:
        ax = fig.add_axes((0.40, 0.40, 0.50, 0.32))
        style_axes(ax)
        m = data["memoir"]
        vals = [100 * r["memoir_accuracy"] for r in m]
        ax.barh(range(len(m)), vals, color=[SLATE, SLATE, SLATE, CYAN], height=0.55)
        for i, v in enumerate(vals):
            ax.text(v + 1.5, i, f"{num(v, lang, 0)} %", va="center", color=WHITE, fontsize=15)
        ax.set_yticks(range(len(m)), [lab[r["condition"]] for r in m], color=WHITE, fontsize=14)
        ax.invert_yaxis()
        ax.set_xlim(0, 100)
        fig.text(0.06, 0.765, t[1], color=WHITE, fontsize=15)
        fig.text(0.06, 0.30, t[2], color=GRAY, fontsize=14, va="top", linespacing=1.4)
        fig.text(0.06, 0.17, num(max(diffs), lang, 3), color=CYAN, fontsize=40, fontweight="bold")
        tv = list(data["tratado_vs_essayists_share_hostos"].values())
        fig.text(0.52, 0.30, t[3], color=GRAY, fontsize=14, va="top", linespacing=1.4)
        rng = f"{num(100 * min(tv), lang, 0)}–{num(100 * max(tv), lang, 0)} %"
        fig.text(0.52, 0.17, rng, color=CYAN, fontsize=40, fontweight="bold")

    footer: Any = {
        "es": "Fuente: results/metrics/phase2b_bias_experiments.json (EXP-ORTHO-01, EXP-TOPIC-01, EXP-LAYER-01, EXP-EDIT-01b). Memoria: 28 fragmentos; Tratado: 61 fragmentos, 6 configuraciones. Variantes derivadas solo en memoria; los textos auténticos no se alteran. Exploratorio.",
        "en": "Source: results/metrics/phase2b_bias_experiments.json (EXP-ORTHO-01, EXP-TOPIC-01, EXP-LAYER-01, EXP-EDIT-01b). Memoir: 28 chunks; Tratado: 61 chunks, 6 configurations. Variants derived in memory only; authentic texts unchanged. Exploratory.",
    }[lang]
    meta = CardMeta(
        "P05-F1",
        5,
        lang,
        "data",
        experiment_id="EXP-ORTHO-01, EXP-TOPIC-01, EXP-LAYER-01",
        data_source="results/metrics/phase2b_bias_experiments.json",
        data_commit=head_commit(),
        sample_size="28 memoir chunks; 321 primary chunks",
        metric="share of memoir chunks attributed to Hostos; |Δ balanced accuracy|",
        unit="percent; proportion",
        method="leave-one-unit-out Cosine Delta; in-memory orthographic variant",
        limitations="single independent work with different spelling; exploratory",
        script=SCRIPT,
    )
    return render_card(
        PUB / "05-linguistic-identity-evolution", "infographic", lang, 5, t[0], "", draw, footer, meta
    )


def write_figure_data(part_dir: Path, data: dict, metas: list[CardMeta]) -> None:
    from dataclasses import asdict

    payload = {"data": data, "figures": [asdict(m) for m in metas]}
    (part_dir / "figure_data.json").write_text(
        json.dumps(payload, indent=1, ensure_ascii=False), encoding="utf-8"
    )


# ---------------------------------------------------------------- Parts 06-10 (failure benchmark)
BENCH = "results/benchmark"
PAID_RUN = "pilot_openrouter_paid_v2"
DETECTIONS = f"{BENCH}/metrics/detections_{PAID_RUN}.jsonl"
PAID_EVAL = f"results/metrics/generated_eval_{PAID_RUN}_evalv2.json"
ABL = f"{BENCH}/diagnostics/diagnostics_abl_components_v1.json"
DIAG_GEMMA = f"{BENCH}/diagnostics/diagnostics_diag_g5_gemma4_31b_v1.json"
CF = f"{BENCH}/diagnostics/diagnostics_cf_signals_v2.json"
DIMS = [
    "lexical",
    "syntactic",
    "punctuation",
    "rhetorical",
    "discourse",
    "historical_orthography",
    "genre_form",
    "formulaic_or_markup",
    "idea_coverage_proxy",
    "literal_reproduction",
]
DIM_LABEL = {
    "es": {
        "lexical": "Léxico",
        "syntactic": "Sintaxis",
        "punctuation": "Puntuación",
        "rhetorical": "Retórica",
        "discourse": "Discurso",
        "historical_orthography": "Ortografía\nhistórica",
        "genre_form": "Forma del\ngénero",
        "formulaic_or_markup": "Fórmulas o\nMarkdown",
        "idea_coverage_proxy": "Ideas\n(proxy)",
        "literal_reproduction": "Copia\nliteral",
    },
    "en": {
        "lexical": "Lexicon",
        "syntactic": "Syntax",
        "punctuation": "Punctuation",
        "rhetorical": "Rhetoric",
        "discourse": "Discourse",
        "historical_orthography": "Historical\nspelling",
        "genre_form": "Genre\nform",
        "formulaic_or_markup": "Formulaic /\nMarkdown",
        "idea_coverage_proxy": "Ideas\n(proxy)",
        "literal_reproduction": "Literal\ncopy",
    },
}
SHORT = {
    "anthropic/claude-haiku-5.5": "Claude Haiku 5.5",
    "anthropic/claude-sonnet-5.5": "Claude Sonnet 5.5",
    "deepseek/deepseek-v4-flash": "DeepSeek V4 Flash",
    "google/gemini-3.1-flash-lite": "Gemini 3.1 Flash Lite",
    "meta-llama/llama-3.3-70b-instruct": "Llama 3.3 70B",
    "mistralai/mistral-small-2603": "Mistral Small 2603",
    "openai/gpt-6-luna": "GPT-6 Luna",
    "openai/gpt-6-sol": "GPT-6 Sol",
    "qwen/qwen3.7-flash": "Qwen 3.7 Flash",
    "google/gemma-4-31b-it": "Gemma 4 31B",
}


def _detections() -> list[dict]:
    return [json.loads(x) for x in (ROOT / DETECTIONS).read_text(encoding="utf-8").splitlines() if x.strip()]


def part06_data() -> dict:
    acc: dict = defaultdict(lambda: defaultdict(list))
    keys: dict = defaultdict(set)
    for d in _detections():
        keys[d["model_id"]].add(d["key"])
        for x in d["detections"]:
            if x["severity"] != "N/A" and x["dimension"] in DIMS:
                acc[d["model_id"]][x["dimension"]].append(int(x["failed"]))
    rows = []
    for m in sorted(acc):
        if len(keys[m]) < 10:
            continue  # Qwen 3.7 Flash (4 valid generations) is reported in part 09 only
        rows.append(
            {
                "model": m,
                "n_generations": len(keys[m]),
                **{dim: (float(np.mean(acc[m][dim])) if acc[m][dim] else None) for dim in DIMS},
                **{f"{dim}__n": len(acc[m][dim]) for dim in DIMS},
            }
        )
    return {
        "source": DETECTIONS,
        "experiment_id": "EXP-PILOT-OR-PAID-01",
        "rows": rows,
        "threshold": "human P95 within the genre group (~5% human failure by construction)",
    }


def part06(lang: str, data: dict) -> CardMeta:
    rows = data["rows"]
    t: Any = {
        "es": (
            "¿En qué fallan los LLM?",
            "Proporción de textos fuera del umbral humano, por modelo y dimensión",
        ),
        "en": ("Where do LLMs fail?", "Share of texts outside the human threshold, by model and dimension"),
    }[lang]

    def draw(fig: Figure) -> None:
        import matplotlib.colors as mcolors

        ax = fig.add_axes((0.25, 0.22, 0.70, 0.54))
        mat = np.array([[np.nan if r[d] is None else r[d] for d in DIMS] for r in rows])
        cmap = mcolors.LinearSegmentedColormap.from_list("plim", [NAVY, "#0E3A52", CYAN])
        ax.imshow(np.nan_to_num(mat, nan=0), cmap=cmap, vmin=0, vmax=1, aspect="auto")
        for i in range(mat.shape[0]):
            for j in range(mat.shape[1]):
                v = mat[i, j]
                ax.text(
                    j,
                    i,
                    "N/A" if np.isnan(v) else num(v, lang, 2),
                    ha="center",
                    va="center",
                    fontsize=10,
                    color=NAVY if (not np.isnan(v) and v > 0.6) else WHITE,
                )
        ax.set_xticks(
            range(len(DIMS)),
            [DIM_LABEL[lang][d] for d in DIMS],
            rotation=60,
            ha="right",
            color=WHITE,
            fontsize=11.5,
        )
        ax.set_yticks(
            range(len(rows)),
            [f"{SHORT[r['model']]} ({r['n_generations']})" for r in rows],
            color=WHITE,
            fontsize=12.5,
        )
        ax.tick_params(length=0)
        for s_ in ax.spines.values():
            s_.set_visible(False)

    footer = {
        "es": "Fuente: results/benchmark/metrics/detections_pilot_openrouter_paid_v2.jsonl (EXP-PILOT-OR-PAID-01, PLIM Failure Benchmark v0.1). Umbral: percentil 95 de textos humanos del mismo género, por eso un texto humano también falla ≈5 % de las veces. G0–G5 agrupadas; 6 textos por modelo y estrategia. Exploratorio; textos generados por IA para un experimento.",
        "en": "Source: results/benchmark/metrics/detections_pilot_openrouter_paid_v2.jsonl (EXP-PILOT-OR-PAID-01, PLIM Failure Benchmark v0.1). Threshold: 95th percentile of same-genre human texts, so a human text also fails ≈5% of the time. G0–G5 pooled; 6 texts per model and strategy. Exploratory; AI-generated texts for an experiment.",
    }[lang]
    meta = CardMeta(
        "P06-F1",
        6,
        lang,
        "data",
        experiment_id="EXP-PILOT-OR-PAID-01",
        data_source=DETECTIONS,
        data_commit=head_commit(),
        model="8 models via OpenRouter (see figure_data.json)",
        sample_size="19-36 valid generations per model",
        metric="failure rate per dimension (LIFA detectors)",
        unit="proportion of generations",
        method="z-distance to author centroid > human P95; F07/F16/F21/F08/F11 rule detectors",
        limitations="n=6 per model x strategy; human false-positive rate ~5% by construction; F08 is a lexical proxy",
        script=SCRIPT,
    )
    return render_card(
        PUB / "06-first-llm-experiment", "infographic", lang, 6, t[0], t[1], draw, footer, meta
    )


def part07_data() -> dict:
    abl = json.loads((ROOT / ABL).read_text(encoding="utf-8"))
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
    rows = []
    for model, vs in abl["models"].items():
        for c in order:
            v = vs[c]
            d = v.get("diff_vs_ref__attr_char") or {}
            rows.append(
                {
                    "model": model,
                    "condition": c,
                    "attr_char": v["attr_char"],
                    "input_tokens": v["input_tokens"],
                    "n_generations": v["n_generations"],
                    "diff_vs_none": d.get("mean"),
                    "diff_ci95": d.get("ci95"),
                }
            )
    diag = json.loads((ROOT / DIAG_GEMMA).read_text(encoding="utf-8"))["models"]["google/gemma-4-31b-it"]
    g5 = {
        k: {
            "attr_char": v["attr_char"],
            "input_tokens": v["input_tokens"],
            "n": v["n_generations"],
            "diff_vs_G5": (v.get("diff_vs_ref__attr_char") or {}).get("mean"),
            "ci95": (v.get("diff_vs_ref__attr_char") or {}).get("ci95"),
        }
        for k, v in diag.items()
    }
    return {"sources": [ABL, DIAG_GEMMA, CF], "ablation": rows, "g5_variants_gemma": g5}


def part07(lang: str, data: dict) -> CardMeta:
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
    lab = {
        "es": {
            "ABL-none": "Nada",
            "ABL-examples": "Ejemplos",
            "ABL-rag": "RAG",
            "ABL-profile": "Perfil",
            "ABL-examples+rag": "Ejemplos + RAG",
            "ABL-profile+examples": "Perfil + ejemplos",
            "ABL-profile+rag": "Perfil + RAG",
            "ABL-full": "Todo",
        },
        "en": {
            "ABL-none": "Nothing",
            "ABL-examples": "Examples",
            "ABL-rag": "RAG",
            "ABL-profile": "Profile",
            "ABL-examples+rag": "Examples + RAG",
            "ABL-profile+examples": "Profile + examples",
            "ABL-profile+rag": "Profile + RAG",
            "ABL-full": "Everything",
        },
    }[lang]
    t: Any = {
        "es": (
            "Más contexto no siempre\nsignifica mejor resultado",
            "Atribución al autor objetivo · cian: Gemma 4 31B · gris: GPT-6 Luna · (tokens de entrada)",
        ),
        "en": (
            "More context does not always\nmean a better result",
            "Attribution to the target author · cyan: Gemma 4 31B · grey: GPT-6 Luna · (input tokens)",
        ),
    }[lang]
    rows = data["ablation"]

    def draw(fig: Figure) -> None:
        ax = fig.add_axes((0.36, 0.17, 0.56, 0.58))
        style_axes(ax)
        for model, color, off in (("google/gemma-4-31b-it", CYAN, -0.16), ("openai/gpt-6-luna", SLATE, 0.16)):
            for i, c in enumerate(order):
                r = next(x for x in rows if x["model"] == model and x["condition"] == c)
                ax.plot(r["attr_char"], i + off, "o", color=color, markersize=14)
                ax.text(
                    r["attr_char"] + 0.03,
                    i + off,
                    num(r["attr_char"], lang),
                    color=WHITE,
                    fontsize=11.5,
                    va="center",
                )
        toks = {c: np.mean([x["input_tokens"] for x in rows if x["condition"] == c]) for c in order}
        sep = "." if lang == "es" else ","
        ax.set_yticks(
            range(len(order)),
            [f"{lab[c]}  ({int(round(toks[c])):,})".replace(",", sep) for c in order],
            color=WHITE,
            fontsize=13,
        )
        ax.invert_yaxis()
        ax.set_xlim(0, 1.08)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, lang, 1)))

    footer = {
        "es": "Fuente: results/benchmark/diagnostics/diagnostics_abl_components_v1.json (EXP-ABL-01). Evaluador controlado por género (n-gramas de caracteres); 18 textos por punto (3 autores × 2 tareas × 3 repeticiones), sin nombre del autor en ningún prompt. Exploratorio: no demuestra que el contexto cause la diferencia.",
        "en": "Source: results/benchmark/diagnostics/diagnostics_abl_components_v1.json (EXP-ABL-01). Genre-controlled evaluator (character n-grams); 18 texts per point (3 authors × 2 tasks × 3 repetitions), author name never in the prompt. Exploratory: does not show that context causes the difference.",
    }[lang]
    meta = CardMeta(
        "P07-F1",
        7,
        lang,
        "data",
        experiment_id="EXP-ABL-01",
        data_source=ABL,
        data_commit=head_commit(),
        model="google/gemma-4-31b-it; openai/gpt-6-luna",
        sample_size="16-18 generations per point",
        metric="share attributed to the target author (genre-controlled char n-gram SVM)",
        unit="proportion",
        method="one component added or removed per condition; paired cell bootstrap vs. no conditioning",
        limitations="6 cells; evaluator with high baseline for GPT-6 Luna; two models only",
        script=SCRIPT,
    )
    return render_card(
        PUB / "07-context-and-personalization", "infographic", lang, 7, t[0], t[1], draw, footer, meta
    )


def part08_data() -> dict:
    e = json.loads((ROOT / PAID_EVAL).read_text(encoding="utf-8"))
    human = e["human_mean_between_author_distance"]
    rows = [
        {
            "strategy": s,
            "D_generated": v["mean_between_author_distance_generated"],
            "D_human": human,
            "PLIM_HI": 1 - v["mean_between_author_distance_generated"] / human,
            "n": v["n"],
        }
        for s, v in e["by_strategy"].items()
    ]
    return {
        "source": PAID_EVAL,
        "experiment_id": "EXP-PILOT-OR-PAID-01",
        "human_mean_between_author_distance": human,
        "rows": rows,
    }


def part08(lang: str, data: dict) -> CardMeta:
    rows, human = data["rows"], data["human_mean_between_author_distance"]
    t: Any = {
        "es": (
            "¿Está la IA borrando\nnuestra diversidad lingüística?",
            "Distancia media entre los tres autores (Cosine Delta): textos generados frente a textos humanos",
        ),
        "en": (
            "Is AI erasing our\nlinguistic diversity?",
            "Mean distance between the three authors (Cosine Delta): generated vs. human texts",
        ),
    }[lang]

    def draw(fig: Figure) -> None:
        ax = fig.add_axes((0.14, 0.2, 0.78, 0.55))
        style_axes(ax)
        for i, r in enumerate(rows):
            ax.barh(i, r["D_generated"], color=CYAN, height=0.55)
            ax.text(
                r["D_generated"] + 0.03,
                i,
                f"{num(r['D_generated'], lang)}   HI {num(r['PLIM_HI'], lang)}",
                color=WHITE,
                fontsize=13,
                va="center",
            )
        ax.axvline(human, color=WHITE, lw=2, ls="--")
        ax.text(
            human - 0.03,
            -0.95,
            {"es": f"humanos\n{num(human, lang)}", "en": f"human\n{num(human, lang)}"}[lang],
            color=WHITE,
            fontsize=13,
            ha="right",
            va="center",
        )
        ax.set_yticks(range(len(rows)), [r["strategy"] for r in rows], color=WHITE, fontsize=15)
        ax.set_ylim(len(rows) - 0.5, -1.4)
        ax.set_xlim(0, 1.6)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, lang, 1)))

    footer = {
        "es": "Fuente: results/metrics/generated_eval_pilot_openrouter_paid_v2_evalv2.json (EXP-PILOT-OR-PAID-01). 8 modelos agrupados, 44–48 textos por estrategia. PLIM-HI = 1 − D generada / D humana (índice experimental, no validado). Los textos generados son más cortos y los centroides usan menos textos: exploratorio.",
        "en": "Source: results/metrics/generated_eval_pilot_openrouter_paid_v2_evalv2.json (EXP-PILOT-OR-PAID-01). 8 models pooled, 44–48 texts per strategy. PLIM-HI = 1 − generated D / human D (experimental index, not validated). Generated texts are shorter and centroids use fewer texts: exploratory.",
    }[lang]
    meta = CardMeta(
        "P08-F1",
        8,
        lang,
        "data",
        experiment_id="EXP-PILOT-OR-PAID-01",
        data_source=PAID_EVAL,
        data_commit=head_commit(),
        model="8 models pooled",
        sample_size="44-48 generations per strategy",
        metric="mean Cosine Delta between author centroids; PLIM-HI",
        unit="Cosine Delta (0-2); index",
        method="300 MFW z-scored on human texts; centroids per author and strategy",
        limitations="length and composition not matched; pooled models; index not validated",
        script=SCRIPT,
    )
    return render_card(
        PUB / "08-linguistic-homogenization", "infographic", lang, 8, t[0], t[1], draw, footer, meta
    )


def part09_data() -> dict:
    cards = {}
    for f in sorted((ROOT / BENCH / "scorecards").glob("*.json")):
        c = json.loads(f.read_text(encoding="utf-8"))
        cards[c["model_id"]] = c
    acc: dict = defaultdict(lambda: defaultdict(list))
    for d in _detections():
        for x in d["detections"]:
            if x["severity"] != "N/A" and x["dimension"] in ("formulaic_or_markup", "historical_orthography"):
                acc[d["model_id"]][x["dimension"]].append(int(x["failed"]))
    rows = []
    for m, c in cards.items():
        rows.append(
            {
                "model": m,
                "planned": 36,
                "ok": c["generations_ok"],
                "technical_errors": c["technical_errors"],
                "F21_rate": float(np.mean(acc[m]["formulaic_or_markup"]))
                if acc[m]["formulaic_or_markup"]
                else None,
                "F07_rate": float(np.mean(acc[m]["historical_orthography"]))
                if acc[m]["historical_orthography"]
                else None,
                "cost_usd": c["cost_usd"],
                "median_latency_s": c["median_latency_s"],
                "output_tokens": c["output_tokens"],
            }
        )
    rows.sort(key=lambda r: r["model"])
    return {
        "sources": [f"{BENCH}/scorecards/*.json", DETECTIONS],
        "experiment_id": "EXP-PILOT-OR-PAID-01",
        "rows": rows,
        "note": "alphabetical order; no ranking",
    }


def part09(lang: str, data: dict) -> CardMeta:
    rows = data["rows"]
    t: Any = {
        "es": (
            "No todos los LLM fallan\nde la misma manera",
            "Cuatro dimensiones por modelo, sin puntuación global ni ranking (orden alfabético)",
        ),
        "en": (
            "Not all LLMs fail\nin the same way",
            "Four dimensions per model, no overall score or ranking (alphabetical order)",
        ),
    }[lang]
    cols = {
        "es": [
            "Textos válidos\n(de 36)",
            "Fórmulas o\nMarkdown (F21)",
            "Ortografía\nmodernizada (F07)",
            "Coste total\n(USD)",
        ],
        "en": [
            "Valid texts\n(of 36)",
            "Formulaic or\nMarkdown (F21)",
            "Modernised\nspelling (F07)",
            "Total cost\n(USD)",
        ],
    }[lang]

    def draw(fig: Figure) -> None:
        keys = ["ok", "F21_rate", "F07_rate", "cost_usd"]
        maxes = [36, 1, 1, max(r["cost_usd"] for r in rows)]
        x0, w = 0.36, 0.145
        for j, (k, mx) in enumerate(zip(keys, maxes, strict=True)):
            ax = fig.add_axes((x0 + j * (w + 0.01), 0.2, w, 0.55))
            style_axes(ax)
            ax.xaxis.grid(False)
            ax.spines["bottom"].set_visible(False)
            for i, r in enumerate(rows):
                v = r[k]
                if v is None:
                    ax.text(0.02, i, "N/A", color=GRAY, fontsize=12, va="center")
                    continue
                ax.barh(
                    i, v / mx, color=CYAN if k != "ok" or r["technical_errors"] == 0 else SLATE, height=0.55
                )
                label = str(v) if k == "ok" else num(v, lang, 2)
                ax.text(v / mx + 0.05, i, label, color=WHITE, fontsize=11.5, va="center")
            ax.set_xlim(0, 1.6)
            ax.set_xticks([])
            ax.set_ylim(len(rows) - 0.5, -0.5)
            if j == 0:
                ax.set_yticks(
                    range(len(rows)),
                    [SHORT.get(r["model"], r["model"]) for r in rows],
                    color=WHITE,
                    fontsize=12.5,
                )
            else:
                ax.set_yticks([])
            ax.set_title(cols[j], color=WHITE, fontsize=11.5, pad=10)

    footer = {
        "es": "Fuente: results/benchmark/scorecards/*.json y detections_pilot_openrouter_paid_v2.jsonl (EXP-PILOT-OR-PAID-01). Gris: modelos con fallos técnicos (respuestas vacías; en Qwen 3.7 Flash y Mistral Small, por agotar el presupuesto de razonamiento oculto). F07 solo aplica a tareas históricas de Penson y Salomé Ureña. 6 textos por modelo y estrategia: no permite ordenar modelos.",
        "en": "Source: results/benchmark/scorecards/*.json and detections_pilot_openrouter_paid_v2.jsonl (EXP-PILOT-OR-PAID-01). Grey: models with technical failures (empty outputs; for Qwen 3.7 Flash and Mistral Small, after exhausting the hidden-reasoning budget). F07 only applies to historical tasks for Penson and Salomé Ureña. 6 texts per model and strategy: not enough to rank models.",
    }[lang]
    meta = CardMeta(
        "P09-F1",
        9,
        lang,
        "data",
        experiment_id="EXP-PILOT-OR-PAID-01",
        data_source=f"{BENCH}/scorecards/*.json; {DETECTIONS}",
        data_commit=head_commit(),
        model="9 models via OpenRouter",
        sample_size="4-36 valid generations per model",
        metric="valid generations; F21 rate; F07 rate; total cost",
        unit="count; proportion; USD",
        method="per-model scorecards; LIFA rule detectors",
        limitations="n=6 per cell; no ranking; F07 applies to a subset of tasks",
        script=SCRIPT,
    )
    return render_card(PUB / "09-llm-benchmark", "infographic", lang, 9, t[0], t[1], draw, footer, meta)


P10: dict[str, dict[str, Any]] = {
    "es": {
        "title": "Hacia una IA que preserve\nnuestra identidad",
        "subtitle": "Arquitectura propuesta: una capa de identidad independiente del modelo y un ciclo de fallos",
        "boxes": [
            ("Corpus auténtico", "Procedencia, derechos,\ncapa diplomática y normalizada"),
            ("Perfil + Style RAG", "Capa PLIM portable:\nmismo perfil para cualquier modelo"),
            ("LLM existentes", "Comerciales y de pesos abiertos,\nsin modificar sus pesos"),
            ("Evaluadores", "Calibrados con textos humanos,\nseparados de los generadores"),
            ("Registro de fallos", "LIFA F01–F21: qué falla,\ndónde y por qué"),
            ("Mitigación", "Perfil compacto, recordatorio\nde género, selección (por evaluar)"),
        ],
        "footer": "Propuesta arquitectónica (no es un resultado). Las mitigaciones aún no se han evaluado. Futuro: PLIM-SLM solo si los fallos de los modelos existentes lo justifican.",
    },
    "en": {
        "title": "Towards AI that preserves\nour identity",
        "subtitle": "Proposed architecture: a model-independent identity layer and a failure loop",
        "boxes": [
            ("Authentic corpus", "Provenance, rights,\ndiplomatic and normalised layers"),
            ("Profile + Style RAG", "Portable PLIM layer:\nsame profile for any model"),
            ("Existing LLMs", "Commercial and open-weight,\nweights unchanged"),
            ("Evaluators", "Calibrated on human texts,\nseparate from generators"),
            ("Failure registry", "LIFA F01–F21: what fails,\nwhere and why"),
            ("Mitigation", "Compact profile, genre\nreminder, selection (to be tested)"),
        ],
        "footer": "Architectural proposal (not a result). Mitigations have not been evaluated yet. Future: PLIM-SLM only if the failures of existing models justify it.",
    },
}


def part10(lang: str) -> CardMeta:
    t = P10[lang]

    def draw(fig: Figure) -> None:
        ax = fig.add_axes((0, 0, 1, 1), facecolor="none")
        ax.set_axis_off()
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ys = [0.70, 0.60, 0.50, 0.40, 0.30, 0.20]
        for (title, body), y in zip(t["boxes"], ys, strict=True):
            edge = CYAN if title.startswith(("Perfil", "Profile")) else SLATE
            ax.add_patch(
                FancyBboxPatch(
                    (0.08, y),
                    0.80,
                    0.075,
                    boxstyle="round,pad=0.006,rounding_size=0.012",
                    fc="#111F36",
                    ec=edge,
                    lw=1.6,
                )
            )
            ax.text(0.11, y + 0.0375, title, color=WHITE, fontsize=15.5, fontweight="bold", va="center")
            ax.text(0.45, y + 0.0375, body, color=GRAY, fontsize=12.5, va="center", linespacing=1.4)
        for y in ys[1:]:
            ax.annotate(
                "",
                xy=(0.48, y + 0.077),
                xytext=(0.48, y + 0.098),
                arrowprops={"arrowstyle": "-|>", "color": GRAY, "lw": 1.6},
            )
        ax.annotate(
            "",
            xy=(0.905, 0.735),
            xytext=(0.905, 0.24),
            arrowprops={"arrowstyle": "-|>", "color": CYAN, "lw": 1.8, "connectionstyle": "arc3,rad=0.25"},
        )

    meta = CardMeta("P10-F1", 10, lang, "conceptual", script=SCRIPT, data_commit=head_commit())
    return render_card(
        PUB / "10-plim-framework", "infographic", lang, 10, t["title"], t["subtitle"], draw, t["footer"], meta
    )
