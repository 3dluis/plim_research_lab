"""Phase-2 report generator: turns results/metrics JSON into a Markdown report.

Numbers are copied from the metrics files; nothing is typed by hand.
"""

from __future__ import annotations

import json
from pathlib import Path

from plim.paths import RESULTS, SPLIT_MANIFEST


def _table(summary: dict) -> list[str]:
    rows = [
        "| Vista | Método | Acc. | Bal. acc. | Macro-F1 | Nula (media) | p perm. | Pliegues |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for r in summary["results"]:
        null = r.get("permutation_null_balanced_accuracy") or []
        null_mean = sum(null) / len(null) if null else float("nan")
        p = r.get("permutation_p")
        rows.append(
            f"| {r['view']} | {r['method']} | {r['accuracy']:.3f} | {r['balanced_accuracy']:.3f} | "
            f"{r['macro_f1']:.3f} | {null_mean:.3f} | {p if p is None else f'{p:.3f}'} | {r['n_folds']} |"
        )
    return rows


def _confusion(r: dict) -> list[str]:
    labels = r["labels"]
    out = ["| real \\ predicho | " + " | ".join(labels) + " |", "|---" * (len(labels) + 1) + "|"]
    for lab, row in zip(labels, r["confusion"], strict=True):
        out.append(f"| {lab} | " + " | ".join(str(x) for x in row) + " |")
    return out


def write_phase2_report(out: Path | None = None) -> Path:
    out = out or RESULTS / "reports" / "phase2_human_differentiation.md"
    lines = ["# Fase 2: diferenciación de autores en textos humanos (generado automáticamente)", ""]
    runs = (
        ("attribution_lowo_c1000.json", "Exclusión de obra completa (LOWO), corpus completo"),
        ("attribution_lounit_c1000.json", "Exclusión de unidad (obra, o capítulo/bloque), corpus completo"),
        ("attribution_lounit_prose_c1000.json", "Exclusión de unidad, solo prosa (Hostos frente a Penson)"),
    )
    for name, title in runs:
        p = RESULTS / "metrics" / name
        if not p.exists():
            continue
        s = json.loads(p.read_text(encoding="utf-8"))
        lines += [
            f"## {title}",
            "",
            f"Diseño: {s['design']}. Fragmentos de {s['chunk_size_tokens']} palabras.",
            "",
        ]
        lines += ["| Autor | Fragmentos | Unidades evaluables | Géneros |", "|---|---|---|---|"]
        for a, n in sorted(s["chunks_per_author"].items()):
            lines.append(
                f"| {a} | {n} | {len(s['works_per_author'][a])} | {', '.join(s['genres_per_author'][a])} |"
            )
        lines += ["", *_table(s), ""]
        lines += [
            f"Con {s['n_permutations']} permutaciones, el p mínimo alcanzable es "
            f"{1 / (s['n_permutations'] + 1):.3f}; tras la corrección de Holm sobre "
            f"{len(s['results'])} configuraciones ningún p puede quedar por debajo de 0,05.",
            "",
            "Exactitud por unidad excluida (solo unidades con errores):",
            "",
        ]
        for r in s["results"]:
            bad = {k.split("::")[1]: v for k, v in r["per_work_accuracy"].items() if v < 1}
            shown = ", ".join(f"{k} {v:.2f}" for k, v in sorted(bad.items())) or "ninguna"
            lines.append(f"- {r['view']}/{r['method']}: {shown}")
        lines.append("")
        best = max(s["results"], key=lambda r: r["balanced_accuracy"])
        lines += [
            f"Matriz de confusión de la mejor configuración ({best['view']}/{best['method']}):",
            "",
            *_confusion(best),
            "",
        ]
    dist = RESULTS / "metrics" / "unit_distances_c1000.json"
    if dist.exists():
        d = json.loads(dist.read_text(encoding="utf-8"))
        lines += ["## Distancias Cosine Delta entre centroides de unidades", ""]
        lines += ["| Comparación | Media | Pares |", "|---|---|---|"]
        for a, m in sorted(d["within_author_mean"].items()):
            lines.append(f"| dentro de {a} | {m:.3f} | {d['within_author_n_pairs'][a]} |")
        lines.append(f"| entre autores | {d['between_authors_mean']:.3f} | — |")
        lines.append("")
        lines.append("Pares dentro de Hostos (obras independientes):")
        lines.append("")
        for k, v in sorted(d["pairs"].items()):
            a, b = k.split(" :: ")
            if a.split("|")[0] == b.split("|")[0] == "eugenio_maria_de_hostos":
                lines.append(f"- {a.split('|')[1]} ↔ {b.split('|')[1]}: {v:.3f}")
        lines.append("")
    if SPLIT_MANIFEST.exists():
        sp = json.loads(SPLIT_MANIFEST.read_text(encoding="utf-8"))
        lines += [
            "## Split",
            "",
            f"Advertencias: {sp['warnings'] or 'ninguna'}. Fugas: {sp['leakage'] or 'ninguna'}.",
            "",
        ]
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines), encoding="utf-8")
    return out
