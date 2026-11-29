El ADN lingüístico humano en la era de la IA · Parte 09/10
No todos los LLM fallan de la misma manera

Comparar modelos de lenguaje con una sola cifra es tentador. Nosotros decidimos no hacerlo, y esta entrega explica por qué.

Evaluamos nueve modelos de ocho familias (GPT, Claude, Gemini, DeepSeek, Llama, Mistral, Qwen y Gemma), con las mismas seis estrategias, los mismos autores y la misma configuración. Cada modelo tiene su ficha con dimensiones separadas; la gráfica resume cuatro.

Lo que diferencia a los modelos no es tanto cuánto imitan, sino cómo fallan:
• Dos modelos devolvieron respuestas vacías al agotar el límite de tokens, incluso pidiendo un esfuerzo de razonamiento bajo. Uno completó 4 de 36 textos; el otro, 19 de 36. Es un fallo técnico, no lingüístico, pero en la práctica pesa igual.
• Las fórmulas o el Markdown propios del modelo van del 3 % al 79 % de los textos según el modelo.
• La modernización ortográfica aparece en todos los modelos evaluables, del 67 % al 100 % de los casos aplicables.
• Entre los modelos que completaron sus 36 textos, el coste va de 0,02 a 0,52 USD. Dos modelos suman el 78 % del gasto.

¿Cuál es el mejor? Con 6 textos por modelo y estrategia, nuestro evaluador no separa modelos ni estrategias: incluso los textos genéricos se atribuyen con frecuencia al autor correcto. Publicar un ranking sería presentar ruido como conocimiento.

¿Qué causó los fallos técnicos? Registramos que agotaron el límite de 2.500 tokens sin devolver texto. El razonamiento oculto es la explicación más probable, pero no la medimos directamente.

Para la comunidad: una ficha por modelo, con errores técnicos, rechazos, coste y fallos por dimensión, ayuda más a elegir que una tabla ordenada. La herramienta adecuada depende de qué fallo te puedes permitir.

¿Qué fallo te haría descartar un modelo, aunque fuera el más preciso?

Datos, fichas y código: github.com/3dluis/plim_research_lab

Referencias: Liang et al. (2023), arXiv:2211.09110; Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442

#LLM #Benchmark #EvaluaciónDeModelos #InteligenciaArtificial #CienciaAbierta #PLN
