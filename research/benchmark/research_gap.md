# Brecha que aborda el PLIM Failure Benchmark

Fecha de verificación: 2026-11-29. Este documento se basa en los trabajos de `state_of_the_art.md` y `related_benchmarks.csv`. Cuando dice «no identificado» quiere decir que el elemento no apareció en las búsquedas descritas al final, no que se haya demostrado su ausencia. **No se afirma que PLIM sea el primer benchmark de su tipo.** La literatura de 2025-2026 crece deprisa, y hay preprints muy próximos (por ejemplo, Gupta & Ishihara, 2026-11-04) que se publicaron pocas semanas antes de esta revisión.

---

## B1. Fallos tipificados frente a puntuaciones agregadas de imitación

**Lo que existe.** Los trabajos de imitación revisados dan puntuaciones de fidelidad: atribución, verificación, distancia de *embeddings*, preferencias de lectores [wang2025catch; gupta2026how; chakrabarty2025readers; bhandarkar2024emulating; mikros2025beyond; dinu2025analyzing]. Algunos describen modos de fallo concretos. Gupta & Ishihara documentan copia de frases de las muestras y preferencias léxicas propias de cada modelo; Chakrabarty et al. hablan de rarezas detectables en la salida por ICL. En evaluación general de NLP sí hay marcos orientados a fallos, como CheckList, Contrast Sets o PromptRobust [ribeiro2020beyond; gardner2020evaluating; zhu2023promptrobust].

**Lo que no se identificó.** Una taxonomía explícita y operacionalizada de fallos de preservación de la identidad lingüística de un autor, del tipo de F01–F21, con un test o una señal para cada código y con tasas de fallo por código, modelo y condición de *prompting*. Los marcos de fallos que existen se aplican a clasificación o a tareas con respuesta correcta, no a la fidelidad idiolectal de una generación abierta.

**Qué aporta PLIM.** Trasladar la lógica de CheckList (capacidad × tipo de prueba, con pruebas INV y DIR) a códigos de fallo de identidad lingüística, de modo que lo que se informe sea *qué* se pierde y no solo *cuánto*.

## B2. Español histórico caribeño y dominicano como objeto de imitación

**Lo que existe.** Benchmarks de rendimiento en español y lenguas ibéricas [grandury2025la; gonzalez2026iberbench]. Pruebas de **reconocimiento** de variedades, antillana y caribeña continental incluidas [mayorrocher2025same], y de léxico geográfico [kawasaki2026evaluating]. Recursos y clasificación sobre prensa latinoamericana del siglo XIX [manriquegomez2024historical; cohen2025historical]. Estudios de imitación o pastiche en otras lenguas y épocas: rumano del siglo XX [dinu2025analyzing], francés literario [icard2026measuring], árabe con dialectos [hamed2026benchmarking] y novelistas ingleses del siglo XIX con ajuste fino [rezaei2025generation].

**Lo que no se identificó.** Ningún benchmark ni estudio de **generación** que evalúe si un LLM, solo con *prompting*, preserva el estilo de autores hispanocaribeños de los siglos XIX y XX. Esto confirma y amplía la brecha G1 de `research/research_gap.md`.

**Qué aporta PLIM.** Unidades de evaluación ancladas en autores concretos (Balaguer, Bosch, Hostos, Duarte, Salomé Ureña, Penson), con su género y su época, y códigos específicos para lo histórico, lo cultural y lo regional (F06, F07, F01).

## B3. Ortografía de época y mediación editorial como fuentes de fallo

**Lo que existe.** El corpus Historical Ink usa un LLM para corregir OCR y detectar formas superficiales [manriquegomez2024historical]. IFEval verifica restricciones formales en general [zhou2023instruction].

**Lo que no se identificó.** Una evaluación que trate la **modernización ortográfica** (F17) y la **normalización editorial** (F18) como fallos del modelo al imitar, separándolos de las variantes que introducen las ediciones modernas de los textos fuente. Ninguno de los trabajos revisados distingue la ortografía del autor de la de su editor.

**Qué aporta PLIM.** Usar los metadatos de edición del corpus (`datasets/manifests/documents.jsonl`) para separar ortografía autorial y editorial, junto con verificadores deterministas al estilo de IFEval aplicados a rasgos de época.

## B4. Interferencia del estilo del modelo dentro de la tarea de imitación

**Lo que existe.** Se ha mostrado que los LLMs tienen firmas reconocibles [sun2025idiosyncrasies; rudnicka2026beyond; massaro2026literary], que tienden a homogeneizar [sourati2026shrinking; padmakumar2024does; kirk2024understanding; agarwal2025ai; zhang2025noveltybench; jiang2025artificial] y que hay tareas de detección de texto humano frente a texto de máquina [bevendorff2024voightkampff; bevendorff2025overview]. Gupta & Ishihara observan que las generaciones quedan separadas de los textos del autor en el espacio de *embeddings* y lo atribuyen a preferencias léxicas propias de cada modelo.

**Lo que no se identificó.** Una medida estandarizada, en un benchmark de imitación de autor, que separe cuánto de la desviación respecto al autor se explica por la firma del modelo (F21) frente a la homogeneización genérica (F09) o a los estereotipos del autor (F10). Por ejemplo, un clasificador de modelo de origen aplicado a las imitaciones, contrastado con una línea base sin instrucción de estilo.

## B5. Memorización de autores de dominio público frente a imitación

