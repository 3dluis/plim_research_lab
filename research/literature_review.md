# Revisión de literatura verificada — PLIM (Personal Linguistic Identity Modeling)

Fecha de verificación de todas las entradas: **2026-11-29**.

## Método de verificación

Cada publicación se contrastó contra al menos una fuente en vivo: API de Crossref (`api.crossref.org/works/<DOI>` y negociación de contenido BibTeX en `doi.org`), OpenAlex (`api.openalex.org`), páginas de ACL Anthology, API de arXiv (`export.arxiv.org/api/query`), Semantic Scholar Graph API y, en un caso, la página de Nature y el índice de CEUR-WS. Los campos de metodología, datos, modelos, métricas y resultados se rellenaron **solo** con lo que dice el abstract o la página consultada; cuando no hubo información se indica «no extraído». No se leyó el texto completo de ningún artículo, por lo que todas las cifras provienen de abstracts.

Estados: `verified_crossref` (DOI resuelto en Crossref con metadatos coincidentes), `verified_acl` (página ACL Anthology + DOI en Crossref), `verified_arxiv` (registro en la API de arXiv), `verified_openalex` (registro OpenAlex sin DOI Crossref), `partially_verified` (registro encontrado pero con metadatos incompletos: sin revista o DOI no registrado en Crossref), `unverified`, `not_found`.

**Resumen:** partially_verified: 4, verified_acl: 13, verified_arxiv: 8, verified_crossref: 34, verified_openalex: 2; unverified/not_found: 2 (ver al final). Total verificado o parcialmente verificado: 61.

Las tipologías distinguen *peer-reviewed* (revista, conferencia o workshop con revisión), *preprint* (arXiv sin versión arbitrada verificada aquí) y *book*.

## Estado de los ítems semilla obligatorios

| # | Ítem | Estado | Observación |
|---|---|---|---|
| 1 | Mosteller & Wallace 1964 (libro) / 1963 (JASA) | `verified_openalex` | Libro verificado en OpenAlex (sin DOI). Artículo JASA 1963 verificado en Crossref; edición Springer 1984 también. |
| 2 | Stamatatos 2009 | `verified_crossref` | DOI correcto. Online 2008-12, impreso 2009 vol. 60(3). |
| 3 | Emulating Author Style | `verified_acl` | Título completo: '...: A Feasibility Study of Prompt-enabled Text Stylization with Off-the-Shelf LLMs'. |
| 4 | Customizing LLM Generation Style (PEFT) | `verified_acl` | Correcto. |
| 5 | Catch Me If You Can? Not Yet | `verified_acl` | Correcto. |
| 6 | Beyond the surface (GPT-4o) | `verified_crossref` | Correcto; autor único G. K. Mikros. |
| 7 | The shrinking landscape of linguistic diversity | `verified_crossref` | EXISTE: Nature Human Behaviour 10(10):1925-1942, 2026 (publicado 2026-08-24); preprint arXiv:2502.11266. |
| 8 | Understanding writing style in social media | `verified_crossref` | DOI correcto; el título real continúa '...with a supervised contrastively pre-trained transformer' (modelo STAR). |
| 9 | Contrastive Disentanglement for Authorship Attribution | `verified_crossref` | Correcto; WWW '24 Companion. |

## Fundamentos de atribución de autoría

### Inference and Disputed Authorship: The Federalist

- **Clave BibTeX:** `mosteller1964inference`
- **Título:** Inference and Disputed Authorship: The Federalist
- **Autores:** Frederick Mosteller; David L. Wallace
- **Año:** 1964
- **DOI:** — (sin DOI)
- **URL:** https://openalex.org/W2153890685
- **Revista/Conferencia:** Libro (Addison-Wesley; editorial no confirmada en el registro OpenAlex)
- **Tipo:** book
- **Metodología:** Análisis estadístico (incluido análisis bayesiano) de frecuencias de palabras de uso frecuente para resolver la autoría de los Federalist Papers disputados (según la descripción editorial en OpenAlex).
- **Dataset:** The Federalist Papers (Hamilton, Madison, textos disputados).
- **Modelos evaluados:** N/A (estadística clásica y bayesiana)
- **Métricas:** no extraído (sin abstract disponible en la fuente consultada)
- **Resultados:** Según la descripción del registro: aplica análisis bayesiano a palabras frecuentes para resolver la autoría disputada; los resultados detallados del libro no fueron extraídos.
- **Limitaciones:** No se dispuso del texto completo; libro sin DOI. Registro OpenAlex sin editorial explícita.
- **Relación con PLIM:** Origen del paradigma de palabras funcionales/frecuentes que PLIM usa como baseline estilométrico (Delta, MFW).
- **Estado de verificación:** `verified_openalex` — OpenAlex W2153890685 (tipo book, 1964, autores Mosteller & Wallace); DOI no existe para la edición de 1964 — comprobado 2026-11-29

### Inference in an Authorship Problem: A Comparative Study of Discrimination Methods Applied to the Authorship of the Disputed Federalist Papers

- **Clave BibTeX:** `mosteller1963inference`
- **Título:** Inference in an Authorship Problem: A Comparative Study of Discrimination Methods Applied to the Authorship of the Disputed Federalist Papers
- **Autores:** Frederick Mosteller; David L. Wallace
- **Año:** 1963
- **DOI:** 10.1080/01621459.1963.10500849
- **URL:** https://doi.org/10.1080/01621459.1963.10500849
- **Revista/Conferencia:** Journal of the American Statistical Association 58(302):275-309
- **Tipo:** peer-reviewed
- **Metodología:** Comparación de métodos de discriminación: función discriminante clásica y análisis bayesiano sobre conteos de palabras; selección de palabras funcionales (an, of, upon...) por su estabilidad frente al tema.
- **Dataset:** The Federalist Papers (12 ensayos disputados).
- **Modelos evaluados:** N/A
- **Métricas:** no extraído (el abstract no especifica métricas)
- **Resultados:** Concluyen que Madison, y no Hamilton, escribió los 12 ensayos disputados. Las palabras funcionales tienen tasas más estables que las palabras de contenido (war, executive, legislature), muy dependientes del tema.
- **Limitaciones:** El propio abstract indica que resume la monografía y ofrece poca base empírica/teórica.
- **Relación con PLIM:** Justifica el uso de palabras funcionales como señal de idiolecto robusta frente al tema, clave cuando PLIM genere textos sobre temas distintos a los del autor.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Applied Bayesian and Classical Inference: The Case of The Federalist Papers

- **Clave BibTeX:** `mosteller1984applied`
- **Título:** Applied Bayesian and Classical Inference: The Case of The Federalist Papers
- **Autores:** Frederick Mosteller; David L. Wallace
- **Año:** 1984
- **DOI:** 10.1007/978-1-4612-5256-6
- **URL:** https://doi.org/10.1007/978-1-4612-5256-6
- **Revista/Conferencia:** Springer Series in Statistics (Springer New York)
- **Tipo:** book
- **Metodología:** no extraído (sin abstract disponible en la fuente consultada)
- **Dataset:** The Federalist Papers
- **Modelos evaluados:** N/A
- **Métricas:** no extraído (sin abstract disponible en la fuente consultada)
- **Resultados:** no extraído (sin abstract disponible en la fuente consultada)
- **Limitaciones:** no extraído (sin abstract disponible en la fuente consultada)
- **Relación con PLIM:** Segunda edición del libro de 1964; referencia citable con DOI.
- **Estado de verificación:** `verified_crossref` — Crossref (tipo book, 1984); subtítulo confirmado por reseña indexada en OpenAlex (10.1080/02331888708802015) — comprobado 2026-11-29

### A survey of modern authorship attribution methods

- **Clave BibTeX:** `stamatatos2009survey`
- **Título:** A survey of modern authorship attribution methods
- **Autores:** Efstathios Stamatatos
- **Año:** 2009
- **DOI:** 10.1002/asi.21001
- **URL:** https://doi.org/10.1002/asi.21001
- **Revista/Conferencia:** Journal of the American Society for Information Science and Technology 60(3):538-556
- **Tipo:** peer-reviewed
- **Metodología:** Revisión (survey) de enfoques automáticos de atribución: representación del texto y clasificación; metodologías y criterios de evaluación.
- **Dataset:** N/A (survey)
- **Modelos evaluados:** N/A
- **Métricas:** Discute metodologías de evaluación (detalle no extraído)
- **Resultados:** Revisión del estado del arte hasta ~2008; enumera preguntas abiertas (detalle no extraído).
- **Limitaciones:** Se centra en requisitos computacionales, no en cuestiones lingüísticas o literarias (declarado por el autor). Anterior a los LLM.
- **Relación con PLIM:** Marco de referencia para elegir rasgos (léxicos, de caracteres, sintácticos) del perfil estilístico estructurado de PLIM.
- **Estado de verificación:** `verified_crossref` — Crossref (publicado online 2008-12-16; impreso 2009-03, vol. 60(3)) + OpenAlex (abstract) — comprobado 2026-11-29

### Authorship Attribution

- **Clave BibTeX:** `juola2008authorship`
- **Título:** Authorship Attribution
- **Autores:** Patrick Juola
- **Año:** 2008
- **DOI:** 10.1561/1500000005
- **URL:** https://doi.org/10.1561/1500000005
- **Revista/Conferencia:** Foundations and Trends in Information Retrieval 1(3):233-334
- **Tipo:** peer-reviewed (survey)
- **Metodología:** Revisión histórica y del estado de la disciplina, con resultados comparativos y recomendaciones de buenas prácticas.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** La disciplina es exitosa incluso con documentos cortos y lenguas poco estudiadas.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Buenas prácticas metodológicas aplicables al protocolo de PLIM.
- **Estado de verificación:** `verified_crossref` — Crossref (abstract) — comprobado 2026-11-29

