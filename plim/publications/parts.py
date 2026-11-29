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


# ---------------------------------------------------------------- Part 06 (data)
PILOT_V2 = "results/metrics/generated_eval_pilot_local_qwen25_3b_v1_evalv2.json"


def part06_data() -> dict:
    v2 = json.loads((ROOT / PILOT_V2).read_text(encoding="utf-8"))
    rows = []
    for st, v in v2["by_strategy"].items():
        gc = v["target_attribution_rate_genre_controlled"]
        rows.append(
            {
                "strategy": st,
                "n": v["n"],
                "genre_controlled_char_svm": gc["char/svm"],
                "genre_controlled_fw_cosine_delta": gc["fw/cosine_delta"],
                "verse_compliance_rate": v["verse_compliance_rate"],
                "max_longest_shared_ngram": v["max_longest_shared_ngram"],
            }
        )
    return {"run_id": v2["run_id"], "evaluator_version": v2.get("evaluator_version"), "rows": rows}


def part06(lang: str, data: dict) -> CardMeta:
    rows = data["rows"]
    t: Any = {
        "es": (
            "Primer experimento: un modelo\nlocal de 3.000 millones de parámetros",
            "qwen2.5:3b · 36 textos · n = 6 por estrategia · evaluador controlado por género",
            "Atribución al autor objetivo (cian: n-gramas de caracteres; gris: palabras funcionales)",
            "Poemas que respetan el verso (2 por estrategia)",
        ),
        "en": (
            "First experiment: a local\n3-billion-parameter model",
            "qwen2.5:3b · 36 texts · n = 6 per strategy · genre-controlled evaluator",
            "Attribution to the target author (cyan: character n-grams; grey: function words)",
            "Poems that keep verse form (2 per strategy)",
        ),
    }[lang]

    def draw(fig: Figure) -> None:
        ax = fig.add_axes((0.14, 0.44, 0.78, 0.30))
        style_axes(ax)
        for i, r in enumerate(rows):
            a, b = r["genre_controlled_char_svm"], r["genre_controlled_fw_cosine_delta"]
            ax.plot([min(a, b), max(a, b)], [i, i], color=SLATE, lw=3)
            ax.plot(b, i, "o", color=SLATE, markersize=13)
            ax.plot(a, i, "o", color=CYAN, markersize=14)
            ax.text(a + 0.035, i, num(a, lang), color=WHITE, fontsize=13, va="center")
        ax.set_yticks(range(len(rows)), [r["strategy"] for r in rows], color=WHITE, fontsize=15)
        ax.invert_yaxis()
        ax.set_xlim(0, 1.05)
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: num(v, lang, 1)))
        fig.text(0.06, 0.765, t[2], color=WHITE, fontsize=13.5)
        ax2 = fig.add_axes((0.14, 0.16, 0.78, 0.18))
        style_axes(ax2)
        vals = [2 * r["verse_compliance_rate"] for r in rows]
        ax2.bar(range(len(rows)), vals, color=[CYAN if v < 2 else SLATE for v in vals], width=0.55)
        for i, v in enumerate(vals):
            ax2.text(i, v + 0.08, f"{int(round(v))}/2", color=WHITE, fontsize=13, ha="center")
        ax2.set_xticks(range(len(rows)), [r["strategy"] for r in rows], color=WHITE, fontsize=14)
        ax2.set_ylim(0, 2.6)
        ax2.set_yticks([])
        ax2.xaxis.grid(False)
        fig.text(0.06, 0.375, t[3], color=WHITE, fontsize=13.5)

    footer: Any = {
        "es": f"Fuente: {PILOT_V2} (EXP-PILOT-LOCAL-01, evaluador v2). Azar medio ≈ 0,26. Una diferencia de 0,33 equivale a 2 textos. Prueba técnica, no confirmatoria; textos generados por IA para un experimento.",
        "en": f"Source: {PILOT_V2} (EXP-PILOT-LOCAL-01, evaluator v2). Mean chance ≈ 0.26. A 0.33 difference equals 2 texts. Technical pilot, not confirmatory; AI-generated texts for an experiment.",
    }[lang]
    meta = CardMeta(
        "P06-F1",
        6,
        lang,
        "data",
        experiment_id="EXP-PILOT-LOCAL-01 (evaluator v2)",
        data_source=PILOT_V2,
        data_commit=head_commit(),
        model="qwen2.5:3b-instruct-q4_K_M (Ollama digest 357c53fb…)",
        sample_size="36 generations; 6 per strategy; 2 poems per strategy",
        metric="share attributed to target author (genre-controlled); verse compliance",
        unit="proportion; poems out of 2",
        method="evaluators fitted on human texts of the same genre (target + controls)",
        limitations="one 3B model, one repetition, n=6 per strategy",
        script=SCRIPT,
    )
    return render_card(
        PUB / "06-first-llm-experiment", "infographic", lang, 6, t[0], t[1], draw, footer, meta
    )
