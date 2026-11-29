# Metodología

Versión 1.0 (2026-11-29). Las hipótesis y criterios de decisión están en `hypotheses.md`.

## 1. Diseño general

Estudio en seis fases (`README.md`, Roadmap). La fase 2 (diferenciación de textos humanos)
es condición previa: si los autores no son distinguibles en sus propios textos, medir la
fidelidad de una imitación no tiene sentido.

## 2. Corpus

- **Selección:** seis autores (`configs/authors.yaml`). Bosch y Balaguer permanecen en el
  catálogo, pero su procesamiento está bloqueado por derechos de autor (Ley 65-00, art. 21, modificado por la Ley 424-06, art. 36: vida +
  70 años) mientras no exista una licencia.
- **Procedencia:** cada documento tiene un registro en `datasets/manifests/documents.jsonl`
  con fuente, repositorio, fecha de acceso, estado de derechos, autenticación, SHA-256 del
  archivo original y del texto extraído.
- **Capas:** `raw` (archivo original), `diplomatic` (solo reparaciones de codificación),
  `normalized` (reparaciones demostrables de digitalización: guiones de fin de línea,
  números de página, cabeceras repetidas, Unicode invisible). No se moderniza la ortografía.
  Cada reparación se cuenta en `results/reports/normalization_report.jsonl`.
- **Material de terceros:** prólogos, notas y aparato editorial se eliminan con reglas
  explícitas y justificadas en `configs/corpus_cleaning.yaml`.
- **Duplicados:** exactos por hash; casi duplicados por Jaccard de 5-gramas de palabras.
- **Roles:** `primary`, `complementary`, `collation_witness`, `control` (Enmienda 1). Solo
  `primary` entra en la evaluación principal. El *Tratado de sociología* (1904), transcrito por
  discípulos, es `complementary`.

## 3. División de datos

Por `work_id`, determinista (semilla 20261129), 60/20/20. Un autor con menos de tres obras
queda entero en `train` y se marca `insufficient_works`. Los fragmentos de una obra nunca
cruzan la frontera de evaluación. El split se guarda en `datasets/manifests/splits.json`.

## 4. Rasgos y representaciones

- `LinguisticFeatureExtractor` (sin dependencias): riqueza léxica (TTR, MATTR-50, MTLD,
  hapax), longitud de palabra, palabras funcionales, longitud y dispersión de oraciones,
  subordinantes, conectores por tipo, pronombres, puntuación por 1.000 palabras,
  párrafos, preguntas retóricas, exclamaciones, diálogo y, en verso, longitud de verso,
  sílabas ortográficas, rima consonante/asonante aproximada y encabalgamiento aproximado.
- Las medidas sintácticas son aproximaciones de superficie. La profundidad de dependencias,
  la voz pasiva y las secuencias POS requieren la capa opcional spaCy/Stanza (pendiente,
  ver backlog), cuya validez en español del siglo XIX hay que comprobar.
- Vistas para atribución: MFW (300 palabras más frecuentes, z-scores ajustados en cada
  pliegue), n-gramas de caracteres 2–4 (TF-IDF), rasgos manuales estandarizados.
- Embeddings estilísticos (LUAR, STAR, StyleDistance) y semánticos: fase 4. No se asume
  que un embedding semántico capture el estilo.

## 5. Condiciones experimentales (fase 3)

| Grupo | Contenido del prompt | Nombre del autor |
|---|---|---|
| G0 | ficha de contenido | no |
| G1 | ficha + instrucción de estilo | sí |
| G2 | ficha + ejemplos auténticos (train) | sí |
| G3 | ficha + perfil lingüístico medido | no |
| G4 | ficha + ejemplos recuperados por Style RAG (train) | no |
| G5 | ficha + perfil + ejemplos recuperados | no |

Los prompts se generan con `plim/generation/strategies.py`; el código rechaza ejemplos que
no procedan de `train`. Cada generación queda registrada con proveedor, modelo exacto,
fecha, parámetros, prompt completo, tokens, coste, latencia, documentos recuperados,
errores y rechazos, y la etiqueta obligatoria de texto generado por IA.

## 5 bis. Alcance de los generadores (Enmienda 1)

No se modifica el peso de ningún modelo generador. Se evalúan modelos comerciales y de pesos
abiertos tal como están disponibles, y se registran su versión exacta (identificador
publicado o *digest* local), la fecha, los parámetros y la licencia. PLIM es una capa de
identidad lingüística externa al modelo: el mismo perfil y el mismo índice de ejemplos se
entregan sin cambios a todos los generadores (H8).

Modelos **generadores**: los LLM evaluados. Modelos **evaluadores**: Delta, clasificadores y
representaciones vectoriales ajustados solo con textos humanos. Un mismo modelo nunca cumple
los dos papeles.

## 6. Evaluación

- **Atribución sobre textos humanos:** exclusión de obra completa (LOWO). Delta de Burrows
  y Cosine Delta por centroide; regresión logística, SVM lineal y bosque aleatorio. Métricas:
  *accuracy*, *balanced accuracy*, macro-F1, matriz de confusión; nula por permutación de
  etiquetas a nivel de obra.
- **Textos generados:** distancia al centroide del autor sobre test, atribución por
  clasificadores entrenados solo con textos humanos permitidos, preservación del contenido
  frente a la ficha, reproducción literal (n-gramas largos compartidos) y diversidad entre
  autores (H6).
- **Evaluación humana (fase 5):** ciega y aleatorizada; concordancia entre evaluadores
  (α de Krippendorff).
- **PLIM-SFI:** índice compuesto con pesos ajustados en validación; se informa siempre junto
  a sus componentes y no se interpreta como probabilidad de autoría. No validado.

## 7. Estadística

Bootstrap agrupado por obra, permutación, d de Cohen, corrección de Holm; modelos de
efectos mixtos (autor y tarea como efectos aleatorios) en las fases 3–4.

## 8. Reproducibilidad

Todo resultado se obtiene con un comando `plim` documentado. Los textos protegidos están
bajo control de integridad (`plim integrity snapshot|verify`).