### Surveying Stylometry Techniques and Applications

- **Clave BibTeX:** `neal2017surveying`
- **Título:** Surveying Stylometry Techniques and Applications
- **Autores:** Tempestt Neal; Kalaivani Sundararajan; Aneez Fatima; Yiming Yan; Yingfei Xiang; Damon Woodard
- **Año:** 2017
- **DOI:** 10.1145/3132039
- **URL:** https://doi.org/10.1145/3132039
- **Revista/Conferencia:** ACM Computing Surveys 50(6):1-36
- **Tipo:** peer-reviewed (survey)
- **Metodología:** Survey de cinco subtareas (atribución, verificación, perfilado, estilocronometría, estilometría adversarial) + evaluación de 14 algoritmos.
- **Dataset:** Corpus de 1.000 autores
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Reto principal: escalar a muchos autores con pocas muestras.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** La estilocronometría es relevante para autores con carreras largas (Balaguer).
- **Estado de verificación:** `verified_crossref` — Crossref (abstract) — comprobado 2026-11-29

## Imitación de estilo con LLMs

### Emulating Author Style: A Feasibility Study of Prompt-enabled Text Stylization with Off-the-Shelf LLMs

- **Clave BibTeX:** `bhandarkar2024emulating`
- **Título:** Emulating Author Style: A Feasibility Study of Prompt-enabled Text Stylization with Off-the-Shelf LLMs
- **Autores:** Avanti Bhandarkar; Ronald Wilson; Anushka Swarup; Damon Woodard
- **Año:** 2024
- **DOI:** 10.18653/v1/2024.personalize-1.6
- **URL:** https://aclanthology.org/2024.personalize-1.6/
- **Revista/Conferencia:** Proceedings of the 1st Workshop on Personalization of Generative AI Systems (PERSONALIZE 2024), pp. 76-82
- **Tipo:** peer-reviewed (workshop)
- **Metodología:** Estudio de viabilidad de emulación de estilo de autor mediante prompting (sin fine-tuning).
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** 12 LLMs preentrenados del estado del arte (nombres no extraídos)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Resultados prometedores, pero los LLM 'off-the-shelf' no logran una emulación eficaz del estilo del autor.
- **Limitaciones:** Workshop corto; detalles de corpus y métricas no extraídos.
- **Relación con PLIM:** Evidencia directa de que el prompting simple es insuficiente: motiva las condiciones style-RAG y perfil estructurado de PLIM.
- **Estado de verificación:** `verified_acl` — ACL Anthology (página y abstract) + Crossref DOI. Nota: el título completo es más largo que 'Emulating Author Style'. — comprobado 2026-11-29

### Customizing Large Language Model Generation Style using Parameter-Efficient Finetuning

- **Clave BibTeX:** `liu2024customizing`
- **Título:** Customizing Large Language Model Generation Style using Parameter-Efficient Finetuning
- **Autores:** Xinyue Liu; Harshita Diddee; Daphne Ippolito
- **Año:** 2024
- **DOI:** 10.18653/v1/2024.inlg-main.34
- **URL:** https://aclanthology.org/2024.inlg-main.34/
- **Revista/Conferencia:** Proceedings of the 17th International Natural Language Generation Conference (INLG 2024), pp. 412-426
- **Tipo:** peer-reviewed
- **Metodología:** Fine-tuning eficiente en parámetros (PEFT) con LoRA para adaptar el estilo de generación a autores concretos.
- **Dataset:** Textos de 10 autores (corpus concreto no extraído)
- **Modelos evaluados:** LLaMA-2
- **Métricas:** Alineación léxica, sintáctica y de superficie (métricas concretas no extraídas)
- **Resultados:** El texto generado muestra alineación léxica, sintáctica y superficial con el autor objetivo, pero falla en memorización de contenido.
- **Limitaciones:** Un solo modelo base (LLaMA-2); autores en inglés.
- **Relación con PLIM:** Baseline paramétrico (LoRA) contra el cual comparar las condiciones no paramétricas de PLIM (RAG, perfil). Usa explícitamente el término 'idiolect'.
- **Estado de verificación:** `verified_acl` — ACL Anthology + Crossref DOI — comprobado 2026-11-29

### Catch Me If You Can? Not Yet: LLMs Still Struggle to Imitate the Implicit Writing Styles of Everyday Authors

- **Clave BibTeX:** `wang2025catch`
- **Título:** Catch Me If You Can? Not Yet: LLMs Still Struggle to Imitate the Implicit Writing Styles of Everyday Authors
- **Autores:** Zhengxiang Wang; Nafis Irtiza Tripto; Solha Park; Zhenzhen Li; Jiawei Zhou
- **Año:** 2025
- **DOI:** 10.18653/v1/2025.findings-emnlp.532
- **URL:** https://aclanthology.org/2025.findings-emnlp.532/
- **Revista/Conferencia:** Findings of the Association for Computational Linguistics: EMNLP 2025, pp. 10040-10055
- **Tipo:** peer-reviewed
- **Metodología:** Imitación de estilo personal vía in-context learning con pocas muestras del usuario; análisis de estrategias de prompting (p.ej. número de demostraciones).
- **Dataset:** Textos de >400 autores reales en noticias, email, foros y blogs; >40.000 generaciones por modelo. Datos y código liberados.
- **Modelos evaluados:** Varios LLM del estado del arte (nombres no extraídos)
- **Métricas:** Ensamble: atribución de autoría, verificación de autoría, style matching y detección de IA.
- **Resultados:** Los LLM aproximan el estilo en formatos estructurados (noticias, email) pero fallan en escritura informal (blogs, foros).
- **Limitaciones:** Autores contemporáneos en inglés; no aborda textos históricos.
- **Relación con PLIM:** Diseño de evaluación más cercano a PLIM (ensamble AA+AV+style matching+detección IA); PLIM puede replicarlo para español histórico.
- **Estado de verificación:** `verified_acl` — ACL Anthology + Crossref DOI — comprobado 2026-11-29

### Beyond the surface: stylometric analysis of GPT-4o's capacity for literary style imitation

- **Clave BibTeX:** `mikros2025beyond`
- **Título:** Beyond the surface: stylometric analysis of GPT-4o's capacity for literary style imitation
- **Autores:** George K. Mikros
- **Año:** 2025
- **DOI:** 10.1093/llc/fqaf035
- **URL:** https://doi.org/10.1093/llc/fqaf035
- **Revista/Conferencia:** Digital Scholarship in the Humanities 40(2):587-600
- **Tipo:** peer-reviewed
- **Metodología:** Tres estrategias de prompting (zero-shot generation, zero-shot imitation, in-context learning); 45 imitaciones; atribución por distancia (1.000 MFW + distancia coseno) y random forest; t-SNE.
- **Dataset:** Textos originales de Ernest Hemingway y Mary Shelley; imitaciones restringidas a temas narrativos compartidos.
- **Modelos evaluados:** GPT-4o
- **Métricas:** Distancia coseno sobre 1.000 MFW; clasificación random forest con rasgos de complejidad/legibilidad, perfiles n-grama multinivel, word embeddings y LIWC.
- **Resultados:** GPT-4o capta elementos superficiales pero no reproduce la profundidad de la firma estilométrica; ICL mejora la alineación pero sigue solapándose con la salida genérica de GPT.
- **Limitaciones:** Dos autores, inglés, un solo modelo, n=45 imitaciones.
- **Relación con PLIM:** Protocolo estilométrico (MFW + coseno + clasificador) directamente reutilizable en PLIM; confirma que ICL ayuda pero no basta.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

## Homogeneización lingüística por LLMs

### The shrinking landscape of linguistic diversity in the age of large language models

- **Clave BibTeX:** `sourati2026shrinking`
- **Título:** The shrinking landscape of linguistic diversity in the age of large language models
- **Autores:** Zhivar Sourati; Farzan Karimi-Malekabadi; Meltem Ozcan; Colin McDaniel; Alireza S. Ziabari; Jackson P. Trager; Ala Nekouvaght Tak; Meng Chen; Fred Morstatter; Morteza Dehghani
- **Año:** 2026
- **DOI:** 10.1038/s41562-026-02550-0
- **URL:** https://www.nature.com/articles/s41562-026-02550-0
- **Revista/Conferencia:** Nature Human Behaviour 10(10):1925-1942
- **Tipo:** peer-reviewed (Article); preprint previo arXiv:2502.11266
- **Metodología:** Tres estudios; comparación de textos antes/después de ChatGPT y textos pulidos/reescritos por LLMs.
- **Dataset:** Siete datasets de distintos dominios (redes sociales, noticias, escritura científica), >880.000 textos.
- **Modelos evaluados:** Varios LLMs (nombres no extraídos)
- **Métricas:** Varianza de complejidad de escritura; señales de género, edad, ideología y valores morales.
- **Resultados:** Los LLM homogeneizan estilos: reducen la varianza de complejidad de escritura un 21-50% (P<=0,05) entre datasets y modelos, amplifican patrones dominantes y eliminan señales de género, edad, ideología y valores morales.
- **Limitaciones:** No extraído del texto completo.
- **Relación con PLIM:** Motiva la hipótesis de PLIM sobre 'regresión a la media' estilística: la salida del LLM tenderá a perder rasgos idiolectales.
- **Estado de verificación:** `verified_crossref` — Crossref (vol. 10, n.º 10, pp. 1925-1942, publicado 2026-08-24) + página Nature (abstract, tipo Article) + Semantic Scholar (arXiv 2502.11266). EXISTE. — comprobado 2026-11-29

