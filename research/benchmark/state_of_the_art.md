# Estado del arte para el PLIM Failure Benchmark

Fecha de verificación: 2026-11-29. Complementa `research/literature_review.md` y `research/state_of_the_art.md`; aquí el foco son los **benchmarks y marcos de evaluación** de los que el PLIM Failure Benchmark puede tomar diseño, métricas o código. La ficha de cada trabajo está en `related_benchmarks.csv` y las referencias en `references.bib` (mismo directorio).

## Alcance y método

- **Qué se buscó.** Marcos holísticos de evaluación de LLMs, pruebas de comportamiento y contrafactuales, sensibilidad al *prompt*, evaluación de transferencia de estilo, personalización, autoría y representaciones de estilo, imitación de autores con LLMs, homogeneización, memorización, LLM como juez, calibración y evaluación en español o en lengua histórica.
- **Fuentes en vivo.** API de Crossref y negociación de contenido BibTeX en `doi.org`, DataCite (Zenodo, UCI), API de arXiv, OpenAlex, Semantic Scholar (solo abstracts), páginas de ACL Anthology, JMLR, PMLR y CEUR-WS, API de GitHub (licencia, *releases*, estado archivado), PyPI y la API de Hugging Face (licencia declarada en la ficha del modelo o del dataset).
- **Entradas reutilizadas.** Las que ya estaban en `research/references.bib` se copiaron tal cual y no se volvieron a verificar; en el CSV figuran como `copied from research/references.bib`.
- **Límites.** Se leyeron abstracts y páginas de metadatos, no textos completos. Cuando una métrica o un detalle no aparecía en esas fuentes, el CSV dice «not extracted». Para la venue de los preprints, lo que dice el comentario de arXiv se trata como información del autor, no como verificación independiente, salvo que OpenAlex, JMLR, PMLR o CEUR la confirmen.
- **Licencias.** El código de PLIM se publica con Apache-2.0 y la documentación con CC BY 4.0 (`LICENSE`, `LICENSE-docs`). Abajo se indica, para cada recurso, si su licencia permite incorporar código o datos en esas condiciones. Es un análisis de compatibilidad, no asesoría jurídica. Criterio aplicado: MIT y Apache-2.0 pueden incorporarse en código Apache-2.0 conservando los avisos de copyright y licencia (y el `NOTICE` en el caso de Apache-2.0); CC BY 4.0 es compatible con documentación CC BY 4.0 si se atribuye; CC BY-NC-SA 4.0 no es compatible con una redistribución bajo Apache-2.0 o CC BY 4.0; un repositorio sin licencia se trata como «todos los derechos reservados».

La numeración F01–F21 sigue la taxonomía de fallos del benchmark: F01 léxico, F02 sintáctico, F03 retórico, F04 discursivo, F05 pragmático, F06 cultural, F07 histórico, F08 preservación semántica, F09 homogeneización, F10 estereotipación del autor, F11 memorización, F12 inconsistencia entre generaciones, F13 portabilidad entre modelos, F14 sensibilidad al contexto, F15 conflicto de instrucciones, F16 confusión de género, F17 sesgo ortográfico, F18 sesgo editorial, F19 fallo de evaluación, F20 entrelazamiento contenido-estilo, F21 interferencia del estilo del modelo.

---

## 1. Marcos holísticos y arneses de evaluación

### HELM — Holistic Evaluation of Language Models [liang2023holistic; bommasani2023holistic]
- **Tipo:** *peer-reviewed* (TMLR 2023, según el `journal_ref` de arXiv y el registro de OpenAlex; resumen breve en *Annals of the NYAS*, DOI verificado en Crossref).
- **Qué mide:** según el abstract, siete métricas (exactitud, calibración, robustez, equidad, sesgo, toxicidad y eficiencia) en 16 escenarios centrales, más 7 evaluaciones dirigidas sobre 26 escenarios.
- **Unidad de análisis:** escenario × métrica × modelo, con las predicciones guardadas por instancia.
- **Cómo trata los fallos:** de forma parcial. Mide robustez con perturbaciones y deja escritos los escenarios que faltan o están infrarrepresentados; el abstract cita como ejemplo los dialectos del inglés desatendidos. No clasifica los fallos por tipo.
- **Qué puede reutilizar PLIM:** la matriz escenario × métrica × modelo, la costumbre de declarar qué queda fuera y el registro por instancia. Para F13 y F14 es el modelo de cómo comparar muchos modelos en condiciones idénticas.
- **Implementación:** `stanford-crfm/helm`, Apache-2.0, última *release* v0.5.16 (2026-04-30; PyPI `crfm-helm` 0.5.16). **Compatible** con Apache-2.0.

