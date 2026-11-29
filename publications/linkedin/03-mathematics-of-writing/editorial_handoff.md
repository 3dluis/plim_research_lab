# Entrega editorial · Parte 03/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 03/10 |
| Título (es) | ¿Podemos medir realmente la identidad lingüística? |
| Título (en) | Can we really measure linguistic identity? |
| Estado editorial | FIGURES_READY |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | TASK-01 |
| Experimentos | EXP-GENRE-01 (rasgos) |
| Hipótesis | H1, H9 |
| Categorías de fallo | F19 |

## Pregunta de investigación

¿Qué rasgos estilométricos son medibles y qué los distorsiona?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Viene de la Parte 02 («¿Los LLM aprenden nuestro estilo o simplemente lo imitan?»). Prepara la Parte 04 («Cuando una exactitud del 98 % puede resultar engañosa»).
Modelos: —. Autores: 11 (3 principales + 8 de control).
Métricas: palabras por oración, punto y coma por 1.000 palabras, MATTR, MTLD.

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: OCR, convención de imprenta, verso frente a prosa.

## Contribución a la comunidad

Código de extracción abierto y auditable; advierte que un número estilométrico no es una huella dactilar. Detalle por audiencia en `community_impact.md`.

## Material editorial

### Borrador en español (2227 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 03/10
¿Podemos medir realmente la identidad lingüística?

¿Se puede convertir una forma de escribir en números sin perder lo esencial?

La estilometría lo intenta midiendo lo que solemos ignorar al leer: la frecuencia de palabras funcionales («de», «que», «y»), la longitud de las oraciones, la riqueza léxica (MATTR, MTLD), los n-gramas de caracteres, la puntuación. Cada fragmento de texto se convierte en un vector, y la distancia entre vectores, como la Delta de Burrows o su variante Cosine Delta, estima cuánto se parecen dos estilos.

Medimos más de cincuenta rasgos en 909 fragmentos de once autores de dominio público. Algunos resultados son intuitivos: los ensayistas escriben oraciones más largas que los poetas (Hostos, 30,5 palabras por oración; Salomé Ureña, 11,0).

Otros obligan a pensar. Dentro de un mismo género, la variación entre autores es amplia: en narración, Javier Angulo Guridi usa 14,5 punto y coma por cada 1.000 palabras y Ricardo Palma, 5,0. ¿Es eso estilo personal, convención de la imprenta o error del reconocimiento óptico de caracteres? Con estos datos no podemos separarlo todavía: ese es uno de los fallos metodológicos que registramos.

Y una advertencia: el verso corta las oraciones de otra manera, así que comparar a una poeta con un ensayista mide sobre todo el género. Por eso comparamos siempre dentro de cada género, con autores de control. Esos rasgos alimentan hoy los detectores de nuestro benchmark de fallos: un texto generado falla cuando se aleja del autor más que el 95 % de sus propios textos.

Para la comunidad, la lección es práctica: un número estilométrico no es una huella dactilar. Depende de la edición, de la digitalización y de cómo se fragmenta el texto. Publicamos el código de extracción para que cualquiera pueda revisar esas decisiones.

¿Qué rasgo medirías tú para reconocer tu propia escritura?

Repositorio: github.com/3dluis/plim_research_lab

Referencias: Burrows (2002), doi:10.1093/llc/17.3.267; Evert et al. (2017), doi:10.1093/llc/fqx023; McCarthy y Jarvis (2010), doi:10.3758/BRM.42.2.381

#Estilometría #CienciaDeDatos #PLN #LingüísticaComputacional #LiteraturaCaribeña #InteligenciaArtificial
```

### Borrador en inglés (2028 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 03/10
Can we really measure linguistic identity?

Can a way of writing be turned into numbers without losing what matters?

Stylometry tries by measuring what we usually ignore when reading: the frequency of function words ("of", "that", "and"), sentence length, lexical richness (MATTR, MTLD), character n-grams, punctuation. Each chunk of text becomes a vector, and the distance between vectors, such as Burrows' Delta or its Cosine Delta variant, estimates how similar two styles are.

We measured more than fifty features in 909 chunks from eleven public-domain authors. Some results are intuitive: essayists write longer sentences than poets (Hostos, 30.5 words per sentence; Salomé Ureña, 11.0).

Others force us to think. Within a single genre, the variation between authors is wide: in narrative, Javier Angulo Guridi uses 14.5 semicolons per 1,000 words and Ricardo Palma 5.0. Is that personal style, a printing-house convention or an OCR error? With these data we cannot yet tell them apart, and we log it as one of our methodological failures.

One warning: verse breaks sentences differently, so comparing a poet with an essayist mostly measures genre. That is why we always compare within a genre, against control authors. The same features now power the detectors of our failure benchmark: a generated text fails when it drifts further from the author than 95% of the author's own texts.

The practical lesson for the community: a stylometric number is not a fingerprint. It depends on the edition, the digitisation and how the text is chunked. We publish the extraction code so anyone can audit those decisions.

What would you measure to recognise your own writing?

Repository: github.com/3dluis/plim_research_lab

References: Burrows (2002), doi:10.1093/llc/17.3.267; Evert et al. (2017), doi:10.1093/llc/fqx023; McCarthy & Jarvis (2010), doi:10.3758/BRM.42.2.381

#Stylometry #DataScience #NLP #ComputationalLinguistics #CaribbeanLiterature #ArtificialIntelligence
```

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/03-mathematics-of-writing/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: ¿Qué rasgo medirías tú para reconocer tu propia escritura? / What would you measure to recognise your own writing?

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
