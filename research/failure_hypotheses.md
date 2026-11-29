# Hipótesis de fallo y diagnósticos (LIFA)

Versión 1.0 · 2026-11-29 · Declaradas antes de ejecutar los diagnósticos (ADR-0005).

## Observación de partida

En EXP-PILOT-LOCAL-01 (qwen2.5 3B, 1 repetición, n = 6 por estrategia), con el evaluador
controlado por género (v2) y n-gramas de caracteres, G5 obtuvo 0,50 de atribución al autor
objetivo frente a 0,83 de G2, G3 y G4. Además, las dos generaciones de poesía con G5 salieron
en prosa. Con n = 6, la diferencia equivale a dos textos y puede ser azar.

## Hipótesis sobre G5

| ID | Hipótesis | Diagnóstico (se cambia una sola variable respecto de G5) | Predicción si es cierta |
|---|---|---|---|
| G5-H1 | Sobrecarga contextual | G5 con 1 ejemplo en lugar de 3 | mejora la atribución y el cumplimiento de género |
| G5-H2 | Perfil demasiado complejo | G5 con perfil compacto (10 rasgos más discriminantes) | mejora respecto de G5 |
| G5-H3 | Formato del perfil (JSON) | G5 con el mismo perfil redactado en lenguaje natural | mejora respecto de G5 |
| G5-H4 | Conflicto u orden de instrucciones | G5 con el perfil después de los ejemplos; G5 con recordatorio final del género | mejora el cumplimiento de género |
| G5-H5 | Recuperación inadecuada | G5 con los ejemplos aleatorios de G2 en lugar de los recuperados | si mejora, la recuperación estilística elige peor que el azar |
| G5-H6 | Capacidad del modelo | misma batería con un modelo de pesos abiertos mayor (Gemma 4 31B, nivel gratuito) | la diferencia G5 frente a G2/G4 se reduce o desaparece |
| G5-H7 | Limitación de la métrica | comparar las cuatro vistas del evaluador y los fallos por dimensión | el orden de las estrategias cambia según la vista |
| G5-H8 | Variabilidad de una muestra pequeña | 3 repeticiones por celda; IC por bootstrap agrupado por tarea | el IC de G5 − G2 incluye 0 |

Ninguna se da por cierta antes del diagnóstico. Un resultado nulo también se registra.

## Diseño EXP-DIAG-G5-01 (local, sin coste)

- Modelo: `qwen2.5:3b-instruct-q4_K_M` (Ollama, *digest* registrado).
- Autores y tareas: los 3 autores principales × 2 tareas (prueba A y prueba B) = 6 celdas.
- Repeticiones: 3 por celda (semillas distintas) → 18 generaciones por variante.
- Variantes: G2, G4, G5 (referencia), G5-k1, G5-compact, G5-natural, G5-profile-last,
  G5-genre-reminder, G5-random-examples → 162 generaciones.
- Evaluación: evaluador v2 (controlado por género), cumplimiento de género, fallos por
  dimensión calibrados con humanos, reproducción literal.
- Análisis: diferencias de cada variante con G5 por celda; IC 95 % por bootstrap sobre las 6
  celdas; sin corrección confirmatoria (diagnóstico exploratorio).

## Otros diagnósticos registrados (pendientes)

| ID | Pregunta | Estado |
|---|---|---|
| DIAG-TEMP-01 | Sensibilidad a la temperatura (0,2 / 0,7 / 1,0) | diseñado |
| DIAG-TOPIC-01 | Transferencia entre temas (prueba A frente a B) | datos en EXP-DIAG-G5-01 |
| DIAG-GENRE-01 | Transferencia entre géneros (pedir ensayo a Salomé Ureña) | diseñado |
| DIAG-PORT-01 | Portabilidad entre modelos (mismo perfil, varios modelos) | requiere el benchmark |
| DIAG-SEMSTY-01 | Recuperación semántica frente a estilística | diseñado |
| DIAG-MIT-01 | Mitigación: selección entre varias generaciones con el evaluador (condición independiente) | diseñado |