### Does Writing with Language Models Reduce Content Diversity?

- **Clave BibTeX:** `padmakumar2024does`
- **Título:** Does Writing with Language Models Reduce Content Diversity?
- **Autores:** Vishakh Padmakumar; He He
- **Año:** 2024
- **DOI:** 10.48550/arXiv.2309.05196
- **URL:** https://arxiv.org/abs/2309.05196
- **Revista/Conferencia:** ICLR 2024 (según comentario arXiv)
- **Tipo:** peer-reviewed (ICLR 2024; verificado vía arXiv)
- **Metodología:** Experimento controlado de co-escritura de ensayos argumentativos en tres condiciones; métricas de diversidad propias.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** GPT-3 (base), InstructGPT
- **Métricas:** Similitud entre autores; diversidad léxica y de contenido
- **Resultados:** Escribir con InstructGPT (no con GPT-3) reduce significativamente la diversidad; se atribuye al texto aportado por InstructGPT.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Sugiere que modelos instruction-tuned homogeneizan más: PLIM debe comparar modelos base vs instruct.
- **Estado de verificación:** `verified_arxiv` — arXiv API (comentario 'ICLR 2024') + OpenAlex — comprobado 2026-11-29

### Understanding the Effects of RLHF on LLM Generalisation and Diversity

- **Clave BibTeX:** `kirk2024understanding`
- **Título:** Understanding the Effects of RLHF on LLM Generalisation and Diversity
- **Autores:** Robert Kirk; Ishita Mediratta; Christoforos Nalmpantis; Jelena Luketina; Eric Hambro; Edward Grefenstette; Roberta Raileanu
- **Año:** 2023
- **DOI:** 10.48550/arXiv.2310.06452
- **URL:** https://arxiv.org/abs/2310.06452
- **Revista/Conferencia:** arXiv (publicación en conferencia no verificada aquí)
- **Tipo:** preprint
- **Metodología:** Análisis de SFT, modelado de recompensa y RLHF sobre generalización OOD y diversidad de salida.
- **Dataset:** Tareas de resumen y seguimiento de instrucciones
- **Modelos evaluados:** Dos modelos base
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (abstract truncado en la extracción)
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Mecanismo plausible de la pérdida de diversidad estilística en modelos alineados.
- **Estado de verificación:** `verified_arxiv` — arXiv API — comprobado 2026-11-29

### AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances

- **Clave BibTeX:** `agarwal2025ai`
- **Título:** AI Suggestions Homogenize Writing Toward Western Styles and Diminish Cultural Nuances
- **Autores:** Dhruv Agarwal; Mor Naaman; Aditya Vashistha
- **Año:** 2025
- **DOI:** 10.1145/3706598.3713564
- **URL:** https://doi.org/10.1145/3706598.3713564
- **Revista/Conferencia:** Proceedings of the 2025 CHI Conference on Human Factors in Computing Systems, pp. 1-21
- **Tipo:** peer-reviewed
- **Metodología:** Experimento controlado transcultural de escritura con y sin sugerencias de IA.
- **Dataset:** 118 participantes de India y EE. UU.; tareas culturalmente situadas.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Las sugerencias llevaron a participantes indios a adoptar estilos occidentales; la IA homogeneiza hacia normas occidentales.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Fundamenta la hipótesis de PLIM de que los LLM borrarán rasgos culturales caribeños/dominicanos.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Do LLMs write like humans? Variation in grammatical and rhetorical styles

- **Clave BibTeX:** `reinhart2025llms`
- **Título:** Do LLMs write like humans? Variation in grammatical and rhetorical styles
- **Autores:** Alex Reinhart; Ben Markey; Michael Laudenbach; Kachatad Pantusen; Ronald Yurko; Gordon Weinberg; David West Brown
- **Año:** 2025
- **DOI:** 10.1073/pnas.2422455122
- **URL:** https://doi.org/10.1073/pnas.2422455122
- **Revista/Conferencia:** Proceedings of the National Academy of Sciences 122(8)
- **Tipo:** peer-reviewed
- **Metodología:** Dos corpus paralelos humano/LLM con prompts comunes; rasgos léxicos, gramaticales y retóricos de Biber.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** Variantes de Llama 3 y GPT-4o
- **Métricas:** Rasgos de Biber
- **Resultados:** Diferencias sistemáticas humano-LLM y entre LLMs, que persisten al escalar y son mayores en modelos instruction-tuned que en base.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Los rasgos de Biber son candidatos para el perfil estructurado de PLIM; confirma efecto instruct vs base.
- **Estado de verificación:** `verified_crossref` — Crossref (abstract). Nombres de pila de autores tomados de Crossref. — comprobado 2026-11-29

## Representaciones de estilo / embeddings

### Understanding writing style in social media with a supervised contrastively pre-trained transformer

- **Clave BibTeX:** `huertastato2024understanding`
- **Título:** Understanding writing style in social media with a supervised contrastively pre-trained transformer
- **Autores:** Javier Huertas-Tato; Alejandro Martín; David Camacho
- **Año:** 2024
- **DOI:** 10.1016/j.knosys.2024.111867
- **URL:** https://doi.org/10.1016/j.knosys.2024.111867
- **Revista/Conferencia:** Knowledge-Based Systems 296:111867
- **Tipo:** peer-reviewed
- **Metodología:** STAR (Style Transformer for Authorship Representations), preentrenado con Supervised Contrastive Loss para acercar textos del mismo autor.
- **Dataset:** 4,5 millones de textos de 70.000 autores de fuentes públicas; partición de test en Reddit.
- **Modelos evaluados:** STAR (transformer); modelo publicado en Hugging Face AIDA-UPM/star
- **Métricas:** Rendimiento zero-shot en tareas PAN de atribución, clustering y verificación; exactitud.
- **Resultados:** Competitivo en zero-shot en PAN; con 8 documentos de 512 tokens distingue autores entre hasta 1.616 con >=80% de exactitud.
- **Limitaciones:** Dominio de redes sociales; no se extrajo la composición lingüística (posible sesgo al inglés).
- **Relación con PLIM:** Codificador de estilo candidato para la métrica de similitud estilística de PLIM (junto a LUAR y StyleDistance).
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract). Nota: el título real es más largo que el indicado ('...with a supervised contrastively pre-trained transformer'). — comprobado 2026-11-29

### Contrastive Disentanglement for Authorship Attribution

