# Brecha de investigación (research gap) — PLIM

Fecha de verificación: 2026-11-29. Este documento recoge lo que sigue **abierto** según la literatura verificada en `literature_review.md`. Afirmar que algo «no existe» significa que no apareció en las búsquedas hechas, que se detallan en cada punto. No es una prueba de ausencia.

---

## G1. Español histórico caribeño y dominicano: brecha de lengua, época y región

**Lo que existe:**
- Estilometría en español centrada en el Siglo de Oro y la Edad Media peninsular [calvotello2018conquest; vegagarcialuengos2021comedias; cuellar2026indignity; fradejas2019estilometria; hernandezlorenzo2019herrera].
- Un caso forense de idiolecto en español contemporáneo [turell2011textual].
- Modelos BERT en español contemporáneo [canete2020spanish].

**Lo que no encontramos:**
- Estudios de imitación de estilo con LLMs en español. Todos los trabajos verificados de imitación usan textos en inglés [bhandarkar2024emulating; liu2024customizing; mikros2025beyond; wang2025catch].
- Estilometría de autores dominicanos o caribeños del siglo XIX (Duarte, Hostos, Salomé Ureña, Penson) o del siglo XX (Bosch, Balaguer). La búsqueda en OpenAlex «stylometry Dominican Republic authorship» no devolvió nada pertinente.
- Una calibración de Delta (número de MFW, tamaño mínimo de muestra) para español americano del XIX. Los estudios de calibración verificados cubren otras lenguas [rybicki2011deeper; eder2015size].
- Codificadores de estilo entrenados o evaluados con español histórico. LUAR, STAR, StyleDistance y LISA se entrenaron con texto web contemporáneo [riverasoto2021learning; huertastato2024understanding; patel2025styledistance; patel2023learning].

**Pregunta abierta:** ¿Pueden los LLM aproximar el idiolecto de autores hispanocaribeños históricos, con su ortografía de época, su léxico regional y sus registros (epistolar, político, poético), y lo detectan las métricas estilométricas estándar?

## G2. Portabilidad entre modelos y condiciones de condicionamiento

- Los estudios existentes evalúan **un modelo** [mikros2025beyond: GPT-4o; liu2024customizing: LLaMA-2] o varios modelos con **una sola** técnica [bhandarkar2024emulating y wang2025catch: *prompting*/ICL].
- No encontramos una comparación sistemática y reproducible, con los mismos autores y las mismas métricas, de **zero-shot frente a few-shot/ICL frente a style-RAG frente a perfil estilístico estructurado frente a PEFT** entre varias familias de modelos.
- Tampoco encontramos estudios sobre si un **perfil estilístico estructurado** (rasgos explícitos e interpretables, al estilo LISA [patel2023learning] o los rasgos de Biber [reinhart2025llms]) es **portable**: ¿el mismo perfil produce la misma fidelidad en modelos distintos?
- La recuperación de ejemplares del propio autor está probada para personalización general [salemi2024lamp], pero no evaluada con métricas estilométricas (Delta, AV con impostores).

**Pregunta abierta:** ¿Qué condicionamiento transfiere mejor la identidad lingüística entre modelos, y cuánto de la fidelidad depende del modelo frente al método?

## G3. Homogeneización frente a idiolecto

- La homogeneización está documentada en escritura asistida contemporánea [sourati2026shrinking; padmakumar2024does; agarwal2025ai], y los LLM tienen un estilo propio detectable [reinhart2025llms; osullivan2025stylometric; przystalski2026stylometry].
- Mikros observa que incluso las imitaciones con ICL «se solapan» con la salida genérica de GPT [mikros2025beyond].
- **Lo que falta:** medir si la imitación de **varios autores distintos** del mismo contexto cultural converge hacia un estilo común del modelo, es decir, si la distancia entre autores se reduce en el texto generado respecto a los originales. También falta medir si esa convergencia borra marcas regionales caribeñas, en la línea de la «occidentalización» descrita por Agarwal et al. pero aplicada a variedades del español.
- **Métrica propuesta (a validar):** comparar las matrices de distancia Cosine Delta entre autores en originales y generados, y la varianza de MTLD y MATTR [mccarthy2010mtld; covington2010cutting].