### BIG-bench [srivastava2023beyond] y BIG-Bench Hard [suzgun2023challenging]
- **Tipo:** BIG-bench, *peer-reviewed* (TMLR; OpenReview `uyTL5Bvosj` según arXiv). BBH, *peer-reviewed* (Findings of ACL 2023, pp. 13003-13051).
- **Qué miden:** BIG-bench reúne 204 tareas aportadas por 450 autores, pensadas para quedar fuera del alcance de los modelos de entonces. BBH toma un subconjunto difícil y compara la respuesta directa con *chain-of-thought*.
- **Unidad:** tarea × tamaño del modelo (BIG-bench); tarea × condición de *prompting* (BBH).
- **Métricas:** propias de cada tarea (exact match, exactitud en opción múltiple) y puntuaciones agregadas.
- **Fallos:** parcial; la estructura es de capacidades, no de fallos.
- **Qué puede reutilizar PLIM:** (a) el esquema declarativo de tarea; (b) la **cadena *canary*** que lleva cada fichero de tarea para detectar fugas a los datos de entrenamiento, según el README del repositorio. Es una práctica que PLIM puede adoptar en sus ítems y textos retenidos (F11). (c) De BBH, tratar la estrategia de *prompting* como factor experimental controlado (F14).
- **Implementación:** `google/BIG-bench`, Apache-2.0, archivado y sin *releases*. `suzgunmirac/BIG-Bench-Hard`, MIT, sin *releases*. Los dos son **compatibles**.

### LM Evaluation Harness (EleutherAI) [sutawika2026lmeval]
- **Tipo:** software. DOI conceptual de Zenodo 10.5281/zenodo.5371628; la versión v0.4.13 tiene su propio DOI, 10.5281/zenodo.22214970.
- **Qué mide:** es un arnés genérico que ejecuta tareas configuradas en YAML sobre distintos *backends* de modelo.
- **Unidad:** tarea × modelo; registra las muestras.
- **Fallos:** no los analiza; se limita a puntuar.
- **Qué puede reutilizar PLIM:** el formato de configuración de tareas y la abstracción de *backends*, en los subtests de PLIM que se puedan puntuar instancia por instancia (por ejemplo, los *probes* de memorización o los ítems de verificación léxica).
- **Implementación:** MIT, según la API de GitHub y el `rightsList` de DataCite. Última versión v0.4.13 (2026-08-31; PyPI `lm-eval` 0.4.13). **Compatible.**

## 2. Pruebas de comportamiento y contrafactuales

### CheckList [ribeiro2020beyond]
- **Tipo:** *peer-reviewed*, ACL 2020, pp. 4902-4912. La ficha de ACL Anthology le asigna el premio *Best Overall Paper* (dato obtenido con búsqueda web; los metadatos son de Crossref).
- **Qué mide:** el comportamiento de un modelo NLP organizado en una matriz de capacidades lingüísticas × tipos de prueba.
- **Unidad:** casos de prueba generados con plantillas y agrupados por capacidad y tipo.
- **Métricas:** tasa de fallo por prueba en los tres tipos: MFT (funcionalidad mínima), INV (invariancia) y DIR (expectativa direccional).
- **Fallos:** **sí**. De los trabajos revisados, es el antecedente metodológico más directo de un benchmark de fallos.
- **Qué puede reutilizar PLIM:** la matriz capacidad × tipo de prueba, trasladada a código de fallo × tipo de prueba. Un ejemplo de INV para F20: si se cambia el tema, el perfil estilístico no debería cambiar. Un ejemplo de DIR para F17: si se pide ortografía de época, la proporción de formas modernizadas debería bajar.
- **Implementación:** `marcotcr/checklist`, MIT, sin *releases* en GitHub (PyPI `checklist` 0.0.11). **Compatible.**

