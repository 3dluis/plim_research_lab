# Entrega editorial · Parte 03/10

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 03/10 |
| Título (es) | La matemática detrás de nuestra escritura |
| Título (en) | The mathematics behind our writing |
| Estado editorial | FIGURES_READY |
| Commit de referencia | b568a9e (rama feature/research-foundation) |
| Experimentos relacionados | Rasgos del corpus de EXP-GENRE-01 |

## Contexto científico

Muestra cómo se extraen rasgos lingüísticos y se comparan con distancias estilométricas, con datos reales de 11 autores.

## Hallazgos principales (solo con evidencia)

- Las diferencias más grandes entre autores coinciden con diferencias de género.
- Dentro de un género la variación es amplia, pero no puede separarse aún de la edición y el OCR.

## Datos exactos

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Más de 50 rasgos por fragmento | results/metrics/features_chunks.csv: 67 columnas de rasgos en prosa (plim/linguistics/features.py) | propio |
| 909 fragmentos de 11 autores | figure_data.json (part03_data; autores con ≥ 10 fragmentos; Deligne excluido) | propio |
| Hostos 30,5 y Salomé Ureña 11,0 palabras por oración | figure_data.json: sent_len_mean 30.47 / 11.05 | propio |
| Angulo Guridi 14,5 y Palma 5,0 punto y coma por 1.000 palabras | figure_data.json: punct_semicolon_per_k 14.49 / 4.95 | propio |
| Delta y Cosine Delta | references.bib: burrows2002delta; evert2017understanding | tercero |
| MTLD | references.bib: mccarthy2010mtld | tercero |

Valores dibujados en las figuras: `figure_data.json`.

## Interpretación

Muestra que los rasgos estilométricos dependen de decisiones de preprocesamiento y edición; el código abierto permite auditarlas.

## Limitaciones

- Puntuación medida sobre OCR sin colacionar.
- El verso y la prosa no son comparables en longitud de oración.
- Las medias por autor ocultan la variación entre obras (ver Parte 05).

## Contribución a la comunidad

Muestra que los rasgos estilométricos dependen de decisiones de preprocesamiento y edición; el código abierto permite auditarlas.

- **Científicos de datos:** Los rasgos dependen de la fragmentación, la edición y el OCR; documentar esas decisiones.
- **Lingüistas:** Valores reales de 11 autores del XIX para contraste y crítica.
- **Investigadores:** Código de extracción abierto y auditable.
- **Universidades:** Material docente reproducible con datos de dominio público.

## Continuidad narrativa

- Anterior: La Parte 02 explicó la generación condicionada.
- Siguiente: La Parte 04 pregunta si esos rasgos identifican al autor o al género.

## Material editorial

### Borrador en español (2014 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 03/10

¿Se puede convertir una forma de escribir en números sin perder lo esencial?

La estilometría lo intenta midiendo lo que solemos ignorar al leer: la frecuencia de palabras funcionales («de», «que», «y»), la longitud de las oraciones, la riqueza léxica (MATTR, MTLD), los n-gramas de caracteres, la puntuación. Cada fragmento de texto se convierte en un vector, y la distancia entre vectores, como la Delta de Burrows o su variante Cosine Delta, estima cuánto se parecen dos estilos.

Medimos más de cincuenta rasgos en 909 fragmentos de once autores de dominio público. Algunos resultados son intuitivos: los ensayistas escriben oraciones más largas que los poetas (Hostos, 30,5 palabras por oración; Salomé Ureña, 11,0).

Otros obligan a pensar. Dentro de un mismo género, la variación entre autores es amplia: en narración, Javier Angulo Guridi usa 14,5 punto y coma por cada 1.000 palabras y Ricardo Palma, 5,0. ¿Es eso estilo personal, convención de la imprenta o error del reconocimiento óptico de caracteres? Con estos datos no podemos separarlo todavía: ese es uno de los fallos metodológicos que registramos.

