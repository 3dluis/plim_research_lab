# Ampliación del corpus histórico: 2026-11-29

Ámbito: corpus histórico (PLIM Research Lab). Continúa `corpus_discovery_2026-11-29.md`.
Objetivo: añadir autores de control del mismo género y periodo (para separar género/época de identidad autoral), más obras de Penson y Salomé Ureña, textos de Duarte y vías de licencia para Bosch y Balaguer.
Salidas: carpetas nuevas en `datasets/raw/<author_id>/<document_id>/` y en `datasets/raw/anthologies/`, y `datasets/manifests/documents_proposed.jsonl` (37 registros: 27 con descarga y 10 solo de catálogo). No se modificaron `datasets/manifests/documents.jsonl` ni `configs/`.

Condiciones de trabajo: User-Agent `PLIM-Research-Lab/0.1 (academic research)`, sin correo; pausas de 1 a 2 s entre peticiones; todas las descargas desde `archive.org`. No se eludió ningún login, desafío de Cloudflare, préstamo controlado ni `robots.txt`. Los scripts (en el scratchpad de la sesión) se ejecutaron con `python3 -I`; ningún archivo descargado se ejecutó. Total descargado: unos 250 MB; el archivo más grande pesa 41 MB. Todas las descargas coinciden con el MD5 que publica IA (`download_log.json`).

Ningún texto de este log ni del corpus se generó con IA en sustitución de una fuente. Los recuentos de palabras son tokens separados por espacio del OCR bruto; las cifras «de autor» descuentan los rangos de paratexto identificados y son aproximadas.

## 1. Resumen por autor

| Autor | Papel | Género | Obras / unidades descargadas | Palabras de autor aprox. | Estado propuesto |
|---|---|---|---|---|---|
| José Joaquín Pérez (m. 1900) | control | poesía | *Fantasías indíjenas* (1877); 4 poemas en *Parnaso antillano* (1918) | ≈24 500 + 2 200 | allowed |
| Gertrudis Gómez de Avellaneda (m. 1873) | control | poesía | *Poesías* (1841); *Poesías líricas* (1877) | ≈21 600 + 63 800 (con solapamiento) | allowed |
| José Gautier Benítez (m. 1880) | control | poesía | *Poesías* (ed. 1929) | ≈21 400 | allowed |
| Gastón F. Deligne (m. 1913) | control | poesía | 6 poemas en *Parnaso antillano* | ≈3 400 | allowed (volumen bajo) |
| Félix María del Monte (m. 1899) | control | poesía | 3 poemas en *Parnaso* | ≈300 | allowed (insuficiente) |
| Lola Rodríguez de Tió (m. 1924) | control | poesía | 2 poemas en *Parnaso* | ≈220 | allowed (insuficiente) |
| Manuel de Jesús Galván (m. 1910) | control | novela histórica | *Enriquillo* (1882) + 2.º testimonio | ≈170 700 | allowed / witness pending |
| Javier Angulo Guridi (m. 1884) | control | tradición | *La campana del higo* (1866) | ≈26 800 | allowed (OCR pobre) |
| Ricardo Palma (m. 1919) | control fuera de la región | tradición | *Tradiciones* (1872); series 7.ª-8.ª (1893); *Mis últimas tradiciones* (1906) | ≈82 300 + 121 900 + 149 600 | allowed |
| Américo Lugo (m. 1952) | control | ensayo | *A punto largo* (1901); *La intervención americana* (1916); *El plan de validación* (1922); *El nacionalismo dominicano* (1923) | ≈39 500 + 5 800 + 3 600 + 3 800 | allowed (el de 1923, pending) |
| Emiliano Tejera (m. 1923) | control | ensayo histórico | *Los dos restos de Cristóbal Colón* (1879) | ≈45 000-50 000 (no medido) | allowed |
| Juan Pablo Duarte (m. 1876) | primario | jurídico-político, epistolar, proclama | Proyecto de Ley Fundamental; carta de Baní (1844); mensaje a Puerto Plata (1844); carta a F. M. del Monte (1865), todos en *Clío* (1935-1937) | ≈3 600 | pending (segmentación manual) |
| Salomé Ureña (m. 1897) | primario | poesía | «En la investidura de las primeras maestras normales» (1887) en *Parnaso*; otros 2 poemas, solo para colación | ≈450 nuevas | allowed |
| César Nicolás Penson (m. 1901) | primario | poesía | «La víspera del combate» en *Parnaso* | ≈270 | allowed |
| Billini, Bonó, J. R. López, Espaillat, J. A. Perdomo, *Lira de Quisqueya* | control | narrativa / ensayo / poesía | solo catálogo | — | pending |
| Bosch, Balaguer | primario | — | solo catálogo y vías de licencia | — | blocked |

