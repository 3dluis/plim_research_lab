# Evidencia · Parte 09 — No todos los LLM fallan de la misma manera

| Afirmación del borrador | Fuente y valor | Tipo |
|---|---|---|
| 9 modelos de 8 familias, misma configuración | configs/experiments_pilot_openrouter_paid.yaml (max_tokens 2.500; reasoning effort low, exclude) | propio |
| Un modelo completó 4 de 36; otro 19 de 36 (respuestas vacías al agotar el límite) | results/benchmark/scorecards/qwen__qwen3.7-flash.json `generations_ok` 4; mistralai__mistral-small-2603.json 19; datasets/generated/pilot_openrouter_paid_v2/run_manifest.jsonl (exclusión por cortacircuitos de Qwen 3.7 Flash) | propio |
| Agotaron 2.500 tokens sin devolver texto | generations.jsonl de la ejecución: `error` = «empty response (finish_reason=length)», output_tokens 2.500 | propio |
| Razonamiento oculto como explicación más probable (no medido) | los tokens de razonamiento no se registraron en v2 (corregido después) | hipótesis |
| Fórmulas o Markdown del 3 % al 79 % | figure_data.json `F21_rate`: GPT-6 Sol 0.028 … Mistral Small 0.789 (Qwen 3.7 Flash 0.25 con n = 4) | propio exploratorio |
| Modernización ortográfica 67–100 % en modelos evaluables | figure_data.json `F07_rate` 0.667–1.000 (N/A en Qwen 3.7 Flash) | propio exploratorio |
| Coste 0,02–0,52 USD entre modelos con 36 textos | scorecards `cost_usd`: GPT-6 Luna 0.018, Claude Sonnet 5.5 0.522 | propio |
| Dos modelos = 78 % del gasto | (0.522 + 0.336) / 1.101 = 0.78; suma de `cost_usd` de las 9 fichas = 1.101 | propio |
| El evaluador no separa modelos ni estrategias; G0 se atribuye con frecuencia al autor | results/reports/failure_analysis.md §2 y §4; G0 0,33–0,80 | propio |
| Sin rechazos del proveedor | scorecards `refusals` = 0 en los 9 modelos | propio |
| Evaluación holística multidimensional | Liang et al. (2023), arXiv:2211.09110 | tercero |
| Pruebas conductuales | Ribeiro et al. (2020), doi:10.18653/v1/2020.acl-main.442 | tercero |
