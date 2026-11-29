# Descubrimiento del corpus histórico: 2026-11-29

Ámbito: corpus histórico (PLIM Research Lab).
Alcance: localizar, verificar y descargar textos auténticos y legalmente utilizables, y construir el manifiesto de procedencia.
Salidas: `datasets/raw/<author_id>/<document_id>/`, `datasets/manifests/documents.jsonl` (48 entradas) y `datasets/manifests/authors_catalog.csv`.

User-Agent de todas las peticiones: `PLIM-Research-Lab/0.1 (academic research)`. Se hicieron pausas de 1 a 4 s entre peticiones. No se eludió ningún login, desafío de Cloudflare, préstamo controlado ni DRM. Los scripts se ejecutaron desde el scratchpad con `python3 -I`. Ningún archivo descargado se ejecutó.

## 1. Resumen

| Autor | Docs descargados (primarios + duplicados) | Obras con descarga | Palabras de autor aprox. en docs `allowed` | Estado |
|---|---|---|---|---|
| Hostos | 4 (todos primarios) | 4 | ≈221k (más ≈75k en `pending`) | Objetivo cumplido |
| Salomé Ureña | 2 (1 + 1 duplicado) | 1 (≈30 poemas) | ≈27k | Volumen justo; una sola edición; falta la obra posterior a 1880 |
| Penson | 2 (1 + 1 duplicado) | 1 (11 tradiciones) | ≈98k | Volumen suficiente; un solo libro y un solo género |
| Duarte | 0 | 0 | 0 | No alcanzado |
| Bosch | 0 (solo catálogo) | — | — | Bloqueado (protegido) |
| Balaguer | 0 (solo catálogo) | — | — | Bloqueado (protegido) |

Las cifras de palabras son estimaciones brutas: tokens separados por espacio del OCR sin corregir, menos los paratextos identificados. No son recuentos depurados.

## 2. Qué se buscó y qué respondió cada fuente