### Contrast Sets [gardner2020evaluating] y datos contrafactuales [kaushik2020learning]
- **Tipo:** los dos *peer-reviewed* (Findings of EMNLP 2020; ICLR 2020, según el comentario de arXiv y OpenAlex).
- **Qué miden:** el primero, las fronteras de decisión locales mediante ediciones mínimas hechas por expertos; el segundo, la dependencia de rasgos espurios mediante revisiones humanas mínimas que cambian la etiqueta.
- **Unidad:** la instancia original junto con su variante editada.
- **Fallos:** sí en el primero y parcial en el segundo.
- **Qué puede reutilizar PLIM:** pares mínimos de dos clases, con el mismo contenido y otro estilo o con el mismo estilo y otro contenido, para separar F08 (preservación semántica) de F20 (entrelazamiento contenido-estilo).
- **Implementación:** licencias no comprobadas. Solo se reutiliza el protocolo.

## 3. Sensibilidad al *prompt*, instrucciones y estilo de la entrada

### PromptBench [zhu2024promptbench] y PromptRobust [zhu2023promptrobust]
- **Tipo:** PromptBench es *peer-reviewed* (JMLR 25(254):1-22, 2024, comprobado en la página de JMLR). PromptRobust es un trabajo aparte y figura como preprint (informe técnico).
- **Qué miden:** PromptBench es una biblioteca para construir *prompts*, aplicar ataques adversarios y usar protocolos de evaluación dinámica. PromptRobust mide la robustez ante 4.788 *prompts* adversarios con ataques de carácter, palabra, oración y semántica, en 8 tareas y 13 datasets.
- **Unidad:** *prompt* (limpio o perturbado) × dataset × modelo.
- **Métricas:** caída de rendimiento bajo ataque.
- **Fallos:** sí en PromptRobust y parcial en PromptBench.
- **Qué puede reutilizar PLIM:** los niveles de perturbación aplicados a las instrucciones de estilo, para medir si una paráfrasis inocua de la consigna cambia la fidelidad (F14) o si las instrucciones compiten entre sí (F15).
- **Implementación:** el repositorio `microsoft/promptbench` redirige a `microsoftarchive/promptbench`, con licencia MIT y **archivado**; PyPI `promptbench` 0.0.4. Es **compatible**, pero ya no se mantiene.

### FormatSpread [sclar2024quantifying]
- **Tipo:** *peer-reviewed* (ICLR 2024, según el comentario de arXiv).
- **Qué mide:** la sensibilidad a cambios de formato del *prompt* que no alteran su significado. Los autores informan diferencias de hasta 76 puntos de exactitud con LLaMA-2-13B y recomiendan dar un **rango** de resultados sobre formatos plausibles en lugar de una sola cifra.
- **Qué puede reutilizar PLIM:** informar la fidelidad estilística como una distribución sobre variantes de formato, lo que concierne a F14 y a F12.

### IFEval [zhou2023instruction]
- **Tipo:** preprint.
- **Qué mide:** el seguimiento de unas 500 instrucciones de 25 tipos verificables automáticamente.
- **Qué puede reutilizar PLIM:** verificadores deterministas de restricciones duras, como «conserva la ortografía de la fuente» o «no uses léxico posterior a 1900», para detectar el conflicto entre una consigna de estilo y otras instrucciones (F15, F17).
- **Implementación:** directorio `instruction_following_eval` del monorepo `google-research/google-research`, Apache-2.0. **Compatible.**

### Persona-Augmented Benchmarking [truong2025persona]
- **Tipo:** *peer-reviewed* (EMNLP 2025, pp. 22687-22720).
- **Qué mide:** cuánto varía la evaluación de un LLM cuando los *prompts* se reescriben en estilos diversos mediante personas.
- **Relación con PLIM:** mira el problema desde el otro extremo. Allí el estilo de la **entrada** es una variable molesta; en PLIM el objeto de estudio es el estilo de la **salida**. Su método de reescritura sirve para variar el estilo de la consigna (F14).

## 4. Evaluación de transferencia de estilo

### Mir et al. 2019 [mir2019evaluating]
- **Tipo:** *peer-reviewed* (NAACL-HLT 2019, pp. 495-504).
- **Qué mide:** tres ejes de la transferencia de estilo: intensidad de la transferencia, preservación del contenido (con las palabras de estilo enmascaradas) y naturalidad. Compara las métricas automáticas con juicios humanos.
- **Unidad:** el par entrada-salida.
- **Fallos:** no los tipifica.
- **Qué puede reutilizar PLIM:** la separación en ejes, que corresponde a fidelidad de estilo frente a preservación semántica (F08) y a la idea de enmascarar el estilo antes de comparar contenido (F20).
- **Implementación:** `passeul/style-transfer-model-evaluation` no tiene licencia detectada, así que **no** se debe copiar el código; hay que reimplementarlo.

