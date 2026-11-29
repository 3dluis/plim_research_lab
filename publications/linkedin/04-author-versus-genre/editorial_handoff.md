# Entrega editorial · Parte 04/10

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 04/10 |
| Título (es) | ¿Estamos identificando al escritor o al género literario? |
| Título (en) | Are we identifying the writer or the literary genre? |
| Estado editorial | FIGURES_READY |
| Commit de referencia | b568a9e (rama feature/research-foundation) |
| Experimentos relacionados | Fase 2; EXP-PERM-01; EXP-GENRE-01 |

## Contexto científico

Analiza por qué una exactitud alta en atribución de autoría no demostraba identidad lingüística y cómo se corrigió el diseño.

## Hallazgos principales (solo con evidencia)

- Con una nula que respeta la dependencia entre capítulos, la separación de la fase 2 no es significativa.
- En narración y poesía la señal medida es la del libro, no la del autor.
- El ensayo muestra una señal de autor débil, no significativa tras Holm.

## Datos exactos

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Exactitud equilibrada 0,92–0,98 (7 clasificadores) | results/metrics/attribution_lounit_c1000.json: results[*].balanced_accuracy 0.921–0.980 | propio, exploratorio |
| Nula por libro: p = 0,10–0,20 | results/metrics/phase2b_bias_experiments.json: permutation_exact_books[*].p_exact 0.1–0.2 (20 asignaciones) | propio, exploratorio |
| Ensayo p = 0,043 | results/metrics/phase2c_genre_controlled.json: groups.ensayo.exact_book_permutation p 0.0429 (fw y handcrafted) | propio, exploratorio |
| Narración p = 0,50 y 0,80; poesía p = 0,065 y 0,245 | phase2c_genre_controlled.json | propio, exploratorio |
| Exactitudes 0,73–0,92 en narración y poesía | phase2c_genre_controlled.json: observed 0.796/0.732 (narr.), 0.840/0.916 (poesía) | propio |
| Holm en ensayo: p ajustada 0,086 | results/reports/phase2c_genre_controlled.md | propio |

Valores dibujados en las figuras: `figure_data.json`.

## Interpretación

Ilustra un error frecuente en evaluación de modelos: métricas altas explicadas por una variable de confusión. Aplica a cualquier clasificador, no solo a la estilometría.

## Limitaciones

- Pocos libros independientes por autor; baja potencia.
- Solo dos configuraciones con prueba de permutación por grupo.
- OCR deficiente en varias ediciones de control.

## Contribución a la comunidad

Ilustra un error frecuente en evaluación de modelos: métricas altas explicadas por una variable de confusión. Aplica a cualquier clasificador, no solo a la estilometría.

- **Ingenieros y científicos de datos:** Una métrica alta puede deberse a una variable de confusión; usar nulas que respeten la dependencia.
- **Investigadores:** La unidad independiente (libro) determina la significación; reportar ambos diseños.
- **Lingüistas:** Género y edición pesan tanto como el autor en estilometría de obras históricas.
- **Usuarios de IA:** Desconfiar de detectores o atribuidores que no controlan el género.

## Continuidad narrativa

- Anterior: La Parte 03 presentó los rasgos.
- Siguiente: La Parte 05 examina la variación dentro de un mismo autor (ortografía, edición).

## Material editorial

### Borrador en español (2060 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 04/10

Un 95 % de acierto parece una buena noticia. En nuestro caso era una señal de alarma.

Queríamos comprobar algo previo a cualquier experimento con IA: ¿se distinguen Hostos, Penson y Salomé Ureña en sus propios textos? Siete clasificadores lo lograron con una exactitud equilibrada de 0,92 a 0,98.

El problema: cada autor aportaba un solo género. Ensayo, tradición narrativa y poesía. El clasificador podía estar reconociendo el género, o incluso el libro, en vez de la persona.

Lo pusimos a prueba de dos maneras.
Primero, con una referencia nula más exigente: reasignar al azar los autores a libros completos, porque los capítulos de un mismo libro no son independientes. La separación dejó de ser significativa (p = 0,10 a 0,20).
Después, sumamos autores de control de la misma época y género: Lugo y Tejera frente a Hostos; Palma, Angulo Guridi y Galván frente a Penson; Pérez, Avellaneda y Gautier frente a Salomé Ureña.