| Fuente | Consulta / URL | Resultado |
|---|---|---|
| es.wikisource API | `action=parse` de `Autor:Eugenio María de Hostos`; `Autor:Salomé Ureña`, `Autor:Salomé Ureña de Henríquez`, `Autor:César Nicolás Penson`, `Autor:Juan Pablo Duarte`; `list=search` / `prefixsearch` / `intitle:` | Hostos: la página existe, pero sus tres obras son escaneos marcados «A transcribir», sin texto. Las demás páginas de autor no existen (`missingtitle`). Las búsquedas no devolvieron textos de Duarte, Salomé ni Penson. |
| Project Gutenberg | `gutendex.com/books/?search=…` (timeout >120 s); `www.gutenberg.org/ebooks/search/?query=hostos/penson/ureña/duarte` | HTTP 503 en las cuatro consultas. Sin resultados utilizables. |
| Internet Archive | `advancedsearch.php` por creator y título; `/metadata/<id>` | Fuente principal. Ver §3. Los volúmenes de *Obras completas* de Hostos (1939) en IA (`cartas0004emde`, `diario0002emde`, `laperegrinaciond0008emde`…) pertenecen a `inlibrary/printdisabled`; el PDF y el djvu.txt devuelven HTTP 401 (préstamo controlado). No se usaron. |
| BNPHU (bd.bnphu.gob.do, DSpace 7) | Páginas handle semilla BNPHU/585 y BNPHU/214 (HTTP 200); API REST `/server/api/pid/find`, `/discover/search/objects`, bundles/bitstreams | Metadatos públicos y muy ricos (primeras ediciones de Hostos 1887/1888, Salomé 1880/1920, Penson 1877/1891, Serra 1915, Ideario de Duarte 1953). **Todos** los bitstreams (ORIGINAL y TEXT) devuelven **HTTP 401 «Authentication is required»**; `canDownload` = 0 para usuarios anónimos. Se catalogaron como `pending`. robots.txt solo prohíbe `/search` (UI), `/admin`, etc. |
| AGN (colecciones.agn.gob.do) | Las dos fichas semilla de Duarte | **HTTP 403**, página de desafío de Cloudflare («Just a moment… Enable JavaScript and cookies»). `robots.txt`: sin respuesta (código 000). |
| Biblioteca Digital Hispánica (bdh.bne.es) | `bnesearch/Search.do?text=hostos/penson/juan+pablo+duarte` | **HTTP 403**: «SE HA BLOQUEADO EL ACCESO POR PARTE DE LOS SISTEMAS DE SEGURIDAD DE BIBLIOTECA NACIONAL DE ESPAÑA» (Cloudflare 1000s). La consulta con «ureña» devolvió HTTP 400 (URL sin codificar). |
| Biblioteca Virtual Miguel de Cervantes | `/buscador/?q=…` | HTTP 403 (Cloudflare). |
| BVMC, portal Hostos | `/portales/eugenio_maria_de_hostos/` y `/su_obra_catalogo/` | HTTP 200 dos veces. El portal declara que tiene primeras ediciones (Derecho, Sociología, *Moral social*…) y las ediciones española y chilena de *La peregrinación de Bayoán*. Las peticiones siguientes (`/obras/autor/…`, `/obra/cartas/`, `/obra/moral-social/`, etc.) devolvieron HTTP 403 (Cloudflare). |
| HathiTrust | `catalog.hathitrust.org/Search/Home?lookfor=…` (5 consultas) | HTTP 403 (desafío de Cloudflare). |
| Google Books API | `googleapis.com/books/v1/volumes?q=…&filter=free-ebooks` | «Quota exceeded … Queries per day» (clave anónima compartida). Sin resultados. |
| Academia Dominicana de la Historia | PDFs localizados por búsqueda web: `catalogo.academiadominicanahistoria.org.do/opac-tmpl/files/libros/AlfauDuran-Vetilio-IdeariodeDuarteysuProyectodeConstitucion-2006.pdf`, `…/RodriguezDemoriziE_Apuntes_Rosa_Duarte_1970.pdf` (y la ed. 1994) | **No descargados**: el `robots.txt` del host declara `User-agent: * / Disallow: /` (con `Crawl-delay: 60`). Ver §5. |
| Senado RD, memoria histórica | Bitstreams aparecidos en la búsqueda web sobre el «Proyecto de Ley Fundamental» | Son proyectos de ley de 2008 y 2021 sin relación con Duarte. Descartados. |
| IA: José Gabriel García | *Rasgos biográficos de dominicanos célebres* (1875) y *Compendio de la historia de Santo Domingo* (1893-94), revisados con grep en el scratchpad | Mencionan a Duarte (más de 60 veces en los vols. 1-2 del *Compendio*), pero no se encontraron documentos de Duarte transcritos literalmente. No se descargaron al corpus. |

## 3. Qué se descargó

Cada carpeta contiene: `original_scan.pdf` (archivo original), `original_djvu.txt` (OCR del repositorio), `ia_metadata.json`, `download_log.json` (URL, bytes, SHA-256, coincidencia con el MD5 de IA: **todas coinciden**), `extracted.txt` y `extraction_meta.json`.

| document_id | Edición | Repositorio / procedencia | Extracción | Palabras brutas | Estado |
|---|---|---|---|---|---|
| `hostos_moral_social_1906_columbia` | Madrid, Bailly-Baillière, 1906 (2.ª ed.; 1.ª 1888) | IA `ldpd_10797267_000`, Columbia Univ. Libraries | pdftotext (capa ABBYY 11) | 67 430 | allowed |
| `hostos_tratado_sociologia_1904_harvard` | Madrid, Bailly-Baillière, 1904 | IA `tratadodesociol00hostgoog` (Google/Harvard) | OCR IA (PDF solo imagen) | 75 422 | **pending** (ver §6) |
| `hostos_lecciones_derecho_constitucional_1908_bne` | París, Ollendorff, 1908 (nueva ed.; 1.ª 1887) | IA `lecciones-de-derecho-constitucional`, subido por F. Ignacio Larramendi a partir del ejemplar BNE HA 19367 | OCR IA tesseract (capa PDF descartada por letras espaciadas) | 131 025 | allowed |
| `hostos_memoria_certamen_1872_chile` | Santiago de Chile, 1873 | IA `memoriaspremiad00hostgoog` (Google) | OCR IA | 81 516 (≈29 840 de Hostos) | allowed (aislar la memoria A) |
| `salome_poesias_1880_ia_uc` | Santo Domingo, García Hermanos, 1880 | IA `poesiasdesalomu00henrgoog` (Google/UC) | OCR IA | 29 805 | allowed |
| `salome_poesias_1880_ia_witness2` | ídem | IA `poesias-salome-urena` (subida de usuario) | OCR IA | 26 163 | pending (duplicado) |
| `penson_cosas_anejas_1891_harvard` | Santo Domingo, Imprenta Quisqueya, 1891 | IA `cosasaejastradi00pensgoog` (Google/Harvard) | OCR IA | 105 300 | allowed |
| `penson_cosas_anejas_1891_ia_witness2` | ídem | IA `cosas-anejas` (subida de usuario) | OCR IA | 104 144 | pending (duplicado) |

