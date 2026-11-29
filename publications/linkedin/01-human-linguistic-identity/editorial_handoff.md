# Entrega editorial · Parte 01/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 01/10 |
| Título (es) | El ADN lingüístico humano |
| Título (en) | Human linguistic DNA |
| Estado editorial | DRAFT_READY |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | — |
| Experimentos | catálogo de autores, manifiesto documental |
| Hipótesis | H1 |
| Categorías de fallo | — |

## Pregunta de investigación

¿Qué es una identidad lingüística y por qué tiene sentido preguntar si un LLM puede reproducirla?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Abre la serie. Prepara la Parte 02 («¿Los LLM aprenden nuestro estilo o simplemente lo imitan?»).
Modelos: —. Autores: 6 principales + controles (catálogo).
Métricas: —.

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: género, época, edición.

## Contribución a la comunidad

Marco conceptual (idiolecto, estilometría) y transparencia sobre el corpus disponible y bloqueado. Detalle por audiencia en `community_impact.md`.

## Material editorial

### Borrador en español (2253 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 01/10
El ADN lingüístico humano

¿Por qué reconocemos a alguien por cómo escribe, aunque no firme el texto?

La lingüística llama idiolecto a la variedad propia de cada persona: las palabras pequeñas que repetimos, la longitud de nuestras frases, dónde ponemos una coma, cómo abrimos y cerramos un argumento. La estilometría intenta medir parte de esa huella. Mosteller y Wallace la usaron en 1964 para atribuir artículos anónimos de The Federalist; Burrows formalizó en 2002 la Delta que todavía hoy sirve de referencia.

Los modelos de lenguaje escriben «al estilo de» casi cualquiera. La pregunta de PLIM Research Lab es más incómoda: ¿aprenden de verdad una identidad lingüística o producen una aproximación genérica? Y si la aproximan, ¿se conserva la diversidad entre autores?

Elegimos seis autores dominicanos y caribeños: Hostos, Salomé Ureña, Penson, Duarte, Bosch y Balaguer. El primer obstáculo no fue técnico. Bosch y Balaguer siguen protegidos por derechos de autor (vida + 70 años, Ley 424-06), así que quedan en el catálogo sin procesar. De Duarte apenas hay transcripciones fiables. Lo documentamos en lugar de rellenar huecos con textos de dudosa autoría.

Más adelante descubrimos algo que cambió el diseño: un clasificador puede reconocer el género literario en vez del autor. Por eso sumamos autores de control del mismo género y época, como Américo Lugo, Ricardo Palma o José Joaquín Pérez.

Tres preguntas guían la serie:
1. ¿Se distinguen estos autores en sus propios textos, más allá del género y la edición?
2. ¿Qué información necesita un modelo, sin reentrenarlo, para acercarse a un autor?
3. ¿Reduce la IA la diversidad entre voces?

En diez entregas compartiremos lo que funcione y, sobre todo, lo que falle: construimos un benchmark abierto para medir dónde pierden los LLM la identidad lingüística de una persona.

¿Qué rasgo de tu forma de escribir crees que te delata?

Código, datos y protocolo: github.com/3dluis/plim_research_lab

Referencias: Mosteller y Wallace (1964); Burrows (2002), doi:10.1093/llc/17.3.267; Coulthard (2004), doi:10.1093/applin/25.4.431

#Idiolecto #Estilometría #LingüísticaComputacional #InteligenciaArtificial #LiteraturaDominicana #PLN
```

### Borrador en inglés (2210 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 01/10
Human linguistic DNA

Why can we often recognise someone by the way they write, even when the text is unsigned?

Linguists call it idiolect: each person's own variety of language. The small words we repeat, how long our sentences run, where the commas go, how we open and close an argument. Stylometry tries to measure part of that trace. Mosteller and Wallace used it in 1964 to attribute the disputed Federalist Papers; Burrows formalised the Delta measure in 2002, still a reference today.

Language models can write "in the style of" almost anyone. PLIM Research Lab asks a less comfortable question: do they actually learn a linguistic identity, or do they produce a generic approximation? And if they approximate it, does the diversity between authors survive?

We chose six Dominican and Caribbean authors: Hostos, Salomé Ureña, Penson, Duarte, Bosch and Balaguer. The first obstacle was not technical. Bosch and Balaguer are still under copyright (life + 70 years under Dominican law), so they stay in the catalogue unprocessed. Reliable transcriptions of Duarte are scarce. We documented these gaps instead of filling them with texts of doubtful authorship.

Later we found something that changed the design: a classifier can recognise the literary genre instead of the author. So we added control authors from the same genre and period, such as Américo Lugo, Ricardo Palma and José Joaquín Pérez.

Three questions drive the series:
1. Can these authors be told apart in their own writing, beyond genre and edition?
2. What does a model need, without retraining, to get close to an author?
3. Does AI reduce the diversity between voices?

Over ten parts we will share what works and, above all, what fails: we built an open failure benchmark to measure where LLMs lose a person's linguistic identity.

Which feature of your writing do you think gives you away?

Code, data and protocol: github.com/3dluis/plim_research_lab

References: Mosteller & Wallace (1964); Burrows (2002), doi:10.1093/llc/17.3.267; Coulthard (2004), doi:10.1093/applin/25.4.431

#Idiolect #Stylometry #ComputationalLinguistics #ArtificialIntelligence #CaribbeanLiterature #NLP
```

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/01-human-linguistic-identity/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: ¿Qué rasgo de tu forma de escribir crees que te delata? / Which feature of your writing do you think gives you away?

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
