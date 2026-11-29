# Fase 2: diferenciación de autores en textos humanos (generado automáticamente)

## Exclusión de obra completa (LOWO), corpus completo

Diseño: leave-one-work-out; authors with <2 works excluded from evaluation folds but kept in training. Fragmentos de 1000 palabras.

| Autor | Fragmentos | Unidades evaluables | Géneros |
|---|---|---|---|
| cesar_nicolas_penson | 69 | 1 | narrativa_costumbrista |
| eugenio_maria_de_hostos | 201 | 3 | ensayo_filosofico, ensayo_sociologico, juridico_politico |
| salome_urena | 51 | 1 | poesia |

| Vista | Método | Acc. | Bal. acc. | Macro-F1 | Nula (media) | p perm. | Pliegues |
|---|---|---|---|---|---|---|---|
| mfw | burrows_delta | 0.776 | 0.776 | 0.874 | 0.512 | 0.333 | 3 |
| mfw | cosine_delta | 0.861 | 0.861 | 0.925 | 0.476 | 0.333 | 3 |
| mfw | logreg | 0.945 | 0.945 | 0.972 | 0.555 | 0.190 | 3 |
| char | svm | 1.000 | 1.000 | 1.000 | 0.576 | 0.190 | 3 |
| char | logreg | 1.000 | 1.000 | 1.000 | 0.561 | 0.190 | 3 |
| handcrafted | logreg | 0.980 | 0.980 | 0.990 | 0.518 | 0.190 | 3 |
| handcrafted | random_forest | 0.990 | 0.990 | 0.995 | 0.540 | 0.190 | 3 |

Con 20 permutaciones, el p mínimo alcanzable es 0.048; tras la corrección de Holm sobre 7 configuraciones ningún p puede quedar por debajo de 0,05.

Exactitud por unidad excluida (solo unidades con errores):

- mfw/burrows_delta: hostos_lecciones_derecho_constitucional 0.96, hostos_memoria_exposicion_1872 0.07, hostos_moral_social 0.75
- mfw/cosine_delta: hostos_lecciones_derecho_constitucional 0.99, hostos_memoria_exposicion_1872 0.07, hostos_moral_social 0.98
- mfw/logreg: hostos_lecciones_derecho_constitucional 0.99, hostos_memoria_exposicion_1872 0.64
- char/svm: ninguna
- char/logreg: ninguna
- handcrafted/logreg: hostos_lecciones_derecho_constitucional 0.99, hostos_memoria_exposicion_1872 0.93, hostos_moral_social 0.98
- handcrafted/random_forest: hostos_memoria_exposicion_1872 0.93

Matriz de confusión de la mejor configuración (char/svm):

| real \ predicho | eugenio_maria_de_hostos |
|---|---|
| eugenio_maria_de_hostos | 201 |

## Exclusión de unidad (obra, o capítulo/bloque), corpus completo

Diseño: leave-one-unit-out: works for multi-work authors, chapters/blocks for single-work authors. WARNING: chapter/block units of one book share edition, OCR, topic and characters; accuracy for those authors is an upper bound, not evidence of generalisation to new works.. Fragmentos de 1000 palabras.

| Autor | Fragmentos | Unidades evaluables | Géneros |
|---|---|---|---|
| cesar_nicolas_penson | 69 | 11 | narrativa_costumbrista |
| eugenio_maria_de_hostos | 201 | 3 | ensayo_filosofico, ensayo_sociologico, juridico_politico |
| salome_urena | 51 | 5 | poesia |

| Vista | Método | Acc. | Bal. acc. | Macro-F1 | Nula (media) | p perm. | Pliegues |
|---|---|---|---|---|---|---|---|
| mfw | burrows_delta | 0.857 | 0.921 | 0.847 | 0.451 | 0.048 | 19 |
| mfw | cosine_delta | 0.913 | 0.954 | 0.903 | 0.436 | 0.048 | 19 |
| mfw | logreg | 0.960 | 0.969 | 0.952 | 0.300 | 0.048 | 19 |
| char | svm | 0.991 | 0.980 | 0.987 | 0.294 | 0.048 | 19 |
| char | logreg | 0.991 | 0.980 | 0.987 | 0.313 | 0.048 | 19 |
| handcrafted | logreg | 0.978 | 0.974 | 0.971 | 0.296 | 0.048 | 19 |
| handcrafted | random_forest | 0.978 | 0.966 | 0.967 | 0.305 | 0.048 | 19 |

Con 20 permutaciones, el p mínimo alcanzable es 0.048; tras la corrección de Holm sobre 7 configuraciones ningún p puede quedar por debajo de 0,05.

Exactitud por unidad excluida (solo unidades con errores):