### Briakou et al. 2021 [briakou2021evaluating; briakou2021review]
- **Tipo:** los dos *peer-reviewed* (EMNLP 2021; GEM 2021).
- **Qué miden:** el primero valida métricas automáticas de transferencia de formalidad en portugués de Brasil, francés e italiano frente a juicios humanos, y según su abstract es la primera evaluación multilingüe de métricas en este campo. El segundo revisa la evaluación humana en 97 artículos de transferencia de estilo y concluye que los protocolos están infraespecificados y sin estandarizar.
- **Qué puede reutilizar PLIM:** (a) validar cada métrica en español contra juicio humano antes de usarla para declarar un fallo; (b) documentar el protocolo humano con todo lo que la revisión echó en falta. Las dos cosas tocan F19.

### Krishna et al. 2020 [krishna2020reformulating], Jin et al. 2022 [jin2022deep], Reif et al. 2022 [reif2022recipe]
- STRAP plantea la transferencia de estilo como paráfrasis y critica la práctica de evaluación del momento. Su repositorio `martiansideofthemoon/style-transfer-paraphrase` tiene licencia MIT y es **compatible**. La normalización por paráfrasis puede servir como línea base de control de contenido (F20).
- La revisión de Jin et al. y la receta de *prompting* de Reif et al. dan contexto sobre la transferencia de estilo con LLMs sin ajuste fino, que es la condición que estudia PLIM.

### Jangra et al. 2026 [jangra2026evaluating]
- **Tipo:** *peer-reviewed* (EMNLP 2026). Examina BLEU, *embeddings* y LLM-as-judge en la generación personalizada por estilo y encuentra que los ensambles de métricas superan a los evaluadores únicos. Respalda el diseño multimétrica de PLIM y la cautela con un evaluador único (F19).

## 5. Benchmarks de personalización

### LaMP [salemi2024lamp] y LongLaMP [kumar2024longlamp]
- **Tipo:** LaMP es *peer-reviewed* (ACL 2024). LongLaMP es un preprint; no se encontró versión arbitrada en OpenAlex.
- **Qué miden:** LaMP tiene 7 tareas condicionadas por el perfil del usuario, 3 de clasificación y 4 de generación, con recuperación desde el perfil. LongLaMP evalúa la generación personalizada de textos largos.
- **Unidad:** usuario × instancia de tarea.
- **Métricas:** propias de cada tarea (exactitud, ROUGE en LaMP); las de LongLaMP no se extrajeron.
- **Fallos:** no los analizan. Miden la utilidad personalizada, no la preservación de una identidad lingüística.
- **Licencias:** **LaMP es CC BY-NC-SA 4.0**, según el fichero de licencia y el README, y sus datasets heredan las licencias de origen. **No es compatible** con redistribuir su código o sus datos dentro de PLIM; se puede citar y reimplementar la idea de condicionar con ejemplares recuperados. LongLaMP no tiene licencia en el repositorio ni en la ficha de Hugging Face, así que no debe redistribuirse.

### PersonalLLM [zollo2025personalllm]
- **Tipo:** *peer-reviewed* (ICLR 2025, según OpenAlex).
- **Qué mide:** la adaptación a preferencias latentes heterogéneas, con usuarios simulados a partir de modelos de recompensa. El abstract observa que el *persona-prompting* basado en atributos produce preferencias más homogéneas que las humanas.
- **Relación con PLIM:** es un indicio de que las consignas de persona o autor tienden a colapsar la variación (F09, F10).
- **Licencias:** el código es Apache-2.0 y el dataset de Hugging Face es CC BY 4.0. **Compatible.**

### Malik et al. 2024 [malik2024empirical]
- *Peer-reviewed* (EMNLP 2024), pero de este trabajo solo se verificaron los metadatos porque no se pudo recuperar el abstract. Por su título (estilos de escritura de LLMs con persona asignada) podría ser pertinente para F10. Se marca como pendiente de lectura.

## 6. Autoría y representaciones de estilo

