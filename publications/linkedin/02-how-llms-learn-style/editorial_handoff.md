# Entrega editorial · Parte 02/10

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 02/10 |
| Título (es) | ¿Cómo aprende un LLM nuestra forma de escribir? |
| Título (en) | How does an LLM learn the way we write? |
| Estado editorial | DRAFT_READY |
| Commit de referencia | b568a9e (rama feature/research-foundation) |
| Experimentos relacionados | Protocolo G0–G5 (ADR-0004); EXP-PILOT-LOCAL-01 (solo reproducción literal) |

## Contexto científico

Explica preentrenamiento, tokens, embeddings, atención, generación probabilística y aprendizaje en contexto, y distingue imitación, aprendizaje y memorización.

## Hallazgos principales (solo con evidencia)

- La personalización estudiada actúa solo sobre el contexto.
- En el piloto no hubo reproducción literal (máximo 5–6 palabras compartidas).
- El primer fallo fue de medición (evaluador sensible al género).

## Datos exactos

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Transformer y atención | references.bib: vaswani2017attention (arXiv:1706.03762, verificado 2026-11-29) | tercero (preprint; versión NeurIPS no verificada aquí) |
| Aprendizaje en contexto | references.bib: brown2020language (arXiv:2005.14165, verificado 2026-11-29) | tercero (preprint) |
| Los LLM aún fallan al imitar estilos implícitos | references.bib: wang2025catch, doi:10.18653/v1/2025.findings-emnlp.532 | tercero |
| PLIM no modifica pesos (sin fine-tuning ni LoRA) | docs/decisions/ADR-0004-scope-amendment-1.md | propio |
| Secuencia literal más larga compartida: 5–6 palabras | results/metrics/generated_eval_pilot_local_qwen25_3b_v1_evalv2.json: by_strategy.*.max_longest_shared_ngram ∈ {5, 6} | propio, exploratorio |
| Un texto genérico parecía «de Hostos» por ser ensayo | results/metrics/generated_eval_pilot_local_qwen25_3b_v1.json: G0 target_attribution_rate fw/mfw/char = 1.0 | propio, exploratorio |

Valores dibujados en las figuras: `figure_data.json`.

## Interpretación

Aclara, para un público técnico y no técnico, qué significa «escribir como alguien» para un LLM y por qué la memorización debe medirse aparte.

## Limitaciones

- Infografía conceptual y simplificada.
- No es posible verificar el contenido del preentrenamiento de ningún modelo.
- La ausencia de copia literal se midió en un solo piloto de 36 textos.

## Contribución a la comunidad

Aclara, para un público técnico y no técnico, qué significa «escribir como alguien» para un LLM y por qué la memorización debe medirse aparte.

- **Ingenieros de IA:** Distinguir imitación, aprendizaje y memorización al evaluar personalización por prompt.
- **Arquitectos de IA:** La personalización sin reentrenar es portable entre modelos, pero depende del contexto disponible.
- **Usuarios de IA:** Saber que «escribe como X» desplaza probabilidades; no garantiza fidelidad.
- **Investigadores:** La memorización debe medirse aparte (n-gramas compartidos).

## Continuidad narrativa

- Anterior: La Parte 01 planteó las preguntas.
- Siguiente: La Parte 03 muestra cómo convertimos un estilo en números.

## Material editorial

### Borrador en español (2005 caracteres)

```text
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
```

### Borrador en inglés (1864 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 02/10

When we ask a language model to write "like Hostos", what actually happens inside?

An LLM does not store books. During pre-training it learns to predict the next token from billions of texts. Each token becomes a vector (an embedding), and attention decides which parts of the context matter most for the prediction. When generating, the model picks one token at a time from a probability distribution. Writing "in the style of" someone therefore means shifting that distribution. It is also why the same prompt can return a different text every time.

In PLIM we do not touch the weights: no fine-tuning, no LoRA. We only test what fits in the context, known as in-context learning. Six strategies, from G0 (topic only) to G5 (a measured profile plus examples retrieved by stylistic similarity).

Three things are often mixed up:
• Imitating: reproducing recognisable surface features.
• Learning a style: generalising those features to new topics.
• Memorising: returning fragments of the original text.

Our first pilot measured the third. With a local 3-billion-parameter model, the longest sequence shared with the author's work was 5 or 6 words: no verbatim copying. But we cannot know which works each model saw during pre-training, and that limits any claim about what it "knows" about an author.

The failure that taught us most was not the model's but ours: at first, a generic text already looked "like Hostos" simply because it was an essay. Part 04 explains why.

Where would you draw the line between drawing on a style and copying it?

Repository: github.com/3dluis/plim_research_lab

References: Vaswani et al. (2017), arXiv:1706.03762; Brown et al. (2020), arXiv:2005.14165; Wang et al. (2025), Findings of EMNLP

#LanguageModels #LLM #InContextLearning #Stylometry #ArtificialIntelligence #NLP
```

### Gráficas

| ID | Idioma | Tipo | Experimento | Muestra | Archivos |
|---|---|---|---|---|---|
| P02-F1 | es | conceptual | — | — | infographic.es.png, infographic.es.svg |
| P02-F1 | en | conceptual | — | — | infographic.en.png, infographic.en.svg |

Regenerar: `python publications/linkedin/02-how-llms-learn-style/generate_figures.py` (desde la raíz del repositorio).

### Referencias verificadas

vaswani2017attention, brown2020language, bhandarkar2024emulating, wang2025catch, mikros2025beyond, lewis2020retrieval (ver `references.bib`).

### Preguntas sugeridas para la comunidad

- ¿Dónde pondrías la frontera entre inspirarse en un estilo y copiarlo?

## Revisión pendiente (humana / editorial)

- Precisión divulgativa de la explicación del transformer.
- Citar NeurIPS en lugar de arXiv si el editor lo prefiere (requiere verificación).
- Revisión de voz y naturalidad en ambos idiomas, sin alterar cifras, referencias ni la etiqueta de textos generados.
- Límite: 2.500 caracteres por idioma; validar con `python scripts/validate_linkedin_posts.py` tras cada edición.
