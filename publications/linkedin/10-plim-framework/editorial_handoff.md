# Entrega editorial · Parte 10/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 10/10 |
| Título (es) | Hacia una inteligencia artificial que preserve nuestra identidad |
| Título (en) | Towards an AI that preserves our identity |
| Estado editorial | WAITING_FOR_EVIDENCE |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | TASK-12, TASK-15 |
| Experimentos | pendientes: mitigaciones (TASK-15), benchmark ampliado |
| Hipótesis | H2–H8 |
| Categorías de fallo | — |

## Pregunta de investigación

¿Qué arquitectura y qué mitigaciones reducen los fallos sin modificar los modelos?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Viene de la Parte 09 («No todos los LLM fallan de la misma manera»). Cierra la serie.
Modelos: —. Autores: —.
Métricas: PLIM-RI (por definir).

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: —.

## Contribución a la comunidad

Pendiente de resultados. Detalle por audiencia en `community_impact.md`.

## Material editorial

Sin borrador: la entrega espera evidencia (ver estado).

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/10-plim-framework/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: —

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
