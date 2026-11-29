# Estado del arte: síntesis temática para PLIM

Fecha de verificación: 2026-11-29. Las claves entre corchetes remiten a `references.bib` y a `literature_review.md`. Todas las afirmaciones sobre resultados salen de abstracts o páginas oficiales consultadas ese día. No se leyó ningún texto completo, así que las cifras deben revisarse en los artículos antes de citarlas en una publicación.

---

## 1. De Mosteller y Wallace a Delta: la señal de las palabras funcionales

La atribución estadística de autoría arranca con el trabajo de Mosteller y Wallace sobre los *Federalist Papers* [mosteller1963inference; mosteller1964inference; mosteller1984applied]. Allí ya aparece la idea que sostiene casi toda la estilometría posterior: las palabras funcionales (*an, of, upon*, artículos, preposiciones, conjunciones) tienen tasas de uso estables e independientes del tema, mientras que las palabras de contenido dependen del asunto tratado. Kestemont da a esta práctica una justificación teórica y propone llamar *functors* a estas unidades [kestemont2014function].

Burrows formaliza la medida **Delta**: z-scores sobre las palabras más frecuentes (MFW) y distancia media [burrows2002delta]. Según su abstract, Delta es fiable con textos de más de ~1.500 palabras y sirve para reducir candidatos con ~100 palabras. Rinde peor cuando el texto pertenece a un género atípico del autor o está muy separado en el tiempo. A partir de ahí aparecieron variantes [smith2011improving], y Evert et al. explican por qué funcionan [evert2015towards; evert2017understanding]: **la normalización del vector (implícita en la distancia coseno) es el factor decisivo**, y la información autoral está en el *perfil* de desviaciones de las MFW, no en su magnitud. Hoy la herramienta de referencia en humanidades digitales es el paquete R `stylo` [eder2016stylometry].

Tres advertencias empíricas importan especialmente para PLIM:
- **La lengua importa.** Delta funciona mejor en prosa inglesa y alemana que en lenguas aglutinantes [rybicki2011deeper]. Para el español del siglo XIX no existe una calibración publicada que hayamos verificado.
- **El tamaño importa.** Las muestras mínimas estables van de ~2.500 palabras (prosa latina) a ~5.000 (novelas en la mayoría de lenguas), y el muestreo aleatorio de tipo *bag of words* supera a los pasajes contiguos [eder2015size].
- **Los baselines clásicos siguen siendo fuertes.** En el benchmark Valla, un modelo de n-gramas gana en 5 de 7 tareas de atribución frente a BERT [tyo2022state].

**Revisiones de referencia:** [stamatatos2009survey; juola2008authorship; neal2017surveying; grieve2007quantitative]. Grieve, tras comparar 39 tipos de medidas, recomienda combinar muchas medidas en lugar de confiar en una sola.

## 2. Idiolecto e individualidad lingüística

Coulthard sitúa el idiolecto y la unicidad lingüística en el centro de la identificación forense de autor [coulthard2004author]. Nini propone una *Theory of Linguistic Individuality* de base cognitiva y formalizable con razones de verosimilitud [nini2023theory]. Grant y MacLeod trabajan la identidad lingüística como desempeño, con recursos y restricciones [grant2020online]. Grieve sostiene que la estilometría funciona porque cada autor escribe en un **registro** sutilmente distinto, más que en un dialecto propio [grieve2023register]. Para PLIM esto significa que el registro y el género deben controlarse explícitamente.

En el plano computacional, Zhu y Jurgens aprenden representaciones de idiolectos y concluyen que la variación individual es «distintiva pero consistente» [zhu2021idiosyncratic].

**En español**, Turell aplica el «estilo idiolectal» a un caso forense real. Los marcadores que identifica son gramaticales y concretos: *yo* redundante y el relativo perifrástico *el cual* [turell2011textual]. Es uno de los pocos precedentes de idiolecto operacionalizado en español.

## 3. Verificación de autoría (AV)