Lectura de conjunto:

- **Narrativa:** es el contraste mejor cubierto. Penson tiene ahora tres comparadores. Angulo Guridi comparte país, década y subgénero («tradición dominicana»). Galván comparte país y periodo, con narrativa histórica extensa. Palma es el modelo del género y aporta tres obras independientes.
- **Poesía:** Avellaneda y Gautier aportan volumen, pero son caribeños no dominicanos. De los poetas dominicanos solo Pérez llega a un volumen útil (≈27k); Deligne, del Monte y Rodríguez de Tió quedan en muestras de antología.
- **Ensayo:** Lugo tiene cuatro obras independientes (≈53k) y Tejera una larga. No se pudo descargar ningún texto de Bonó, López ni Espaillat. Lugo fue discípulo de Hostos, así que una semejanza puede reflejar influencia directa y no solo género.
- **Duarte:** es la primera vez que hay texto suyo descargado. Es poco volumen y viene de una revista a dos columnas.

## 2. Fuentes consultadas y respuestas

| Fuente | Consulta | Resultado |
|---|---|---|
| Internet Archive `advancedsearch.php` y `/metadata/` | Búsquedas por creator, title y subject de todos los autores de la lista | HTTP 200. Fuente de todas las descargas. Sin resultados para Bonó, J. R. López, Espaillat, J. A. Perdomo, *Galaripsos*, *Lira de Quisqueya*, *Mis cantares* ni *Mi libro de Cuba*. *Baní o Engracia y Antoñita* solo aparece en la reedición de 1962 en préstamo controlado (`banioengraciayan0000fran`), que no se tocó. |
| IA: *Antología de poetas hispano-americanos* (RAE / Menéndez y Pelayo, 1893), t. II | `antologiadepoeta02real_djvu.txt`, descargado solo al scratchpad para revisarlo | La sección de Santo Domingo es un estudio crítico sin poemas, porque la antología excluía a los autores vivos. No se incorporó. Sirve como fuente secundaria: cita *Lira de Quisqueya* (1874) y una colección de 1892 preparada por Billini, Salomé, F. Henríquez y Carvajal, P. Castillo y Penson. |
| es.wikisource API (`list=search`) | Deligne, J. J. Pérez, F. M. del Monte, Perdomo, Rodríguez de Tió, *Enriquillo*, Penson, Salomé, Duarte, Espaillat, Bonó | Sin textos útiles. Rodríguez de Tió: solo «Mi libro de Cuba», con 167 palabras. Tras unas 12 consultas devolvió **HTTP 429 Too Many Requests** y se dejó de consultar. |
| dLOC (`dloc.com`) | `robots.txt` (HTTP 200; no prohíbe búsquedas) y `/search?q=penson` | La página es una aplicación JavaScript (React) cuya búsqueda llama a `api.dloc.patron.uflib.ufl.edu`. No se exploró esa API no documentada (el control de permisos local denegó el sondeo), así que dLOC queda **sin consultar**. Recomendación: búsqueda manual en el navegador. |
| Biblioteca del Congreso RD (`bibliotecadelcongreso.gob.do/Libros/*.pdf`) | `robots.txt` (solo «content signals» de Cloudflare, sin reglas `Disallow`); HEAD de 2 PDF (HTTP 200) | Los PDF son accesibles, pero no se identificó su contenido. Parecen ediciones modernas y no se descargaron. Queda como pista para la búsqueda manual. |
| Academia Dominicana de la Historia (`catalogo.academiadominicanahistoria.org.do`) | Encontrada por búsqueda web: Bonó, *Textos selectos* (2007); Galván, *Textos reunidos*; Rodríguez Demorizi, *Cancionero de la Restauración* | **No descargado**: `robots.txt` = `Disallow: /` (ver log anterior). |
| Funglode (`diccionario.funglode.org`) | Encontrada por búsqueda web: J. R. López, *Escritos dispersos* t. III (AGN, 2005) | Edición moderna con aparato protegido. No descargada; no se revisó su `robots.txt`. |
| WIPO Lex (S3) | Texto de la Ley 65-00 | **HTTP 403**. Se usó la copia de la Dirección General de Aduanas (`aduanas.gob.do`, HTTP 200) y la Ley 424-06 publicada por Hacienda (`hacienda.gob.do`, HTTP 200). Ambas se guardaron solo en el scratchpad. |
| Búsqueda web | Bosch y Balaguer con licencia abierta | No se encontró ninguna licencia abierta. Ver §6. |

