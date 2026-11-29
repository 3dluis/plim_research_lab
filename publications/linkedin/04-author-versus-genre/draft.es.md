El ADN lingüístico humano en la era de la IA · Parte 04/10
Cuando una exactitud del 98 % puede resultar engañosa

Un 98 % de acierto parece una buena noticia. En nuestro caso era una señal de alarma.

Queríamos comprobar algo previo a cualquier experimento con IA: ¿se distinguen Hostos, Penson y Salomé Ureña en sus propios textos? Siete clasificadores lo lograron con una exactitud equilibrada de 0,92 a 0,98.

El problema: cada autor aportaba un solo género. Ensayo, tradición narrativa y poesía. El clasificador podía estar reconociendo el género, o incluso el libro, en vez de la persona.

Lo pusimos a prueba de dos maneras.
Primero, con una referencia nula más exigente: reasignar al azar los autores a libros completos, porque los capítulos de un mismo libro no son independientes. La separación dejó de ser significativa (p = 0,10 a 0,20).
Después, sumamos autores de control de la misma época y género: Lugo y Tejera frente a Hostos; Palma, Angulo Guridi y Galván frente a Penson; Pérez, Avellaneda y Gautier frente a Salomé Ureña.

Resultado: en narración y poesía, las exactitudes de 0,73–0,92 no superan lo que logra un clasificador que solo reconoce libros (p = 0,065 a 0,80). Solo en el ensayo aparece una señal de autor (p = 0,043), que no resiste la corrección por comparaciones múltiples.

¿Dónde estuvo el fallo? En la metodología, no en el modelo; nuestro benchmark lo registra como un fallo de evaluación. Una métrica alta con un diseño débil mide lo que no buscábamos. La mitigación fue cambiar la pregunta: comparar siempre dentro de un género y con una nula que respete la dependencia de los datos.

Para quien evalúa sistemas de IA, la lección se extiende más allá de la literatura: antes de celebrar una exactitud, pregunta qué otra variable podría explicarla.

¿Qué «exactitud alta» de tu trabajo resistiría esta prueba?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Evert et al. (2017), doi:10.1093/llc/fqx023; Eder (2015), doi:10.1093/llc/fqt066; Wegmann et al. (2022), doi:10.18653/v1/2022.repl4nlp-1.26

#Estilometría #AtribuciónDeAutoría #CienciaDeDatos #EvaluaciónDeModelos #InteligenciaArtificial #LiteraturaDominicana
