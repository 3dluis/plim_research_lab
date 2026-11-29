# Entrega editorial · Parte 05/10

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 05/10 |
| Título (es) | ¿Puede cambiar nuestra identidad lingüística con el tiempo? |
| Título (en) | Can our linguistic identity change over time? |
| Estado editorial | FIGURES_READY |
| Commit de referencia | b568a9e (rama feature/research-foundation) |
| Experimentos relacionados | EXP-ORTHO-01; EXP-TOPIC-01; EXP-LAYER-01; EXP-EDIT-01/01b; distancias de unidades |

## Contexto científico

Estudia la variación dentro de un autor (Hostos), el efecto de la ortografía y de la edición, la normalización y la mediación editorial.

## Hallazgos principales (solo con evidencia)

- La hipótesis ortográfica quedó refutada en parte.
- La normalización documentada no altera la atribución.
- La mediación editorial del Tratado no borró la señal de Hostos.

## Datos exactos

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Memoria 1872: 7 % atribuido a Hostos (28 fragmentos) | results/metrics/phase2b_bias_experiments.json: orthography mfw/cosine_delta/original memoir_accuracy 0.0714 | propio, exploratorio |
| 26 de 28 fragmentos a Salomé Ureña con Cosine Delta | results/reports/phase2_interpretation.md (punto 4) | propio |
| Distancia dentro de Hostos 1,09; entre autores 1,04 | results/metrics/unit_distances_c1000.json: within_author_mean 1.090; between_authors_mean 1.041 | propio |
| Variante i→y: 14 %; sin variantes: 18 %; palabras funcionales: 32 % | phase2b_bias_experiments.json: 0.1429 / 0.1786; topic fw/cosine_delta memoir 0.3214 | propio, exploratorio |
| Diplomático vs normalizado ≤ 0,007 | phase2b_bias_experiments.json: layers (máx. |Δ| = 0.0073, MFW Cosine Delta) | propio |
| Tratado atribuido a Hostos 85–100 % frente a ensayistas | phase2b_bias_experiments.json: editorial_genre_controlled 0.852–1.0 (61 fragmentos) | propio, exploratorio |
| Hostos nació en 1839; memoria 1872; obras 1887–1888 | datasets/manifests/documents.jsonl (publication_year); configs/authors.yaml | propio |

Valores dibujados en las figuras: `figure_data.json`.

## Interpretación

Muestra a lingüistas e ingenieros que una identidad lingüística no es un vector fijo: depende de época, edición y género, y eso afecta a cualquier sistema de personalización.

## Limitaciones

- Un solo caso independiente con otra ortografía.
- Las ediciones de 1906/1908 son póstumas: la ortografía puede ser del editor.
- La cercanía temática puede explicar parte del resultado del Tratado.
- Distancias del Tratado y entre obras calculadas con ajustes de z-scores sobre el mismo corpus primario, pero en ejecuciones distintas.

## Contribución a la comunidad

Muestra a lingüistas e ingenieros que una identidad lingüística no es un vector fijo: depende de época, edición y género, y eso afecta a cualquier sistema de personalización.

- **Arquitectos de IA:** Un perfil portable quizá deba describir rangos por época y edición, no un promedio.
- **Lingüistas e historiadores:** Evidencia cuantitativa del peso de la ortografía editorial en la atribución.
- **Científicos de datos:** Probar hipótesis con variantes derivadas sin tocar los datos originales.
- **Comunidad dominicana y caribeña:** Lectura cuantitativa de Hostos y de la transmisión de su obra.

## Continuidad narrativa

- Anterior: La Parte 04 mostró la confusión autor–género.
- Siguiente: La Parte 06 lleva estas lecciones al primer experimento con un LLM.

## Material editorial

### Borrador en español (2060 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 05/10

¿Escribe igual una persona a los 33 años que quince años después? ¿Y si además cambian el país, la imprenta y la ortografía?

Hostos nos dio el caso. Su memoria publicada en Chile en 1872 sigue la ortografía de Bello: escribe «i» donde las ediciones de sus obras de 1887–1888 escriben «y». Los métodos basados en las palabras más frecuentes solo atribuyeron a Hostos el 7 % de sus 28 fragmentos; con Cosine Delta, 26 fueron asignados a Salomé Ureña. Las distancias lo confirmaban: entre obras del propio Hostos (1,09) eran tan grandes como entre autores distintos (1,04).