## 3. Qué se descargó

Cada carpeta sigue el formato del log anterior: `original_scan.pdf`, `original_djvu.txt` (OCR del repositorio), `extracted.txt` (copia bruta y sin editar de ese OCR), `ia_metadata.json`, `download_log.json` (URL, HTTP, bytes, SHA-256 y coincidencia con el MD5 de IA) y `extraction_meta.json` (recuento de tokens, ratio de tokens ruidosos y SHA-256). La excepción es `galvan_enriquillo_1882_utexas_witness2`, para el que solo se bajó el djvu.txt.

| Carpeta | Ítem de IA | Edición | MB |
|---|---|---|---|
| `jose_joaquin_perez/perez_fantasias_indigenas_ia_upload` | `fantasias-indigenas-jose-joaquin-perez` | Santo Domingo, García Hermanos, 1877 (escaneo de Google re-subido) | 5,3 |
| `gertrudis_gomez_de_avellaneda/avellaneda_poesias_1841_bpl` | `poesias00gome` | Madrid, 1841 (BPL) | 8,7 |
| `gertrudis_gomez_de_avellaneda/avellaneda_poesias_liricas_1877_toronto` | `poesaslricas00gmez` | Madrid, 1877 (Toronto) | 19,2 |
| `jose_gautier_benitez/gautier_poesias_1929_unc` | `poesasdejosgauti00gaut` | San Juan, Campos, 1929 (UNC) | 41,0 |
| `anthologies/parnaso_antillano_1918_umich` | `ael9175.0001.001.umich.edu` | Barcelona, Maucci, [1918] (UMich) | 13,9 |
| `manuel_de_jesus_galvan/galvan_enriquillo_1882_nypl` | `enriquilloleyen00galvgoog` | Santo Domingo, García Hermanos, 1882 (NYPL/Google) | 23,6 |
| `manuel_de_jesus_galvan/galvan_enriquillo_1882_utexas_witness2` | `enriquilloleyen01galvgoog` | ídem (U. Texas), solo djvu.txt | 1,0 |
| `javier_angulo_guridi/angulo_campana_del_higo_1866_harvard` | `lacampanadelhig00gurigoog` | Santo Domingo, García Hermanos, 1866 | 4,1 |
| `ricardo_palma/palma_tradiciones_1872_oxford` | `perutradiciones00palmgoog` | Lima, Imprenta del Estado, 1872 | 9,1 |
| `ricardo_palma/palma_tradiciones_peruanas_t2_1893_umich` | `tradicionesperu02palmgoog` | Barcelona, Montaner y Simón, 1893- (series 7.ª y 8.ª) | 15,4 |
| `ricardo_palma/palma_mis_ultimas_tradiciones_1906_umich` | `misltimastradic00palmgoog` | Barcelona, Maucci, 1906 | 18,8 |
| `americo_lugo/lugo_a_punto_largo_1901_umich` | `ahm5480.0001.001.umich.edu` | Santo Domingo, La Cuna de América, 1901 | 11,2 |
| `americo_lugo/lugo_intervencion_americana_1916_unc` | `laintervenciname00lugo` | Santo Domingo, El Progreso, 1916 | 3,2 |
| `americo_lugo/lugo_plan_validacion_1922_unc` | `elplandevalidaci00lugo` | Santo Domingo, 1922 | 3,0 |
| `americo_lugo/lugo_nacionalismo_dominicano_1923_ia_upload` | `lugo-20-a-20-20-el-20-nacionalismo-20-dominicano` | Santiago, La Información, 1923 (digitalización ADH re-subida) | 2,0 |
| `emiliano_tejera/tejera_dos_restos_colon_1879_brandeis` | `losdosrestosdecr00teje` | Santo Domingo, García Hermanos, 1879 | 8,7 |
| `juan_pablo_duarte/duarte_clio_1935_n17_proyecto_ley_fundamental` | `clio-1933-no-6` → `Clio_1935_No_17` | *Clío* n.º 17, 1935 | 10,9 |
| `juan_pablo_duarte/duarte_clio_1935_n18_carta_junta_central_1844` | ídem → `Clio_1935_No_18` | *Clío* n.º 18, 1935 | 10,9 |
| `juan_pablo_duarte/duarte_clio_1936_n21_mensaje_puerto_plata_1844` | ídem → `Clio_1936_No_21` | *Clío* n.º 21, 1936 | 11,6 |
| `juan_pablo_duarte/duarte_clio_1937_n25_carta_del_monte_1865` | ídem → `Clio_1937_No_25` | *Clío* n.º 25, 1937 | 12,9 |

