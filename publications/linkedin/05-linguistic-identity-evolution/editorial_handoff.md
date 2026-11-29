# Entrega editorial · Parte 05/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 05/10 |
| Título (es) | Los sesgos invisibles de la identidad lingüística |
| Título (en) | The invisible biases of linguistic identity |
| Estado editorial | FIGURES_READY |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | TASK-07 |
| Experimentos | EXP-ORTHO-01, EXP-TOPIC-01, EXP-LAYER-01, EXP-EDIT-01 |
| Hipótesis | H9 |
| Categorías de fallo | F17, F18, F19 |

## Pregunta de investigación

¿Cuánto pesan la ortografía, la edición y la mediación editorial en lo que llamamos estilo de un autor?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Viene de la Parte 04 («Cuando una exactitud del 98 % puede resultar engañosa»). Prepara la Parte 06 («¿En qué fallan los grandes modelos de lenguaje?»).
Modelos: —. Autores: Hostos (+ ensayistas de control).
Métricas: aciertos en la memoria de 1872, diferencia de exactitud entre capas, atribución del Tratado.

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: género de la memoria, tema, otras convenciones ortográficas.

## Contribución a la comunidad

Muestra cómo decisiones de edición y normalización pueden pasar por rasgos de autor. Detalle por audiencia en `community_impact.md`.

## Material editorial

### Borrador en español (2234 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 05/10
Los sesgos invisibles de la identidad lingüística

¿Escribe igual una persona a los 33 años que quince años después? ¿Y si además cambian el país, la imprenta y la ortografía?

Hostos nos dio el caso. Su memoria publicada en Chile en 1872 sigue la ortografía de Bello: escribe «i» donde las ediciones de sus obras de 1887–1888 escriben «y». Los métodos basados en las palabras más frecuentes solo atribuyeron a Hostos el 7 % de sus 28 fragmentos; con Cosine Delta, 26 fueron asignados a Salomé Ureña. Las distancias lo confirmaban: entre obras del propio Hostos (1,09) eran tan grandes como entre autores distintos (1,04).

Nuestra primera explicación fue la ortografía. La pusimos a prueba creando, solo en memoria, una variante con cada «i» convertida en «y». Los aciertos subieron del 7 % al 14 %. Al quitar todas las palabras de ortografía variable, al 18 %. Con palabras funcionales de clase cerrada, al 32 %. La letra explicaba poco: la hipótesis quedó refutada en parte, y quedan en la lista el género del texto, el tema y otras convenciones de la edición.

Dos resultados en sentido contrario. Comparar el corpus diplomático con el normalizado cambió la exactitud en 0,007 como máximo: normalizar con cuidado no distorsionó la medida. Y el Tratado de sociología, que sus discípulos transcribieron de lecciones orales sin revisión del autor, se atribuyó a Hostos en el 85–100 % de los casos frente a otros ensayistas. La mediación editorial no borró su huella, aunque la cercanía temática con Moral social puede explicar parte del resultado.

Nuestro benchmark de fallos los registra ya como tres categorías: sesgo ortográfico, sesgo editorial y fallo del evaluador. Lo que fallaba aquí no era un modelo de IA, sino nuestra suposición de que un autor tiene un único perfil estable. Un perfil lingüístico útil quizá tenga que describir rangos, épocas y ediciones, no un promedio.

¿Reconocerías tu forma de escribir de hace veinte años?

Repositorio: github.com/3dluis/plim_research_lab

Referencias: Burrows (2002), doi:10.1093/llc/17.3.267; Kestemont (2014), doi:10.3115/v1/W14-0908

#Estilometría #Ortografía #PatrimonioLiterario #Hostos #PLN #InteligenciaArtificial
```

### Borrador en inglés (2072 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 05/10
The invisible biases of linguistic identity

Does a person write the same way at 33 as fifteen years later? What if the country, the printer and the spelling rules change too?

Hostos gave us the case. His memoir printed in Chile in 1872 follows Bello's orthography: it writes "i" where the editions of his 1887–1888 works write "y" (Spanish for "and"). Methods based on the most frequent words attributed only 7% of its 28 chunks to Hostos; with Cosine Delta, 26 went to Salomé Ureña. The distances agreed: between Hostos's own works (1.09) they were as large as between different authors (1.04).

Our first explanation was spelling. We tested it by creating, in memory only, a variant with every "i" turned into "y". Correct attributions rose from 7% to 14%. Removing every spelling-variable word: 18%. Using closed-class function words: 32%. The letter explained little. The hypothesis was partly refuted, and genre, topic and other edition conventions stay on the list.

Two results pointed the other way. Comparing the diplomatic and normalised corpus changed accuracy by 0.007 at most: careful normalisation did not distort the measure. And the Tratado de sociología, transcribed by his students from oral lectures and never revised by him, was attributed to Hostos in 85–100% of cases against other essayists. Editorial mediation did not erase his trace, though its closeness in topic to Moral social may explain part of it.

Our failure benchmark now logs these as three categories: orthographic bias, editorial bias and evaluator failure. What failed here was not an AI model but our assumption that an author has one stable profile. A useful linguistic profile may need to describe ranges, periods and editions, not an average.

Would you recognise the way you wrote twenty years ago?

Repository: github.com/3dluis/plim_research_lab

References: Burrows (2002), doi:10.1093/llc/17.3.267; Kestemont (2014), doi:10.3115/v1/W14-0908

#Stylometry #Orthography #LiteraryHeritage #Hostos #NLP #ArtificialIntelligence
```

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/05-linguistic-identity-evolution/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: ¿Reconocerías tu forma de escribir de hace veinte años? / Would you recognise the way you wrote twenty years ago?

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