## G4. Evaluación

- Las métricas aisladas son poco fiables [krishna2020reformulating; jangra2026evaluating]. Wang et al. proponen un ensamble (AA, AV, *style matching*, detección de IA) [wang2025catch].
- No existe un protocolo validado para **textos históricos**, donde el cambio de dominio respecto al entrenamiento de los codificadores (texto web moderno) puede invalidar las métricas de embeddings [riverasoto2021learning; wegmann2022same].
- **Pregunta abierta:** ¿Coinciden Delta, los embeddings de estilo y los LLM como jueces al evaluar imitaciones de textos del siglo XIX en español?

## G5. Pocos datos por autor

Algunos autores, Duarte en particular, tienen un corpus pequeño. La literatura de pocos recursos [patel2022lowresource; liu2024authorship] usa Reddit, y los mínimos de Eder (2.500–5.000 palabras) [eder2015size] pueden no cumplirse. Es una restricción real que PLIM debe reportar.

---

## Comprobación de originalidad del nombre «PLIM» / «Personal Linguistic Identity Modeling»

Búsquedas realizadas el 2026-11-29:

| Fuente | Consulta | Resultado |
|---|---|---|
| WebSearch | `"Personal Linguistic Identity Modeling"` (frase exacta) | **Sin coincidencias exactas.** Aparecieron trabajos afines sin ese nombre: Zhu y Jurgens 2021 sobre idiolectos (verificado: [zhu2021idiosyncratic]) y un artículo de PrivateNLP 2026 sobre «linguistic identity leakage» (aclanthology.org/2026.privatenlp-main.8; solo visto en resultados de búsqueda, **no verificado**). |
| OpenAlex | `search=Personal Linguistic Identity Modeling` | Sin coincidencias de nombre; solo trabajos generales de identidad lingüística (p. ej. Bucholtz y Hall 2005). |
| OpenAlex | `search=PLIM linguistic identity language model` | Sin coincidencias pertinentes. |
| OpenAlex | `search=PLIM` | **El acrónimo ya está en uso en otros campos:** *Phosphorescence Lifetime Imaging (Microscopy)* (PLIM, microscopía, muchos artículos); *Plant Life Management* (PLiM, ingeniería nuclear, IAEA); *Programmable Logic-in-Memory* (PLiM, arquitectura de computadores, 2016–2017); «PLIM – Eine virtuelle PL/1-Maschine» (1973); BIM/PLIM (gestión del ciclo de vida, 2013); además de la serie infantil «Plim Plim». |
| WebSearch | `PLIM acronym natural language processing model paper` | En el ámbito de la IA: **«CarefulAI: Prompt-LLM Improvement Method (PLIM)»**, un método de validación de prompts listado en el catálogo de técnicas de aseguramiento de IA del gobierno del Reino Unido (gov.uk/ai-assurance-techniques/carefulai-prompt-llm-improvement-method-plim). Es un método de proveedor, no un artículo revisado por pares. |
| Semantic Scholar API | `PLIM language model`, `PLIM stylometry`, `"Personal Linguistic Identity"` | La API devolvió límite de tasa o resultados vacíos; **no concluyente**. |

**Conclusión:** la expansión «Personal Linguistic Identity Modeling» no aparece en la literatura indexada consultada. El acrónimo «PLIM» **sí colisiona**:
- en el mismo ámbito (IA/LLM) con *Prompt-LLM Improvement Method* (CarefulAI);
- fuera de él con *Phosphorescence Lifetime Imaging*, muy citado en biofísica, y con *Plant Life Management* en ingeniería nuclear.

Para facilitar la búsqueda y evitar confusiones, conviene usar siempre la expansión completa en títulos y abstracts, por ejemplo «PLIM (Personal Linguistic Identity Modeling)». Se recomienda repetir la búsqueda en Google Scholar y en Semantic Scholar sin límite de tasa antes de publicar.