### Tareas compartidas PAN [kestemont2020overview; bevendorff2024voightkampff; ayele2024overview; bevendorff2025overview]
- **Tipo:** *peer-reviewed* (CEUR-WS y LNCS).
- **Qué miden:** verificación de autoría entre dominios (2020) y, desde 2024, la tarea «Voight-Kampff», que consiste en distinguir texto humano de texto generado (CEUR Vol-3740, pp. 2486-2506). Incluyen además análisis de estilo con varios autores.
- **Unidad:** par de textos.
- **Fallos:** parcial; hay resultados por equipo y por subconjunto.
- **Qué puede reutilizar PLIM:** la **evaluación ciega con datos retenidos por los organizadores** (plataforma TIRA), que sirve de modelo para los textos *held-out* de PLIM; la verificación entre dominios como prueba de cambio de género (F16); y la discriminación entre texto humano y LLM como señal de F21.

### Datasets clásicos: Reuter_50_50 / CCAT50 [liu2006reuter] y Blog Authorship Corpus
- **Reuter_50_50** (UCI, DOI de DataCite 10.24432/C5DS42) tiene licencia **CC BY 4.0** según la página de UCI. Sirve para una comprobación rápida del *pipeline* de atribución, pero está en inglés y es periodismo contemporáneo. Que «CCAT50» y Reuter_50_50 sean el mismo recurso es la denominación habitual en la literatura de atribución; no se volvió a verificar.
- **Blog Authorship Corpus** (Schler et al.): solo está **parcialmente verificado**. OpenAlex lo registra sin DOI y con año y venue que no cuadran, y la ficha de Hugging Face declara licencia «unknown». Queda fuera de `references.bib` y no debe redistribuirse.

### Valla [tyo2022state] y AVShift [kiefer2026when]
- Valla (preprint) estandariza conjuntos de datos y métricas de atribución y verificación.
- AVShift (preprint, 2026) es un benchmark alemán de verificación de autoría con cambios controlados de género, de tiempo (21 años) y de «era IA», sobre más de 150.000 pares. Según el abstract, la **deriva temporal** es uno de los factores que más degradan la verificación. De los trabajos revisados, es el más próximo al problema de estabilidad del estilo entre géneros y épocas que PLIM afronta en español histórico (F07, F16).

### STEL [wegmann2021stel] y representaciones de estilo [wegmann2022same; riverasoto2021learning; huertastato2024understanding; patel2025styledistance; patel2023learning]
- **STEL** (*peer-reviewed*, EMNLP 2021) evalúa con control de contenido si una medida distingue el estilo de dos oraciones. Cubre las dimensiones formal/informal y simple/complejo, y los rasgos contracción y sustitución de números.
- **Qué puede reutilizar PLIM:** el **formato de tarea de STEL** para crear dimensiones propias del español histórico, como la ortografía de época o el léxico regional, y validar con ellas los codificadores de estilo antes de usarlos como jueces (F17, F19, F20).
- **Licencias:** el `LICENSE` de `nlpsoc/STEL` contiene el texto MIT (la API de GitHub devuelve NOASSERTION), pero los datos de formalidad requieren permiso de Yahoo (GYAFC) y **no se pueden redistribuir**. `nlpsoc/Style-Embeddings` (Wegmann 2022) es MIT. LUAR (`LLNL/LUAR`) es Apache-2.0, igual que su modelo en Hugging Face. StyleDistance declara MIT en Hugging Face. **STAR** (`AIDA-UPM/star`) no declara licencia en su ficha, así que puede usarse para evaluación local, pero sus pesos no deben redistribuirse.
- **Advertencia ya registrada en `research/research_gap.md`:** estos codificadores se entrenaron con texto web contemporáneo y casi todo en inglés. Que funcionen con español del siglo XIX no está demostrado.
- Huang et al. 2024 [huang2024can] estudian a los LLMs como analistas de autoría; es relevante si PLIM usa un LLM como atribuidor (F19).

## 7. Imitación del estilo de un autor con LLMs (trabajos más cercanos)

