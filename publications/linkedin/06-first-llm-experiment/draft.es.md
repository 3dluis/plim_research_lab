El ADN lingüístico humano en la era de la IA · Parte 06/10
¿En qué fallan los grandes modelos de lenguaje?

Pedimos a nueve modelos de ocho familias que escribieran como Hostos, Penson y Salomé Ureña. No preguntamos cuál lo hacía mejor, sino en qué fallaba cada uno.

Construimos para ello la primera versión del PLIM Failure Benchmark. Calibramos un detector por dimensión con textos humanos del mismo género: un texto generado «falla» cuando se aleja del autor más que el 95 % de sus propios textos. Analizamos 274 generaciones válidas.

Lo que vimos (la gráfica tiene el detalle por modelo):
• Ningún modelo conservó la ortografía del siglo XIX de Penson y Salomé Ureña: entre el 67 % y el 100 % de los textos salieron modernizados.
• El discurso y el vocabulario se alejaron del autor mucho más que la puntuación.
• Algunos modelos imponen su propio estilo: fórmulas de cierre o Markdown en el 72–79 % de los textos de dos de ellos, frente al 3–8 % en otros tres.
• Casi no hubo copia literal del corpus (≤ 3 %).

También fallamos nosotros. En el piloto local, el servidor recortaba en silencio los prompts largos: 69 generaciones se quedaron exactamente en 2.050 tokens de entrada. El peor resultado de la estrategia combinada (G5) en ese piloto se midió con instrucciones incompletas. Esa causa está demostrada; ya fijamos y registramos la ventana de contexto.

Otras causas solo son sospechas. Nuestros prompts nunca pidieron ortografía de época: la modernización puede ser tanto del modelo como del diseño de la tarea.

Límites: 6 textos por modelo y estrategia, y un umbral que por construcción marca como fallo el 5 % de los textos humanos.

Lección para quien evalúa IA: medir por dimensiones muestra problemas que una sola puntuación esconde, y revisar la infraestructura es parte del experimento.

¿Qué fallo esperabas encontrar y cuál te sorprende?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442; Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532

#LLM #EvaluaciónDeModelos #Estilometría #InteligenciaArtificial #PLN #LiteraturaDominicana
