"""Editorial metadata of the series and generator of derived editorial files.

Single source for titles, status and the scientific linkage of each part (research question,
hypotheses, benchmark tasks, experiments, failure categories, causes, mitigations). Numbers are
NOT stored here: they live in each part's evidence.md and figure_data.json, which the generated
files reference. Run: python -m plim.publications.editorial
"""

from __future__ import annotations

import json
import subprocess
from pathlib import Path

import yaml

from plim.paths import ROOT

PUB = ROOT / "publications" / "linkedin"
SERIES = {
    "es": "El ADN lingüístico humano en la era de la inteligencia artificial",
    "en": "Human Linguistic DNA in the Age of Artificial Intelligence",
}

PARTS: list[dict] = [
    {
        "part": "01",
        "dir": "01-human-linguistic-identity",
        "status": "DRAFT_READY",
        "title_es": "El ADN lingüístico humano",
        "title_en": "Human linguistic DNA",
        "question": "¿Qué es una identidad lingüística y por qué tiene sentido preguntar si un LLM puede reproducirla?",
        "hypotheses": ["H1"],
        "tasks": [],
        "experiments": ["catálogo de autores", "manifiesto documental"],
        "failure_categories": [],
        "models": [],
        "authors": "6 principales + controles (catálogo)",
        "metrics": [],
        "confounders": ["género", "época", "edición"],
        "causes_demonstrated": [],
        "causes_suspected": [],
        "mitigations": ["autores de control del mismo género y época"],
        "impact": "Marco conceptual (idiolecto, estilometría) y transparencia sobre el corpus disponible y bloqueado.",
        "figure": "conceptual",
    },
    {
        "part": "02",
        "dir": "02-how-llms-learn-style",
        "status": "DRAFT_READY",
        "title_es": "¿Los LLM aprenden nuestro estilo o simplemente lo imitan?",
        "title_en": "Do LLMs learn our style or merely imitate it?",
        "question": "¿Qué diferencia hay entre imitar, aprender un estilo y memorizar, y cuál podemos medir?",
        "hypotheses": ["H2", "H3"],
        "tasks": ["TASK-14"],
        "experiments": ["EXP-PILOT-OR-PAID-01"],
        "failure_categories": ["F11"],
        "models": ["9 modelos (EXP-PILOT-OR-PAID-01)"],
        "authors": "Hostos, Penson, Salomé Ureña",
        "metrics": ["n-grama compartido más largo", "proporción de 8-gramas compartidos"],
        "confounders": ["contenido del preentrenamiento no verificable"],
        "causes_demonstrated": [],
        "causes_suspected": [],
        "mitigations": ["detector F11 en todas las ejecuciones"],
        "impact": "Separa tres conceptos que se confunden en el debate sobre LLM y estilo.",
        "figure": "conceptual",
    },
    {
        "part": "03",
        "dir": "03-mathematics-of-writing",
        "status": "FIGURES_READY",
        "title_es": "¿Podemos medir realmente la identidad lingüística?",
        "title_en": "Can we really measure linguistic identity?",
        "question": "¿Qué rasgos estilométricos son medibles y qué los distorsiona?",
        "hypotheses": ["H1", "H9"],
        "tasks": ["TASK-01"],
        "experiments": ["EXP-GENRE-01 (rasgos)"],
        "failure_categories": ["F19"],
        "models": [],
        "authors": "11 (3 principales + 8 de control)",
        "metrics": ["palabras por oración", "punto y coma por 1.000 palabras", "MATTR", "MTLD"],
        "confounders": ["OCR", "convención de imprenta", "verso frente a prosa"],
        "causes_demonstrated": [],
        "causes_suspected": ["OCR o convención editorial en la puntuación"],
        "mitigations": ["comparar dentro del género", "detectores calibrados con humanos"],
        "impact": "Código de extracción abierto y auditable; advierte que un número estilométrico no es una huella dactilar.",
        "figure": "data",
    },
    {
        "part": "04",
        "dir": "04-author-versus-genre",
        "status": "FIGURES_READY",
        "title_es": "Cuando una exactitud del 98 % puede resultar engañosa",
        "title_en": "When 98% accuracy can be misleading",
        "question": "¿Medían nuestros clasificadores la identidad del autor o el género y el libro?",
        "hypotheses": ["H1", "H9"],
        "tasks": ["TASK-01"],
        "experiments": ["Fase 2", "EXP-PERM-01", "EXP-GENRE-01"],
        "failure_categories": ["F16", "F19"],
        "models": [],
        "authors": "3 principales + 8 de control",
        "metrics": ["exactitud equilibrada", "p de permutación por libro"],
        "confounders": ["género", "libro", "edición"],
        "causes_demonstrated": ["confusión autor-género en el diseño (PLIM-F-000001, PLIM-F-000002)"],
        "causes_suspected": [],
        "mitigations": ["nula por libro", "autores de control", "evaluación dentro del género"],
        "impact": "Lección general de evaluación: preguntar qué otra variable explica una métrica alta.",
        "figure": "data",
    },
    {
        "part": "05",
        "dir": "05-linguistic-identity-evolution",
        "status": "FIGURES_READY",
        "title_es": "Los sesgos invisibles de la identidad lingüística",
        "title_en": "The invisible biases of linguistic identity",
        "question": "¿Cuánto pesan la ortografía, la edición y la mediación editorial en lo que llamamos estilo de un autor?",
        "hypotheses": ["H9"],
        "tasks": ["TASK-07"],
        "experiments": ["EXP-ORTHO-01", "EXP-TOPIC-01", "EXP-LAYER-01", "EXP-EDIT-01"],
        "failure_categories": ["F17", "F18", "F19"],
        "models": [],
        "authors": "Hostos (+ ensayistas de control)",
        "metrics": [
            "aciertos en la memoria de 1872",
            "diferencia de exactitud entre capas",
            "atribución del Tratado",
        ],
        "confounders": ["género de la memoria", "tema", "otras convenciones ortográficas"],
        "causes_demonstrated": [],
        "causes_suspected": [
            "convenciones de la edición chilena distintas de i/y",
            "género y tema de la memoria",
        ],
        "mitigations": ["vistas de palabras funcionales", "variantes ortográficas solo en memoria"],
        "impact": "Muestra cómo decisiones de edición y normalización pueden pasar por rasgos de autor.",
        "figure": "data",
    },
    {
        "part": "06",
        "dir": "06-first-llm-experiment",
        "status": "FIGURES_READY",
        "title_es": "¿En qué fallan los grandes modelos de lenguaje?",
        "title_en": "Where do large language models fail?",
        "question": "¿Qué dimensiones del estilo pierden los LLM y qué fallos son nuestros y no del modelo?",
        "hypotheses": ["H2", "H3", "H4", "H5"],
        "tasks": ["TASK-02", "TASK-03", "TASK-04", "TASK-14"],
        "experiments": ["EXP-PILOT-OR-PAID-01", "EXP-PILOT-LOCAL-01"],
        "failure_categories": ["F01", "F02", "F04", "F07", "F11", "F14", "F21"],
        "models": [
            "Claude Haiku 5.5",
            "Claude Sonnet 5.5",
            "GPT-6 Luna",
            "GPT-6 Sol",
            "Gemini 3.1 Flash Lite",
            "DeepSeek V4 Flash",
            "Llama 3.3 70B",
            "Mistral Small 2603",
            "Qwen 2.5 3B (local)",
        ],
        "authors": "Hostos, Penson, Salomé Ureña",
        "metrics": ["tasa de fallo por dimensión (umbral P95 humano)"],
        "confounders": [
            "los prompts no pedían ortografía de época",
            "longitud de los textos",
            "n = 6 por celda",
        ],
        "causes_demonstrated": [
            "recorte de prompts por la ventana de contexto del servidor local (PLIM-F-000675)"
        ],
        "causes_suspected": [
            "modernización por diseño de la tarea o por el modelo",
            "estilo propio del modelo (F21)",
        ],
        "mitigations": [
            "fijar y registrar num_ctx (aplicado)",
            "condición con instrucción ortográfica explícita (por evaluar)",
        ],
        "impact": "Medir por dimensiones y auditar la infraestructura como parte del experimento.",
        "figure": "data",
    },
    {
        "part": "07",
        "dir": "07-context-and-personalization",
        "status": "FIGURES_READY",
        "title_es": "Más información no siempre significa mejores resultados",
        "title_en": "More information does not always mean better results",
        "question": "¿Mejora la fidelidad al añadir perfil, ejemplos y recuperación estilística al contexto?",
        "hypotheses": ["H3", "H4", "H5", "G5-H1…H8"],
        "tasks": ["TASK-04", "TASK-08", "TASK-09"],
        "experiments": ["EXP-ABL-01", "EXP-DIAG-G5-01 (Gemma 4 31B)", "EXP-CF-01"],
        "failure_categories": ["F14", "F15", "F19"],
        "models": ["Gemma 4 31B", "GPT-6 Luna"],
        "authors": "Hostos, Penson, Salomé Ureña",
        "metrics": [
            "atribución al autor objetivo (evaluador controlado por género)",
            "tokens de entrada",
            "cumplimiento de forma (F16)",
        ],
        "confounders": ["evaluador con línea base alta", "perfiles de otro autor también son de otro género"],
        "causes_demonstrated": [],
        "causes_suspected": [
            "saturación del contexto",
            "el modelo usa poco el perfil si hay ejemplos",
            "evaluador insensible al perfil",
        ],
        "mitigations": [
            "perfil compacto",
            "ejemplos sin perfil",
            "medir tokens antes de combinar (por evaluar)",
        ],
        "impact": "Medir cada componente por separado antes de combinar técnicas de personalización.",
        "figure": "data",
    },
    {
        "part": "08",
        "dir": "08-linguistic-homogenization",
        "status": "FIGURES_READY",
        "title_es": "¿Está la IA borrando nuestra diversidad lingüística?",
        "title_en": "Is AI erasing our linguistic diversity?",
        "question": "¿Mantienen los textos generados la distancia estilística entre autores distintos?",
        "hypotheses": ["H6"],
        "tasks": ["TASK-11"],
        "experiments": ["EXP-PILOT-OR-PAID-01"],
        "failure_categories": ["F09"],
        "models": ["8 modelos agrupados"],
        "authors": "Hostos, Penson, Salomé Ureña",
        "metrics": ["distancia Cosine Delta media entre autores", "PLIM-HI (experimental)"],
        "confounders": ["longitud de los textos", "número de textos por centroide", "modelos agrupados"],
        "causes_demonstrated": [],
        "causes_suspected": [
            "convergencia hacia el estilo del modelo",
            "artefacto de longitud y composición",
        ],
        "mitigations": ["igualar longitud y composición", "medir por modelo (pendiente)"],
        "impact": "Propone medir la diversidad entre autores, no solo la fidelidad a cada uno.",
        "figure": "data",
    },
    {
        "part": "09",
        "dir": "09-llm-benchmark",
        "status": "FIGURES_READY",
        "title_es": "No todos los LLM fallan de la misma manera",
        "title_en": "Not all LLMs fail in the same way",
        "question": "¿Cómo difieren los modelos en sus fallos, costes y fiabilidad técnica?",
        "hypotheses": ["H8"],
        "tasks": ["TASK-02", "TASK-03", "TASK-04", "TASK-12", "TASK-14"],
        "experiments": ["EXP-PILOT-OR-PAID-01"],
        "failure_categories": ["F07", "F13", "F19", "F21"],
        "models": ["9 modelos de 8 familias"],
        "authors": "Hostos, Penson, Salomé Ureña",
        "metrics": ["textos válidos", "tasa F21", "tasa F07", "coste USD"],
        "confounders": ["n = 6 por celda", "evaluador poco sensible"],
        "causes_demonstrated": ["respuestas vacías al agotar el límite de 2.500 tokens (registrado)"],
        "causes_suspected": ["razonamiento oculto no controlado por effort: low"],
        "mitigations": [
            "cortacircuitos por modelo (aplicado)",
            "registro de tokens de razonamiento (aplicado tras v2)",
        ],
        "impact": "Fichas por modelo en lugar de rankings; elegir según el fallo que uno puede permitirse.",
        "figure": "data",
    },
    {
        "part": "10",
        "dir": "10-plim-framework",
        "status": "WAITING_FOR_EVIDENCE",
        "title_es": "Hacia una inteligencia artificial que preserve nuestra identidad",
        "title_en": "Towards an AI that preserves our identity",
        "question": "¿Qué arquitectura y qué mitigaciones reducen los fallos sin modificar los modelos?",
        "hypotheses": ["H2–H8"],
        "tasks": ["TASK-12", "TASK-15"],
        "experiments": ["pendientes: mitigaciones (TASK-15), benchmark ampliado"],
        "failure_categories": [],
        "models": [],
        "authors": "—",
        "metrics": ["PLIM-RI (por definir)"],
        "confounders": [],
        "causes_demonstrated": [],
        "causes_suspected": [],
        "mitigations": [
            "perfil compacto",
            "recordatorio de género",
            "selección entre candidatos (por evaluar)",
        ],
        "impact": "Pendiente de resultados.",
        "figure": "conceptual",
    },
]