| Trabajo | Tipo | Lengua y época | Condición | Evaluación | Fallos tipificados |
|---|---|---|---|---|---|
| Wang et al. 2025 [wang2025catch] | *peer-reviewed* (Findings EMNLP) | inglés, contemporáneo, más de 400 autores | *prompting*/ICL | atribución, verificación, *style matching*, detección de IA | parcial (por dominio) |
| Gupta & Ishihara 2026 [gupta2026how] | preprint | inglés, reseñas de producto | ICL simple y guiado con estilometría, 6 LLMs | distancia coseno al entrenamiento, solapamiento, análisis factorial | sí: copia y preferencias léxicas propias de cada modelo |
| Chakrabarty et al. 2025 [chakrabarty2025readers] | preprint | inglés literario, 50 autores | ICL frente a *fine-tuning* | preferencias ciegas de lectores expertos y legos, detectores | parcial |
| Bhandarkar et al. 2024 [bhandarkar2024emulating] | *peer-reviewed* (PERSONALIZE) | inglés | *prompting* | medidas de autoría | parcial |
| Mikros 2025 [mikros2025beyond] | *peer-reviewed* (DSH) | inglés literario | GPT-4o | estilometría | parcial |
| Dinu et al. 2025 [dinu2025analyzing] | *peer-reviewed* (NLP4DH) | rumano del siglo XX, corpus arcaico pequeño | continuación de una novela inacabada | similitud, estilometría, *clustering*, atribución, análisis manual | parcial |
| Icard et al. 2026 [icard2026measuring] | *peer-reviewed* (NLP4DH) | francés literario | reescritura por LLM | dispersión de *embeddings* | parcial |
| Hamed et al. 2026 [hamed2026benchmarking] | *peer-reviewed* (LREC) | árabe estándar y dialectal | LLM que reconoce y genera estilos | modelo de atribución como evaluador | parcial |
| Rezaei et al. 2025 [rezaei2025generation] | preprint | novelistas ingleses del siglo XIX | *fine-tuning* | detector y explicabilidad | parcial |
| Hicke & Mimno 2025 [hicke2025looking] | preprint | inglés literario | atribución y género | sondeo | parcial: memorización frente a estilo aprendido |

Lo que aportan a PLIM:
- **Gupta & Ishihara** muestran que una imitación que parece lograda puede deberse a la **copia** de frases de los textos de muestra (F11) y que hay **preferencias léxicas y fraseológicas propias de cada modelo** (F21). De ahí sale una regla: toda puntuación de fidelidad debe ir acompañada de un control de solapamiento con los ejemplares.
- **Chakrabarty et al.** encuentran que los lectores expertos penalizan la fidelidad de la imitación por ICL y los legos no. Esto apoya que PLIM estratifique a los evaluadores (F19). También muestran que el ajuste fino elimina las «rarezas» que delatan al modelo, lo que confirma que la condición *solo prompting* tiene un perfil de fallo propio (F21).
- **Dinu et al.** es el caso más parecido en lengua no inglesa, de una época anterior y con un corpus pequeño. Allí los métodos clásicos superaron a los profundos en *clustering* y atribución, y los autores lo atribuyen al tamaño del corpus. Esto pesa en la elección de métricas para F07.
- Los trabajos con ajuste fino [rezaei2025generation; liu2024customizing; patel2022lowresource] quedan fuera de la condición experimental de PLIM. Solo se aprovecha su parte de evaluación.

## 8. Homogeneización e interferencia del estilo del modelo

- **Diversidad lingüística y homogeneización** [sourati2026shrinking; padmakumar2024does; kirk2024understanding; agarwal2025ai] dan la base teórica de F09 y de F06. Agarwal et al. documentan la homogeneización hacia estilos occidentales.
- **NoveltyBench** [zhang2025noveltybench] (preprint) mide si los modelos producen salidas distintas y de calidad. Con 20 modelos encuentra menos diversidad que en escritores humanos, y a veces menos en los modelos grandes de cada familia. No se identificó el repositorio oficial.
- **Infinity-Chat / Artificial Hivemind** [jiang2025artificial] (NeurIPS 2025 D&B, según arXiv) separa la repetición dentro de un modelo de la homogeneidad entre modelos en 26.000 consultas abiertas. Esa distinción se corresponde con F12 por un lado y con F13 y F21 por otro.
- **Idiosyncrasies in LLMs** [sun2025idiosyncrasies] (ICML 2025, según arXiv) identifica el modelo de origen con un 97,1 % de exactitud en una clasificación de cinco vías, y esos patrones persisten tras reescritura o traducción. Un clasificador de modelo de origen aplicado a las imitaciones permite **operacionalizar F21**: si la imitación de un autor revela qué modelo la escribió, el estilo del modelo está interfiriendo.
- **Rudnicka & Juzek 2026** [rudnicka2026beyond] y **Massaro 2026** [massaro2026literary] (preprints) describen firmas idiolectales de cada modelo y cambios entre cohortes de 2024 y 2026, lo que importa para F13 cuando cambia la versión del modelo. **Reinhart et al. 2025** [reinhart2025llms] aportan un conjunto de rasgos de Biber útil para F02, F03 y F21.

