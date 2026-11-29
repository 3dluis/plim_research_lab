El ADN lingüístico humano en la era de la IA · Parte 02/10

Cuando le pedimos a un modelo de lenguaje que escriba «como Hostos», ¿qué ocurre por dentro?

Un LLM no guarda libros: aprende, durante el preentrenamiento, a predecir el siguiente token a partir de miles de millones de textos. Cada token se convierte en un vector (embedding) y los mecanismos de atención deciden qué partes del contexto pesan más en la predicción. Al generar, el modelo elige palabra a palabra según una distribución de probabilidad. Escribir «al estilo de» alguien es, por tanto, desplazar esa distribución. Por eso el mismo prompt puede devolver un texto distinto cada vez.

En PLIM no tocamos los pesos: nada de fine-tuning ni LoRA. Probamos solo lo que cabe en el contexto, lo que se conoce como aprendizaje en contexto. Seis estrategias, de G0 (solo el tema) a G5 (perfil medido más ejemplos recuperados por similitud estilística).

Conviene separar tres cosas que a menudo se confunden:
• Imitar: reproducir rasgos superficiales reconocibles.
• Aprender un estilo: generalizar esos rasgos a temas nuevos.
• Memorizar: devolver fragmentos del texto original.

Nuestro primer piloto midió la tercera. Con un modelo local de 3.000 millones de parámetros, la secuencia más larga compartida con la obra del autor fue de 5 o 6 palabras: no hubo copia literal. Pero no podemos afirmar qué obras vio cada modelo durante su preentrenamiento, y eso limita cualquier conclusión sobre lo que «sabe» de un autor.

El fallo que más nos enseñó no fue del modelo, sino de la medición: al principio, un texto genérico ya parecía «de Hostos» porque era un ensayo. Lo explicaremos en la Parte 04.

¿Dónde pondrías la frontera entre inspirarse en un estilo y copiarlo?

Repositorio: github.com/3dluis/plim_research_lab

Referencias: Vaswani et al. (2017), arXiv:1706.03762; Brown et al. (2020), arXiv:2005.14165; Wang et al. (2025), Findings of EMNLP

#ModelosDeLenguaje #LLM #AprendizajeEnContexto #Estilometría #InteligenciaArtificial #PLN