Resultado: en narración y poesía, las exactitudes de 0,73–0,92 no superan lo que logra un clasificador que solo reconoce libros (p = 0,065 a 0,80). Solo en el ensayo aparece una señal de autor (p = 0,043), que no resiste la corrección por comparaciones múltiples.

¿Dónde estuvo el fallo? En la metodología, no en el modelo. Una métrica alta con un diseño débil mide lo que no buscábamos. La mitigación fue cambiar la pregunta: comparar siempre dentro de un género y con una nula que respete la dependencia de los datos.

Para quien evalúa sistemas de IA, la lección se extiende más allá de la literatura: antes de celebrar una exactitud, pregunta qué otra variable podría explicarla.

¿Qué «exactitud alta» de tu trabajo resistiría esta prueba?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Evert et al. (2017), doi:10.1093/llc/fqx023; Eder (2015), doi:10.1093/llc/fqt066; Wegmann et al. (2022), doi:10.18653/v1/2022.repl4nlp-1.26

#Estilometría #AtribuciónDeAutoría #CienciaDeDatos #EvaluaciónDeModelos #InteligenciaArtificial #LiteraturaDominicana
```

### Borrador en inglés (1974 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 04/10

95% accuracy looks like good news. For us it was a warning sign.

Before any AI experiment, we wanted to check something basic: can Hostos, Penson and Salomé Ureña be told apart in their own writing? Seven classifiers did it, with balanced accuracy between 0.92 and 0.98.

The catch: each author contributed a single genre. Essay, narrative tradition and poetry. The classifier could be recognising the genre, or even the book, rather than the person.

We tested this in two ways.
First, with a stricter null baseline: randomly reassigning authors to whole books, because chapters of the same book are not independent. The separation was no longer significant (p = 0.10 to 0.20).
Then we added control authors from the same period and genre: Lugo and Tejera against Hostos; Palma, Angulo Guridi and Galván against Penson; Pérez, Avellaneda and Gautier against Salomé Ureña.

Result: in narrative and poetry, accuracies of 0.73–0.92 do not beat what a classifier that only recognises books achieves (p = 0.065 to 0.80). Only in the essay does an author signal appear (p = 0.043), and it does not survive correction for multiple comparisons.

Where was the failure? In the methodology, not the model. A high metric on a weak design measures something we were not looking for. The fix was to change the question: always compare within a genre, against a null that respects the dependence in the data.

For anyone evaluating AI systems, the lesson goes beyond literature: before celebrating an accuracy, ask what other variable could explain it.

Which "high accuracy" in your own work would survive this test?

Data and code: github.com/3dluis/plim_research_lab

References: Evert et al. (2017), doi:10.1093/llc/fqx023; Eder (2015), doi:10.1093/llc/fqt066; Wegmann et al. (2022), doi:10.18653/v1/2022.repl4nlp-1.26

#Stylometry #AuthorshipAttribution #DataScience #ModelEvaluation #ArtificialIntelligence #CaribbeanLiterature
```

### Gráficas

| ID | Idioma | Tipo | Experimento | Muestra | Archivos |
|---|---|---|---|---|---|
| P04-F1 | es | data | EXP-PERM-01, EXP-GENRE-01 | 3 primary + 8 control authors; 5-7 books per design | infographic.es.png, infographic.es.svg |
| P04-F1 | en | data | EXP-PERM-01, EXP-GENRE-01 | 3 primary + 8 control authors; 5-7 books per design | infographic.en.png, infographic.en.svg |

Regenerar: `python publications/linkedin/04-author-versus-genre/generate_figures.py` (desde la raíz del repositorio).

### Referencias verificadas

burrows2002delta, evert2017understanding, eder2015size, stamatatos2009survey, wegmann2022same (ver `references.bib`).

### Preguntas sugeridas para la comunidad

- ¿Qué «exactitud alta» de tu trabajo resistiría esta prueba?

## Revisión pendiente (humana / editorial)

- Explicación divulgativa de la «nula por libro».
- Si incluir la matriz de confusión como segunda imagen o carrusel.
- Revisión de voz y naturalidad en ambos idiomas, sin alterar cifras, referencias ni la etiqueta de textos generados.
- Límite: 2.500 caracteres por idioma; validar con `python scripts/validate_linkedin_posts.py` tras cada edición.