## 9. Memorización

- **Speak, Memory** [chang2023speak] (*peer-reviewed*, EMNLP 2023) usa un *probe* de *name cloze* para mostrar que ChatGPT y GPT-4 memorizaron muchos libros. La memorización depende de cuánto circulan los pasajes en la web y mejora el rendimiento en tareas posteriores sobre esos libros. Se puede reutilizar directamente: un *probe* de memorización de los textos de los autores de PLIM, que son de dominio público y probablemente circulan en línea (F11).
- **Carlini et al.** [carlini2023quantifying] (ICLR 2023, según OpenAlex) describen la memorización verbatim en función de la capacidad, la duplicación y el contexto. Su prueba de extracción por prefijo solo da una aproximación en modelos cerrados.
- **PSALM** [scharrenberg2026probing] (preprint) evalúa la similitud estilística y estructural más allá de la copia literal. Ayuda a trazar la frontera entre imitar y reproducir.
- La **cadena *canary*** de BIG-bench (sección 1) complementa estas pruebas en la parte de prevención.

## 10. LLM como juez y calibración

- **MT-Bench / Chatbot Arena** [zheng2023judging] (NeurIPS 2023 D&B, según arXiv) estudia cuánto coinciden los jueces LLM con las preferencias humanas y qué sesgos tienen (de posición, verbosidad y autopromoción). Es la base para tratar al juez LLM como fuente de error (F19).
- **Calibración:** Guo et al. 2017 [guo2017calibration] (ICML, PMLR 70:1321-1330) proponen el ECE y los diagramas de fiabilidad. Kadavath et al. 2022 [kadavath2022language] (preprint) estudian la autoevaluación P(True) y P(IK). PLIM puede usarlos para calibrar sus atribuidores y detectores y la confianza que declaran los jueces (F19).

## 11. Español y lengua histórica

- **La Leaderboard** [grandury2025la] (*peer-reviewed*, ACL 2025) evalúa LLMs generativos en variedades del español y lenguas de España y Latinoamérica; su versión inicial combina 66 datasets. **IberBench** [gonzalez2026iberbench] (*Computer Speech & Language* 96) cubre lenguas ibéricas e iberoamericanas. Los dos miden **rendimiento en tareas**, no la preservación del estilo de un autor ni la generación histórica.
- **Variedades del español:** Mayor-Rocher et al. 2025 [mayorrocher2025same] (arXiv, con `journal_ref` SEPLN 2025 sin verificar) evalúan si los modelos reconocen rasgos de siete variedades, **antillana y caribeña continental incluidas**. Kawasaki 2026 [kawasaki2026evaluating] (preprint) evalúa el conocimiento léxico geográfico con 934 ítems de 21 países. Ambos son tareas de **reconocimiento**, no de generación. Son útiles para F01 y F06.
- **Español histórico:** el corpus Historical Ink [manriquegomez2024historical] (*peer-reviewed*, NLP4DH 2024) reúne prensa latinoamericana del siglo XIX y propone una corrección de OCR con LLM. Para PLIM esto señala que la propia corrección automática puede **normalizar la ortografía de época** (F17, F18). El estudio de ironía en el mismo corpus [cohen2025historical] (preprint) aborda la pragmática histórica con GPT-4o, pero como clasificación (F05, F07).
- BETO [canete2020spanish] y su conjunto GLUE-like corresponden al español contemporáneo.

## 12. Resumen de reutilización y licencias