Los dos «witness2» son la misma edición. Se guardan solo para colación y corrección de OCR (su OCR es algo más limpio) y **no deben contarse como muestras independientes**.

## 4. Calidad de OCR

No hay Tesseract local y no se hizo OCR propio; todo el texto procede de capas o archivos OCR de los repositorios. La heurística usada es la proporción de tokens con símbolos o mezclas anómalas de letras y dígitos, y la proporción de tokens de una sola letra.

- Moral social 1906, capa ABBYY 11: muy buena (ruido ≈0,003). El `djvu.txt` de ese ítem solo tiene unas 32k palabras y está incompleto; no se usó.
- Lecciones 1908: el OCR tesseract de IA es bueno (ruido ≈0,002). La capa embebida del PDF tiene palabras con letras espaciadas (≈13 % de tokens de una letra) y se rechazó.
- Escaneos de Google (ABBYY 8): aceptables (ruido 0,014 en Penson y ≈0,03 en Salomé). Hay errores en capitulares y mayúsculas, guiones y «¬» de fin de línea, y unas 1 100 palabras de boilerplate bilingüe de Google al inicio de cada archivo.
- Memorias 1873: usa grafía chilena de Bello (*i* por *y*, *j* por *g*). Es ortografía original, no error de OCR, pero es un confusor estilométrico.
- Recomendación: antes de normalizar, colacionar Penson y Salomé con sus dos testimonios, y eliminar el boilerplate y los paratextos (pendiente).

## 5. Razonamiento legal (orientativo; **no constituye asesoría legal**)

- **Jurisdicción principal: República Dominicana, Ley 65-00.** Plazo general de vida del autor + 70 años, contado desde el 1 de enero siguiente a la muerte. Hostos (m. 1903), Salomé Ureña (m. 1897), Penson (m. 1901) y Duarte (m. 1876) están en dominio público desde hace décadas. Los plazos de leyes anteriores, más cortos, llevan a la misma conclusión.
- **EE. UU. / Puerto Rico:** a 2026, las obras publicadas antes de 1931 están en dominio público. Todas las ediciones descargadas son de 1873 a 1908.
- **España:** los autores fallecidos antes del 7-12-1987 tienen vida + 80 años. Los cuatro autores están en dominio público. Caso relevante: Pedro Henríquez Ureña (m. 1946), editor de Salomé en 1920 y prologuista de la *Antología* de Hostos (1952), está en dominio público en RD desde 2017, pero en España sigue protegido hasta el 31-12-2026.
- **Bosch (m. 2001) y Balaguer (m. 2002):** protegidos en RD hasta el 31-12-2071 y el 31-12-2072. Solo se catalogaron; no se descargó ningún texto completo.
- **Ediciones modernas de obras en dominio público:** el texto del autor sigue libre, pero prólogos, notas, selección y aparato crítico pueden estar protegidos. Casos detectados:
  - *Ideario de Duarte* y *Apuntes de Rosa Duarte*: Alfau Durán (m. 1985) y Rodríguez Demorizi (m. 1986), protegidos hasta 2055 y 2056.
  - *Obras completas* de Hostos (1939): aparato familiar con fechas no verificadas.
  - *Antología* de Hostos (1952).
  - Ediciones de 1951 y 1968 de *Cosas añejas*.
  - *Reseña* de Penson (1980).
