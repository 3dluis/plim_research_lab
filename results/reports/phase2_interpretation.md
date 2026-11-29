# Fase 2: interpretación de los resultados (exploratorio)

- Fecha: 2026-11-29
- Datos: `results/metrics/attribution_*_c1000.json`, `results/metrics/unit_distances_c1000.json`
- Tablas completas: `results/reports/phase2_human_differentiation.md` (generado con `plim report generate`)
- Estado: preliminar. No es una prueba confirmatoria de H1.

## Corpus analizado

Cinco documentos de dominio público, unas 306.000 palabras normalizadas, sin prólogos,
notas ni apéndices de terceros (`configs/corpus_cleaning.yaml`): tres obras de Hostos
(*Moral social*, 1906; *Lecciones de derecho constitucional*, 1908; memoria de 1872), *Cosas
añejas* de Penson (1891, 11 tradiciones) y las *Poesías* de Salomé Ureña (1880). Duarte no
tiene textos descargables con atribución fiable. Bosch y Balaguer están bloqueados por derechos
de autor. Total: 321 fragmentos de unas 1.000 palabras (500 en verso).

## Resultados

**1. El diseño principal no puede evaluar H1 con este corpus.** Solo Hostos tiene más de una
obra. La exclusión de obra completa evalúa, por tanto, si las obras de Hostos se atribuyen a
Hostos, sin ningún pliegue para Penson ni Salomé. Las *balanced accuracy* (0,78–1,00) son, en
realidad, la exhaustividad de una sola clase, y ninguna configuración supera la nula por
permutación (p = 0,19–0,33).

**2. El diseño alternativo por capítulos o bloques separa a los tres autores.** Excluyendo
cada vez una obra de Hostos o una tradición o bloque de Penson y Salomé (19 pliegues), las
siete configuraciones obtienen una *balanced accuracy* de 0,921 a 0,980, frente a una media
nula de 0,294 a 0,451. Todas superan el máximo de su distribución nula (0,509–0,763). Hay dos
reservas:

- Con 20 permutaciones el p mínimo posible es 0,048. Tras la corrección de Holm sobre siete
  configuraciones, ninguna diferencia es significativa al 5 %. Hacen falta más permutaciones.
- Los capítulos de un mismo libro comparten edición, OCR, tema y personajes. Para Penson y
  Salomé, estas cifras son una cota superior.

**3. El autor y el género coinciden.** Cada autor aporta un solo género principal: ensayo y
prosa jurídica (Hostos), tradición narrativa (Penson) y poesía (Salomé). En solo prosa (Hostos
frente a Penson) la exactitud se mantiene entre 0,903 y 1,000. Esa comparación sigue
enfrentando ensayo con narración. Con estos datos no puede distinguirse una señal de autor de
una señal de género (H9).

**4. La única obra independiente con otra ortografía rompe la Delta.** La memoria de 1872
(publicación oficial chilena) se atribuyó correctamente a Hostos en el 7 % de sus fragmentos
con Delta de Burrows y con Cosine Delta. Con Cosine Delta, 26 de sus 28 fragmentos se asignaron a
Salomé Ureña. Esa edición escribe la conjunción *y* como *i* (38,1 por 1.000 palabras frente a
0,1 de *y*). Las otras dos obras de Hostos usan *y* (unas 30 por 1.000). Las distancias lo
reflejan: dentro de Hostos, la distancia media entre obras (1,090) es similar a la distancia
media entre autores (1,041). La memoria queda más cerca de los bloques de Salomé (≈0,97–1,01)
que de las *Lecciones* del propio Hostos (1,262).

La relación entre la ortografía de esa edición y el error de atribución es una hipótesis
coherente con los datos, no un hecho demostrado. Para comprobarla hay que repetir el análisis
con una variante ortográficamente normalizada, registrada como análisis exploratorio
(backlog B-15).

## Qué cambia por esto

Antes de medir si un LLM imita a un autor, PLIM necesita un corpus con varias obras por
autor y más de un género por autor. Además, la normalización ortográfica es una decisión
metodológica con efectos medibles y no un detalle de preprocesamiento. Las vistas de n-gramas
de caracteres y de rasgos manuales resistieron mejor el cambio de edición (0,93–1,00 en la
memoria) que las palabras más frecuentes. Este resultado sale de una sola obra y no permite
generalizar.

## Estado de las hipótesis

| Hipótesis | Estado |
|---|---|
| H1 | no evaluable con el diseño registrado; evidencia exploratoria favorable con unidades dependientes y confundida con el género |
| H9 | evidencia exploratoria a favor: la edición, la ortografía o el género alteran la atribución |
| H2–H8 | no evaluadas: no se ha generado ningún texto con LLM |

## Actualización (fase 2b y EXP-GENRE-01, 2026-11-29)

Los experimentos registrados en la Enmienda 1 matizan este informe, que se conserva tal como
se escribió:

- La hipótesis ortográfica del punto 4 quedó refutada en parte. Convertir *i* en *y* solo sube
  los aciertos de la memoria de 1872 del 7 % al 14 %
  (`results/reports/phase2b_bias_experiments.md`).
- Con una nula que reasigna autores a libros completos, la separación entre autores deja de
  ser significativa (p = 0,10–0,20).
- Frente a autores de control del mismo género, solo el ensayo muestra una señal de autor por
  encima de la nula por libro (p = 0,043, no significativa tras Holm). En narración y poesía no
  la muestra (`results/reports/phase2c_genre_controlled.md`).
