# Evidencia · Parte 06

Cada afirmación de los borradores y su fuente. Tipo: tercero, propio, propio exploratorio.

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Modelo qwen2.5:3b-instruct-q4_K_M, local, 0 USD | results/reports/pilot_local_qwen25_3b_v1.md (tabla de diseño) | propio |
| G0 atribuido al autor objetivo 1,0 con 3 de 4 evaluadores (v1) | generated_eval_pilot_local_qwen25_3b_v1.json: G0 fw/mfw/char 1.0, handcrafted 0.33 | propio, exploratorio |
| Evaluador por género: G0 0,33–0,50; G2/G3/G4 0,83 (char) | generated_eval_pilot_local_qwen25_3b_v1_evalv2.json: target_attribution_rate_genre_controlled | propio, exploratorio |
| 3 de 4 poemas con perfil en prosa; 0 de 8 sin perfil | evalv2.json: verse_compliance_rate G3 0.5, G5 0.0; G0/G1/G2/G4 1.0 (2 poemas por estrategia) | propio, exploratorio |
| Distancia entre autores 0,74–0,95 frente a 1,44 | evalv2.json: mean_between_author_distance_generated; human_mean_between_author_distance 1.439 | propio, exploratorio |
| Secuencia literal máxima 5–6 palabras | evalv2.json: max_longest_shared_ngram | propio |
| G5 char 0,50; fw 0,33 | evalv2.json: G5 | propio, exploratorio |