- **Clave BibTeX:** `hu2024contrastive`
- **Título:** Contrastive Disentanglement for Authorship Attribution
- **Autores:** Zhiqiang Hu; Thao Thanh Nguyen; Yujia Hu; Chia-Yu Hung; Ming Shan Hee; Chun Wei Seah; Roy Ka-Wei Lee
- **Año:** 2024
- **DOI:** 10.1145/3589335.3652501
- **URL:** https://doi.org/10.1145/3589335.3652501
- **Revista/Conferencia:** Companion Proceedings of the ACM Web Conference 2024 (WWW '24), pp. 1657-1666
- **Tipo:** peer-reviewed
- **Metodología:** ContrastDistAA: aprendizaje contrastivo + maximización de información mutua para separar contenido y estilo en representaciones latentes.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** ContrastDistAA
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Supera al estado del arte en atribución a nivel individual y regional (cifras no extraídas).
- **Limitaciones:** Detalles no extraídos.
- **Relación con PLIM:** Apoya la necesidad de desentrelazar tema y estilo; el nivel 'regional' es pertinente para rasgos caribeños/dominicanos.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Learning Universal Authorship Representations

- **Clave BibTeX:** `riverasoto2021learning`
- **Título:** Learning Universal Authorship Representations
- **Autores:** Rafael A. Rivera-Soto; Olivia Elizabeth Miano; Juanita Ordonez; Barry Y. Chen; Aleem Khan; Marcus Bishop; Nicholas Andrews
- **Año:** 2021
- **DOI:** 10.18653/v1/2021.emnlp-main.70
- **URL:** https://aclanthology.org/2021.emnlp-main.70/
- **Revista/Conferencia:** Proceedings of EMNLP 2021, pp. 913-919
- **Tipo:** peer-reviewed
- **Metodología:** Estudio a gran escala de transferencia zero-shot entre dominios de representaciones neuronales de autoría para AV (modelo conocido como LUAR).
- **Dataset:** Reseñas de Amazon, fanfiction y comentarios de Reddit.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Transferencia sorprendente entre algunos dominios pero no entre otros; proponen métodos simples para mejorarla.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Codificador de estilo estándar para la métrica de similitud de embeddings de PLIM; su limitada transferencia entre dominios es una advertencia para textos del siglo XIX.
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

### Same Author or Just Same Topic? Towards Content-Independent Style Representations

- **Clave BibTeX:** `wegmann2022same`
- **Título:** Same Author or Just Same Topic? Towards Content-Independent Style Representations
- **Autores:** Anna Wegmann; Marijn Schraagen; Dong Nguyen
- **Año:** 2022
- **DOI:** 10.18653/v1/2022.repl4nlp-1.26
- **URL:** https://aclanthology.org/2022.repl4nlp-1.26/
- **Revista/Conferencia:** Proceedings of the 7th Workshop on Representation Learning for NLP (RepL4NLP), pp. 249-268
- **Tipo:** peer-reviewed (workshop)
- **Metodología:** Variación de la tarea AV de entrenamiento con control de contenido (etiquetas de conversación o dominio); evaluación con una variante de STEL.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** STEL (variante propia)
- **Resultados:** Controlar por conversación produce representaciones que capturan mejor el estilo independiente del contenido.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Riesgo clave para PLIM: un embedding de 'estilo' puede premiar el tema; usar modelos con control de contenido.
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

### Learning Interpretable Style Embeddings via Prompting LLMs

- **Clave BibTeX:** `patel2023learning`
- **Título:** Learning Interpretable Style Embeddings via Prompting LLMs
- **Autores:** Ajay Patel; Delip Rao; Ansh Kothary; Kathleen McKeown; Chris Callison-Burch
- **Año:** 2023
- **DOI:** 10.18653/v1/2023.findings-emnlp.1020
- **URL:** https://aclanthology.org/2023.findings-emnlp.1020/
- **Revista/Conferencia:** Findings of EMNLP 2023, pp. 15270-15290
- **Tipo:** peer-reviewed
- **Metodología:** Estilometría por prompting a LLMs para crear un dataset sintético (StyleGenome) y entrenar embeddings interpretables (LISA).
- **Dataset:** StyleGenome (sintético, liberado)
- **Modelos evaluados:** LISA
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Representaciones de estilo interpretables por humanos (cifras no extraídas).
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Modelo para el 'perfil estilístico estructurado' interpretable de PLIM.
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

### StyleDistance: Stronger Content-Independent Style Embeddings with Synthetic Parallel Examples

- **Clave BibTeX:** `patel2025styledistance`
- **Título:** StyleDistance: Stronger Content-Independent Style Embeddings with Synthetic Parallel Examples
- **Autores:** Ajay Patel; Jiacheng Zhu; Justin Qiu; Zachary Horvitz; Marianna Apidianaki; Kathleen McKeown; Chris Callison-Burch
- **Año:** 2025
- **DOI:** 10.18653/v1/2025.naacl-long.436
- **URL:** https://aclanthology.org/2025.naacl-long.436/
- **Revista/Conferencia:** Proceedings of NAACL 2025 (Volume 1: Long Papers), pp. 8662-8685
- **Tipo:** peer-reviewed
- **Metodología:** Dataset sintético de paráfrasis casi exactas con variaciones de estilo controladas en 40 rasgos; aprendizaje contrastivo.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** Evaluación humana y automática
- **Resultados:** Embeddings más independientes del contenido que generalizan a benchmarks reales y superan a otras representaciones de estilo.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Candidato fuerte a codificador de estilo de PLIM por su independencia del contenido.
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

## Estilometría clásica (Delta)

### 'Delta': a Measure of Stylistic Difference and a Guide to Likely Authorship

- **Clave BibTeX:** `burrows2002delta`
- **Título:** 'Delta': a Measure of Stylistic Difference and a Guide to Likely Authorship
- **Autores:** J. F. Burrows
- **Año:** 2002
- **DOI:** 10.1093/llc/17.3.267
- **URL:** https://doi.org/10.1093/llc/17.3.267
- **Revista/Conferencia:** Literary and Linguistic Computing 17(3):267-287
- **Tipo:** peer-reviewed
- **Metodología:** Medida Delta basada en frecuencias relativas (z-scores) de las palabras más comunes; batería de pruebas.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** N/A
- **Métricas:** Acierto de atribución (detalle no extraído)
- **Resultados:** Método simple y relativamente preciso para textos >~1.500 palabras; útil para reducir candidatos incluso con ~100 palabras. Peor con géneros atípicos del autor y textos muy separados en el tiempo.
- **Limitaciones:** Sensible a género y cronología (según el autor).
- **Relación con PLIM:** Métrica central de PLIM para medir distancia estilística entre textos generados y originales; advierte de efectos de género (poesía de Salomé Ureña vs prosa de Hostos).
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Improving Authorship Attribution: Optimizing Burrows' Delta Method

- **Clave BibTeX:** `smith2011improving`
- **Título:** Improving Authorship Attribution: Optimizing Burrows' Delta Method
- **Autores:** Peter W. H. Smith; W. Aldridge
- **Año:** 2011
- **DOI:** 10.1080/09296174.2011.533591
- **URL:** https://doi.org/10.1080/09296174.2011.533591
- **Revista/Conferencia:** Journal of Quantitative Linguistics 18(1):63-88
- **Tipo:** peer-reviewed
- **Metodología:** Optimización/variantes de Delta (Cosine Delta se asocia a este trabajo; el abstract extraído está truncado).
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (abstract truncado en la fuente)
- **Limitaciones:** Abstract incompleto en OpenAlex.
- **Relación con PLIM:** Variante coseno de Delta que PLIM debe usar junto con Burrows Delta.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract parcial) — comprobado 2026-11-29

### Understanding and explaining Delta measures for authorship attribution

- **Clave BibTeX:** `evert2017understanding`
- **Título:** Understanding and explaining Delta measures for authorship attribution
- **Autores:** Stefan Evert; Fotis Jannidis; Thomas Proisl; Isabella Reger; Steffen Pielström; Christof Schöch; Thorsten Vitt
- **Año:** 2017
- **DOI:** 10.1093/llc/fqx023
- **URL:** https://doi.org/10.1093/llc/fqx023
- **Revista/Conferencia:** Digital Scholarship in the Humanities 32(suppl_2):ii4-ii16
- **Tipo:** peer-reviewed
- **Metodología:** Experimentos controlados variando escalado de rasgos (estandarización, normalización) y distancia (Manhattan, Euclídea, Coseno).
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** N/A
- **Métricas:** Atribuciones correctas
- **Resultados:** La normalización del vector (implícita en coseno) es el factor decisivo de la mejora de Delta; la información autoral reside en el perfil de desviaciones sobre las MFW, no en su magnitud.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Justifica usar Cosine Delta con normalización L2 como métrica principal de PLIM.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Towards a better understanding of Burrows's Delta in literary authorship attribution

- **Clave BibTeX:** `evert2015towards`
- **Título:** Towards a better understanding of Burrows's Delta in literary authorship attribution
- **Autores:** Stefan Evert; Thomas Proisl; Thorsten Vitt; Christof Schöch; Fotis Jannidis; Steffen Pielström
- **Año:** 2015
- **DOI:** 10.3115/v1/W15-0709
- **URL:** https://doi.org/10.3115/v1/W15-0709
- **Revista/Conferencia:** Proceedings of the Fourth Workshop on Computational Linguistics for Literature (CLFL), pp. 79-88
- **Tipo:** peer-reviewed (workshop)
- **Metodología:** Efecto de estandarización y normalización vectorial sobre distribuciones de rasgos y calidad de clustering; selección supervisada de palabras discriminantes.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (abstract truncado)
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Precursor de Evert et al. 2017.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex — comprobado 2026-11-29

### Stylometry with R: A Package for Computational Text Analysis

- **Clave BibTeX:** `eder2016stylometry`
- **Título:** Stylometry with R: A Package for Computational Text Analysis
- **Autores:** Maciej Eder; Jan Rybicki; Mike Kestemont
- **Año:** 2016
- **DOI:** 10.32614/RJ-2016-007
- **URL:** https://doi.org/10.32614/RJ-2016-007
- **Revista/Conferencia:** The R Journal 8(1):107-121
- **Tipo:** peer-reviewed (software paper)
- **Metodología:** Paquete R 'stylo' para análisis estilométrico exploratorio, con GUI y pipelines estándar y varias métricas de similitud.
- **Dataset:** Casos de prueba de literatura inglesa y francesa
- **Modelos evaluados:** N/A
- **Métricas:** Varias distancias (Delta y otras)
- **Resultados:** Herramienta de referencia en humanidades digitales.
- **Limitaciones:** Implementación en R (PLIM es Python; requiere reimplementación o puente).
- **Relación con PLIM:** Herramienta de validación cruzada: los resultados de Delta de PLIM pueden contrastarse con stylo.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Deeper Delta across genres and languages: do we really need the most frequent words?

- **Clave BibTeX:** `rybicki2011deeper`
- **Título:** Deeper Delta across genres and languages: do we really need the most frequent words?
- **Autores:** Jan Rybicki; Maciej Eder
- **Año:** 2011
- **DOI:** 10.1093/llc/fqr031
- **URL:** https://doi.org/10.1093/llc/fqr031
- **Revista/Conferencia:** Literary and Linguistic Computing 26(3):315-321
- **Tipo:** peer-reviewed
- **Metodología:** Prueba de cientos de combinaciones de vectores de palabras (no solo el tope de las MFW) en corpus de varias lenguas y géneros.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Delta funciona mejor en prosa en inglés y alemán y peor en lenguas aglutinantes (polaco, latín).
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** La eficacia de Delta depende de la lengua: PLIM debe calibrar el número de MFW para español del siglo XIX.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Does size matter? Authorship attribution, small samples, big problem

- **Clave BibTeX:** `eder2015size`
- **Título:** Does size matter? Authorship attribution, small samples, big problem
- **Autores:** Maciej Eder
- **Año:** 2015
- **DOI:** 10.1093/llc/fqt066
- **URL:** https://doi.org/10.1093/llc/fqt066
- **Revista/Conferencia:** Digital Scholarship in the Humanities 30(2):167-182
- **Tipo:** peer-reviewed
- **Metodología:** Pruebas controladas de longitud de muestra con Delta sobre MFW; experimentos adicionales con SVM y k-NN sobre MFW, n-gramas de caracteres y POS.
- **Dataset:** Novelas/prosa en latín, inglés, alemán, polaco, húngaro
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** Tasa de atribución correcta
- **Resultados:** Tamaño mínimo de muestra entre ~2.500 palabras (prosa latina) y ~5.000 (novelas en la mayoría de lenguas); muestras aleatorias 'bag of words' superan a pasajes contiguos.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Crítico para PLIM: fija la longitud mínima de los textos generados/evaluados y el muestreo de corpus pequeños (p.ej. Duarte).
- **Estado de verificación:** `verified_crossref` — Crossref (online 2013-11-14; impreso 2015-06, vol. 30(2)) + OpenAlex (abstract) — comprobado 2026-11-29