Notas:

- **Parnaso antillano:** se guarda una sola vez en `datasets/raw/anthologies/`. Tiene 8 registros en el archivo de propuestas (uno por autor), cada uno con su rango de líneas.
- **Clío:** el ítem de IA reúne los números 1-25 (1933-1937), subidos por un usuario sin declarar la procedencia del escaneo. Se descargaron solo los 4 números que traen textos de Duarte; los otros 21 djvu.txt se revisaron en el scratchpad. Se borró una carpeta de *Clío* n.º 24 que se había creado por error: ese número trae la lista de documentos de Rosa Duarte, no textos de Duarte.

## 4. Material de terceros (rangos de líneas en `extracted.txt`)

Los rangos son aproximados y conviene comprobarlos con las imágenes antes de fijar reglas de limpieza.

- **Fantasías indíjenas (1877):**
  - 1-27: portada.
  - 28-1695: «Estudio» de M. de J. de Peña (carta-ensayo fechada el 20-3-1877).
  - 1696-1824: «Impresiones», poema de Salomé Ureña al autor. Ya figura en *Poesías* 1880, así que solo sirve para colación.
  - La portada anuncia un prólogo de Apolinar Tejera que no aparece en el OCR; pueden faltar páginas.
  - El texto de Pérez va de la línea 1825 a la 9433.
- **Poesías 1841:** 62-451, prólogo de Juan Nicasio Gallego. Poemas: 452-8100.
- **Poesías líricas 1877:**
  - 39-304: prólogo de Gallego.
  - 305-807: «Noticia biográfica» de N. Pastor Díaz.
  - 808-1370: «Adición», firmada «E. G.» (sin identificar).
  - Poemas: 1373-19067. Índice: 19068-final.
  - Solapamiento: buena parte de 1841 se reimprimió revisada en 1877. Hay que deduplicar por título antes de tratarlas como obras independientes.
- **Gautier, 1929:**
  - 1-1469: prólogo / estudio («el Bécquer puertorriqueño»), de autor no identificado en el OCR.
  - 7872-10514: «Corona literaria» de homenaje, con poemas de otros (Lola Rodríguez de Tió hacia 8034-8140).
  - 10515-final: índice.
  - Poemas: 1470-7871.
- **Parnaso antillano:** prólogo de Bazil ≈126-410. Secciones de autor:

  | Autor | Líneas |
  |---|---|
  | Avellaneda | 2145-2508 |
  | Gautier | 9893-10235 |
  | Rodríguez de Tió | 11753-11829 |
  | G. F. Deligne | 13311-14102 |
  | F. M. del Monte | 16259-16363 |
  | Penson | 16922-17006 |
  | J. J. Pérez | 17041-17499 |
  | Salomé | 17943-18196 («Investidura», 18096-18196) |

  Índice: 18201-final.
- **Enriquillo (1882):**
  - 1-247: boilerplate y dedicatoria a R. M. de Labra.
  - 248-301: dedicatoria del autor.
  - 302-480: «Prólogo» no firmado en el OCR (excluir).
  - 481-21051: texto. Incluye notas al pie con citas de Las Casas, Herrera y Quintana, que pide una regla para citas.
  - 21052-21481: «Apéndice» con transcripciones de cronistas.
  - 21482-final: índice.