**Lo que existe.** *Probes* de memorización de libros [chang2023speak], memorización verbatim [carlini2023quantifying], la cadena *canary* de BIG-bench [srivastava2023beyond], la detección de copia en imitación [gupta2026how] y la similitud estilística más allá de la copia literal [scharrenberg2026probing].

**Lo que no se identificó.** Un protocolo que, dentro de la misma evaluación de imitación, separe la reproducción de pasajes memorizados de autores de dominio público (F11) de la generalización estilística, y que informe la fidelidad con y sin los fragmentos solapados. Es un problema serio en PLIM porque sus autores son de dominio público y probablemente circulan mucho en la web.

## B6. Estabilidad entre generaciones, modelos, contextos y géneros

**Lo que existe.** HELM compara muchos modelos en condiciones homogéneas [liang2023holistic]. FormatSpread y PromptBench miden la sensibilidad al formato y a las perturbaciones [sclar2024quantifying; zhu2024promptbench]. Artificial Hivemind distingue la homogeneidad dentro de un modelo de la homogeneidad entre modelos [jiang2025artificial]. AVShift mide la verificación de autoría ante cambios de género y tiempo en alemán [kiefer2026when].

**Lo que no se identificó.** La combinación de estos ejes aplicada a la **fidelidad de imitación de un autor concreto**: varias muestras por *prompt* (F12), varias familias y versiones de modelo (F13), variantes de consigna (F14), conflicto entre la instrucción de estilo y otras (F15) y cambio de género (F16), todo con las mismas métricas de identidad lingüística. Esto amplía la brecha G2 de `research/research_gap.md`.

## B7. Validez de las métricas de estilo en español histórico

**Lo que existe.** Validación multilingüe de métricas de transferencia de formalidad, sin español [briakou2021evaluating]. Revisión de protocolos humanos [briakou2021review]. Críticas a las métricas de personalización por estilo [jangra2026evaluating]. Sesgos de los jueces LLM [zheng2023judging]. Marcos de calibración [guo2017calibration; kadavath2022language]. Validación de codificadores de estilo con STEL, en inglés contemporáneo [wegmann2021stel].

**Lo que no se identificó.** Una validación de codificadores de estilo (LUAR, STAR, StyleDistance, LISA) y de jueces LLM con español del siglo XIX, ni dimensiones STEL para rasgos de época. Sin ella, un «fallo» detectado puede ser en realidad un fallo de la métrica (F19).

**Qué aporta PLIM.** Tratar el fallo de evaluación como un código más de la taxonomía, que se informa por separado y se valida con juicio humano estratificado (lectores expertos y no expertos, como sugieren los resultados de Chakrabarty et al.).

## B8. Dimensiones discursivas y pragmáticas

No se identificó ningún benchmark de imitación que evalúe por separado la organización discursiva (F04) o los rasgos pragmáticos (F05) del autor, como la ironía, la cortesía epistolar o la apelación política. Lo más cercano es la clasificación de ironía en prensa histórica [cohen2025historical].

---

## Detalle de las búsquedas (2026-11-29)

- **API de arXiv** (`export.arxiv.org/api/query`, ordenado por relevancia, 15 resultados por consulta): `ti:"style imitation" AND abs:LLM`; `abs:"author style" AND abs:imitat* AND abs:benchmark`; `abs:idiolect AND abs:"language model"`; `abs:"authorial style" AND abs:"large language model"`; `ti:"writing style" AND ti:benchmark`; `abs:"literary style" AND abs:imitat* AND abs:LLM`; `abs:"historical Spanish" AND abs:"language model"`; `ti:Spanish AND ti:benchmark AND abs:LLM`; `abs:stylometr* AND abs:"style imitation"`; `ti:pastiche OR (abs:pastiche AND abs:LLM)`; `abs:"imitate" AND abs:"authors" AND abs:style AND abs:stylometr*`; `ti:"in the style of" AND abs:LLM`; `abs:"style imitation" AND abs:"language models"`; `abs:"authorship style transfer" AND abs:LLM`; `ti:"copyrighted books" AND abs:style`; `abs:"literary style" AND abs:"language models" AND abs:author`; `abs:homogeniz* AND abs:style AND abs:LLM AND abs:benchmark`; `abs:"style consistency" AND abs:LLM AND abs:generation`; `abs:"low-resource" AND abs:"historical" AND abs:"text generation" AND abs:Spanish`.
- **Búsqueda web:** «aclanthology LLM imitate author literary style evaluation benchmark 2025»; «Spanish LLM evaluation benchmark leaderboard IberoBench "La Leaderboard" aclanthology»; «benchmark LLM generation historical Spanish 19th century texts dialect Caribbean Spanish evaluation».
- **OpenAlex** (búsqueda por título): HELM, PromptBench, PersonalLLM, LongLaMP, NoveltyBench, Carlini 2023, Kaushik 2020, Guo 2017, PAN 2024 y 2025, Blog Authorship Corpus, IberBench y BIG-bench.
- **Crossref** (`query.bibliographic`): Persona-Augmented Benchmarking.
- **Lo que no cubrieron:** la búsqueda en ACL Anthology se hizo con un buscador web general y no con el índice completo de la Anthology. No se consultaron Google Scholar, DBLP ni las actas de SEPLN o IberLEF número a número. Tampoco se buscó en español con términos como «imitación de estilo» o «estilometría» junto a «modelos de lenguaje». Una búsqueda en esas fuentes podría encontrar trabajos próximos que aquí no aparecen.