### Function Words in Authorship Attribution. From Black Magic to Theory?

- **Clave BibTeX:** `kestemont2014function`
- **Título:** Function Words in Authorship Attribution. From Black Magic to Theory?
- **Autores:** Mike Kestemont
- **Año:** 2014
- **DOI:** 10.3115/v1/W14-0908
- **URL:** https://doi.org/10.3115/v1/W14-0908
- **Revista/Conferencia:** Proceedings of the 3rd Workshop on Computational Linguistics for Literature (CLFL), pp. 59-66
- **Tipo:** peer-reviewed (position paper)
- **Metodología:** Discusión teórica del uso de palabras funcionales y su relación con n-gramas de caracteres.
- **Dataset:** N/A
- **Modelos evaluados:** N/A
- **Métricas:** N/A
- **Resultados:** Propone sustituir 'function word' por 'functor'.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Justificación teórica de los rasgos funcionales del perfil de PLIM.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

## Estilometría en español

### The Conquest of Jerusalem: by Cervantes? Stylometric analysis on authorship in the Golden Age Spanish theater

- **Clave BibTeX:** `calvotello2018conquest`
- **Título:** The Conquest of Jerusalem: by Cervantes? Stylometric analysis on authorship in the Golden Age Spanish theater
- **Autores:** José Calvo Tello; Juan Cerezo Soler
- **Año:** 2018
- **DOI:** 10.63744/t83q6vr8ddb3
- **URL:** https://dhq.digitalhumanities.org/vol/12/1/000346/000346.html
- **Revista/Conferencia:** Digital Humanities Quarterly 12(1)
- **Tipo:** peer-reviewed
- **Metodología:** Delta sobre distintos rangos de MFW y clustering.
- **Dataset:** 17 obras teatrales de 7 autores de la 'generación teatral de 1580'.
- **Modelos evaluados:** N/A
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (solo abstract)
- **Limitaciones:** Teatro del Siglo de Oro, no prosa del XIX.
- **Relación con PLIM:** Precedente de Delta aplicado a español histórico.
- **Estado de verificación:** `verified_crossref` — Crossref (DOI registrado por la ACH) + OpenAlex (abstract) — comprobado 2026-11-29

### Las comedias de Lope de Vega: confirmaciones de autoría y nuevas atribuciones desde la estilometría (I)

- **Clave BibTeX:** `vegagarcialuengos2021comedias`
- **Título:** Las comedias de Lope de Vega: confirmaciones de autoría y nuevas atribuciones desde la estilometría (I)
- **Autores:** Germán Vega García-Luengos
- **Año:** 2021
- **DOI:** 10.5209/tret.74625
- **URL:** https://doi.org/10.5209/tret.74625
- **Revista/Conferencia:** Talía. Revista de estudios teatrales 3:91-108
- **Tipo:** peer-reviewed
- **Metodología:** Análisis estilométrico con el paquete stylo (proyecto ETSO).
- **Dataset:** 342 comedias de Lope consideradas más probablemente auténticas (cronología Morley-Bruerton).
- **Modelos evaluados:** N/A
- **Métricas:** Proporción de autorías confirmadas
- **Resultados:** Confirma la autoría de 333 de 342 (97,36%).
- **Limitaciones:** Teatro en verso del Siglo de Oro.
- **Relación con PLIM:** Evidencia de que stylo/Delta funciona a gran escala en español histórico.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Estilometría y la Edad Media castellana

- **Clave interna:** `fradejas2019estilometria` (sin entrada BibTeX: verificación parcial)
- **Título:** Estilometría y la Edad Media castellana
- **Autores:** José Manuel Fradejas Rueda
- **Año:** 2019
- **DOI:** — (sin DOI)
- **URL:** https://openalex.org/works?search=Estilometr%C3%ADa%20y%20la%20Edad%20Media%20castellana
- **Revista/Conferencia:** (revista no identificada; registro vía LA Referencia)
- **Tipo:** peer-reviewed (no confirmado)
- **Metodología:** stylo sobre transcripciones semipaleográficas y regularizadas de textos castellanos medievales.
- **Dataset:** Obras completas de don Juan Manuel; obras del Scriptorium alfonsí.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Las transcripciones semipaleográficas son utilizables para stylo; con 100 MFW las obras alfonsíes se agrupan en dos bloques.
- **Limitaciones:** Sin DOI ni revista confirmada.
- **Relación con PLIM:** Pertinente para el manejo de ortografía histórica no normalizada en los textos del siglo XIX de PLIM.
- **Estado de verificación:** `partially_verified` — OpenAlex (registro y abstract); sin DOI ni revista verificables — comprobado 2026-11-29

### Fernando de Herrera y la autoría de Versos: un primer acercamiento al drama textual desde la Estilometría

- **Clave interna:** `hernandezlorenzo2019herrera` (sin entrada BibTeX: verificación parcial)
- **Título:** Fernando de Herrera y la autoría de Versos: un primer acercamiento al drama textual desde la Estilometría
- **Autores:** Laura Hernández-Lorenzo
- **Año:** 2019
- **DOI:** 10.17613/k6etx-gpj47
- **URL:** https://doi.org/10.17613/k6etx-gpj47
- **Revista/Conferencia:** (depositado en repositorio; revista no confirmada)
- **Tipo:** peer-reviewed (no confirmado)
- **Metodología:** Rolling Stylometry (Eder) para detectar varias manos en poesía dubitada.
- **Dataset:** Obra poética de Fernando de Herrera.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (solo abstract)
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Ejemplo de estilometría sobre poesía en español (relevante para Salomé Ureña / Penson).
- **Estado de verificación:** `partially_verified` — OpenAlex (registro y abstract); DOI no está en Crossref (probable DataCite) — comprobado 2026-11-29

### For the Indignity of the Text: Measuring Stylometric Robustness in Authorship Attribution under Textual Corruption

- **Clave interna:** `cuellar2026indignity` (sin entrada BibTeX: verificación parcial)
- **Título:** For the Indignity of the Text: Measuring Stylometric Robustness in Authorship Attribution under Textual Corruption
- **Autores:** Álvaro Cuéllar
- **Año:** 2026
- **DOI:** 10.14603/13e2026
- **URL:** https://doi.org/10.14603/13e2026
- **Revista/Conferencia:** Arte Nuevo
- **Tipo:** peer-reviewed (no confirmado)
- **Metodología:** Corrupción sintética progresiva de corpus de autoría segura; clasificador estándar sobre frecuencias de MFW.
- **Dataset:** Tres corpus de teatro del Siglo de Oro de autoría segura.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Robustez sustancial en un amplio rango de degradación; caída gradual cuando la corrupción domina.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Relevante para textos digitalizados con OCR imperfecto (fuentes dominicanas del XIX).
- **Estado de verificación:** `partially_verified` — OpenAlex (registro y abstract); DOI resuelve en doi.org (HTTP 302) pero no está en Crossref — comprobado 2026-11-29

## Idiolecto y teoría de la individualidad lingüística

### Author Identification, Idiolect, and Linguistic Uniqueness

- **Clave BibTeX:** `coulthard2004author`
- **Título:** Author Identification, Idiolect, and Linguistic Uniqueness
- **Autores:** M. Coulthard
- **Año:** 2004
- **DOI:** 10.1093/applin/25.4.431
- **URL:** https://doi.org/10.1093/applin/25.4.431
- **Revista/Conferencia:** Applied Linguistics 25(4):431-447
- **Tipo:** peer-reviewed
- **Metodología:** Dos medidas de similitud: proporción de vocabulario compartido y número/longitud de frases compartidas; casos forenses y de plagio.
- **Dataset:** Casos judiciales reales e incidentes de plagio estudiantil.
- **Modelos evaluados:** N/A
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Explora hasta qué punto los conceptos de idiolecto y unicidad del enunciado responden preguntas de autoría (detalle no extraído).
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Fundamento teórico del concepto 'idiolecto' que PLIM operacionaliza.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Quantitative Authorship Attribution: An Evaluation of Techniques

- **Clave BibTeX:** `grieve2007quantitative`
- **Título:** Quantitative Authorship Attribution: An Evaluation of Techniques
- **Autores:** J. Grieve
- **Año:** 2007
- **DOI:** 10.1093/llc/fqm020
- **URL:** https://doi.org/10.1093/llc/fqm020
- **Revista/Conferencia:** Literary and Linguistic Computing 22(3):251-270
- **Tipo:** peer-reviewed
- **Metodología:** Comparación de 39 tipos de medidas textuales en el mismo dataset.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** Exactitud de atribución
- **Resultados:** Propone un enfoque más preciso que combina muchas medidas textuales distintas.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Justifica el perfil estilístico multi-rasgo de PLIM frente a una sola métrica.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Register variation explains stylometric authorship analysis

- **Clave BibTeX:** `grieve2023register`
- **Título:** Register variation explains stylometric authorship analysis
- **Autores:** Jack Grieve
- **Año:** 2023
- **DOI:** 10.1515/cllt-2022-0040
- **URL:** https://doi.org/10.1515/cllt-2022-0040
- **Revista/Conferencia:** Corpus Linguistics and Linguistic Theory 19(1):47-77
- **Tipo:** peer-reviewed
- **Metodología:** Análisis estilométrico y análisis multidimensional de registro en paralelo.
- **Dataset:** Artículos periodísticos de dos columnistas.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Ambos análisis distinguen a los autores e identifican los mismos patrones subyacentes; argumenta que la estilometría funciona porque los autores escriben en registros sutilmente distintos.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Implica que PLIM debe controlar el registro/género (discurso político de Duarte vs ensayo de Hostos) al comparar.
- **Estado de verificación:** `verified_crossref` — Crossref (abstract) — comprobado 2026-11-29