- **La campana del higo:** sin paratextos de terceros; solo hay que quitar el boilerplate de Google.
- **Palma:**
  - 1872: 1-75 portada; 12886-final índice.
  - 1893: 1-180 portada; 20614-final índice.
  - 1906: 1-3137 son nota editorial y juicios críticos de terceros (≈15 200 palabras); la sección final de cartas polémicas es ensayo/epistolar, no tradición.
- **Lugo y Tejera:** sin prólogos de terceros. Tejera cita mucho y literalmente documentos y actas.
- **Clío (Duarte):**

  | Documento | Número | Líneas |
  |---|---|---|
  | Proyecto de Ley Fundamental | n.º 17 | 2728-3349 |
  | Carta de Baní | n.º 18 | 1070-1117 |
  | Circular a la Comisión Militar (firma compartida; no contarla) | n.º 18 | 1303-1325 |
  | Mensaje a Puerto Plata | n.º 21 | 722-795 |
  | Carta a F. M. del Monte | n.º 25 | 631-953 |

  En los cuatro casos, las «Notas explicativas» de la redacción quedan intercaladas por la maquetación a dos columnas. Todo lo demás de cada número es de terceros (documentos *dirigidos* a Duarte, actas académicas, artículos).

## 5. Razonamiento legal (orientativo; **no constituye asesoría legal**)

**Corrección importante al log anterior.** El plazo general de «vida + 70 años» no viene del texto original de la Ley 65-00. El art. 21 original fijaba 50 años *post mortem*. Los 70 años vienen de la **Ley 424-06 (art. 36)**, que modificó los arts. 21, 23, 24, 25, 26 y 29 de la Ley 65-00. El cómputo empieza el 1 de enero del año siguiente a la muerte (art. 28). Las conclusiones para autores muertos antes de 1936 no cambian. Para Lugo (m. 1952), Bazil (m. 1946) y F. Henríquez y Carvajal (m. 1952), cualquiera de los dos plazos lleva hoy al dominio público en RD: Lugo y Henríquez y Carvajal lo están desde el 1-1-2023 con el plazo vigente.

**Textos oficiales.** La Ley 65-00 no tiene ningún artículo que excluya expresamente del derecho de autor los textos oficiales. Lo que hay es una excepción de reproducción, el **art. 41**: «Se permite la reproducción de la Constitución Política, las leyes, los decretos, ordenanzas y reglamentos debidamente actualizados, los convenios y demás actos administrativos y las decisiones judiciales, bajo la obligación de indicar la fuente y conformarse textualmente con la edición oficial, siempre y cuando no esté prohibido.» Para el proyecto esto implica:

- Los decretos y leyes firmados por Balaguer o Bosch se pueden reproducir citando la *Gaceta Oficial*. Su valor estilométrico es casi nulo, porque los redactan equipos jurídicos (autoría `doubtful`).
- Los **discursos** son obras protegidas: el **art. 2.2** incluye «las conferencias, alocuciones, sermones». El **art. 35** solo permite publicarlos en prensa como noticia de actualidad y dice expresamente que «no pueden publicarse en colecciones separadas sin autorización del autor». Por eso las colecciones de discursos de Balaguer y Bosch requieren licencia.
- **Colecciones y antologías** (art. 6.2): el compilador tiene derecho sobre la selección y la disposición, no sobre los textos incluidos. **Obras colectivas** (art. 25 modificado): 70 años desde la publicación; así, *Clío* (1933-1937) como obra colectiva está vencida.
- **Dominio público** (arts. 146-148): su uso es libre, con obligación de respetar la paternidad y la integridad de la obra.

**Por documento:**

- Todos los autores descargados murieron antes de 1953 y todas las ediciones son de 1841-1937.
- **EE. UU.:** las publicadas antes de 1931 son de dominio público, lo que incluye el aparato de Gautier 1929. Los números de *Clío* de 1935-1937 no entran en esa regla: su estatus en EE. UU. depende de las formalidades (registro y renovación), que no se comprobaron. Sin efecto en RD.
- **España** (vida + 80 para quienes murieron antes del 7-12-1987):
  - Lugo sigue protegido hasta el 31-12-2032.
  - Bazil, hasta el 31-12-2026.
  - Los demás están en dominio público.
