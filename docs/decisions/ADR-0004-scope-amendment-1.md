# ADR-0004: Enmienda 1 al protocolo — alcance sin modificación de pesos, corpus por roles y experimentos de sesgo

- Estado: aceptado
- Fecha: 2026-11-29
- ¿Se conocían resultados afectados? Sí, los de la fase 2 (textos humanos); los de fase 2b,
  no. No se conocía ningún resultado con LLM salvo la prueba técnica de la tubería con el
  proveedor simulado. Las hipótesis H1–H9 y sus criterios de decisión no cambian.

## Cambios

1. **Alcance de los generadores.** En esta etapa ningún LLM se entrena, ajusta (fine-tuning,
   LoRA, adaptadores) ni modifica. G0–G5 condicionan solo mediante el prompt y el contexto.
   El objeto de estudio son las capacidades actuales de modelos comerciales y de pesos
   abiertos.
2. **Generadores y evaluadores separados.** Los modelos estadísticos, clasificadores y
   representaciones vectoriales (incluido cualquier aprendizaje contrastivo) solo se usan
   como **evaluadores**, ajustados exclusivamente con textos humanos. Ningún modelo generador
   evalúa sus propias salidas.
3. **Roles del corpus** (`corpus_role` en el manifiesto): `primary` (evaluación principal),
   `complementary` (experimentos separados), `collation_witness` (segundo ejemplar de una
   edición; nunca es una muestra independiente) y `control` (autores del mismo género y época
   para separar autor de género y época).
4. **Tratado de sociología de Hostos (1904):** se incorpora como `complementary`. Es una
   obra póstuma transcrita de lecciones orales por sus discípulos y no revisada por el autor.
   Queda fuera de la evaluación principal y se usa en EXP-EDIT-01.
5. **Experimentos exploratorios de la fase 2b** (`plim analysis bias`), declarados antes de
   conocer sus resultados:
   - EXP-ORTHO-01: sensibilidad ortográfica (variante derivada *i*→*y* de la memoria de 1872,
     y ablación de MFW sin variantes ortográficas);
   - EXP-LAYER-01: capa diplomática frente a capa normalizada;
   - EXP-TOPIC-01: solo palabras funcionales de clase cerrada;
   - EXP-EDIT-01: atribución del *Tratado* con modelos ajustados en el corpus primario;
   - EXP-PERM-01: prueba exacta que reasigna las etiquetas de autor a libros completos
     (unidades independientes) y prueba Monte Carlo a nivel de unidad (999 permutaciones),
     las dos con dependencia declarada.
6. **Piloto local** EXP-PILOT-LOCAL-01 (`configs/experiments_pilot_local.yaml`): un modelo de
   pesos abiertos en local, sin coste, para validar la tubería de punta a punta. No es una
   prueba confirmatoria de H2–H8.
7. **PLIM-SLM** se registra como línea futura (roadmap). No se implementa. Solo se
   justificará si la evaluación de los modelos existentes muestra limitaciones que un modelo
   pequeño especializado podría resolver.