Nuestra primera explicación fue la ortografía. La pusimos a prueba creando, solo en memoria, una variante con cada «i» convertida en «y». Los aciertos subieron del 7 % al 14 %. Al quitar todas las palabras de ortografía variable, al 18 %. Con palabras funcionales de clase cerrada, al 32 %. La letra explicaba poco: la hipótesis quedó refutada en parte, y quedan en la lista el género del texto, el tema y otras convenciones de la edición.

Dos resultados en sentido contrario. Comparar el corpus diplomático con el normalizado cambió la exactitud en 0,007 como máximo: normalizar con cuidado no distorsionó la medida. Y el Tratado de sociología, que sus discípulos transcribieron de lecciones orales sin revisión del autor, se atribuyó a Hostos en el 85–100 % de los casos frente a otros ensayistas. La mediación editorial no borró su huella, aunque la cercanía temática con Moral social puede explicar parte del resultado.

Lo que fallaba aquí no era un modelo de IA, sino nuestra suposición de que un autor tiene un único perfil estable. Un perfil lingüístico útil quizá tenga que describir rangos, épocas y ediciones, no un promedio.

¿Reconocerías tu forma de escribir de hace veinte años?

Repositorio: github.com/3dluis/plim_research_lab

Referencias: Burrows (2002), doi:10.1093/llc/17.3.267; Kestemont (2014), doi:10.3115/v1/W14-0908

#Estilometría #Ortografía #PatrimonioLiterario #Hostos #PLN #InteligenciaArtificial
```

### Borrador en inglés (1913 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 05/10

Does a person write the same way at 33 as fifteen years later? What if the country, the printer and the spelling rules change too?

Hostos gave us the case. His memoir printed in Chile in 1872 follows Bello's orthography: it writes "i" where the editions of his 1887–1888 works write "y" (Spanish for "and"). Methods based on the most frequent words attributed only 7% of its 28 chunks to Hostos; with Cosine Delta, 26 went to Salomé Ureña. The distances agreed: between Hostos's own works (1.09) they were as large as between different authors (1.04).

Our first explanation was spelling. We tested it by creating, in memory only, a variant with every "i" turned into "y". Correct attributions rose from 7% to 14%. Removing every spelling-variable word: 18%. Using closed-class function words: 32%. The letter explained little. The hypothesis was partly refuted, and genre, topic and other edition conventions stay on the list.

Two results pointed the other way. Comparing the diplomatic and normalised corpus changed accuracy by 0.007 at most: careful normalisation did not distort the measure. And the Tratado de sociología, transcribed by his students from oral lectures and never revised by him, was attributed to Hostos in 85–100% of cases against other essayists. Editorial mediation did not erase his trace, though its closeness in topic to Moral social may explain part of it.

What failed here was not an AI model but our assumption that an author has one stable profile. A useful linguistic profile may need to describe ranges, periods and editions, not an average.

Would you recognise the way you wrote twenty years ago?

Repository: github.com/3dluis/plim_research_lab

References: Burrows (2002), doi:10.1093/llc/17.3.267; Kestemont (2014), doi:10.3115/v1/W14-0908

#Stylometry #Orthography #LiteraryHeritage #Hostos #NLP #ArtificialIntelligence
```

### Gráficas

| ID | Idioma | Tipo | Experimento | Muestra | Archivos |
|---|---|---|---|---|---|
| P05-F1 | es | data | EXP-ORTHO-01, EXP-TOPIC-01, EXP-LAYER-01 | 28 memoir chunks; 321 primary chunks | infographic.es.png, infographic.es.svg |
| P05-F1 | en | data | EXP-ORTHO-01, EXP-TOPIC-01, EXP-LAYER-01 | 28 memoir chunks; 321 primary chunks | infographic.en.png, infographic.en.svg |

Regenerar: `python publications/linkedin/05-linguistic-identity-evolution/generate_figures.py` (desde la raíz del repositorio).

### Referencias verificadas

burrows2002delta, evert2017understanding, kestemont2014function, grieve2023register (ver `references.bib`).

### Preguntas sugeridas para la comunidad

- ¿Reconocerías tu forma de escribir de hace veinte años?

## Revisión pendiente (humana / editorial)

- Gancho de edad (33 años / quince años después): confirmar que es la lectura deseada.
- Si mencionar a Bello por nombre en la versión inglesa.
- Revisión de voz y naturalidad en ambos idiomas, sin alterar cifras, referencias ni la etiqueta de textos generados.
- Límite: 2.500 caracteres por idioma; validar con `python scripts/validate_linkedin_posts.py` tras cada edición.
