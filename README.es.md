# PLIM Research Lab

**Personal Linguistic Identity Modeling.** Laboratorio de investigación abierto y reproducible
que estudia hasta qué punto los grandes modelos de lenguaje (LLM) pueden aprender,
representar y preservar la identidad lingüística de una persona. El banco de pruebas son
autores históricos dominicanos y caribeños.

[English version](README.md) · Estado: **v0.1.0 Research Foundation (en revisión)**

> Todo texto generado por un LLM en este proyecto se identifica como material experimental
> generado por IA. No es una obra, cita ni opinión de los autores históricos.

## 1. Planteamiento del problema

Cada persona repite ciertas elecciones al escribir: palabras funcionales, ritmo de las
oraciones, puntuación, conectores, organización del discurso. La lingüística llama
*idiolecto* a esa variedad individual y la estilometría mide una parte de ella. Los LLM
pueden escribir «al estilo de» alguien, pero las evaluaciones publicadas tratan sobre todo
autores contemporáneos en inglés, prueban un modelo o una técnica cada vez y rara vez
controlan el tema, el género o la edición (`research/research_gap.md`). Además, trabajos
recientes observan que la escritura asistida por LLM reduce la diversidad estilística
(Sourati et al., 2026, *Nature Human Behaviour*).

## 2. Preguntas de investigación

1. ¿Se distinguen estilométricamente los autores en sus propios textos una vez controlados
   el tema, la obra y el género? (requisito previo)
2. ¿Qué condicionamiento acerca más un texto generado al autor: el nombre, ejemplos
   auténticos, un perfil medido, la recuperación estilística o su combinación?
3. ¿Se transfiere un perfil estructurado e independiente del modelo entre modelos
   fundacionales?
4. ¿Reducen los LLM las diferencias entre autores?

Las hipótesis H1–H9, sus nulas y los criterios de decisión están en `research/hypotheses.md`
(registro del 2026-11-29, anterior a cualquier generación).

## 3. Fundamentos científicos

Estilometría de palabras funcionales desde Mosteller y Wallace (1964) hasta la Delta de
Burrows (2002) y Cosine Delta (Evert et al., 2017); verificación de autoría;
representaciones neuronales de estilo (LUAR, STAR, StyleDistance); imitación de estilo con
LLM (Bhandarkar et al., 2024; Mikros, 2025; Wang et al., 2025). Revisión verificada de 61
publicaciones: `research/literature_review.md`.

## 4. Autores

| Autor | Años | Estado del corpus |
|---|---|---|
| Eugenio María de Hostos | 1839–1903 | dominio público, procesado (3 obras) |
| César Nicolás Penson | 1855–1901 | dominio público, procesado (*Cosas añejas*, 11 tradiciones) |
| Salomé Ureña de Henríquez | 1850–1897 | dominio público, procesado (*Poesías*, 1880) |
| Juan Pablo Duarte | 1813–1876 | dominio público; 4 documentos transcritos en *Clío* (1935–37), pendientes de separar las notas editoriales |
| Juan Bosch | 1909–2001 | solo catálogo; protegido (Ley 65-00, art. 21, modificado por la Ley 424-06, art. 36: vida + 70 años) |
| Joaquín Balaguer | 1906–2002 | solo catálogo; protegido |

Catálogo: `datasets/manifests/authors_catalog.csv` y `datasets/manifests/documents.jsonl`.

## 5. Arquitectura

```mermaid
flowchart LR
  SRC[Bibliotecas digitales] -->|SHA-256| RAW[(raw, inmutable)]
  RAW --> GATE{gate de derechos}
  GATE -->|permitido| NORM[diplomático → normalizado]
  NORM --> SPLIT[split por obra 60/20/20]
  SPLIT --> FEAT[LinguisticFeatureExtractor]
  FEAT --> PROF[Linguistic Identity Profile]
  SPLIT --> RAG[Style RAG]
  PROF & RAG --> GEN[prompts G0–G5]
  GEN --> LLM[LLMProvider: mock / APIs / locales]
  LLM --> OUT[(generaciones, inmutables, etiquetadas)]
  OUT --> EVAL[evaluación contra test reservado]
  EVAL --> STATS[bootstrap por obra, permutación, Holm]
```

Detalle: `docs/architecture/overview.md`.

## 6. Metodología experimental

| Grupo | El prompt contiene | Nombra al autor |
|---|---|---|
| G0 | ficha de contenido | no |
| G1 | ficha + instrucción de estilo | sí |
| G2 | + ejemplos auténticos (train) | sí |
| G3 | + perfil lingüístico medido | no |
| G4 | + ejemplos recuperados por Style RAG | no |
| G5 | + perfil + ejemplos recuperados (PLIM) | no |

Metodología completa: `research/methodology.md`.

## 7. Instalación

```bash
git clone https://github.com/3dluis/plim_research_lab.git && cd plim_research_lab
uv venv -p 3.12 .venv && uv pip install -e ".[dev]"
.venv/bin/pre-commit install --hook-type pre-commit --hook-type commit-msg
.venv/bin/pytest -q
```

## 8. Configuración

