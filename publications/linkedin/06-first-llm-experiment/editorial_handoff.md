# Entrega editorial · Parte 06/10

## Identificación

| Campo | Valor |
|---|---|
| Publicación | 06/10 |
| Título (es) | Nuestro primer experimento con un modelo de lenguaje |
| Título (en) | Our first experiment with a language model |
| Estado editorial | FIGURES_READY |
| Commit de referencia | b568a9e (rama feature/research-foundation) |
| Experimentos relacionados | EXP-PILOT-LOCAL-01 (evaluador v1 y v2); EXP-PILOT-OR-FREE-01 (Gemma 4 31B, pendiente) |

## Contexto científico

Presenta el piloto G0–G5 con un modelo local de 3B, el fallo del evaluador sensible al género y su corrección, y los fallos de formato y diversidad.

## Hallazgos principales (solo con evidencia)

- El evaluador entre géneros premiaba el género; el controlado por género discrimina.
- G2–G4 superan a G0 en n-gramas de caracteres (señal, n = 6).
- El perfil estructurado coincidió con pérdida de la forma poética.
- Menor diversidad entre autores en los textos generados (exploratorio).

## Datos exactos

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Modelo qwen2.5:3b-instruct-q4_K_M, local, 0 USD | results/reports/pilot_local_qwen25_3b_v1.md (tabla de diseño) | propio |
| G0 atribuido al autor objetivo 1,0 con 3 de 4 evaluadores (v1) | generated_eval_pilot_local_qwen25_3b_v1.json: G0 fw/mfw/char 1.0, handcrafted 0.33 | propio, exploratorio |
| Evaluador por género: G0 0,33–0,50; G2/G3/G4 0,83 (char) | generated_eval_pilot_local_qwen25_3b_v1_evalv2.json: target_attribution_rate_genre_controlled | propio, exploratorio |
| 3 de 4 poemas con perfil en prosa; 0 de 8 sin perfil | evalv2.json: verse_compliance_rate G3 0.5, G5 0.0; G0/G1/G2/G4 1.0 (2 poemas por estrategia) | propio, exploratorio |
| Distancia entre autores 0,74–0,95 frente a 1,44 | evalv2.json: mean_between_author_distance_generated; human_mean_between_author_distance 1.439 | propio, exploratorio |
| Secuencia literal máxima 5–6 palabras | evalv2.json: max_longest_shared_ngram | propio |
| G5 char 0,50; fw 0,33 | evalv2.json: G5 | propio, exploratorio |

Valores dibujados en las figuras: `figure_data.json`.

## Interpretación

Documenta, con datos abiertos, cómo un evaluador mal calibrado puede inflar la «personalización» y qué fallos concretos (formato, homogeneización) deben medirse antes de comparar modelos.

## Limitaciones

- Un modelo de 3B, una repetición, n = 6 por estrategia.
- Centroides generados de 2 textos por autor y estrategia.
- Sin evaluación de contenido ni de consistencia factual.
- Causas del bajo rendimiento de G5 sin demostrar (diagnóstico LIFA en curso).

## Contribución a la comunidad

Documenta, con datos abiertos, cómo un evaluador mal calibrado puede inflar la «personalización» y qué fallos concretos (formato, homogeneización) deben medirse antes de comparar modelos.

- **Ingenieros de IA:** Calibrar el evaluador por género antes de comparar estrategias; medir el cumplimiento de formato.
- **Arquitectos de IA:** Más contexto (G5) no implicó mejor resultado en un modelo pequeño; medir antes de combinar componentes.
- **Investigadores:** Datos, prompts y generaciones registrados con hash para replicar el piloto.
- **Escritores:** Los textos generados pierden diferencias entre voces (señal exploratoria).

## Continuidad narrativa

- Anterior: La Parte 05 mostró la variación dentro de un autor.
- Siguiente: La Parte 07 estudiará si más contexto mejora la personalización (ablaciones LIFA).

## Material editorial

### Borrador en español (2103 caracteres)

