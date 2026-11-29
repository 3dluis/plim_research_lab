# Evidencia · Parte 06 — ¿En qué fallan los grandes modelos de lenguaje?

Tipos: **propio** (resultado de PLIM), **propio exploratorio**, **tercero** (publicado por otros), **hipótesis**.

| Afirmación del borrador | Fuente y valor | Tipo |
|---|---|---|
| 9 modelos de 8 familias | results/benchmark/scorecards/*.json (9 fichas) | propio |
| 274 generaciones válidas | results/reports/failure_analysis.md §1 (274 / 324); suma de `generations_ok` en las fichas = 274 | propio |
| Detector calibrado con textos humanos del mismo género, umbral P95 | plim/evaluation/failure_analysis/detectors.py; research/failure_taxonomy.md | propio |
| Ortografía modernizada en el 67–100 % | results/benchmark/metrics/detections_pilot_openrouter_paid_v2.jsonl → figure_data.json `historical_orthography` 0.667 (GPT-6 Sol) – 1.000 (5 modelos) | propio exploratorio |
| Discurso y léxico se alejan más que la puntuación | figure_data.json: discourse 0.25–0.67, lexical 0.16–0.64, punctuation 0.00–0.28 | propio exploratorio |
| Fórmulas o Markdown en 72–79 % de dos modelos; 3–8 % en tres | figure_data.json `formulaic_or_markup`: Claude Haiku 5.5 0.722, Mistral Small 0.789; GPT-6 Sol 0.028, GPT-6 Luna 0.056, Gemini 3.1 Flash Lite 0.083 | propio exploratorio |
| Copia literal ≤ 3 % | figure_data.json `literal_reproduction` 0.000–0.029 | propio |
| 69 generaciones con exactamente 2.050 tokens (recorte del servidor local) | results/benchmark/failures/registry.jsonl PLIM-F-000675 (`n_generations_at_cap` 69, `prompt_eval_count_mode` 2050); datasets/generated/*/run_manifest.jsonl (evento `context_truncation_detected`) | propio (causa respaldada) |
| G5 del piloto Qwen medido con prompts incompletos | mismo registro; results/reports/failure_analysis.md §3 | propio |
| Los prompts nunca pidieron ortografía de época | plim/generation/strategies.py (`_content_block`, sin instrucción ortográfica) | propio (observación de diseño) |
| Umbral marca ≈ 5 % de textos humanos | results/benchmark/metrics/failure_summary_pilot_openrouter_paid_v2.json `human_false_positive_rate` (≈0.05 por construcción) | propio |
| 6 textos por modelo y estrategia | 3 autores × 2 tareas (configs/experiments_pilot_openrouter_paid.yaml) | propio |
| Pruebas conductuales por capacidades | Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442 | tercero |
| LLM aún no imitan estilos implícitos de autores cotidianos | Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532 | tercero |