def _commit() -> str:
    return subprocess.run(
        ["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, capture_output=True, text=True
    ).stdout.strip()


def _chars(path: Path) -> int | None:
    return len(path.read_text(encoding="utf-8").strip()) if path.exists() else None


def _lst(items: list[str]) -> str:
    return "\n".join(f"- {x}" for x in items) if items else "- (no aplica)"


def write_calendar() -> None:
    cal = {
        "series": SERIES,
        "rule": "Nada se publica automáticamente; PUBLISHED solo con confirmación del investigador.",
        "cadence": "una entrega cada 7-10 días, tras HUMAN_APPROVAL",
        "parts": [{k: v for k, v in p.items()} for p in PARTS],
    }
    (PUB / "editorial_calendar.yaml").write_text(
        "# Generado por plim/publications/editorial.py — editar allí.\n"
        + yaml.safe_dump(cal, allow_unicode=True, sort_keys=False, width=110),
        encoding="utf-8",
    )


def write_status() -> None:
    old = json.loads((PUB / "series_status.json").read_text(encoding="utf-8"))
    parts = {}
    for p in PARTS:
        d = PUB / p["dir"]
        parts[p["part"]] = {
            "dir": p["dir"],
            "title_es": p["title_es"],
            "title_en": p["title_en"],
            "status": p["status"],
            "chars_es": _chars(d / "draft.es.md"),
            "chars_en": _chars(d / "draft.en.md"),
            "tasks": p["tasks"],
            "experiments": p["experiments"],
            "failure_categories": p["failure_categories"],
        }
    old.update({"reference_commit": _commit(), "parts": parts})
    (PUB / "series_status.json").write_text(json.dumps(old, indent=1, ensure_ascii=False), encoding="utf-8")


def write_analyses(p: dict) -> None:
    d = PUB / p["dir"]
    fa = f"""# Análisis de fallos · Parte {p["part"]}

Valores numéricos: `evidence.md` y `figure_data.json` de esta carpeta. Registro: `results/benchmark/failures/registry.jsonl`.
Taxonomía: `research/failure_taxonomy.md`.

## Categorías de fallo que aplican
{_lst(p["failure_categories"])}

## Causas demostradas (una variable cambiada o firma inequívoca)
{_lst(p["causes_demonstrated"])}

## Causas sospechadas (no demostradas)
{_lst(p["causes_suspected"])}

## Factores de confusión
{_lst(p["confounders"])}
"""
    mi = f"""# Análisis de mitigaciones · Parte {p["part"]}

Ninguna mitigación modifica pesos de modelos. Cada una se evalúa como condición experimental independiente
(TASK-15); mientras no se evalúe, figura como «por evaluar».

{_lst(p["mitigations"])}
"""
    if p["status"] != "WAITING_FOR_EVIDENCE" or p["part"] == "10":
        (d / "failure_analysis.md").write_text(fa, encoding="utf-8")
        (d / "mitigation_analysis.md").write_text(mi, encoding="utf-8")


def write_handoff(p: dict) -> None:
    d = PUB / p["dir"]
    es, en = d / "draft.es.md", d / "draft.en.md"
    drafts = ""
    if es.exists():
        drafts = (
            f"### Borrador en español ({_chars(es)} caracteres)\n\n```text\n{es.read_text(encoding='utf-8').strip()}\n```\n\n"
            f"### Borrador en inglés ({_chars(en)} caracteres)\n\n```text\n{en.read_text(encoding='utf-8').strip()}\n```\n"
        )
    else:
        drafts = "Sin borrador: la entrega espera evidencia (ver estado).\n"
    figs = sorted(x.name for x in d.glob("infographic.*"))
    idx = [q["part"] for q in PARTS].index(p["part"])
    prev = PARTS[idx - 1] if idx > 0 else None
    nxt = PARTS[idx + 1] if idx + 1 < len(PARTS) else None
    continuity = (
        f"Viene de la Parte {prev['part']} («{prev['title_es']}»). " if prev else "Abre la serie. "
    ) + (f"Prepara la Parte {nxt['part']} («{nxt['title_es']}»)." if nxt else "Cierra la serie.")
    questions: list[str] = []
    for f in (es, en):
        if f.exists():
            qs = [
                ln.strip()
                for ln in f.read_text(encoding="utf-8").splitlines()
                if ln.strip().endswith("?") and len(ln) < 160
            ]
            questions += qs[-1:]
    text = f"""# Entrega editorial · Parte {p["part"]}/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | {p["part"]}/10 |
| Título (es) | {p["title_es"]} |
| Título (en) | {p["title_en"]} |
| Estado editorial | {p["status"]} |
| Commit de referencia | {_commit()} (feature/research-foundation) |
| Tareas del benchmark | {", ".join(p["tasks"]) or "—"} |
| Experimentos | {", ".join(p["experiments"]) or "—"} |
| Hipótesis | {", ".join(p["hypotheses"]) or "—"} |
| Categorías de fallo | {", ".join(p["failure_categories"]) or "—"} |

## Pregunta de investigación

{p["question"]}

## Contexto científico y continuidad

Serie «{SERIES["es"]}». {continuity}
Modelos: {", ".join(p["models"]) or "—"}. Autores: {p["authors"]}.
Métricas: {", ".join(p["metrics"]) or "—"}.

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: {", ".join(p["confounders"]) or "—"}.

## Contribución a la comunidad

{p["impact"]} Detalle por audiencia en `community_impact.md`.

## Material editorial

{drafts}
Gráficas: {", ".join(figs) or "pendientes"} (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/{p["dir"]}/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: {" / ".join(questions) or "—"}

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
"""
    (d / "editorial_handoff.md").write_text(text, encoding="utf-8")


def main() -> None:
    write_calendar()
    for p in PARTS:
        write_analyses(p)
        write_handoff(p)
    write_status()


if __name__ == "__main__":
    main()
