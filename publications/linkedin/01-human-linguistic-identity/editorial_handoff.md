# Entrega editorial · Parte 01/10

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 01/10 |
| Título (es) | El ADN lingüístico humano |
| Título (en) | Human linguistic DNA |
| Estado editorial | DRAFT_READY |
| Commit de referencia | b568a9e (rama feature/research-foundation) |
| Experimentos relacionados | Catálogo de autores y protocolo (no experimental) |

## Contexto científico

Presenta el idiolecto, la estilometría, la motivación de PLIM, la selección de autores (y por qué tres no se pueden procesar todavía) y las preguntas de investigación.

## Hallazgos principales (solo con evidencia)

- La serie parte de una pregunta abierta, no de un resultado favorable.
- Tres de los seis autores tienen obstáculos documentales o legales; se registran, no se sustituyen.
- La confusión autor–género obligó a añadir autores de control (detalle en la Parte 04).

## Datos exactos

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Mosteller y Wallace (1964) atribuyeron The Federalist | research/references.bib: mosteller1964inference (verificado en OpenAlex) | tercero |
| Burrows formalizó la Delta en 2002 | research/references.bib: burrows2002delta, doi:10.1093/llc/17.3.267 | tercero |
| Idiolecto como variedad individual | research/references.bib: coulthard2004author, doi:10.1093/applin/25.4.431 | tercero |
| Bosch y Balaguer protegidos (vida + 70, Ley 424-06) | configs/authors.yaml; docs/research_log/corpus_discovery_2026-11-29.md (fe de erratas) | propio (cribado legal, no asesoría) |
| Pocas transcripciones fiables de Duarte | datasets/manifests/documents.jsonl (4 registros pending de Clío 1935–37); docs/research_log/corpus_expansion_2026-11-29.md | propio |
| Clasificador que reconoce el género en vez del autor | results/reports/phase2c_genre_controlled.md | propio, exploratorio |
| Autores de control Lugo, Palma, J. J. Pérez | configs/authors.yaml (control_authors) | propio |

Valores dibujados en las figuras: `figure_data.json`.

## Interpretación

Ofrece un vocabulario común (idiolecto, estilometría, confusores) y un caso real de cómo documentar los límites de un corpus antes de experimentar con IA.

## Limitaciones

- Entrega conceptual: no presenta datos experimentales.
- El cribado de derechos no es asesoría jurídica.
- Seis autores no representan a la población general.

## Contribución a la comunidad

Ofrece un vocabulario común (idiolecto, estilometría, confusores) y un caso real de cómo documentar los límites de un corpus antes de experimentar con IA.

- **Ingenieros y arquitectos de IA:** Antes de personalizar un modelo, delimitar qué rasgos se quieren preservar y cuáles son confusores.
- **Lingüistas:** Un caso aplicado de idiolecto con autores hispanocaribeños, poco estudiados en estilometría computacional.
- **Escritores y usuarios de IA:** Entender qué hace reconocible su escritura y qué podría perderse al delegarla.
- **Universidades:** Un protocolo abierto y registrado antes de los experimentos, reutilizable en docencia.
- **Comunidad dominicana y caribeña:** Preservación digital documentada de autores del patrimonio literario.

## Continuidad narrativa

- Anterior: Primera entrega.
- Siguiente: La Parte 02 explica cómo un LLM condiciona el estilo sin modificar sus pesos.

## Material editorial

### Borrador en español (2120 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 01/10

¿Por qué reconocemos a alguien por cómo escribe, aunque no firme el texto?

La lingüística llama idiolecto a la variedad propia de cada persona: las palabras pequeñas que repetimos, la longitud de nuestras frases, dónde ponemos una coma, cómo abrimos y cerramos un argumento. La estilometría intenta medir parte de esa huella. Mosteller y Wallace la usaron en 1964 para atribuir artículos anónimos de The Federalist; Burrows formalizó en 2002 la Delta que todavía hoy sirve de referencia.

Los modelos de lenguaje escriben «al estilo de» casi cualquiera. La pregunta de PLIM Research Lab es más incómoda: ¿aprenden de verdad una identidad lingüística o producen una aproximación genérica? Y si la aproximan, ¿se conserva la diversidad entre autores?

Elegimos seis autores dominicanos y caribeños: Hostos, Salomé Ureña, Penson, Duarte, Bosch y Balaguer. El primer obstáculo no fue técnico. Bosch y Balaguer siguen protegidos por derechos de autor (vida + 70 años, Ley 424-06), así que quedan en el catálogo sin procesar. De Duarte apenas hay transcripciones fiables. Lo documentamos en lugar de rellenar huecos con textos de dudosa autoría.