`configs/authors.yaml`, `configs/models.yaml` (todos los proveedores de pago desactivados),
`configs/experiments.yaml` (`allow_paid_calls: false`), `configs/metrics.yaml`,
`configs/corpus_cleaning.yaml` (recortes justificados por documento). Las claves van en
`.env` (ver `.env.example`), nunca en Git.

## 9. Ejecución

```bash
plim corpus validate && plim corpus ingest && plim corpus split
plim features extract
plim authors classify                 # exclusión de obra completa
plim authors classify --unit-level    # alternativa por capítulos/bloques (dependiente)
plim statistics distances             # Cosine Delta dentro y entre autores
plim profiles build
plim report generate
plim experiment run --dry-run         # plan G0–G5 con el proveedor offline
```

Los textos del corpus no se guardan en el repositorio (ADR-0001): se descargan de las
fuentes del manifiesto y se comprueban con los hashes registrados.

## 10. Métricas

Delta de Burrows, Cosine Delta, distancias euclídea estandarizada y Manhattan, divergencia
de Jensen-Shannon, distancia de Wasserstein, MATTR, MTLD, distribuciones de puntuación y de
longitud de oración, n-gramas de caracteres; *accuracy*, *balanced accuracy*, macro-F1 y
matrices de confusión. El PLIM-SFI está definido pero **no validado** y nunca se lee como
probabilidad de autoría.

## 11. Resultados verificados

Todas las cifras proceden de `results/metrics/` y pueden reproducirse con los comandos de la
sección 9. Interpretación completa: `results/reports/phase2_interpretation.md`. Fase 2,
exploratoria. No se ha generado ningún texto con LLM.

| Análisis | Resultado |
|---|---|
| Corpus procesable | 5 documentos y unas 306.000 palabras: Hostos (3 obras), Penson (1 obra, 11 tradiciones), Salomé Ureña (1 obra) |
| Exclusión de obra completa (diseño registrado) | **no evalúa H1**: solo Hostos tiene más de una obra; p por permutación = 0,19–0,33 |
| Exclusión de capítulo o bloque (alternativa dependiente) | *balanced accuracy* de 0,921 a 0,980 frente a una nula media de 0,29–0,45; p = 0,048 (mínimo con 20 permutaciones, no significativo tras Holm) |
| Solo prosa (Hostos frente a Penson) | 0,903–1,000, todavía confundido con el género (ensayo frente a narración) |
| Obra independiente con otra ortografía (Hostos, 1872) | Delta de Burrows y Cosine Delta aciertan el 7 % de sus fragmentos; esa edición escribe *i* por *y* |
| Distancia Cosine Delta media | dentro de Hostos 1,090 · entre autores 1,041 |

Con estos datos no puede atribuirse la separación entre autores a su idiolecto en lugar del
género, la edición o la ortografía.

**Fase 2b y 2c (exploratorias, Enmienda 1):**

| Experimento | Resultado |
|---|---|
| Nula que reasigna autores a libros completos | p = 0,10–0,20: la separación deja de ser significativa |
| Variante ortográfica *i*→*y* en la memoria de 1872 | aciertos del 7 % al 14 %: la conjunción explica poco |
| Capa diplomática frente a normalizada | diferencias ≤ 0,008 |
| Atribución dentro del género, con autores de control | ensayo p = 0,043 (no significativo tras Holm); narración p = 0,50–0,80; poesía p = 0,065–0,245 |
| *Tratado de sociología* (mediación editorial) frente a ensayistas | 85–100 % de sus fragmentos atribuidos a Hostos |
| Piloto local G0–G5 (qwen2.5 3B, 36 textos, 0 USD) | G0 ya se atribuye al autor «correcto» por el género; ninguna estrategia supera a G0; menor distancia entre autores que en los textos humanos |

Informes: `results/reports/phase2b_bias_experiments.md`,
`results/reports/phase2c_genre_controlled.md`, `results/reports/pilot_local_qwen25_3b_v1.md`.

## 12. Limitaciones

`research/limitations.md`.

## 13. Consideraciones éticas

Ningún texto generado se atribuye a una persona real. Las obras protegidas no se descargan,
procesan ni envían a APIs de terceros sin autorización. Acceso público no equivale a dominio
público. Los resultados negativos se publican.

## 14. Referencias

`research/references.bib` (57 entradas verificadas). Principales: Mosteller y Wallace (1964);
Burrows (2002), doi:10.1093/llc/17.3.267; Stamatatos (2009), doi:10.1002/asi.21001; Evert et al.
(2017), doi:10.1093/llc/fqx023; Eder (2015), doi:10.1093/llc/fqt066; Mikros (2025),
doi:10.1093/llc/fqaf035; Sourati et al. (2026), doi:10.1038/s41562-026-02550-0.

## 15. Licencias

Apache-2.0 para el código (`LICENSE`) y CC BY 4.0 para la documentación científica propia
del proyecto (`LICENSE-docs`). Los textos históricos,
los datasets externos, los modelos de terceros y los archivos heredados de terceros
conservan sus propias condiciones.

## 16. Contribución

`CONTRIBUTING.md`. Todo commit y PR pasa el Repository Publication
Quality Gate (`scripts/repository_quality_gate.py`).

## 17. Citación

`CITATION.cff`. Todavía no hay DOI; la integración con Zenodo está preparada (`.zenodo.json`).

## 18. Roadmap

`docs/roadmap.md`.