- mfw/burrows_delta: hostos_lecciones_derecho_constitucional 0.96, hostos_memoria_exposicion_1872 0.07, hostos_moral_social 0.75, penson_cosas_anejas#profanacion 0.50
- mfw/cosine_delta: hostos_lecciones_derecho_constitucional 0.99, hostos_memoria_exposicion_1872 0.07, hostos_moral_social 0.98
- mfw/logreg: hostos_lecciones_derecho_constitucional 0.99, hostos_memoria_exposicion_1872 0.64, salome_poesias_1880#block_1 0.82
- char/svm: salome_poesias_1880#block_1 0.73
- char/logreg: salome_poesias_1880#block_1 0.73
- handcrafted/logreg: hostos_lecciones_derecho_constitucional 0.99, hostos_memoria_exposicion_1872 0.93, hostos_moral_social 0.98, salome_poesias_1880#block_1 0.73
- handcrafted/random_forest: hostos_memoria_exposicion_1872 0.93, penson_cosas_anejas#los_tres_que_echaron_a_pedro 0.86, salome_poesias_1880#block_1 0.64

Matriz de confusión de la mejor configuración (char/svm):

| real \ predicho | cesar_nicolas_penson | eugenio_maria_de_hostos | salome_urena |
|---|---|---|---|
| cesar_nicolas_penson | 69 | 0 | 0 |
| eugenio_maria_de_hostos | 0 | 201 | 0 |
| salome_urena | 0 | 3 | 48 |

## Exclusión de unidad, solo prosa (Hostos frente a Penson)

Diseño: leave-one-unit-out: works for multi-work authors, chapters/blocks for single-work authors. WARNING: chapter/block units of one book share edition, OCR, topic and characters; accuracy for those authors is an upper bound, not evidence of generalisation to new works.. Fragmentos de 1000 palabras.

| Autor | Fragmentos | Unidades evaluables | Géneros |
|---|---|---|---|
| cesar_nicolas_penson | 69 | 11 | narrativa_costumbrista |
| eugenio_maria_de_hostos | 201 | 3 | ensayo_filosofico, ensayo_sociologico, juridico_politico |

| Vista | Método | Acc. | Bal. acc. | Macro-F1 | Nula (media) | p perm. | Pliegues |
|---|---|---|---|---|---|---|---|
| mfw | burrows_delta | 0.856 | 0.903 | 0.836 | 0.608 | 0.048 | 14 |
| mfw | cosine_delta | 0.893 | 0.928 | 0.874 | 0.600 | 0.095 | 14 |
| mfw | logreg | 0.933 | 0.955 | 0.919 | 0.435 | 0.048 | 14 |
| char | svm | 1.000 | 1.000 | 1.000 | 0.412 | 0.048 | 14 |
| char | logreg | 0.993 | 0.995 | 0.990 | 0.453 | 0.048 | 14 |
| handcrafted | logreg | 0.989 | 0.993 | 0.986 | 0.450 | 0.048 | 14 |
| handcrafted | random_forest | 0.993 | 0.995 | 0.990 | 0.430 | 0.048 | 14 |

Con 20 permutaciones, el p mínimo alcanzable es 0.048; tras la corrección de Holm sobre 7 configuraciones ningún p puede quedar por debajo de 0,05.

Exactitud por unidad excluida (solo unidades con errores):

- mfw/burrows_delta: hostos_lecciones_derecho_constitucional 0.97, hostos_memoria_exposicion_1872 0.04, hostos_moral_social 0.85
- mfw/cosine_delta: hostos_lecciones_derecho_constitucional 0.98, hostos_memoria_exposicion_1872 0.04
- mfw/logreg: hostos_lecciones_derecho_constitucional 0.99, hostos_memoria_exposicion_1872 0.39
- char/svm: ninguna
- char/logreg: hostos_memoria_exposicion_1872 0.93
- handcrafted/logreg: hostos_lecciones_derecho_constitucional 0.99, hostos_memoria_exposicion_1872 0.93
- handcrafted/random_forest: hostos_memoria_exposicion_1872 0.93

Matriz de confusión de la mejor configuración (char/svm):

| real \ predicho | cesar_nicolas_penson | eugenio_maria_de_hostos |
|---|---|---|
| cesar_nicolas_penson | 69 | 0 |
| eugenio_maria_de_hostos | 0 | 201 |

## Distancias Cosine Delta entre centroides de unidades

| Comparación | Media | Pares |
|---|---|---|
| dentro de cesar_nicolas_penson | 0.527 | 55 |
| dentro de eugenio_maria_de_hostos | 1.090 | 3 |
| dentro de salome_urena | 0.334 | 10 |
| entre autores | 1.041 | — |

Pares dentro de Hostos (obras independientes):

- hostos_lecciones_derecho_constitucional ↔ hostos_memoria_exposicion_1872: 1.262
- hostos_lecciones_derecho_constitucional ↔ hostos_moral_social: 0.894
- hostos_memoria_exposicion_1872 ↔ hostos_moral_social: 1.115

## Split

Advertencias: ['cesar_nicolas_penson: insufficient_works (1); all assigned to train', 'salome_urena: insufficient_works (1); all assigned to train']. Fugas: ninguna.
