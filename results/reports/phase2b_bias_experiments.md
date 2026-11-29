# Fase 2b: experimentos de sesgo (exploratorios)

- Fecha: 2026-11-29 · Registro previo: ADR-0004 (Enmienda 1)
- Datos: `results/metrics/phase2b_bias_experiments.json` · Comando: `plim analysis bias`
- Corpus: el primario de la fase 2 (Hostos, Penson, Salomé Ureña), fragmentos de unas 1.000
  palabras, exclusión de una unidad por pliegue (obra, capítulo o bloque)

## EXP-ORTHO-01: ortografía de la edición

La memoria de Hostos de 1872 sigue la ortografía de Bello (*i* por *y*). Se creó en memoria,
sin tocar ningún archivo, una variante con las 1.017 conjunciones *i* sustituidas por *y*.

| Configuración | Exactitud equilibrada | Aciertos en la memoria de 1872 |
|---|---|---|
| MFW / Cosine Delta, texto original | 0,954 | 7 % |
| MFW / Cosine Delta, variante *i*→*y* | 0,957 | 14 % |
| MFW / Delta de Burrows, original | 0,921 | 7 % |
| MFW / Delta de Burrows, variante *i*→*y* | 0,930 | 7 % |
| MFW sin palabras de ortografía variable / Cosine Delta | 0,957 | 18 % |

**La hipótesis de la fase 2 queda refutada en parte.** La conjunción explica una fracción
pequeña del error: incluso eliminando todas las palabras de ortografía variable, la memoria
se atribuye a Hostos en menos de una quinta parte de sus fragmentos. Siguen abiertas otras
explicaciones: el resto de las convenciones ortográficas de esa edición (*j* por *g*, acentos),
el género (memoria de concurso) y el tema.

## EXP-LAYER-01: corpus diplomático frente a normalizado

Las diferencias entre capas son de 0,008 o menos en las cinco configuraciones (p. ej., Cosine
Delta MFW: 0,946 diplomático frente a 0,954 normalizado). La normalización documentada no
altera la atribución. El texto auténtico se conserva intacto en las dos capas.

## EXP-TOPIC-01: solo palabras funcionales

Con un vocabulario cerrado de palabras funcionales, menos dependiente del tema, la exactitud
se mantiene (0,952 con Cosine Delta; 0,956 con regresión logística) y la memoria de 1872 sube
del 7 % al 32 %. Parte del error de las MFW procede de palabras de contenido o de ortografía
variable que no son palabras funcionales.

## EXP-EDIT-01: mediación editorial (*Tratado de sociología*, 1904)

El *Tratado* se publicó a partir de lecciones orales transcritas por discípulos y no revisadas
por Hostos. Los modelos se ajustaron con el corpus primario y se aplicaron a sus 61 fragmentos.

| Candidatos | Fragmentos atribuidos a Hostos |
|---|---|
| Hostos, Penson, Salomé Ureña (géneros distintos) | 90–100 % |
| Hostos, Américo Lugo, Emiliano Tejera (todos ensayistas) | 85–100 % |

La distancia Cosine Delta del *Tratado* a *Moral social* (0,537) es menor que cualquier
distancia entre dos obras escritas por Hostos (mínimo 0,894). Con estos datos, la mediación
de los discípulos no borró una señal atribuible a Hostos. La cercanía temática con *Moral
social* (ciencias sociales) puede explicar parte del resultado.

## EXP-PERM-01: permutaciones según la dependencia

| Prueba | Unidad permutada | Resultado |
|---|---|---|
| Exacta por libro (20 asignaciones distintas de 5 libros) | libro completo | p = 0,10–0,20 (mínimo posible 0,05) |
| Monte Carlo por unidad (999 permutaciones) | obra, capítulo o bloque | p = 0,001; nula media 0,38–0,41, máximo 0,85–0,89 |

La conclusión cambia según la dependencia que se asuma. Si los capítulos de un libro se tratan
como intercambiables, la separación entre autores es muy significativa. Si la unidad
independiente es el libro, no lo es. Como un capítulo comparte edición, OCR y tema con el resto
de su libro, la prueba por libro es la adecuada. Con cinco libros no hay potencia para rechazar
la hipótesis nula.

## Síntesis

- La separación de autores observada en la fase 2 no sobrevive a una nula que respete la
  dependencia entre capítulos.
- La ortografía de la edición no basta para explicar el caso más llamativo.
- La normalización no introduce sesgo medible.
- La mediación editorial del *Tratado* no impidió reconocer a Hostos.
