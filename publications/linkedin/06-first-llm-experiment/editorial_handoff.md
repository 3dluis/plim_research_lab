# Entrega editorial · Parte 06/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 06/10 |
| Título (es) | ¿En qué fallan los grandes modelos de lenguaje? |
| Título (en) | Where do large language models fail? |
| Estado editorial | FIGURES_READY |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | TASK-02, TASK-03, TASK-04, TASK-14 |
| Experimentos | EXP-PILOT-OR-PAID-01, EXP-PILOT-LOCAL-01 |
| Hipótesis | H2, H3, H4, H5 |
| Categorías de fallo | F01, F02, F04, F07, F11, F14, F21 |

## Pregunta de investigación

¿Qué dimensiones del estilo pierden los LLM y qué fallos son nuestros y no del modelo?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Viene de la Parte 05 («Los sesgos invisibles de la identidad lingüística»). Prepara la Parte 07 («Más información no siempre significa mejores resultados»).
Modelos: Claude Haiku 5.5, Claude Sonnet 5.5, GPT-6 Luna, GPT-6 Sol, Gemini 3.1 Flash Lite, DeepSeek V4 Flash, Llama 3.3 70B, Mistral Small 2603, Qwen 2.5 3B (local). Autores: Hostos, Penson, Salomé Ureña.
Métricas: tasa de fallo por dimensión (umbral P95 humano).

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: los prompts no pedían ortografía de época, longitud de los textos, n = 6 por celda.

## Contribución a la comunidad

Medir por dimensiones y auditar la infraestructura como parte del experimento. Detalle por audiencia en `community_impact.md`.

## Material editorial

### Borrador en español (2139 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 06/10
¿En qué fallan los grandes modelos de lenguaje?

Pedimos a nueve modelos de ocho familias que escribieran como Hostos, Penson y Salomé Ureña. No preguntamos cuál lo hacía mejor, sino en qué fallaba cada uno.

Construimos para ello la primera versión del PLIM Failure Benchmark. Calibramos un detector por dimensión con textos humanos del mismo género: un texto generado «falla» cuando se aleja del autor más que el 95 % de sus propios textos. Analizamos 274 generaciones válidas.

Lo que vimos (la gráfica tiene el detalle por modelo):
• Ningún modelo conservó la ortografía del siglo XIX de Penson y Salomé Ureña: entre el 67 % y el 100 % de los textos salieron modernizados.
• El discurso y el vocabulario se alejaron del autor mucho más que la puntuación.
• Algunos modelos imponen su propio estilo: fórmulas de cierre o Markdown en el 72–79 % de los textos de dos de ellos, frente al 3–8 % en otros tres.
• Casi no hubo copia literal del corpus (≤ 3 %).

También fallamos nosotros. En el piloto local, el servidor recortaba en silencio los prompts largos: 69 generaciones se quedaron exactamente en 2.050 tokens de entrada. El peor resultado de la estrategia combinada (G5) en ese piloto se midió con instrucciones incompletas. Esa causa está demostrada; ya fijamos y registramos la ventana de contexto.

Otras causas solo son sospechas. Nuestros prompts nunca pidieron ortografía de época: la modernización puede ser tanto del modelo como del diseño de la tarea.

Límites: 6 textos por modelo y estrategia, y un umbral que por construcción marca como fallo el 5 % de los textos humanos.

Lección para quien evalúa IA: medir por dimensiones muestra problemas que una sola puntuación esconde, y revisar la infraestructura es parte del experimento.

¿Qué fallo esperabas encontrar y cuál te sorprende?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442; Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532

#LLM #EvaluaciónDeModelos #Estilometría #InteligenciaArtificial #PLN #LiteraturaDominicana
```

### Borrador en inglés (2016 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 06/10
Where do large language models fail?

We asked nine models from eight families to write like Hostos, Penson and Salomé Ureña. Instead of asking which one did it best, we asked where each one failed.

To answer that we built the first version of the PLIM Failure Benchmark. Each dimension has a detector calibrated on human texts of the same genre: a generated text "fails" when it drifts further from the author than 95% of the author's own texts. We analysed 274 valid generations.

What we saw (the chart breaks it down by model):
• No model kept the 19th-century spelling of Penson and Salomé Ureña: 67–100% of texts came out modernised.
• Discourse and vocabulary drifted from the author far more often than punctuation.
• Some models impose their own style: closing formulas or Markdown in 72–79% of texts from two of them, versus 3–8% for three others.
• There was almost no literal copying of the corpus (≤ 3%).

We failed too. In the local pilot, the server silently truncated long prompts: 69 generations stopped at exactly 2,050 input tokens. The weak result of the combined strategy (G5) in that pilot was measured with incomplete instructions. That cause is demonstrated; the context window is now set and logged.

Other causes are only suspicions. Our prompts never asked for period spelling, so the modernisation may come from the model or from the task design.

Limits: 6 texts per model and strategy, and a threshold that by construction flags 5% of human texts.

The lesson for anyone evaluating AI: measuring by dimension exposes problems a single score hides, and checking the infrastructure is part of the experiment.

Which failure did you expect, and which one surprises you?

Data and code: github.com/3dluis/plim_research_lab

References: Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442; Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532

#LLM #ModelEvaluation #Stylometry #ArtificialIntelligence #NLP #CaribbeanLiterature
```

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/06-first-llm-experiment/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: ¿Qué fallo esperabas encontrar y cuál te sorprende? / Which failure did you expect, and which one surprises you?

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
