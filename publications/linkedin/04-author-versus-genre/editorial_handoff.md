# Entrega editorial · Parte 04/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 04/10 |
| Título (es) | Cuando una exactitud del 98 % puede resultar engañosa |
| Título (en) | When 98% accuracy can be misleading |
| Estado editorial | FIGURES_READY |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | TASK-01 |
| Experimentos | Fase 2, EXP-PERM-01, EXP-GENRE-01 |
| Hipótesis | H1, H9 |
| Categorías de fallo | F16, F19 |

## Pregunta de investigación

¿Medían nuestros clasificadores la identidad del autor o el género y el libro?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Viene de la Parte 03 («¿Podemos medir realmente la identidad lingüística?»). Prepara la Parte 05 («Los sesgos invisibles de la identidad lingüística»).
Modelos: —. Autores: 3 principales + 8 de control.
Métricas: exactitud equilibrada, p de permutación por libro.

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: género, libro, edición.

## Contribución a la comunidad

Lección general de evaluación: preguntar qué otra variable explica una métrica alta. Detalle por audiencia en `community_impact.md`.

## Material editorial

### Borrador en español (2173 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 04/10
Cuando una exactitud del 98 % puede resultar engañosa

Un 98 % de acierto parece una buena noticia. En nuestro caso era una señal de alarma.

Queríamos comprobar algo previo a cualquier experimento con IA: ¿se distinguen Hostos, Penson y Salomé Ureña en sus propios textos? Siete clasificadores lo lograron con una exactitud equilibrada de 0,92 a 0,98.

El problema: cada autor aportaba un solo género. Ensayo, tradición narrativa y poesía. El clasificador podía estar reconociendo el género, o incluso el libro, en vez de la persona.

Lo pusimos a prueba de dos maneras.
Primero, con una referencia nula más exigente: reasignar al azar los autores a libros completos, porque los capítulos de un mismo libro no son independientes. La separación dejó de ser significativa (p = 0,10 a 0,20).
Después, sumamos autores de control de la misma época y género: Lugo y Tejera frente a Hostos; Palma, Angulo Guridi y Galván frente a Penson; Pérez, Avellaneda y Gautier frente a Salomé Ureña.

Resultado: en narración y poesía, las exactitudes de 0,73–0,92 no superan lo que logra un clasificador que solo reconoce libros (p = 0,065 a 0,80). Solo en el ensayo aparece una señal de autor (p = 0,043), que no resiste la corrección por comparaciones múltiples.

¿Dónde estuvo el fallo? En la metodología, no en el modelo; nuestro benchmark lo registra como un fallo de evaluación. Una métrica alta con un diseño débil mide lo que no buscábamos. La mitigación fue cambiar la pregunta: comparar siempre dentro de un género y con una nula que respete la dependencia de los datos.

Para quien evalúa sistemas de IA, la lección se extiende más allá de la literatura: antes de celebrar una exactitud, pregunta qué otra variable podría explicarla.

¿Qué «exactitud alta» de tu trabajo resistiría esta prueba?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Evert et al. (2017), doi:10.1093/llc/fqx023; Eder (2015), doi:10.1093/llc/fqt066; Wegmann et al. (2022), doi:10.18653/v1/2022.repl4nlp-1.26

#Estilometría #AtribuciónDeAutoría #CienciaDeDatos #EvaluaciónDeModelos #InteligenciaArtificial #LiteraturaDominicana
```

### Borrador en inglés (2058 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 04/10
When 98% accuracy can be misleading

98% accuracy looks like good news. For us it was a warning sign.

Before any AI experiment, we wanted to check something basic: can Hostos, Penson and Salomé Ureña be told apart in their own writing? Seven classifiers did it, with balanced accuracy between 0.92 and 0.98.

The catch: each author contributed a single genre. Essay, narrative tradition and poetry. The classifier could be recognising the genre, or even the book, rather than the person.

We tested this in two ways.
First, with a stricter null baseline: randomly reassigning authors to whole books, because chapters of the same book are not independent. The separation was no longer significant (p = 0.10 to 0.20).
Then we added control authors from the same period and genre: Lugo and Tejera against Hostos; Palma, Angulo Guridi and Galván against Penson; Pérez, Avellaneda and Gautier against Salomé Ureña.

Result: in narrative and poetry, accuracies of 0.73–0.92 do not beat what a classifier that only recognises books achieves (p = 0.065 to 0.80). Only in the essay does an author signal appear (p = 0.043), and it does not survive correction for multiple comparisons.

Where was the failure? In the methodology, not the model; our benchmark logs it as an evaluation failure. A high metric on a weak design measures something we were not looking for. The fix was to change the question: always compare within a genre, against a null that respects the dependence in the data.

For anyone evaluating AI systems, the lesson goes beyond literature: before celebrating an accuracy, ask what other variable could explain it.

Which "high accuracy" in your own work would survive this test?

Data and code: github.com/3dluis/plim_research_lab

References: Evert et al. (2017), doi:10.1093/llc/fqx023; Eder (2015), doi:10.1093/llc/fqt066; Wegmann et al. (2022), doi:10.18653/v1/2022.repl4nlp-1.26

#Stylometry #AuthorshipAttribution #DataScience #ModelEvaluation #ArtificialIntelligence #CaribbeanLiterature
```

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/04-author-versus-genre/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: ¿Qué «exactitud alta» de tu trabajo resistiría esta prueba? / Which "high accuracy" in your own work would survive this test?

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
