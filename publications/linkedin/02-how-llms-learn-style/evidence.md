# Evidencia · Parte 02

Cada afirmación de los borradores y su fuente. Tipo: tercero, propio, propio exploratorio.

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Transformer y atención | references.bib: vaswani2017attention (arXiv:1706.03762, verificado 2026-11-29) | tercero (preprint; versión NeurIPS no verificada aquí) |
| Aprendizaje en contexto | references.bib: brown2020language (arXiv:2005.14165, verificado 2026-11-29) | tercero (preprint) |
| Los LLM aún fallan al imitar estilos implícitos | references.bib: wang2025catch, doi:10.18653/v1/2025.findings-emnlp.532 | tercero |
| PLIM no modifica pesos (sin fine-tuning ni LoRA) | docs/decisions/ADR-0004-scope-amendment-1.md | propio |
| Secuencia literal más larga compartida: 5–6 palabras | results/metrics/generated_eval_pilot_local_qwen25_3b_v1_evalv2.json: by_strategy.*.max_longest_shared_ngram ∈ {5, 6} | propio, exploratorio |
| Un texto genérico parecía «de Hostos» por ser ensayo | results/metrics/generated_eval_pilot_local_qwen25_3b_v1.json: G0 target_attribution_rate fw/mfw/char = 1.0 | propio, exploratorio |