El método de **impostores** de Koppel y Winter reduce la atribución a la pregunta «¿escribió la misma persona estos dos textos?». Lo hace mediante submuestreo de rasgos frente a un conjunto de impostores [koppel2014determining]. Las tareas compartidas PAN fijaron protocolos de evaluación. PAN 2020 usó *fanfiction* en inglés con datos a mayor escala [kestemont2020overview]. PAN 2023 evaluó AV entre tipos de discurso distintos, escritos y orales [stamatatos2023overview; verificación parcial]. Esta configuración entre discursos se parece mucho al problema de PLIM, cuyo corpus mezcla cartas, discursos, ensayo y poesía del mismo autor.

## 4. Representaciones neuronales de estilo

- **LUAR** [riverasoto2021learning]: representaciones de autoría a gran escala. La transferencia *zero-shot* entre dominios (Amazon, *fanfiction*, Reddit) funciona en unos casos y no en otros.
- **Contenido frente a estilo**: entrenar con el objetivo de AV puede codificar el tema [wegmann2022same]. Controlar por conversación da representaciones más puras. **StyleDistance** usa paráfrasis sintéticas con 40 rasgos controlados para aumentar la independencia del contenido [patel2025styledistance]. **ContrastDistAA** separa estilo y contenido con aprendizaje contrastivo e información mutua, y además trabaja la atribución a nivel *regional* [hu2024contrastive].
- **STAR** [huertastato2024understanding]: aprendizaje contrastivo supervisado sobre 4,5 M textos de 70.000 autores. Con 8 documentos de 512 tokens alcanza ≥80% de exactitud entre hasta 1.616 autores en Reddit.
- **Interpretabilidad**: los embeddings **LISA** se entrenan con estilometría sintética obtenida mediante *prompting* a LLMs [patel2023learning]. Son un modelo natural para el «perfil estilístico estructurado» de PLIM.

Limitación transversal: todos estos codificadores se entrenaron con texto web contemporáneo, mayoritariamente en inglés. Ninguno de los trabajos verificados evalúa español histórico.

## 5. Transferencia de estilo y generación «a la manera de»

La revisión de Jin et al. cubre más de 100 trabajos neuronales desde 2017 [jin2022deep]. STRAP reformula la transferencia como generación de paráfrasis y muestra que las métricas automáticas habituales pueden manipularse con facilidad [krishna2020reformulating]. Con LLMs, la transferencia *zero-shot* basada solo en instrucciones da resultados prometedores [reif2022recipe]. STEER combina datos generados por *product-of-experts* con aprendizaje por refuerzo y supera a GPT-3 175B con un modelo 226 veces menor [hallinan2023steer].

El escenario de **pocos recursos** está menos estudiado. Patel et al. trabajan con unos 16 posts (~500 palabras) por autor objetivo [patel2022lowresource]. Liu et al. proponen una técnica de ajuste más optimización de políticas [liu2024authorship]. Algunos autores del corpus de PLIM, como Duarte, tienen un corpus pequeño, lo que encaja en este escenario.

## 6. Imitación del estilo de autores concretos con LLMs (núcleo de PLIM)

| Trabajo | Enfoque | Hallazgo (según abstract) |
|---|---|---|
| [bhandarkar2024emulating] | *Prompting*, 12 LLMs | Los LLM *off-the-shelf* no logran emular con eficacia el estilo del autor |
| [liu2024customizing] | LoRA sobre LLaMA-2, 10 autores | Alineación léxica, sintáctica y superficial; falla la memorización de contenido |
| [mikros2025beyond] | GPT-4o, *zero-shot* y ICL; Hemingway y Shelley; 1.000 MFW + coseno + random forest | Capta lo superficial pero no la firma profunda; ICL mejora sin dejar de solaparse con la salida genérica de GPT |
| [wang2025catch] | ICL, >400 autores, >40.000 generaciones por modelo; ensamble AA+AV+*style matching*+detección de IA | Bien en formatos estructurados (noticias, email), mal en registros informales |
| [jangra2026evaluating] | Metaevaluación de métricas (BLEU, embeddings, LLM como juez) | Los ensambles de métricas diversas superan a cualquier evaluador único |

La literatura coincide en que los LLM actuales **aproximan** el estilo superficial pero **no reproducen** la firma estilométrica profunda, ni siquiera con ICL o PEFT. La evaluación fiable exige **ensambles de métricas**. Los LLM también pueden actuar como analistas de autoría *zero-shot* y explicar sus decisiones [huang2024can], aunque su uso como jueces requiere cautela [jangra2026evaluating].

