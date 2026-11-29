# Backlog

Prioridad: P1 bloquea la siguiente versión; P2 importante; P3 mejora.

| ID | Prioridad | Tarea | Área |
|---|---|---|---|
| B-02 | P1 | Confirmar la autoría de las muestras del perfil del investigador y aportar 2–3 muestras más por registro | investigador |
| B-03 | P1 | Reglas de limpieza por documento (prólogos, notas, índices) en `configs/corpus_cleaning.yaml` | investigación |
| B-04 | P1 | Script de adquisición reproducible (`plim corpus fetch`) que descargue desde el manifiesto y verifique SHA-256 | implementación |
| B-05 | P1 | Corpus de Duarte: transcripciones fiables de cartas y del Proyecto de Ley Fundamental (AGN, Instituto Duartiano) | investigación |
| B-06 | P2 | OCR con Tesseract (`spa`) para documentos sin capa de texto; medir errores por 100 palabras en muestras | implementación |
| B-07 | P2 | Añadir prosa de Salomé Ureña (cartas, escritos educativos) y poesía de Penson/Hostos para romper la confusión autor-género | investigación |
| B-08 | P2 | Capa spaCy/Stanza: POS, dependencias, voz pasiva; validar en español del XIX | implementación |
| B-09 | P2 | Embeddings de estilo (LUAR, STAR, StyleDistance) y semánticos **como evaluadores**; comparación y ablación; validar en español del XIX | implementación |
| B-10 | P2 | Adaptadores de proveedores reales con identificadores verificados en la fecha de ejecución | implementación |
| B-11 | P2 | Presupuesto de la fase 3 (720 generaciones) para aprobación | implementación + investigador |
| B-12 | P3 | Data Card del corpus y Experiment Cards (plantillas en `docs/cards/`) | investigación |
| B-13 | P3 | Dashboard: PCA/UMAP, radar de rasgos, costes | implementación |
| B-14 | P3 | Integración Zenodo tras la primera release aprobada | investigador |
| B-15 | P1 | Análisis de sensibilidad ortográfica (variante normalizada *i*→*y*, *j*→*g* de la memoria de 1872), registrado como exploratorio | investigación |
| B-16 | P2 | Repetir la atribución con ≥ 999 permutaciones para que los p sobrevivan a la corrección de Holm | implementación |
| B-17 | P1 | Decidir si el *Tratado de sociología* (lecciones recogidas por discípulos) entra en el corpus | investigador |
| B-18 | P1 | Benchmark de modelos existentes: matriz con versiones exactas, contexto, español, coste, licencia y reproducibilidad | investigación |
| B-19 | P1 | Aprobar el presupuesto del piloto de pago (ver `docs/experiments/`) | investigador |
| B-20 | P2 | Evaluación del contenido de las generaciones (ideas obligatorias, información añadida) con evaluadores distintos de los generadores | implementación |
| B-21 | P2 | Separar en local las muestras del investigador en originales, asistidas por IA y sin clasificar antes de rehacer su perfil | investigador |
| B-22 | P3 | PLIM-SLM: solo tras documentar las limitaciones de los modelos existentes (roadmap) | investigación |