- **Licencias de digitalización:** Larramendi declara CC BY-NC-ND 4.0 y BNPHU declara CC BY-NC-ND 3.0 US sobre reproducciones fieles de obras en dominio público. Una reproducción servil no suele generar nuevos derechos sobre el texto. Aun así, se respeta el uso no comercial y no se redistribuyen los archivos. Los escaneos de Google traen pautas de uso no comercial, que no son una licencia de copyright. No se consultaron sistemas de Google de forma automatizada salvo la API pública, que respondió con error de cuota.
- **robots.txt:** se respetó. ADH prohíbe todo acceso automatizado, así que sus PDF quedan para recuperación manual por el investigador. Esa recuperación tampoco resuelve el problema del aparato protegido.

## 6. Material de terceros y problemas de autoría detectados

- **Tratado de sociología (1904):** la nota «AL LECTOR» dice que la obra «se publica tal como la recogieron de labios del Sr. Hostos sus discípulos de 1901, en sus improvisaciones orales», y que Hostos no revisó el manuscrito. Es una transcripción mediada de lecciones orales. Queda en `pending` hasta que el equipo decida si se admite.
- **Moral social (1906):** apéndices «Obras del autor» y «La opinión de eminentes hombres [y de la prensa]» (pp. 245-262).
- **Lecciones (1908):** «Noticia biográfica» preliminar de terceros (reproducida de *Eugenio M. Hostos: Biografía y bibliografía*, 1905).
- **Memorias premiadas (1873):** volumen de autoría mixta. Solo es de Hostos la memoria A (líneas ≈4724-8859 de `extracted.txt`). La memoria B es de Ambrosio Letelier, y el resto son documentos oficiales.
- **Poesías (1880):** nota preliminar de la Sociedad «Amigos del País» y apéndice con la lista de suscriptores.
- **Cosas añejas (1891):** «Prólogo» de un tercero (pp. I-VII; firma no localizada en el OCR). El «Prefacio» es del autor, firmado «El Autor. Santo Domingo, enero de 1891». Las «Notas» finales contienen documentos de archivo (sentencia de los reos de Galindo, 1822) y coplas populares recitadas por una informante.

## 7. Huecos y próximos pasos

1. **Duarte:** no hay ningún texto descargado. Fuentes localizadas:
   - Fichas AGN (403 de Cloudflare).
   - BNPHU/1821, *Ideario de Duarte* (1953; requiere login).
   - BNPHU/735, Serra, *Apuntes para la historia de los Trinitarios* (1915; juramento trinitario de atribución secundaria; requiere login).
   - PDFs de ADH (bloqueados por robots.txt y con aparato protegido).

   Hace falta que un investigador los recupere manualmente con su navegador o con cuenta BNPHU, y que aísle los pasajes de Duarte (Proyecto de Ley Fundamental, cartas, versos). Es previsible que el total quede por debajo de 20k palabras. No se incluyeron citas populares sin respaldo documental.
2. **Salomé:** hacen falta *Poesías* (1920, BNPHU/891) para los poemas tardíos («Mi Pedro», «Sombras») y alguna fuente de cartas. No se localizó epistolario de acceso abierto.
3. **Penson:** hace falta *La mujer* (1877, BNPHU/1866) como segundo género (ensayo). Su volumen es pequeño (≈2,5-3k palabras, estimado por el tamaño del TEXT bitstream).
4. **Hostos:** faltan *La peregrinación de Bayoán* (1863 y 2.ª ed. chilena; BVMC tras Cloudflare) para el género novela y *Cartas* / *Diario* (1939; restringidos) para el epistolar. Las primeras ediciones de *Moral social* (1888) y *Lecciones* (1887) están en BNPHU, con login.
5. **Fuentes con muros de acceso** (BNPHU con login; AGN, BDH, BVMC y HathiTrust con Cloudflare): una persona puede consultarlas legítimamente con su navegador. En esta fase no se hizo, para no eludir controles de acceso.
6. Validar las firmas de los paratextos (prólogo de *Cosas añejas*, nota preliminar de 1880) sobre las imágenes de las páginas antes de segmentar.


## Fe de erratas (2026-11-29, registro de ampliación)

El plazo de vida + 70 años no figura en el texto original de la Ley 65-00. Su art. 21 fijaba
50 años; la Ley 424-06, art. 36, lo elevó a 70, contados desde el 1 de enero siguiente a la
muerte (art. 28). Las conclusiones sobre los autores de este registro no cambian.
