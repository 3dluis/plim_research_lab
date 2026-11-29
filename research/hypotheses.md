# Hipótesis y protocolo de evaluación (registro previo)

- **Versión:** 1.0
- **Fecha de registro:** 2026-11-29, antes de cualquier generación con LLM. Solo existían
  análisis de textos humanos (fase 2).
- **Regla de cambios:** cualquier modificación posterior se registra como enmienda en
  `docs/decisions/` e indica si los resultados afectados ya se conocían.
- **Enmienda 1 (2026-11-29, ADR-0004):** ningún generador se entrena ni se modifica. Los
  evaluadores se ajustan solo con textos humanos. Se añaden roles de corpus y los
  experimentos exploratorios de sesgo de la fase 2b. H1–H9 y sus criterios no cambian.

## Definiciones operativas

- **Unidad documental:** obra o documento independiente (`work_id`). Los capítulos de una
  misma obra son fragmentos dependientes.
- **Fragmento:** bloque de unas 1.000 palabras de prosa (500 en verso), alineado con los
  párrafos o estrofas.
- **Fidelidad estilística:** proximidad de un texto generado al perfil del autor medida
  sobre textos reservados (split `test`), con las métricas de `configs/metrics.yaml`.
- **Condiciones G0–G5:** ver `research/methodology.md`, sección 5.
- **α = 0,05**, con corrección de Holm dentro de cada familia de hipótesis. Intervalos de
  confianza al 95 % por bootstrap agrupado por obra.

## Hipótesis

| ID | Hipótesis nula (H0) | Alternativa (H1) | VI | VD | Criterio de decisión |
|---|---|---|---|---|---|
| H1 | Los textos humanos no permiten distinguir autores mejor que el azar | Los autores son diferenciables estilométricamente | autor | *balanced accuracy* con exclusión de obra completa (LOWO) | Exactitud equilibrada por encima del percentil 95 de la distribución nula por permutación de etiquetas a nivel de obra, en al menos dos vistas de rasgos |
| H2 | G1 no está más cerca del autor que G0 | G1 (solo el nombre) acerca el texto al autor | G0 vs. G1 | Cosine Delta al centroide del autor (test); atribución al autor correcto | Diferencia pareada por tarea G0−G1 > 0 con IC 95 % que excluye 0 |
| H3 | G2 no mejora a G1 | Los ejemplos auténticos mejoran la fidelidad | G1 vs. G2 | ídem | ídem |
| H4 | G3 no mejora a G0 | Un perfil estructurado, sin nombre, mejora la fidelidad | G0 vs. G3 | ídem | ídem |
| H5 | G5 no mejora a la mejor de G2, G3 y G4 | Perfil + Style RAG supera a cada técnica por separado | G5 vs. max(G2, G3, G4) | ídem + ablaciones | ídem; la comparación con la mejor condición individual se fija antes de ver datos de test usando validación |
| H6 | La dispersión entre autores es igual en textos generados y originales | Los LLM reducen la diversidad entre autores | origen (humano/generado) | media de distancias Cosine Delta entre autores; varianza de MATTR y MTLD | Razón generado/humano < 1 con IC 95 % que excluye 1 |
| H7 | La fidelidad en temas modernos (prueba B) es igual a cero | Algunos rasgos se conservan al cambiar de tema | prueba A vs. B | fidelidad por grupo de rasgos | Fidelidad B > G0 en al menos un grupo de rasgos, con IC que excluye 0 |
| H8 | El efecto de G3/G5 depende del modelo | Un mismo perfil, sin modificar los pesos de ningún modelo, mejora la fidelidad en varios modelos comerciales y de pesos abiertos | modelo × condición | ídem | Mejora en todos los modelos evaluados, sin interacción significativa modelo × condición |
| H9 | La atribución no depende del género, la época ni la edición | Esos factores explican parte de la diferenciación | género, época, edición | caída de exactitud al controlar el género; atribución de género frente a autor | Se informa como análisis de confusión; no se acepta H1 como evidencia de idiolecto si el género basta para explicarla |

## Variables controladas

Longitud objetivo, ficha de contenido común por tarea, temperatura y top-p fijos por modelo,
número de ejemplos en G2/G4/G5, presupuesto de tokens de contexto comparable entre G2–G5
cuando sea posible, semilla cuando el proveedor la admite.

## Criterios previos de exclusión

- Generaciones rechazadas por el proveedor: se registran y cuentan, no se sustituyen.
- Generaciones con más de un 20 % de 8-gramas compartidos con cualquier texto del corpus:
  se analizan aparte como reproducción literal, no como imitación.
- Autores con menos de 3 obras independientes: se analizan por capítulos con advertencia
  de dependencia y no entran en las pruebas confirmatorias de H2–H8.

## Lo que este protocolo no permite concluir

Que un LLM «conoce» o «no conoce» a un autor; que las obras de prueba no estuvieran en el
preentrenamiento; que seis autores representen a la población general.

## Experimentos exploratorios de sesgo (Enmienda 1)

Se informan siempre, confirmen o no las expectativas. No sustituyen a las pruebas
confirmatorias.

| ID | Pregunta | Variable manipulada | Resultado esperado si el factor no influye |
|---|---|---|---|
| EXP-ORTHO-01 | ¿Cuánto pesa la ortografía de la edición? | variante *i*→*y* en memoria; ablación de variantes | sin cambio en la atribución de la memoria de 1872 |
| EXP-LAYER-01 | ¿Altera la normalización la atribución? | capa diplomática / normalizada | sin cambio entre capas |
| EXP-TOPIC-01 | ¿Depende la separación del tema? | solo palabras funcionales | exactitud similar a la de las MFW |
| EXP-EDIT-01 | ¿Cambia la mediación editorial la señal del autor? | *Tratado* frente a obras escritas por Hostos | el *Tratado* se atribuye a Hostos como sus obras |
| EXP-PERM-01 | ¿Sobrevive la separación a una nula que respeta la dependencia? | permutación por libro / por unidad | p > 0,05 |