Más adelante descubrimos algo que cambió el diseño: un clasificador puede reconocer el género literario en vez del autor. Por eso sumamos autores de control del mismo género y época, como Américo Lugo, Ricardo Palma o José Joaquín Pérez.

Tres preguntas guían la serie:
1. ¿Se distinguen estos autores en sus propios textos, más allá del género y la edición?
2. ¿Qué información necesita un modelo, sin reentrenarlo, para acercarse a un autor?
3. ¿Reduce la IA la diversidad entre voces?

En diez entregas compartiremos lo que funcione y, sobre todo, lo que falle.

¿Qué rasgo de tu forma de escribir crees que te delata?

Código, datos y protocolo: github.com/3dluis/plim_research_lab

Referencias: Mosteller y Wallace (1964); Burrows (2002), doi:10.1093/llc/17.3.267; Coulthard (2004), doi:10.1093/applin/25.4.431

#Idiolecto #Estilometría #LingüísticaComputacional #InteligenciaArtificial #LiteraturaDominicana #PLN
```

### Borrador en inglés (2095 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 01/10

Why can we often recognise someone by the way they write, even when the text is unsigned?

Linguists call it idiolect: each person's own variety of language. The small words we repeat, how long our sentences run, where the commas go, how we open and close an argument. Stylometry tries to measure part of that trace. Mosteller and Wallace used it in 1964 to attribute the disputed Federalist Papers; Burrows formalised the Delta measure in 2002, still a reference today.

Language models can write "in the style of" almost anyone. PLIM Research Lab asks a less comfortable question: do they actually learn a linguistic identity, or do they produce a generic approximation? And if they approximate it, does the diversity between authors survive?

We chose six Dominican and Caribbean authors: Hostos, Salomé Ureña, Penson, Duarte, Bosch and Balaguer. The first obstacle was not technical. Bosch and Balaguer are still under copyright (life + 70 years under Dominican law), so they stay in the catalogue unprocessed. Reliable transcriptions of Duarte are scarce. We documented these gaps instead of filling them with texts of doubtful authorship.

Later we found something that changed the design: a classifier can recognise the literary genre instead of the author. So we added control authors from the same genre and period, such as Américo Lugo, Ricardo Palma and José Joaquín Pérez.

Three questions drive the series:
1. Can these authors be told apart in their own writing, beyond genre and edition?
2. What does a model need, without retraining, to get close to an author?
3. Does AI reduce the diversity between voices?

Over ten parts we will share what works and, above all, what fails.

Which feature of your writing do you think gives you away?

Code, data and protocol: github.com/3dluis/plim_research_lab

References: Mosteller & Wallace (1964); Burrows (2002), doi:10.1093/llc/17.3.267; Coulthard (2004), doi:10.1093/applin/25.4.431

#Idiolect #Stylometry #ComputationalLinguistics #ArtificialIntelligence #CaribbeanLiterature #NLP
```

### Gráficas

| ID | Idioma | Tipo | Experimento | Muestra | Archivos |
|---|---|---|---|---|---|
| P01-F1 | es | conceptual | — | — | infographic.es.png, infographic.es.svg |
| P01-F1 | en | conceptual | — | — | infographic.en.png, infographic.en.svg |

Regenerar: `python publications/linkedin/01-human-linguistic-identity/generate_figures.py` (desde la raíz del repositorio).

### Referencias verificadas

mosteller1964inference, burrows2002delta, coulthard2004author, grieve2007quantitative, stamatatos2009survey, sourati2026shrinking (ver `references.bib`).

### Preguntas sugeridas para la comunidad

- ¿Qué rasgo de tu forma de escribir crees que te delata?
- ¿Debería un modelo poder imitar a una persona viva sin su permiso?

## Revisión pendiente (humana / editorial)

- Tono del gancho inicial.
- Si mencionar la Ley 424-06 en la versión inglesa o solo «Dominican law».
- Confirmar que el investigador quiere listar a Bosch y Balaguer como «protegidos» en una publicación pública.
- Revisión de voz y naturalidad en ambos idiomas, sin alterar cifras, referencias ni la etiqueta de textos generados.
- Límite: 2.500 caracteres por idioma; validar con `python scripts/validate_linkedin_posts.py` tras cada edición.