| Recurso | Licencia verificada | ¿Incorporable en PLIM (código Apache-2.0 / docs CC BY 4.0)? | Qué reutilizar |
|---|---|---|---|
| HELM (`stanford-crfm/helm`) v0.5.16 | Apache-2.0 | Sí | matriz escenario × métrica, registro por instancia |
| BIG-bench | Apache-2.0 (archivado) | Sí | esquema de tarea, cadena *canary* |
| BIG-Bench Hard | MIT | Sí | condición de *prompting* como factor |
| LM Evaluation Harness v0.4.13 | MIT | Sí | formato YAML, *backends* |
| PromptBench / PromptRobust | MIT (archivado) | Sí, sin mantenimiento | perturbaciones de *prompt* |
| CheckList 0.0.11 | MIT | Sí | matriz capacidad × MFT/INV/DIR |
| IFEval (google-research) | Apache-2.0 | Sí | verificadores de restricciones |
| STRAP (Krishna 2020) | MIT | Sí | normalización por paráfrasis |
| STEL | MIT en LICENSE; datos GYAFC restringidos | Código sí; datos de formalidad no | formato de tarea con control de contenido |
| Style-Embeddings (Wegmann 2022) | MIT | Sí | codificador con control de contenido |
| LUAR (código y modelo HF) | Apache-2.0 | Sí | codificador de autoría |
| StyleDistance (modelo HF) | MIT | Sí | codificador independiente del contenido |
| STAR (modelo HF) | no declarada | Solo uso local; no redistribuir | codificador |
| Catch Me If You Can (`jaaack-wang/...`) | MIT | Sí | protocolo de imitación |
| PersonalLLM | Apache-2.0 / datos CC BY 4.0 | Sí | — |
| Reuter_50_50 (UCI) | CC BY 4.0 | Sí, con atribución | comprobación de atribución |
| LaMP | CC BY-NC-SA 4.0 | **No** | solo ideas (recuperación de ejemplares) |
| LongLaMP | sin licencia | **No** | — |
| Mir et al. 2019 (repo) | sin licencia | **No** (reimplementar) | ejes de evaluación |
| Blog Authorship Corpus (HF) | «unknown» | **No** | — |

Lo que no se comprobó (Contrast Sets, CAD, NoveltyBench, AVShift, La Leaderboard, IberBench, MT-Bench) figura como `not checked` en el CSV y no debe incorporarse sin revisar antes su licencia.

## 13. Cobertura de la taxonomía F01–F21 en los trabajos revisados

| Código | Trabajos que lo abordan, al menos en parte |
|---|---|
| F01 léxico | Kawasaki 2026; Gupta & Ishihara 2026; Massaro 2026 |
| F02–F03 sintáctico y retórico | Reinhart 2025; Rezaei 2025 |
| F04 discursivo | no identificado como dimensión evaluada |
| F05 pragmático | Cohen 2025 (ironía, clasificación) |
| F06 cultural | Agarwal 2025; Mayor-Rocher 2025; Hamed 2026 (dialecto) |
| F07 histórico | Dinu 2025; Rezaei 2025; AVShift (deriva temporal) |
| F08 preservación semántica | Mir 2019; Briakou 2021; Contrast Sets |
| F09 homogeneización | Sourati 2026; Padmakumar 2024; Kirk 2024; NoveltyBench; Artificial Hivemind; PersonalLLM |
| F10 estereotipación del autor | Malik 2024 (pendiente de lectura); PersonalLLM (indicio) |
| F11 memorización | Chang 2023; Carlini 2023; Gupta & Ishihara 2026; *canary* de BIG-bench; PSALM |
| F12 inconsistencia entre generaciones | NoveltyBench; Artificial Hivemind (dentro del modelo); FormatSpread |
| F13 portabilidad entre modelos | HELM; Artificial Hivemind (entre modelos); Rudnicka 2026 |
| F14 sensibilidad al contexto | PromptBench/PromptRobust; FormatSpread; BBH; Persona-Augmented |
| F15 conflicto de instrucciones | IFEval (restricciones verificables; no el conflicto con el estilo) |
| F16 confusión de género | PAN 2020; AVShift; Grieve 2023 [grieve2023register] |
| F17 sesgo ortográfico | Historical Ink (riesgo de la corrección de OCR), solo indirectamente |
| F18 sesgo editorial | no identificado |
| F19 fallo de evaluación | Briakou 2021 (×2); Jangra 2026; MT-Bench; Guo 2017; Kadavath 2022; Chakrabarty 2025 |
| F20 entrelazamiento contenido-estilo | STEL; Wegmann 2022; StyleDistance; CAD; Mir 2019 |
| F21 interferencia del estilo del modelo | Idiosyncrasies; Rudnicka 2026; Icard 2026; PAN Voight-Kampff; Gupta & Ishihara 2026 |

Las lagunas de esta tabla se desarrollan en `research_gap.md`.
