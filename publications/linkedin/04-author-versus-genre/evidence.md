# Evidencia · Parte 04

Cada afirmación de los borradores y su fuente. Tipo: tercero, propio, propio exploratorio.

| Afirmación | Fuente y valor | Tipo |
|---|---|---|
| Exactitud equilibrada 0,92–0,98 (7 clasificadores) | results/metrics/attribution_lounit_c1000.json: results[*].balanced_accuracy 0.921–0.980 | propio, exploratorio |
| Nula por libro: p = 0,10–0,20 | results/metrics/phase2b_bias_experiments.json: permutation_exact_books[*].p_exact 0.1–0.2 (20 asignaciones) | propio, exploratorio |
| Ensayo p = 0,043 | results/metrics/phase2c_genre_controlled.json: groups.ensayo.exact_book_permutation p 0.0429 (fw y handcrafted) | propio, exploratorio |
| Narración p = 0,50 y 0,80; poesía p = 0,065 y 0,245 | phase2c_genre_controlled.json | propio, exploratorio |
| Exactitudes 0,73–0,92 en narración y poesía | phase2c_genre_controlled.json: observed 0.796/0.732 (narr.), 0.840/0.916 (poesía) | propio |
| Holm en ensayo: p ajustada 0,086 | results/reports/phase2c_genre_controlled.md | propio |