- **Material editorial de terceros** que hay que excluir:
  - Notas de *Clío*. La sección la dirigía el académico Emilio Tejera, cuyo año de muerte no se verificó; algunas notas se atribuyen a F. Henríquez y Carvajal.
  - Prólogo y «Corona» de Gautier 1929.
  - «E. G.» en Avellaneda 1877.
  - Prólogo anónimo de *Enriquillo*.
- **Procedencia.** *El nacionalismo dominicano* (1923) es una digitalización de la ADH que un tercero subió a IA. Se descargó de archive.org, no del servidor de la ADH (que prohíbe el acceso automatizado). Queda en `pending` hasta que la ADH confirme que admite esa redistribución.
- **Licencias de repositorio.** Los escaneos de Google llevan pautas de uso no comercial, que no son una licencia de copyright. El encabezado de Maucci («Es propiedad de esta casa editorial») no crea derechos sobre poemas en dominio público. Se respetan los usos no comerciales y no se redistribuyen los PDF.

## 6. Bosch y Balaguer: vías de licencia (sin descargas)

- **Bosch (m. 2001, protegido en RD hasta el 31-12-2071).** No se encontró ningún texto con licencia abierta.
  - Edición de referencia: *Obras completas*, 40 vols. (Comisión Permanente de Efemérides Patrias, 2009-2012), con un estudio introductorio en cada volumen, también protegido. La CPEP donó ejemplares a la Fundación Juan Bosch; no consta que existan PDF con licencia abierta.
  - A quién pedir permiso: los herederos de Juan Bosch y la **Fundación Juan Bosch** por los textos; la **CPEP** por la edición y los estudios.
- **Balaguer (m. 2002, protegido hasta el 31-12-2072).**
  - Textos oficiales: vía del art. 41, de bajo valor estilométrico.
  - Discursos y obra literaria: licencia de sus causahabientes. Hay que identificar al titular mediante la **Oficina Nacional de Derecho de Autor (ONDA)**; esta sesión no lo verificó.
- En `documents_proposed.jsonl` hay dos registros `blocked`: `bosch_obras_completas_cpep_2009_2012` y `balaguer_textos_oficiales_gaceta`.

## 7. Bloqueos principales y próximos pasos

1. **Duarte (≈3 600 palabras):** está en `pending` hasta que se segmente a mano con las imágenes del PDF, por la maquetación a dos columnas. Antes de dar por terminado *Clío* conviene revisar los números 1-16 y 19-24 en busca de más textos de Duarte; el n.º 5 (1933) cita cartas y menciona versos autógrafos. Hay que revisar la autoría con `historical-author-corpus-reviewer`. El volumen seguirá por debajo de 20k palabras.
2. **Controles dominicanos de poesía y ensayo:** Bonó, J. R. López, Espaillat, J. A. Perdomo, *Galaripsos* de Deligne y *Lira de Quisqueya* solo existen en ediciones modernas o en repositorios con login, Cloudflare o robots.txt restrictivo. Recuperación manual recomendada: BNPHU con cuenta, ADH en el navegador y dLOC con su interfaz web.
3. **Penson y Salomé:** siguen sin aparecer *La mujer* (1877), *Poesías* 1920 ni ningún epistolario de Salomé en acceso abierto. Lo nuevo (dos poemas) es simbólico.
4. **Calidad de OCR:** son débiles *La campana del higo* (ratio ≈0,07), Palma 1872 (≈0,046) y *Fantasías indíjenas* (≈0,04). En esos textos, los rasgos ortográficos y de puntuación no son fiables sin colación.
5. **Confusores:**
   - Lugo fue discípulo de Hostos.
   - Avellaneda 1841 y 1877 se solapan.
   - Las cartas polémicas de Palma 1906 son de otro género.
   - Las ortografías de época (*i* por *y*, *j* por *g*) varían según la edición.
6. **Paso siguiente:** incorporar los registros de `documents_proposed.jsonl` al manifiesto tras la revisión, añadir los nuevos `author_id` a `configs/authors.yaml` (los dos fuera del alcance de esta sesión) y fijar reglas de limpieza con los rangos de §4.
