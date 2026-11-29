# Serie «Identidad lingüística humana en la era de la inteligencia artificial» · Fase 2

**¿Identidad o edición? Lo que una «i» nos enseñó sobre estilometría**

Antes de preguntar si un modelo de lenguaje puede imitar a Hostos, Penson o Salomé Ureña,
hay que responder algo más básico: ¿se distinguen estos autores en sus propios textos?

Analizamos unas 306.000 palabras de obras de dominio público: tres obras de Eugenio María de
Hostos, *Cosas añejas* de César Nicolás Penson y las *Poesías* (1880) de Salomé Ureña.
Eliminamos prólogos, notas y apéndices de terceros, y evaluamos siete clasificadores.

El primer resultado parecía excelente: entre 0,92 y 0,98 de exactitud equilibrada. No lo
tomamos como prueba de identidad lingüística, por tres razones:

1. Cada autor aporta un solo género principal: ensayo, tradición narrativa y poesía. El
   clasificador puede estar reconociendo el género, no a la persona.
2. Penson y Salomé tienen un solo libro cada uno. Evaluar con capítulos del mismo libro da
   una cota superior, no una generalización.
3. Si la prueba estadística trata cada libro como unidad independiente, la separación deja
   de ser significativa (p = 0,10–0,20).

El hallazgo más interesante vino de una obra de Hostos publicada en Chile en 1872. Esa
edición escribe «i» donde las demás escriben «y». Los métodos basados en las palabras más
frecuentes atribuyeron a Hostos solo el 7 % de sus fragmentos. Con Cosine Delta, 26 de sus 28
fragmentos se asignaron a Salomé Ureña. Además, la distancia entre las obras del propio Hostos
(1,09) resultó similar a la distancia entre autores distintos (1,04).

Sospechamos de la ortografía y lo comprobamos: al cambiar cada «i» por «y», los aciertos solo
subieron del 7 % al 14 %. La letra no explicaba el error. Edición, género y tema siguen en la
lista de sospechosos.

¿Qué cambia por esto? Antes de medir si una IA imita a alguien, necesitamos un evaluador
que reconozca al autor en obras que no ha visto. Al comparar cada autor con otros de su mismo
género y época, esa señal solo apareció, débil, en el ensayo. Un resultado negativo bien medido también es conocimiento.

Próxima entrega: qué ocurre cuando un modelo de lenguaje intenta escribir como estos autores.

Datos, código y tablas: github.com/3dluis/plim_research_lab

Referencias: Burrows (2002), doi:10.1093/llc/17.3.267 · Evert et al. (2017),
doi:10.1093/llc/fqx023 · Eder (2015), doi:10.1093/llc/fqt066

#Estilometría #LingüísticaComputacional #InteligenciaArtificial #LiteraturaDominicana
