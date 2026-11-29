El ADN lingüístico humano en la era de la IA · Parte 02/10
¿Los LLM aprenden nuestro estilo o simplemente lo imitan?

Cuando le pedimos a un modelo de lenguaje que escriba «como Hostos», ¿qué ocurre por dentro?

Un LLM no guarda libros: aprende, durante el preentrenamiento, a predecir el siguiente token a partir de miles de millones de textos. Cada token se convierte en un vector (embedding) y los mecanismos de atención deciden qué partes del contexto pesan más en la predicción. Al generar, el modelo elige palabra a palabra según una distribución de probabilidad. Escribir «al estilo de» alguien es, por tanto, desplazar esa distribución. Por eso el mismo prompt puede devolver un texto distinto cada vez.

En PLIM no tocamos los pesos: nada de fine-tuning ni LoRA. Probamos solo lo que cabe en el contexto, lo que se conoce como aprendizaje en contexto. Seis estrategias, de G0 (solo el tema) a G5 (perfil medido más ejemplos recuperados por similitud estilística).

Conviene separar tres cosas que a menudo se confunden:
• Imitar: reproducir rasgos superficiales reconocibles.
• Aprender un estilo: generalizar esos rasgos a temas nuevos.
• Memorizar: devolver fragmentos del texto original.

Nuestro benchmark mide la tercera. Con nueve modelos, como máximo el 3 % de los textos de cada uno compartió un pasaje largo con la obra del autor. Un preprint reciente advierte del caso contrario: una imitación aparente que venía de copiar frases de los ejemplos (Gupta e Ishihara, 2026). Además, no podemos saber qué obras vio cada modelo durante su preentrenamiento, y eso limita cualquier conclusión sobre lo que «sabe» de un autor.

El fallo que más nos enseñó no fue del modelo, sino de la medición: al principio, un texto genérico ya parecía «de Hostos» porque era un ensayo. Lo explicaremos en la Parte 04.

¿Dónde pondrías la frontera entre inspirarse en un estilo y copiarlo?

Repositorio: github.com/3dluis/plim_research_lab

Referencias: Vaswani et al. (2017), arXiv:1706.03762; Brown et al. (2020), arXiv:2005.14165; Gupta e Ishihara (2026), arXiv:2611.05771 (preprint)

#ModelosDeLenguaje #LLM #AprendizajeEnContexto #Estilometría #InteligenciaArtificial #PLN
