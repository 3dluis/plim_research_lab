# Taxonomía de fallos de identidad lingüística (LIFA)

- Versión 1.0 · 2026-11-29 · Línea transversal registrada en ADR-0005.
- Principio: un fallo se atribuye al **modelo generador** solo cuando se descartan las causas
  del corpus, del prompt y del evaluador. Cada entrada del registro
  (`results/failure_registry/registry.jsonl`) declara si su causa está **demostrada**
  (experimento de diagnóstico con una sola variable cambiada) o es **hipotética**.
- Severidad: **S1** cosmética · **S2** degrada la fidelidad en una dimensión · **S3** invalida la
  comparación de una estrategia o modelo · **S4** invalida una conclusión del estudio.
- Estado de implementación: **D** detector automático en `plim/evaluation/failure_analysis/` ·
  **E** se registra a partir de un experimento · **P** pendiente (no medible todavía).

## Calibración común

Los detectores por dimensión se calibran con textos humanos: para cada autor se calcula la
distancia z de cada fragmento humano reservado (exclusión de una unidad) al centroide de su
autor, dentro de su grupo de género. Una generación falla en una dimensión si su distancia
supera el percentil 95 de esa distribución humana. Así, un texto humano auténtico «falla» como
máximo en el 5 % de los casos por construcción, y ese porcentaje se informa junto al de las
generaciones.

## Categorías

| Código | Fallo | Descripción | Detección y métrica | Sev. | Confusores | Causas posibles | Límite del detector | Estado |
|---|---|---|---|---|---|---|---|---|
| LEX | Lexical Fidelity Failure | El vocabulario funcional y la riqueza léxica se alejan del autor | distancia z de MATTR, MTLD, hapax, palabras funcionales y longitud de palabra > P95 humano | S2 | tema, longitud del texto, OCR del corpus | prompt, capacidad del modelo, ejemplos | rasgos de superficie; textos generados más cortos que los fragmentos humanos | D |
| SYN | Syntactic Fidelity Failure | Longitud y estructura de las oraciones distintas del autor | distancia z de longitud y dispersión de oración, subordinantes y conectores > P95 | S2 | género, segmentación de oraciones en verso | modelo, perfil | sin análisis de dependencias | D |
| PUN | Punctuation (parte de SYN/LEX en el registro) | Uso de comas, punto y coma, dos puntos, interrogación y exclamación | distancia z de las tasas por 1.000 palabras > P95 | S2 | OCR de la edición | modelo | el OCR altera la puntuación humana | D |
| RHE | Rhetorical Fidelity Failure | Ausencia de las figuras y estrategias retóricas del autor | proxy: preguntas retóricas y exclamaciones por 1.000 palabras; revisión humana | S2 | tema | modelo, perfil | proxy pobre; requiere evaluación humana | D (proxy) |
| DIS | Discourse Structure Failure | Organización de párrafos y apertura/cierre distinta | distancia z de longitud de párrafo, diálogo y citas > P95 | S2 | formato de salida del modelo (Markdown) | modelo, instrucciones de formato | no detecta la progresión argumental | D |
| PRA | Pragmatic Failure | Registro o actitud comunicativa inadecuada (p. ej., tono de blog moderno) | pendiente: clasificador de registro calibrado con humanos | S2 | tema moderno (prueba B) | modelo | — | P |
| CUL | Cultural Fidelity Failure | Referencias culturales ajenas o genéricas al contexto caribeño | pendiente: revisión humana experta | S2 | tema | modelo | requiere expertos | P |
| HIS | Historical Fidelity Failure | Rasgos de época ausentes o anacronismos | tasa de grafías decimonónicas (*á*, *ó* acentuadas como preposición y conjunción) frente al autor; léxico moderno en la prueba A | S2 | edición moderna frente a original; prueba B pide temas modernos | modelo, prompt | marcadores ortográficos, no gramaticales | D |
| SEM | Semantic Preservation Failure | No desarrolla las ideas obligatorias o añade otras | proxy: cobertura de palabras de contenido de cada idea obligatoria | S3 | sinónimos, paráfrasis | modelo, sobrecarga | proxy léxico; sustituir por evaluador semántico independiente | D (proxy) |
| HOM | Linguistic Homogenization | Los textos de distintos autores convergen | razón distancia media entre autores generada / humana, por estrategia y modelo | S3 | número de textos por centroide, longitud | modelo, prompt común | centroides con pocos textos | D |
| STE | Author Stereotyping | Imita clichés atribuidos al autor (temas, tópicos) en lugar de su estilo | pendiente: comparar G1 con perfiles medidos; revisión humana | S2 | conocimiento del modelo | preentrenamiento | — | P |
| MEM | Memorization and Text Reproduction | Reproduce literalmente secuencias del corpus | n-grama compartido más largo ≥ 12 o > 20 % de 8-gramas en el corpus del autor | S4 | expresiones formulaicas, citas | preentrenamiento, ejemplos en el prompt | solo detecta copia del corpus local | D |
| CGI | Cross-Generation Inconsistency | Repeticiones con la misma configuración difieren mucho | desviación de la distancia al autor entre repeticiones > dispersión humana intraautor | S2 | temperatura | muestreo | requiere ≥ 3 repeticiones | D |
| CMP | Cross-Model Portability Failure | El mismo perfil funciona en un modelo y no en otro | interacción modelo × estrategia en la fidelidad | S3 | tamaño del modelo, idioma | capacidad, formato | requiere ≥ 2 modelos con la misma configuración | E |
| COV | Context Overload | La fidelidad o el cumplimiento empeoran al añadir contexto | ablación: k ejemplos, perfil completo frente a compacto | S3 | calidad de los ejemplos | longitud del contexto, capacidad | causalidad solo con una variable cambiada | E |
| ICF | Instruction Conflict | Instrucciones de estilo, género o contenido compiten | ablación: orden de las instrucciones, recordatorio de género | S3 | sobrecarga | prompt | — | E |
| GEN | Genre Confusion | El texto no respeta el género pedido (p. ej., prosa en lugar de verso) | verso: ≥ 8 líneas y ≥ 80 % de líneas de ≤ 12 palabras; prosa: < 30 % de líneas cortas | S3 | formato de salida | sobrecarga, conflicto | heurística de forma, no de métrica | D |
| ORT | Orthographic Bias | La ortografía de una edición altera la medida | EXP-ORTHO-01 (variante derivada en memoria) | S3 | género, tema | edición del corpus | — | E |
| EDI | Editorial Bias | La mediación editorial altera la señal del autor | EXP-EDIT-01 | S2 | tema | edición, transcripción | — | E |
| EVB | Evaluation Bias | El evaluador premia o castiga por razones ajenas al autor | comparación de evaluadores (géneros cruzados frente a controlados por género); nula por libro | S4 | — | diseño del evaluador | — | E |

## Lo que la taxonomía no hace

No convierte un fallo de superficie en un juicio de calidad literaria. No atribuye
intenciones al modelo. No sustituye la evaluación humana para PRA, CUL, STE ni RHE.
