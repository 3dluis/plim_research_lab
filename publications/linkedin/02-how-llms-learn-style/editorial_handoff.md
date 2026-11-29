# Entrega editorial · Parte 02/10

> Documento para el perfeccionamiento editorial posterior. Las cifras no se repiten aquí: están en
> `evidence.md` y `figure_data.json`. No modificar valores, referencias ni la etiqueta de texto generado por IA.

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 02/10 |
| Título (es) | ¿Los LLM aprenden nuestro estilo o simplemente lo imitan? |
| Título (en) | Do LLMs learn our style or merely imitate it? |
| Estado editorial | DRAFT_READY |
| Commit de referencia | 2401eea (feature/research-foundation) |
| Tareas del benchmark | TASK-14 |
| Experimentos | EXP-PILOT-OR-PAID-01 |
| Hipótesis | H2, H3 |
| Categorías de fallo | F11 |

## Pregunta de investigación

¿Qué diferencia hay entre imitar, aprender un estilo y memorizar, y cuál podemos medir?

## Contexto científico y continuidad

Serie «El ADN lingüístico humano en la era de la inteligencia artificial». Viene de la Parte 01 («El ADN lingüístico humano»). Prepara la Parte 03 («¿Podemos medir realmente la identidad lingüística?»).
Modelos: 9 modelos (EXP-PILOT-OR-PAID-01). Autores: Hostos, Penson, Salomé Ureña.
Métricas: n-grama compartido más largo, proporción de 8-gramas compartidos.

## Hallazgos, datos exactos e interpretación

- Hallazgos y lectura: `findings.md` (solo afirmaciones con evidencia).
- Datos exactos con su archivo de origen: `evidence.md`; valores de la gráfica: `figure_data.json`.
- Fallos y causas (demostradas frente a sospechadas): `failure_analysis.md`.
- Mitigaciones: `mitigation_analysis.md`.

## Limitaciones

`limitations.md`. Resumen de confusores: contenido del preentrenamiento no verificable.

## Contribución a la comunidad

Separa tres conceptos que se confunden en el debate sobre LLM y estilo. Detalle por audiencia en `community_impact.md`.

## Material editorial

### Borrador en español (2174 caracteres)

```text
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
```

### Borrador en inglés (2032 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 02/10
Do LLMs learn our style or merely imitate it?

When we ask a language model to write "like Hostos", what actually happens inside?

An LLM does not store books. During pre-training it learns to predict the next token from billions of texts. Each token becomes a vector (an embedding), and attention decides which parts of the context matter most for the prediction. When generating, the model picks one token at a time from a probability distribution. Writing "in the style of" someone therefore means shifting that distribution. It is also why the same prompt can return a different text every time.

In PLIM we do not touch the weights: no fine-tuning, no LoRA. We only test what fits in the context, known as in-context learning. Six strategies, from G0 (topic only) to G5 (a measured profile plus examples retrieved by stylistic similarity).

Three things are often mixed up:
• Imitating: reproducing recognisable surface features.
• Learning a style: generalising those features to new topics.
• Memorising: returning fragments of the original text.

Our benchmark measures the third. Across nine models, at most 3% of texts per model shared a long passage with the author's corpus. A recent preprint warns of the opposite case: apparent imitation that came from copying sentences out of the examples (Gupta & Ishihara, 2026). And we cannot know which works each model saw during pre-training, which limits any claim about what it "knows" about an author.

The failure that taught us most was not the model's but ours: at first, a generic text already looked "like Hostos" simply because it was an essay. Part 04 explains why.

Where would you draw the line between drawing on a style and copying it?

Repository: github.com/3dluis/plim_research_lab

References: Vaswani et al. (2017), arXiv:1706.03762; Brown et al. (2020), arXiv:2005.14165; Gupta & Ishihara (2026), arXiv:2611.05771 (preprint)

#LanguageModels #LLM #InContextLearning #Stylometry #ArtificialIntelligence #NLP
```

Gráficas: infographic.en.png, infographic.en.svg, infographic.es.png, infographic.es.svg (1080 × 1350; se regeneran desde la raíz del repositorio con
`python publications/linkedin/02-how-llms-learn-style/generate_figures.py`).
Referencias verificadas: `references.bib`.

Preguntas sugeridas para la comunidad: ¿Dónde pondrías la frontera entre inspirarse en un estilo y copiarlo? / Where would you draw the line between drawing on a style and copying it?

## Revisión pendiente (humana / editorial)

- Voz y ritmo en ambos idiomas sin alterar cifras, referencias ni el carácter exploratorio.
- Verificar que cada cifra del texto coincide con `evidence.md` tras cualquier edición.
- Volver a ejecutar `python scripts/validate_linkedin_posts.py` (máximo 2.500 caracteres por idioma).
- No convertir hipótesis en hallazgos ni ordenar modelos.
