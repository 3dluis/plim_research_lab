El ADN lingüístico humano en la era de la IA · Parte 03/10
¿Podemos medir realmente la identidad lingüística?

¿Se puede convertir una forma de escribir en números sin perder lo esencial?

La estilometría lo intenta midiendo lo que solemos ignorar al leer: la frecuencia de palabras funcionales («de», «que», «y»), la longitud de las oraciones, la riqueza léxica (MATTR, MTLD), los n-gramas de caracteres, la puntuación. Cada fragmento de texto se convierte en un vector, y la distancia entre vectores, como la Delta de Burrows o su variante Cosine Delta, estima cuánto se parecen dos estilos.

Medimos más de cincuenta rasgos en 909 fragmentos de once autores de dominio público. Algunos resultados son intuitivos: los ensayistas escriben oraciones más largas que los poetas (Hostos, 30,5 palabras por oración; Salomé Ureña, 11,0).

Otros obligan a pensar. Dentro de un mismo género, la variación entre autores es amplia: en narración, Javier Angulo Guridi usa 14,5 punto y coma por cada 1.000 palabras y Ricardo Palma, 5,0. ¿Es eso estilo personal, convención de la imprenta o error del reconocimiento óptico de caracteres? Con estos datos no podemos separarlo todavía: ese es uno de los fallos metodológicos que registramos.

Y una advertencia: el verso corta las oraciones de otra manera, así que comparar a una poeta con un ensayista mide sobre todo el género. Por eso comparamos siempre dentro de cada género, con autores de control. Esos rasgos alimentan hoy los detectores de nuestro benchmark de fallos: un texto generado falla cuando se aleja del autor más que el 95 % de sus propios textos.

Para la comunidad, la lección es práctica: un número estilométrico no es una huella dactilar. Depende de la edición, de la digitalización y de cómo se fragmenta el texto. Publicamos el código de extracción para que cualquiera pueda revisar esas decisiones.

¿Qué rasgo medirías tú para reconocer tu propia escritura?

Repositorio: github.com/3dluis/plim_research_lab

Referencias: Burrows (2002), doi:10.1093/llc/17.3.267; Evert et al. (2017), doi:10.1093/llc/fqx023; McCarthy y Jarvis (2010), doi:10.3758/BRM.42.2.381

#Estilometría #CienciaDeDatos #PLN #LingüísticaComputacional #LiteraturaCaribeña #InteligenciaArtificial