```text
El ADN lingüístico humano en la era de la IA · Parte 06/10

Le pedimos a un modelo pequeño que escribiera como Hostos, Penson y Salomé Ureña. Lo más revelador fue lo que hizo sin que se lo pidiéramos.

El piloto: un modelo de pesos abiertos de 3.000 millones de parámetros (Qwen 2.5), ejecutado en local, sin coste, con seis estrategias. G0 solo da el tema; G1 nombra al autor; G2 añade tres fragmentos auténticos; G3, un perfil lingüístico medido; G4, fragmentos recuperados por similitud estilística; G5 combina perfil y fragmentos. 36 textos, 6 por estrategia.

Primer resultado: G0, sin nombre ni ejemplos, ya se «atribuía» al autor correcto en todos los casos con tres de los cuatro evaluadores. El evaluador reconocía el género (un ensayo se parece a Hostos), no la imitación. Corregimos el evaluador para que cada texto compitiera solo con autores de su mismo género. Así, G0 bajó a 0,33–0,50, cerca del azar, y G2, G3 y G4 llegaron a 0,83 con n-gramas de caracteres. Con 6 textos por estrategia, esa diferencia equivale a dos textos: es una señal, no una conclusión.

Dos fallos del modelo que registramos:
• Formato: de los 4 poemas pedidos con el perfil estructurado (G3 y G5), 3 salieron en prosa; sin perfil, 0 de 8.
• Diversidad: los textos generados se parecían más entre sí (distancia entre autores 0,74–0,95) que los originales (1,44).

G5, que combina todo, no fue la mejor estrategia en este piloto. Investigamos varias causas posibles: sobrecarga de contexto, instrucciones en conflicto, un modelo demasiado pequeño o simple azar con una muestra mínima. Ninguna está demostrada todavía. Una réplica con un modelo de 31.000 millones de parámetros está pendiente de completarse.

Sin copia literal: la secuencia compartida más larga con las obras originales fue de 5–6 palabras.

¿Qué esperarías de un modelo más grande?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532; Mikros (2025), doi:10.1093/llc/fqaf035

#LLM #ModelosAbiertos #Personalización #Estilometría #InteligenciaArtificial #EvaluaciónDeModelos
```

### Borrador en inglés (1990 caracteres)

```text
Human Linguistic DNA in the Age of AI · Part 06/10

We asked a small model to write like Hostos, Penson and Salomé Ureña. The most revealing part was what it did without being asked.

The pilot: an open-weight model with 3 billion parameters (Qwen 2.5), run locally at no cost, under six strategies. G0 gives only the topic; G1 names the author; G2 adds three authentic excerpts; G3, a measured linguistic profile; G4, excerpts retrieved by stylistic similarity; G5 combines profile and excerpts. 36 texts, 6 per strategy.

First result: G0, with no name and no examples, was already "attributed" to the right author every time by three of the four evaluators. The evaluator was recognising the genre (an essay looks like Hostos), not the imitation. We fixed the evaluator so each text competes only with authors of its own genre. G0 then fell to 0.33–0.50, close to chance, while G2, G3 and G4 reached 0.83 with character n-grams. With 6 texts per strategy, that gap is two texts: a signal, not a conclusion.

Two model failures we logged:
• Form: of the 4 poems requested with the structured profile (G3 and G5), 3 came out as prose; without the profile, 0 of 8.
• Diversity: the generated texts were closer to each other (between-author distance 0.74–0.95) than the originals (1.44).

G5, which combines everything, was not the best strategy in this pilot. We are investigating possible causes: context overload, conflicting instructions, a model that is too small, or plain chance with a tiny sample. None is demonstrated yet. A replication with a 31-billion-parameter model is still being completed.

No verbatim copying: the longest sequence shared with the original works was 5–6 words.

What would you expect from a larger model?

Data and code: github.com/3dluis/plim_research_lab

References: Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532; Mikros (2025), doi:10.1093/llc/fqaf035

#LLM #OpenModels #Personalization #Stylometry #ArtificialIntelligence #ModelEvaluation
```

### Gráficas

| ID | Idioma | Tipo | Experimento | Muestra | Archivos |
|---|---|---|---|---|---|
| P06-F1 | es | data | EXP-PILOT-LOCAL-01 (evaluator v2) | 36 generations; 6 per strategy; 2 poems per strategy | infographic.es.png, infographic.es.svg |
| P06-F1 | en | data | EXP-PILOT-LOCAL-01 (evaluator v2) | 36 generations; 6 per strategy; 2 poems per strategy | infographic.en.png, infographic.en.svg |

Regenerar: `python publications/linkedin/06-first-llm-experiment/generate_figures.py` (desde la raíz del repositorio).

### Referencias verificadas

bhandarkar2024emulating, wang2025catch, mikros2025beyond, brown2020language (ver `references.bib`).

### Preguntas sugeridas para la comunidad

- ¿Qué esperarías de un modelo más grande?
- ¿Qué fallo te parece más grave: perder la forma o perder la diversidad?

## Revisión pendiente (humana / editorial)

- ACTUALIZACIÓN PENDIENTE: añadir los resultados de Gemma 4 31B (EXP-PILOT-OR-FREE-01) cuando el hilo principal los publique.
- Revisar la frase sobre las causas de G5 cuando haya resultados de diagnóstico.
- Confirmar si se nombra a Qwen por versión exacta en la publicación.
- Revisión de voz y naturalidad en ambos idiomas, sin alterar cifras, referencias ni la etiqueta de textos generados.
- Límite: 2.500 caracteres por idioma; validar con `python scripts/validate_linkedin_posts.py` tras cada edición.