Y una advertencia: el verso corta las oraciones de otra manera, así que comparar a una poeta con un ensayista mide sobre todo el género. Por eso comparamos siempre dentro de cada género, con autores de control.

Para la comunidad, la lección es práctica: un número estilométrico no es una huella dactilar. Depende de la edición, de la digitalización y de cómo se fragmenta el texto. Publicamos el código de extracción para que cualquiera pueda revisar esas decisiones.

¿Qué rasgo medirías tú para reconocer tu propia escritura?

Repositorio: github.com/3dluis/plim_research_lab

Referencias: Burrows (2002), doi:10.1093/llc/17.3.267; Evert et al. (2017), doi:10.1093/llc/fqx023; McCarthy y Jarvis (2010), doi:10.3758/BRM.42.2.381

#Estilometría #CienciaDeDatos #PLN #LingüísticaComputacional #LiteraturaCaribeña #InteligenciaArtificial
```

### Borrador en inglés (1819 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 03/10

Can a way of writing be turned into numbers without losing what matters?

Stylometry tries by measuring what we usually ignore when reading: the frequency of function words ("of", "that", "and"), sentence length, lexical richness (MATTR, MTLD), character n-grams, punctuation. Each chunk of text becomes a vector, and the distance between vectors, such as Burrows' Delta or its Cosine Delta variant, estimates how similar two styles are.

We measured more than fifty features in 909 chunks from eleven public-domain authors. Some results are intuitive: essayists write longer sentences than poets (Hostos, 30.5 words per sentence; Salomé Ureña, 11.0).

Others force us to think. Within a single genre, the variation between authors is wide: in narrative, Javier Angulo Guridi uses 14.5 semicolons per 1,000 words and Ricardo Palma 5.0. Is that personal style, a printing-house convention or an OCR error? With these data we cannot yet tell them apart, and we log it as one of our methodological failures.

One warning: verse breaks sentences differently, so comparing a poet with an essayist mostly measures genre. That is why we always compare within a genre, against control authors.

The practical lesson for the community: a stylometric number is not a fingerprint. It depends on the edition, the digitisation and how the text is chunked. We publish the extraction code so anyone can audit those decisions.

What would you measure to recognise your own writing?

Repository: github.com/3dluis/plim_research_lab

References: Burrows (2002), doi:10.1093/llc/17.3.267; Evert et al. (2017), doi:10.1093/llc/fqx023; McCarthy & Jarvis (2010), doi:10.3758/BRM.42.2.381

#Stylometry #DataScience #NLP #ComputationalLinguistics #CaribbeanLiterature #ArtificialIntelligence
```

### Gráficas

| ID | Idioma | Tipo | Experimento | Muestra | Archivos |
|---|---|---|---|---|---|
| P03-F1 | es | data | EXP-GENRE-01 corpus (features) | 909 chunks, 11 authors | infographic.es.png, infographic.es.svg |
| P03-F1 | en | data | EXP-GENRE-01 corpus (features) | 909 chunks, 11 authors | infographic.en.png, infographic.en.svg |

Regenerar: `python publications/linkedin/03-mathematics-of-writing/generate_figures.py` (desde la raíz del repositorio).

### Referencias verificadas

burrows2002delta, evert2017understanding, mccarthy2010mtld, covington2010cutting, eder2015size, kestemont2014function (ver `references.bib`).

### Preguntas sugeridas para la comunidad

- ¿Qué rasgo medirías para reconocer tu propia escritura?

## Revisión pendiente (humana / editorial)

- Selección de los dos rasgos de la figura (alternativa: MATTR).
- Explicar en una línea qué es un n-grama de caracteres.
- Revisión de voz y naturalidad en ambos idiomas, sin alterar cifras, referencias ni la etiqueta de textos generados.
- Límite: 2.500 caracteres por idioma; validar con `python scripts/validate_linkedin_posts.py` tras cada edición.
