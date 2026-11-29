# Entrega editorial · Parte 07/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 07/10 |
| Título (es) | Más información no siempre significa mejores resultados |
| Título (en) | More information does not always mean better results |
| Estado editorial | FIGURES_READY |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | TASK-04, TASK-08, TASK-09 |
| Experimentos | EXP-ABL-01, EXP-DIAG-G5-01 (Gemma 4 31B), EXP-CF-01 |
| Hipótesis | H3, H4, H5, G5-H1…H8 |
| Categorías de fallo | F14, F15, F19 |

## Pregunta de investigación

¿Mejora la fidelidad al añadir perfil, ejemplos y recuperación estilística al contexto?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Viene de la Parte 06 («¿En qué fallan los grandes modelos de lenguaje?»). Prepara la Parte 08 («¿Está la IA borrando nuestra diversidad lingüística?»).
Modelos: Gemma 4 31B, GPT-6 Luna. Autores: Hostos, Penson, Salomé Ureña.
Métricas: atribución al autor objetivo (evaluador controlado por género), tokens de entrada, cumplimiento de forma (F16).

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: evaluador con línea base alta, perfiles de otro autor también son de otro género.

## Contribución a la comunidad

Medir cada componente por separado antes de combinar técnicas de personalización. Detalle por audiencia en `community_impact.md`.

## Material editorial

### Borrador en español (2088 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 07/10
Más información no siempre significa mejores resultados

La intuición dice que, si le damos a un modelo un perfil lingüístico, ejemplos auténticos y fragmentos recuperados por similitud, imitará mejor al autor. Lo medimos.

Diseñamos una ablación: ocho condiciones sin el nombre del autor, añadiendo o quitando un componente cada vez (perfil, ejemplos, recuperación estilística). Dos modelos de familias distintas, 18 textos por condición.

Con Gemma 4 31B, dar cualquier componente mejoró la atribución al autor frente a no dar nada, y el intervalo de confianza de esa mejora excluye el cero. Pero sumar componentes no añadió nada: los ejemplos solos (unos 1.700 tokens) rindieron igual o algo mejor que la combinación completa (unos 6.400). Con GPT-6 Luna, la línea base ya era alta y ningún componente la mejoró.

Probamos también casos contrafactuales. Dar el perfil de otro autor no alejó el texto del autor objetivo. Con el perfil ajeno y los ejemplos propios, Gemma alcanzó su atribución más alta entre los contrafactuales. Y con un perfil de otro género, Gemma rompió la forma pedida en un tercio de los textos; GPT-6 Luna, en ninguno.

¿Qué falló? No lo sabemos todavía, y lo decimos así. Las hipótesis abiertas son la saturación del contexto, que el modelo use poco el perfil cuando tiene ejemplos, o que nuestro evaluador no vea lo que el perfil cambia. Ninguna está demostrada.

Límites: solo dos modelos, 6 combinaciones de autor y tarea, y un evaluador que reconoce al autor incluso en textos genéricos. Una réplica local está en curso.

Lección práctica: antes de combinar técnicas de personalización, mide cada una por separado y cuenta los tokens. Más contexto cuesta más y puede no aportar nada.

¿Cuánto contexto le das a un modelo antes de comprobar si lo usa?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Brown et al. (2020), arXiv:2005.14165; Salemi et al. (2024), doi:10.18653/v1/2024.acl-long.399

#LLM #Personalización #RAG #IngenieríaDePrompts #InteligenciaArtificial #Estilometría
```

### Borrador en inglés (2094 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 07/10
More information does not always mean better results

Intuition says that if we give a model a linguistic profile, authentic examples and passages retrieved by style similarity, it will imitate the author better. We measured it.

We designed an ablation: eight conditions without the author's name, adding or removing one component at a time (profile, examples, style retrieval). Two models from different families, 18 texts per condition.

With Gemma 4 31B, any component improved attribution to the author compared with nothing, and the confidence interval of that gain excludes zero. But stacking components added nothing: examples alone (about 1,700 tokens) did as well as or slightly better than the full combination (about 6,400). With GPT-6 Luna the baseline was already high and no component improved it.

We also ran counterfactual cases. Giving another author's profile did not move the text away from the target author. With another author's profile and the target's own examples, Gemma reached its highest attribution among the counterfactuals. And with a profile from another genre, Gemma broke the requested form in a third of its texts; GPT-6 Luna never did.

What failed? We do not know yet, and we say so. The open hypotheses are context saturation, the model making little use of the profile when it has examples, or our evaluator not seeing what the profile changes. None of them is demonstrated.

Limits: two models, 6 author-task combinations, and an evaluator that recognises the author even in generic texts. A local replication is running.

The practical lesson: before combining personalisation techniques, measure each one on its own and count the tokens. More context costs more and may add nothing.

How much context do you give a model before checking whether it uses it?

Data and code: github.com/3dluis/plim_research_lab

References: Brown et al. (2020), arXiv:2005.14165; Salemi et al. (2024), doi:10.18653/v1/2024.acl-long.399

#LLM #Personalization #RAG #PromptEngineering #ArtificialIntelligence #Stylometry
```

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/07-context-and-personalization/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: ¿Cuánto contexto le das a un modelo antes de comprobar si lo usa? / How much context do you give a model before checking whether it uses it?

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
