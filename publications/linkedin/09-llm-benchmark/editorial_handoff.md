# Entrega editorial · Parte 09/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 09/10 |
| Título (es) | No todos los LLM fallan de la misma manera |
| Título (en) | Not all LLMs fail in the same way |
| Estado editorial | FIGURES_READY |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | TASK-02, TASK-03, TASK-04, TASK-12, TASK-14 |
| Experimentos | EXP-PILOT-OR-PAID-01 |
| Hipótesis | H8 |
| Categorías de fallo | F07, F13, F19, F21 |

## Pregunta de investigación

¿Cómo difieren los modelos en sus fallos, costes y fiabilidad técnica?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Viene de la Parte 08 («¿Está la IA borrando nuestra diversidad lingüística?»). Prepara la Parte 10 («Hacia una inteligencia artificial que preserve nuestra identidad»).
Modelos: 9 modelos de 8 familias. Autores: Hostos, Penson, Salomé Ureña.
Métricas: textos válidos, tasa F21, tasa F07, coste USD.

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: n = 6 por celda, evaluador poco sensible.

## Contribución a la comunidad

Fichas por modelo en lugar de rankings; elegir según el fallo que uno puede permitirse. Detalle por audiencia en `community_impact.md`.

## Material editorial

### Borrador en español (2120 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 09/10
No todos los LLM fallan de la misma manera

Comparar modelos de lenguaje con una sola cifra es tentador. Nosotros decidimos no hacerlo, y esta entrega explica por qué.

Evaluamos nueve modelos de ocho familias (GPT, Claude, Gemini, DeepSeek, Llama, Mistral, Qwen y Gemma), con las mismas seis estrategias, los mismos autores y la misma configuración. Cada modelo tiene su ficha con dimensiones separadas; la gráfica resume cuatro.

Lo que diferencia a los modelos no es tanto cuánto imitan, sino cómo fallan:
• Dos modelos devolvieron respuestas vacías al agotar el límite de tokens, incluso pidiendo un esfuerzo de razonamiento bajo. Uno completó 4 de 36 textos; el otro, 19 de 36. Es un fallo técnico, no lingüístico, pero en la práctica pesa igual.
• Las fórmulas o el Markdown propios del modelo van del 3 % al 79 % de los textos según el modelo.
• La modernización ortográfica aparece en todos los modelos evaluables, del 67 % al 100 % de los casos aplicables.
• Entre los modelos que completaron sus 36 textos, el coste va de 0,02 a 0,52 USD. Dos modelos suman el 78 % del gasto.

¿Cuál es el mejor? Con 6 textos por modelo y estrategia, nuestro evaluador no separa modelos ni estrategias: incluso los textos genéricos se atribuyen con frecuencia al autor correcto. Publicar un ranking sería presentar ruido como conocimiento.

¿Qué causó los fallos técnicos? Registramos que agotaron el límite de 2.500 tokens sin devolver texto. El razonamiento oculto es la explicación más probable, pero no la medimos directamente.

Para la comunidad: una ficha por modelo, con errores técnicos, rechazos, coste y fallos por dimensión, ayuda más a elegir que una tabla ordenada. La herramienta adecuada depende de qué fallo te puedes permitir.

¿Qué fallo te haría descartar un modelo, aunque fuera el más preciso?

Datos, fichas y código: github.com/3dluis/plim_research_lab

Referencias: Liang et al. (2023), arXiv:2211.09110; Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442

#LLM #Benchmark #EvaluaciónDeModelos #InteligenciaArtificial #CienciaAbierta #PLN
```

### Borrador en inglés (2019 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 09/10
Not all LLMs fail in the same way

Comparing language models with a single number is tempting. We chose not to, and this part explains why.

We evaluated nine models from eight families (GPT, Claude, Gemini, DeepSeek, Llama, Mistral, Qwen and Gemma) with the same six strategies, the same authors and the same settings. Each model gets a scorecard with separate dimensions; the chart summarises four.

What sets the models apart is less how much they imitate than how they fail:
• Two models returned empty answers after hitting the token limit, even when asked for low reasoning effort. One completed 4 of 36 texts; the other, 19 of 36. It is a technical failure, not a linguistic one, but in practice it weighs the same.
• The model's own formulas or Markdown range from 3% to 79% of texts depending on the model.
• Spelling modernisation appears in every model we could assess, in 67–100% of applicable cases.
• Among models that completed their 36 texts, cost ranges from USD 0.02 to 0.52. Two models account for 78% of spend.

Which one is best? With 6 texts per model and strategy, our evaluator does not separate models or strategies: even generic texts are often attributed to the right author. Publishing a ranking would present noise as knowledge.

What caused the technical failures? We recorded that they hit the 2,500-token limit without returning text. Hidden reasoning is the most likely explanation, but we did not measure it directly.

For the community: a scorecard per model, with technical errors, refusals, cost and failures by dimension, helps more than a sorted table. The right tool depends on which failure you can afford.

Which failure would make you drop a model, even the most accurate one?

Data, scorecards and code: github.com/3dluis/plim_research_lab

References: Liang et al. (2023), arXiv:2211.09110; Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442

#LLM #Benchmark #ModelEvaluation #ArtificialIntelligence #OpenScience #NLP
```

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/09-llm-benchmark/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: ¿Qué fallo te haría descartar un modelo, aunque fuera el más preciso? / Which failure would make you drop a model, even the most accurate one?

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