### The use of textual, grammatical and sociolinguistic evidence in forensic text comparison

- **Clave BibTeX:** `turell2011textual`
- **Título:** The use of textual, grammatical and sociolinguistic evidence in forensic text comparison
- **Autores:** M. Teresa Turell
- **Año:** 2011
- **DOI:** 10.1558/ijsll.v17i2.211
- **URL:** https://doi.org/10.1558/ijsll.v17i2.211
- **Revista/Conferencia:** The International Journal of Speech, Language and the Law 17(2):211-250
- **Tipo:** peer-reviewed
- **Metodología:** Concepto de 'estilo idiolectal'; análisis cualitativo + marcación/saliencia de variables gramaticales frente a corpus general + secuencias de categorías lingüísticas.
- **Dataset:** Caso forense real en español: 4 faxes no disputados y 4 emails disputados, más un conjunto de control.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Uso preferente de 'yo' redundante y del relativo perifrástico 'el cual'; los bigramas de categorías agrupan los textos con poder discriminante.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Uno de los pocos trabajos de idiolecto en español; ofrece rasgos gramaticales concretos para el perfil estructurado.
- **Estado de verificación:** `verified_crossref` — Crossref (abstract; fecha de publicación registrada 2011-02-24) — comprobado 2026-11-29

### A Theory of Linguistic Individuality for Authorship Analysis

- **Clave BibTeX:** `nini2023theory`
- **Título:** A Theory of Linguistic Individuality for Authorship Analysis
- **Autores:** Andrea Nini
- **Año:** 2023
- **DOI:** 10.1017/9781108974851
- **URL:** https://doi.org/10.1017/9781108974851
- **Revista/Conferencia:** Cambridge Elements in Forensic Linguistics (Cambridge University Press)
- **Tipo:** book (peer-reviewed monograph, Open Access)
- **Metodología:** Teoría de la Individualidad Lingüística basada en lingüística cognitiva, con marco formal y tres experimentos computacionales (incl. likelihood ratio).
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Propone nuevas vías y un cambio de perspectiva en el análisis de autoría (detalle no extraído).
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Base teórica para definir 'identidad lingüística' en PLIM de forma interpretable.
- **Estado de verificación:** `verified_crossref` — Crossref (monografía, abstract) — comprobado 2026-11-29

### Language and Online Identities: The Undercover Policing of Internet Sexual Crime

- **Clave BibTeX:** `grant2020online`
- **Título:** Language and Online Identities: The Undercover Policing of Internet Sexual Crime
- **Autores:** Tim Grant; Nicci MacLeod
- **Año:** 2020
- **DOI:** 10.1017/9781108766425
- **URL:** https://doi.org/10.1017/9781108766425
- **Revista/Conferencia:** Cambridge University Press
- **Tipo:** book
- **Metodología:** no extraído (sin abstract disponible en la fuente consultada)
- **Dataset:** no extraído (sin abstract disponible en la fuente consultada)
- **Modelos evaluados:** N/A
- **Métricas:** no extraído (sin abstract disponible en la fuente consultada)
- **Resultados:** no extraído (sin abstract disponible en la fuente consultada)
- **Limitaciones:** no extraído (sin abstract disponible en la fuente consultada)
- **Relación con PLIM:** Contiene el capítulo 'Resources and Constraints in Abuse Identity Performance' (teoría de recursos y restricciones de la identidad lingüística); útil para el marco de 'identidad lingüística personal'.
- **Estado de verificación:** `verified_crossref` — Crossref (monografía; capítulo 10.1017/9781108766425.008) — comprobado 2026-11-29

### Idiosyncratic but not Arbitrary: Learning Idiolects in Online Registers Reveals Distinctive yet Consistent Individual Styles

- **Clave BibTeX:** `zhu2021idiosyncratic`
- **Título:** Idiosyncratic but not Arbitrary: Learning Idiolects in Online Registers Reveals Distinctive yet Consistent Individual Styles
- **Autores:** Jian Zhu; David Jurgens
- **Año:** 2021
- **DOI:** 10.18653/v1/2021.emnlp-main.25
- **URL:** https://aclanthology.org/2021.emnlp-main.25/
- **Revista/Conferencia:** Proceedings of EMNLP 2021, pp. 279-297
- **Tipo:** peer-reviewed
- **Metodología:** Comparación masiva entre autores para codificar rasgos estilísticos; tarea de sondeo por analogías; perturbación de texto.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** Identificación de autoría en textos cortos; variación inter/intra-autor
- **Resultados:** Las representaciones aprendidas codifican regularidades de los idiolectos; la variación idiolectal es distintiva pero consistente.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Operacionalización neural del idiolecto; el análisis de perturbación es aplicable para saber qué rasgos captura PLIM.
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

## Verificación de autoría

### Determining if two documents are written by the same author

- **Clave BibTeX:** `koppel2014determining`
- **Título:** Determining if two documents are written by the same author
- **Autores:** Moshe Koppel; Yaron Winter
- **Año:** 2014
- **DOI:** 10.1002/asi.22954
- **URL:** https://doi.org/10.1002/asi.22954
- **Revista/Conferencia:** Journal of the Association for Information Science and Technology 65(1):178-187
- **Tipo:** peer-reviewed
- **Metodología:** Método casi no supervisado de 'impostores': submuestreo repetido de rasgos para ver si un documento selecciona al otro frente a un conjunto de impostores.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Precisión 'sorprendentemente alta' (cifras no extraídas).
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Método AV para preguntar '¿podría este texto generado ser de Hostos?' con impostores de autores contemporáneos.
- **Estado de verificación:** `verified_crossref` — Crossref (online 2013-10-23; impreso 2014-01, vol. 65(1)) + abstract Crossref — comprobado 2026-11-29

### Overview of the Cross-Domain Authorship Verification Task at PAN 2020

- **Clave BibTeX:** `kestemont2020overview`
- **Título:** Overview of the Cross-Domain Authorship Verification Task at PAN 2020
- **Autores:** Mike Kestemont; Enrique Manjavacas; Ilia Markov; Janek Bevendorff; Matti Wiegmann; Efstathios Stamatatos; Martin Potthast; Benno Stein
- **Año:** 2020
- **DOI:** — (sin DOI)
- **URL:** https://ceur-ws.org/Vol-2696/paper_264.pdf
- **Revista/Conferencia:** CLEF 2020 Working Notes, CEUR Workshop Proceedings Vol-2696
- **Tipo:** peer-reviewed (shared-task overview)
- **Metodología:** Tarea compartida de verificación de autoría (pares de documentos).
- **Dataset:** Fanfiction en inglés, de autores no profesionales; dataset ampliado.
- **Modelos evaluados:** 13 sistemas de 10 equipos + 2 baselines
- **Métricas:** no extraído (solo abstract)
- **Resultados:** La mayor escala de datos de entrenamiento mejora el estado del arte (según el abstract).
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Protocolo de evaluación AV estándar; PLIM puede adoptar sus métricas.
- **Estado de verificación:** `verified_openalex` — OpenAlex (registro + abstract en repositorio U. Antwerp) + índice CEUR Vol-2696 (paper_264) — comprobado 2026-11-29

### Overview of the Authorship Verification Task at PAN 2023

- **Clave interna:** `stamatatos2023overview` (sin entrada BibTeX: verificación parcial)
- **Título:** Overview of the Authorship Verification Task at PAN 2023
- **Autores:** Efstathios Stamatatos; Krzysztof Kredens; Piotr Pęzik; Annina Heini; Janek Bevendorff; Benno Stein; Martin Potthast
- **Año:** 2023
- **DOI:** — (sin DOI)
- **URL:** https://openalex.org/works?search=Overview%20of%20the%20Authorship%20Verification%20Task%20at%20PAN%202023
- **Revista/Conferencia:** CEUR Workshop Proceedings (volumen no verificado)
- **Tipo:** peer-reviewed (shared-task overview)
- **Metodología:** AV entre tipos de discurso distintos (ensayos, emails, entrevistas, transcripciones de discurso).
- **Dataset:** Nuevos datasets en inglés; plataforma TIRA.
- **Modelos evaluados:** 11 equipos, 27 runs + baselines
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (solo abstract)
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** AV cross-discourse es análogo al problema de PLIM (cartas, discursos, poesía del mismo autor).
- **Estado de verificación:** `partially_verified` — OpenAlex (registro + abstract); volumen CEUR no verificado — comprobado 2026-11-29

### On the State of the Art in Authorship Attribution and Authorship Verification

- **Clave BibTeX:** `tyo2022state`
- **Título:** On the State of the Art in Authorship Attribution and Authorship Verification
- **Autores:** Jacob Tyo; Bhuwan Dhingra; Zachary C. Lipton
- **Año:** 2022
- **DOI:** 10.48550/arXiv.2209.06869
- **URL:** https://arxiv.org/abs/2209.06869
- **Revista/Conferencia:** arXiv
- **Tipo:** preprint
- **Metodología:** Survey + benchmark Valla que estandariza datasets y métricas AA/AV; 8 métodos en 15 datasets.
- **Dataset:** 15 datasets + nuevo dataset de Project Gutenberg
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** Macro-accuracy
- **Resultados:** Un modelo tradicional de n-gramas es el mejor en 5 de 7 tareas AA (76,50% vs 66,71% de un modelo BERT).
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Advierte que los baselines de n-gramas siguen siendo fuertes: PLIM debe incluirlos.
- **Estado de verificación:** `verified_arxiv` — arXiv API (2209.06869) + OpenAlex (abstract) — comprobado 2026-11-29