## 7. Personalización y recuperación (style-RAG)

LaMP establece un benchmark de personalización y muestra que **recuperar elementos del perfil del usuario** mejora la personalización, tanto en *zero-shot* como con *fine-tuning* [salemi2024lamp]. La arquitectura RAG original recupera conocimiento, no estilo [lewis2020retrieval]. LoRA es la técnica paramétrica de referencia [hu2021lora].

No encontramos ningún trabajo verificado que evalúe la **recuperación de pasajes del propio autor como ejemplares de estilo** con una métrica estilométrica como Delta o AV, y menos aún para autores históricos. Ese es el espacio de la condición style-RAG de PLIM.

## 8. Homogeneización lingüística y «acento» de los LLMs

- Sourati et al. (Nature Human Behaviour, 2026) estudian siete datasets y más de 880.000 textos [sourati2026shrinking]. Los LLM reducen un **21–50%** la varianza de la complejidad de escritura y eliminan señales de género, edad, ideología y valores morales.
- Co-escribir con InstructGPT, pero no con GPT-3 base, reduce la diversidad léxica y de contenido [padmakumar2024does]. RLHF y SFT afectan a la diversidad de salida [kirk2024understanding].
- Las sugerencias de IA llevan a participantes indios hacia **estilos occidentales** [agarwal2025ai]. Es el precedente más directo del riesgo cultural para autores caribeños.
- Con los rasgos de Biber, los LLM difieren sistemáticamente de los humanos y entre sí, y la diferencia es mayor en modelos *instruction-tuned* que en modelos base [reinhart2025llms].
- La estilometría con Delta y clustering distingue textos humanos de textos de LLM en escritura creativa [osullivan2025stylometric] y en muestras cortas [przystalski2026stylometry].

**Métricas de diversidad léxica**: MTLD [mccarthy2010mtld] y MATTR [covington2010cutting]. Ambas son robustas a la longitud del texto.

## 9. Estilometría y PLN en español

El trabajo verificado se concentra en el **Siglo de Oro** y la Edad Media peninsular:
- Delta aplicado a *La conquista de Jerusalén* [calvotello2018conquest].
- El proyecto ETSO confirma la autoría de 333 de 342 comedias de Lope, un 97,36% [vegagarcialuengos2021comedias].
- Robustez ante corrupción textual [cuellar2026indignity; parcial].
- Estilometría sobre transcripciones medievales [fradejas2019estilometria; parcial].
- *Rolling stylometry* sobre poesía de Herrera [hernandezlorenzo2019herrera; parcial].

En modelos de lenguaje, BETO ofrece un BERT monolingüe en español contemporáneo [canete2020spanish]. **No encontramos trabajos verificados de estilometría o modelado de estilo con LLMs sobre autores dominicanos o caribeños del siglo XIX.** La búsqueda en OpenAlex con «stylometry Dominican Republic authorship» no devolvió nada pertinente.

## 10. Implicaciones metodológicas para PLIM

1. **Métrica principal**: Cosine Delta con normalización L2 sobre MFW [evert2017understanding], calibrando el número de MFW para el español [rybicki2011deeper].
2. **Longitud mínima**: evaluar muestras de ≥2.500–5.000 palabras o agregar generaciones, y usar muestreo aleatorio [eder2015size].
3. **Ensamble de evaluación**: Delta, AV con impostores, embeddings de estilo independientes del contenido (LUAR, STAR, StyleDistance) y detección de IA [koppel2014determining; wang2025catch; jangra2026evaluating].
4. **Control de registro y género**: comparar dentro del mismo género (poesía con poesía, epistolario con epistolario) [grieve2023register; burrows2002delta].
5. **Homogeneización**: medir MTLD y MATTR y la varianza entre autores de textos generados frente a originales, y comparar modelos base con modelos *instruct* [sourati2026shrinking; padmakumar2024does; reinhart2025llms].
6. **Baselines fuertes**: n-gramas de caracteres y Delta clásico [tyo2022state].
