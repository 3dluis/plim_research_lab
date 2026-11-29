# Evidencia · Parte 07 — Más información no siempre significa mejores resultados

| Afirmación del borrador | Fuente y valor | Tipo |
|---|---|---|
| Ablación de 8 condiciones sin nombre del autor, 2 modelos, 18 textos por condición | experiments/failure_diagnostics/abl_components.yaml; results/benchmark/diagnostics/diagnostics_abl_components_v1.json (n_generations 18; 16 en Gemma «profile+rag») | propio |
| Gemma: cualquier componente mejora frente a nada; IC de la mejora excluye 0 | diagnostics_abl_components_v1.json, google/gemma-4-31b-it: ABL-none 0.389; componentes 0.667–0.833; `diff_vs_ref__attr_char` IC95 inferior ≥ 0.06 en las 7 condiciones | propio exploratorio |
| Ejemplos solos (~1.700 tokens) igual o mejor que todo (~6.400) | Gemma ABL-examples 0.833 (1.739 tokens) vs ABL-full 0.778 (6.394 tokens) | propio exploratorio |
| GPT-6 Luna: base alta, ningún componente mejora | openai/gpt-6-luna ABL-none 0.778; resto 0.722–0.833; IC de todas las diferencias incluyen 0 | propio exploratorio |
| Perfil de otro autor no aleja el texto | results/benchmark/diagnostics/diagnostics_cf_signals_v2.json: Gemma CF-name+own-profile 0.667 vs CF-name+other-profile 0.778; GPT-6 Luna 0.778 vs 0.833 | propio exploratorio |
| Perfil ajeno + ejemplos propios: atribución más alta de Gemma entre contrafactuales | Gemma CF-other-profile+own-examples 0.861 (n 17) | propio exploratorio |
| Perfil de otro género: Gemma rompe la forma en un tercio; Luna en ninguno | diagnostics_cf_signals_v2.json `fail_F16_genre_form`: Gemma CF-name+other-profile 0.333; Luna 0.000; registro PLIM-F-000678 | propio exploratorio |
| G5 en Gemma: menor atribución entre 9 variantes; perfil compacto 0,78 con 1.884 tokens; IC incluyen 0 | results/benchmark/diagnostics/diagnostics_diag_g5_gemma4_31b_v1.json: G5 0.500 (4.782 tokens), G5-compact 0.778 (1.884); registro PLIM-F-000676 (INSUFFICIENT_EVIDENCE) | propio exploratorio |
| Evaluador reconoce al autor incluso en textos genéricos | results/reports/failure_analysis.md §4 punto 2; G0 0,33–0,80 en EXP-PILOT-OR-PAID-01 | propio |
| Réplica local en curso | EXP-DIAG-G5-01 v2 (Qwen 2.5 3B, `num_ctx` 8192) — **pendiente, no citar resultados** | — |
| Aprendizaje en contexto | Brown et al. (2020), arXiv:2005.14165 | tercero |
| Personalización por recuperación | Salemi et al. (2024), doi:10.18653/v1/2024.acl-long.399 | tercero |


## Actualización 2026-11-29: EXP-DIAG-G5-01 v2 (Qwen sin recorte) y GPT-6 Luna

| Afirmación | Fuente | Valor |
|---|---|---|
| G5 en Qwen 3B con el prompt completo | `results/benchmark/diagnostics/diagnostics_diag_g5_qwen25_3b_v2.json` | atribución 0,78 (G2 0,72, G4 0,72) |
| G5 en GPT-6 Luna | `results/benchmark/diagnostics/diagnostics_diag_g5_gpt6luna_v1.json` | 0,67; variantes 0,61–0,83; ningún IC pareado excluye 0 |
| Poemas en prosa con G5 (Qwen 3B) | `results/benchmark/metrics/detections_diag_g5_qwen25_3b_v2.jsonl` | 4/6; con recordatorio de género 0/6; perfil en lenguaje natural 0/6 (Fisher p = 0,06) |
| La inferioridad de G5 del piloto no se reproduce | registro PLIM-F (EXP-DIAG-G5-01) | INSUFFICIENT_EVIDENCE |

Pendiente editorial: revisar si el borrador de la parte 07 debe incorporar esta actualización.