## Transferencia de estilo

### Deep Learning for Text Style Transfer: A Survey

- **Clave BibTeX:** `jin2022deep`
- **Título:** Deep Learning for Text Style Transfer: A Survey
- **Autores:** Di Jin; Zhijing Jin; Zhiting Hu; Olga Vechtomova; Rada Mihalcea
- **Año:** 2022
- **DOI:** 10.1162/coli_a_00426
- **URL:** https://doi.org/10.1162/coli_a_00426
- **Revista/Conferencia:** Computational Linguistics 48(1):155-205
- **Tipo:** peer-reviewed (survey)
- **Metodología:** Revisión sistemática de >100 artículos de transferencia neuronal de estilo desde 2017.
- **Dataset:** N/A (survey)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** Discute evaluación (detalle no extraído)
- **Resultados:** Taxonomía de formulaciones, datasets, evaluación y métodos con datos paralelos y no paralelos.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Marco conceptual de la generación 'en el estilo de' y de su evaluación.
- **Estado de verificación:** `verified_crossref` — Crossref (abstract) — comprobado 2026-11-29

### Reformulating Unsupervised Style Transfer as Paraphrase Generation

- **Clave BibTeX:** `krishna2020reformulating`
- **Título:** Reformulating Unsupervised Style Transfer as Paraphrase Generation
- **Autores:** Kalpesh Krishna; John Wieting; Mohit Iyyer
- **Año:** 2020
- **DOI:** 10.18653/v1/2020.emnlp-main.55
- **URL:** https://aclanthology.org/2020.emnlp-main.55/
- **Revista/Conferencia:** Proceedings of EMNLP 2020, pp. 737-762
- **Tipo:** peer-reviewed
- **Metodología:** Fine-tuning de LMs preentrenados sobre paráfrasis generadas automáticamente (STRAP); revisión de 23 artículos de evaluación.
- **Dataset:** Nuevo dataset de 15M oraciones en 11 estilos.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** Evaluación humana y automática; proponen variantes corregidas de métricas
- **Resultados:** Supera al estado del arte; las métricas automáticas existentes pueden 'trucarse' fácilmente.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Advertencia metodológica para las métricas automáticas de PLIM.
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

### A Recipe for Arbitrary Text Style Transfer with Large Language Models

- **Clave BibTeX:** `reif2022recipe`
- **Título:** A Recipe for Arbitrary Text Style Transfer with Large Language Models
- **Autores:** Emily Reif; Daphne Ippolito; Ann Yuan; Andy Coenen; Chris Callison-Burch; Jason Wei
- **Año:** 2022
- **DOI:** 10.18653/v1/2022.acl-short.94
- **URL:** https://aclanthology.org/2022.acl-short.94/
- **Revista/Conferencia:** Proceedings of ACL 2022 (Volume 2: Short Papers), pp. 837-848
- **Tipo:** peer-reviewed
- **Metodología:** 'Augmented zero-shot learning': transferencia de estilo como reescritura con solo una instrucción en lenguaje natural.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Resultados prometedores en estilos estándar y transformaciones arbitrarias.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Base de la condición 'prompt zero-shot' de PLIM.
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

### STEER: Unified Style Transfer with Expert Reinforcement

- **Clave BibTeX:** `hallinan2023steer`
- **Título:** STEER: Unified Style Transfer with Expert Reinforcement
- **Autores:** Skyler Hallinan; Faeze Brahman; Ximing Lu; Jaehun Jung; Sean Welleck; Yejin Choi
- **Año:** 2023
- **DOI:** 10.18653/v1/2023.findings-emnlp.506
- **URL:** https://aclanthology.org/2023.findings-emnlp.506/
- **Revista/Conferencia:** Findings of EMNLP 2023, pp. 7546-7562
- **Tipo:** peer-reviewed
- **Metodología:** Corpus de pares generado con product-of-experts en decodificación + RL off-policy con recompensas de grano fino.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** Modelo 226 veces menor que GPT-3 175B
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Estado del arte; supera a GPT-3 175B instruction-tuned en calidad global de transferencia.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Alternativa RL para la transferencia a estilo objetivo. Nota: STEER es de Hallinan et al., no de Patel et al.
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

### Low-Resource Authorship Style Transfer: Can Non-Famous Authors Be Imitated?

- **Clave BibTeX:** `patel2022lowresource`
- **Título:** Low-Resource Authorship Style Transfer: Can Non-Famous Authors Be Imitated?
- **Autores:** Ajay Patel; Nicholas Andrews; Chris Callison-Burch
- **Año:** 2022
- **DOI:** 10.48550/arXiv.2212.08986
- **URL:** https://arxiv.org/abs/2212.08986
- **Revista/Conferencia:** arXiv
- **Tipo:** preprint
- **Metodología:** Tarea de transferencia de estilo de autoría con pocos recursos.
- **Dataset:** Autores de Reddit; ~16 posts (~500 palabras) del autor objetivo.
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (solo abstract)
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Los autores dominicanos tienen corpus limitados (p.ej. Duarte): escenario de pocos recursos.
- **Estado de verificación:** `verified_arxiv` — arXiv API (abstract) — comprobado 2026-11-29

### Authorship Style Transfer with Policy Optimization

- **Clave BibTeX:** `liu2024authorship`
- **Título:** Authorship Style Transfer with Policy Optimization
- **Autores:** Shuai Liu; Shantanu Agarwal; Jonathan May
- **Año:** 2024
- **DOI:** 10.48550/arXiv.2403.08043
- **URL:** https://arxiv.org/abs/2403.08043
- **Revista/Conferencia:** arXiv
- **Tipo:** preprint
- **Metodología:** Técnica en dos etapas 'tune-and-optimize' (PEFT + optimización de políticas) para transferencia con pocos ejemplos.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Supera baselines del estado del arte en transferencia de autoría y de estilo de lengua nativa.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Alternativa paramétrica para escenarios de pocos datos.
- **Estado de verificación:** `verified_arxiv` — arXiv API (título/fecha) + OpenAlex (abstract) — comprobado 2026-11-29

## Personalización y RAG de estilo

### LaMP: When Large Language Models Meet Personalization

- **Clave BibTeX:** `salemi2024lamp`
- **Título:** LaMP: When Large Language Models Meet Personalization
- **Autores:** Alireza Salemi; Sheshera Mysore; Michael Bendersky; Hamed Zamani
- **Año:** 2024
- **DOI:** 10.18653/v1/2024.acl-long.399
- **URL:** https://aclanthology.org/2024.acl-long.399/
- **Revista/Conferencia:** Proceedings of ACL 2024 (Volume 1: Long Papers), pp. 7370-7392
- **Tipo:** peer-reviewed
- **Metodología:** Benchmark de personalización (7 tareas: 3 de clasificación, 4 de generación) + dos enfoques de recuperación aumentada desde el perfil del usuario (term matching, semantic matching, time-aware).
- **Dataset:** LaMP
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** La recuperación aumentada es eficaz para personalizar salidas, en zero-shot y con fine-tuning.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Antecedente directo del 'style-RAG' de PLIM (recuperar textos del propio autor como contexto).
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

### Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

- **Clave BibTeX:** `lewis2020retrieval`
- **Título:** Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
- **Autores:** Patrick Lewis; Ethan Perez; Aleksandra Piktus; Fabio Petroni; Vladimir Karpukhin; Naman Goyal; Heinrich Küttler; Mike Lewis; Wen-tau Yih; Tim Rocktäschel; Sebastian Riedel; Douwe Kiela
- **Año:** 2020
- **DOI:** 10.48550/arXiv.2005.11401
- **URL:** https://arxiv.org/abs/2005.11401
- **Revista/Conferencia:** NeurIPS 2020 (según comentario arXiv; actas no verificadas aquí)
- **Tipo:** preprint (aceptado en NeurIPS 2020 según arXiv)
- **Metodología:** Modelos RAG que combinan memoria paramétrica (seq2seq) y no paramétrica (índice vectorial denso de Wikipedia).
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (solo abstract)
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Arquitectura base del style-RAG de PLIM (aunque RAG original recupera conocimiento, no estilo).
- **Estado de verificación:** `verified_arxiv` — arXiv API (comentario: 'Accepted at NeurIPS 2020') — comprobado 2026-11-29

### LoRA: Low-Rank Adaptation of Large Language Models

- **Clave BibTeX:** `hu2021lora`
- **Título:** LoRA: Low-Rank Adaptation of Large Language Models
- **Autores:** Edward J. Hu; Yelong Shen; Phillip Wallis; Zeyuan Allen-Zhu; Yuanzhi Li; Shean Wang; Lu Wang; Weizhu Chen
- **Año:** 2021
- **DOI:** 10.48550/arXiv.2106.09685
- **URL:** https://arxiv.org/abs/2106.09685
- **Revista/Conferencia:** arXiv (versión en conferencia no verificada aquí)
- **Tipo:** preprint
- **Metodología:** Congelar pesos y añadir matrices de descomposición de bajo rango entrenables por capa.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** RoBERTa, DeBERTa, GPT-2, GPT-3
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Reduce parámetros entrenables 10.000x y memoria GPU 3x frente a fine-tuning completo con GPT-3 175B, con calidad igual o mejor.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Técnica usada por Liu et al. 2024; posible condición paramétrica de PLIM.
- **Estado de verificación:** `verified_arxiv` — arXiv API (abstract) — comprobado 2026-11-29

