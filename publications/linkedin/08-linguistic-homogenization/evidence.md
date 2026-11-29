# Evidencia · Parte 08 — ¿Está la IA borrando nuestra diversidad lingüística?

| Afirmación del borrador | Fuente y valor | Tipo |
|---|---|---|
| LLM reducen 21–50 % la varianza de la complejidad de la escritura | Sourati et al. (2026), Nature Human Behaviour, doi:10.1038/s41562-026-02550-0 (research/literature_review.md, resultados del resumen) | tercero |
| Distancia media entre los tres autores en textos humanos: 1,44 | results/metrics/generated_eval_pilot_openrouter_paid_v2_evalv2.json `human_mean_between_author_distance` 1.439 | propio |
| En generados: 0,68–0,89 según estrategia | mismo archivo `by_strategy[*].mean_between_author_distance_generated`: G0 0.678 … G4 0.893 | propio exploratorio |
| PLIM-HI 0,53 a 0,38 | figure_data.json `PLIM_HI` (1 − D_gen/D_hum): G0 0.529, G4 0.380 | propio exploratorio (índice no validado) |
| Estrategias con ejemplos recuperan parte de la distancia | G2 0.821, G4 0.893, G5 0.876 frente a G0 0.678, G1 0.756, G3 0.735 | propio exploratorio |
| Tareas de tres géneros distintos | configs/experiments_pilot_openrouter_paid.yaml (ensayo, narrativa, poesía) | propio |
| Ocho modelos agrupados; 44–48 textos por estrategia | figure_data.json `n` | propio |
| Homogeneización hacia estilos occidentales | Agarwal et al. (2025), doi:10.1145/3706598.3713564 | tercero |
| Escribir con LLM puede reducir la diversidad de contenido | Padmakumar y He (2024), arXiv:2309.05196 | tercero (preprint; ICLR 2024 según comentario de arXiv) |
| Registro del fallo | results/benchmark/failures/registry.jsonl PLIM-F-000677 (F09, OBSERVED) | propio |