### Evaluating Style-Personalized Text Generation: Challenges and Directions

- **Clave BibTeX:** `jangra2026evaluating`
- **Título:** Evaluating Style-Personalized Text Generation: Challenges and Directions
- **Autores:** Anubhav Jangra; Bahareh Sarrafzadeh; Silviu Cucerzan; Adrian de Wynter; Sujay Kumar Jauhar
- **Año:** 2026
- **DOI:** 10.18653/2026.emnlp-main.168
- **URL:** https://doi.org/10.18653/2026.emnlp-main.168
- **Revista/Conferencia:** Proceedings of EMNLP 2026, pp. 3854-3878
- **Tipo:** peer-reviewed
- **Metodología:** Examen crítico de métricas (BLEU, embeddings, LLM-as-judge) con un benchmark de discriminación de estilo: 8 tareas de escritura, 3 escenarios (dominio, atribución, personalizado vs no personalizado).
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** BLEU, embeddings, LLM-as-judge
- **Resultados:** Los ensambles de métricas diversas superan consistentemente a evaluadores únicos.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Respalda el diseño de evaluación multi-métrica de PLIM y la cautela con LLM-as-judge.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract). Nota: el prefijo DOI '10.18653/2026...' (sin 'v1') es el registrado en Crossref. — comprobado 2026-11-29

## LLMs como analistas de autoría

### Can Large Language Models Identify Authorship?

- **Clave BibTeX:** `huang2024can`
- **Título:** Can Large Language Models Identify Authorship?
- **Autores:** Baixiang Huang; Canyu Chen; Kai Shu
- **Año:** 2024
- **DOI:** 10.18653/v1/2024.findings-emnlp.26
- **URL:** https://aclanthology.org/2024.findings-emnlp.26/
- **Revista/Conferencia:** Findings of EMNLP 2024, pp. 445-460
- **Tipo:** peer-reviewed
- **Metodología:** LLMs en verificación zero-shot y atribución entre 10 y 20 candidatos; integración de rasgos lingüísticos explícitos para guiar el razonamiento.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** no extraído (solo abstract)
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Los LLM muestran competencia en ambas tareas sin fine-tuning específico y aportan explicaciones.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Permite usar un LLM como juez/verificador adicional en PLIM (con cautela, ver Jangra et al. 2026).
- **Estado de verificación:** `verified_acl` — ACL Anthology (abstract) + Crossref DOI — comprobado 2026-11-29

## Estilometría de texto generado por IA

### Stylometric comparisons of human versus AI-generated creative writing

- **Clave BibTeX:** `osullivan2025stylometric`
- **Título:** Stylometric comparisons of human versus AI-generated creative writing
- **Autores:** James O'Sullivan
- **Año:** 2025
- **DOI:** 10.1057/s41599-025-05986-3
- **URL:** https://doi.org/10.1057/s41599-025-05986-3
- **Revista/Conferencia:** Humanities and Social Sciences Communications 12
- **Tipo:** peer-reviewed
- **Metodología:** Burrows' Delta sobre MFW + clustering jerárquico y MDS.
- **Dataset:** Dataset balanceado de cuentos a partir de prompts narrativos predefinidos.
- **Modelos evaluados:** GPT-3.5, GPT-4, Llama 70b
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (abstract truncado)
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Mismo instrumental (Delta + clustering) que PLIM para separar humano vs máquina.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

### Stylometry recognizes human and LLM-generated texts in short samples

- **Clave BibTeX:** `przystalski2026stylometry`
- **Título:** Stylometry recognizes human and LLM-generated texts in short samples
- **Autores:** Karol Przystalski; Jan K. Argasiński; Iwona Grabska-Gradzińska; Jeremi K. Ochab
- **Año:** 2026
- **DOI:** 10.1016/j.eswa.2025.129001
- **URL:** https://doi.org/10.1016/j.eswa.2025.129001
- **Revista/Conferencia:** Expert Systems with Applications 296:129001
- **Tipo:** peer-reviewed
- **Metodología:** Benchmark basado en Wikipedia: resúmenes humanos, textos puramente generados y textos procesados por LLM; estilometría.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** GPT-3.5/4, LLaMa 2/3, Orca, Falcon
- **Métricas:** no extraído (solo abstract)
- **Resultados:** no extraído (abstract truncado)
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Muestra que la estilometría detecta LLMs en muestras cortas: el 'acento' del modelo es medible.
- **Estado de verificación:** `verified_crossref` — Crossref (impreso 2026-01, vol. 296) + OpenAlex (abstract) — comprobado 2026-11-29

## Diversidad léxica

### MTLD, vocd-D, and HD-D: A validation study of sophisticated approaches to lexical diversity assessment

- **Clave BibTeX:** `mccarthy2010mtld`
- **Título:** MTLD, vocd-D, and HD-D: A validation study of sophisticated approaches to lexical diversity assessment
- **Autores:** Philip M. McCarthy; Scott Jarvis
- **Año:** 2010
- **DOI:** 10.3758/BRM.42.2.381
- **URL:** https://doi.org/10.3758/BRM.42.2.381
- **Revista/Conferencia:** Behavior Research Methods 42(2):381-392
- **Tipo:** peer-reviewed
- **Metodología:** no extraído (sin abstract disponible en la fuente consultada)
- **Dataset:** no extraído (sin abstract disponible en la fuente consultada)
- **Modelos evaluados:** N/A
- **Métricas:** MTLD, vocd-D, HD-D
- **Resultados:** no extraído (sin abstract disponible en la fuente consultada)
- **Limitaciones:** no extraído (sin abstract disponible en la fuente consultada)
- **Relación con PLIM:** Define/valida MTLD, métrica de diversidad léxica robusta a la longitud que PLIM usará para medir homogeneización.
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (sin abstract) — comprobado 2026-11-29

### Cutting the Gordian Knot: The Moving-Average Type-Token Ratio (MATTR)

- **Clave BibTeX:** `covington2010cutting`
- **Título:** Cutting the Gordian Knot: The Moving-Average Type-Token Ratio (MATTR)
- **Autores:** Michael A. Covington; Joe D. McFall
- **Año:** 2010
- **DOI:** 10.1080/09296171003643098
- **URL:** https://doi.org/10.1080/09296171003643098
- **Revista/Conferencia:** Journal of Quantitative Linguistics 17(2):94-100
- **Tipo:** peer-reviewed
- **Metodología:** Algoritmo de TTR sobre ventana móvil, independiente de la longitud del texto.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** N/A
- **Métricas:** MATTR
- **Resultados:** La medida detecta cambios dentro de un texto y diferencias entre textos.
- **Limitaciones:** no extraído (solo abstract)
- **Relación con PLIM:** Métrica de diversidad léxica de PLIM (complementa a MTLD).
- **Estado de verificación:** `verified_crossref` — Crossref + OpenAlex (abstract) — comprobado 2026-11-29

## PLN en español

### Spanish Pre-trained BERT Model and Evaluation Data

- **Clave BibTeX:** `canete2020spanish`
- **Título:** Spanish Pre-trained BERT Model and Evaluation Data
- **Autores:** José Cañete; Gabriel Chaperon; Rodrigo Fuentes; Jou-Hui Ho; Hojin Kang; Jorge Pérez
- **Año:** 2020
- **DOI:** 10.48550/arXiv.2308.02976
- **URL:** https://arxiv.org/abs/2308.02976
- **Revista/Conferencia:** PML4DC Workshop @ ICLR 2020 (según comentario arXiv; depositado en arXiv en 2023)
- **Tipo:** preprint (workshop)
- **Metodología:** BERT preentrenado solo con datos en español (BETO) + compilación de benchmarks estilo GLUE.
- **Dataset:** no extraído (solo abstract)
- **Modelos evaluados:** BERT en español
- **Métricas:** no extraído (solo abstract)
- **Resultados:** Mejor que modelos multilingües en la mayoría de tareas.
- **Limitaciones:** Español contemporáneo; no cubre variedades históricas.
- **Relación con PLIM:** Codificador en español para la similitud semántica/estilística; ilustra la falta de modelos para español histórico caribeño.
- **Estado de verificación:** `verified_arxiv` — arXiv API (abstract y comentario) — comprobado 2026-11-29

## Ítems no verificados o no encontrados

### Resources and constraints in linguistic identity performance: a theory of authorship
- **Autores:** Tim Grant; Nicci MacLeod
- **Año:** 2018 (supuesto)
- **Revista:** Language and Law / Linguagem e Direito (supuesto)
- **Estado de verificación:** `unverified` — comprobado 2026-11-29
- **Qué se comprobó:** Búsqueda bibliográfica en Crossref (query.bibliographic) sin coincidencias; solo se encontró el capítulo relacionado 'Resources and Constraints in Abuse Identity Performance' (10.1017/9781108766425.008) en el libro de 2020, que sí se incluye (grant2020online). Una búsqueda web mencionó un trabajo de Grant & MacLeod en core.ac.uk sin metadatos verificables.

### STEER (atribuido a Patel et al. en la tarea)
- **Autores:** Patel et al. (atribución incorrecta)
- **Año:** -
- **Revista:** -
- **Estado de verificación:** `not_found` — comprobado 2026-11-29
- **Qué se comprobó:** No existe un 'STEER' de Patel et al. STEER es de Hallinan et al. (Findings EMNLP 2023, verificado). Los trabajos de Patel et al. verificados son LISA (2023), StyleDistance (2025) y Low-Resource Authorship Style Transfer (2022).
