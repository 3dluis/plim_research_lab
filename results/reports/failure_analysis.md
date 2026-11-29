# PLIM Failure Benchmark v0.1: primer análisis de fallos (exploratorio)

- Fecha: 2026-11-29 · Protocolo: ADR-0004, ADR-0005, `research/failure_hypotheses.md`
- Registro: `results/benchmark/failures/registry.jsonl` · *Scorecards*: `results/benchmark/scorecards/`
- Figuras: `results/figures/failure_analysis/` (cada una con su CSV)
- Gasto real en OpenRouter: 1,58 USD de 19 autorizados (`plim experiment spent`)

## 1. Ejecuciones

| ID | Ejecución | Modelos | Generaciones válidas | Notas |
|---|---|---|---|---|
| EXP-PILOT-OR-PAID-01 | `pilot_openrouter_paid_v2` | 9 (8 familias) | 274 / 324 | Qwen 3.7 Flash excluido por el cortacircuitos (4/36): agota los 2.500 tokens en razonamiento oculto pese a `effort: low`; Mistral Small 19/36 por el mismo motivo |
| EXP-DIAG-G5-01 | `diag_g5_gemma4_31b_v1` | Gemma 4 31B | 162 / 162 | 9 variantes × 6 celdas × 3 repeticiones |
| EXP-DIAG-G5-01 | `diag_g5_qwen25_3b_v1` | Qwen 2.5 3B (local) | 162 / 162 | **inválida para la familia G5**: prompts recortados por la ventana de contexto de Ollama |
| EXP-DIAG-G5-01 | `diag_g5_qwen25_3b_v2` | Qwen 2.5 3B (local, `num_ctx` 8192) | 162 / 162 | repetición sin recorte |
| EXP-DIAG-G5-01 | `diag_g5_gpt6luna_v1` | GPT-6 Luna | 162 / 162 | añadida a petición del investigador |
| EXP-ABL-01 | `abl_components_v1` | Gemma 4 31B, GPT-6 Luna | 286 / 288 | 8 condiciones sin nombre del autor |
| EXP-CF-01 | `cf_signals_v2` | Gemma 4 31B, GPT-6 Luna | 178 / 180 | v1 invalidada por un error de configuración (colisión de claves) |
| EXP-PILOT-OR-FREE-01 | `pilot_openrouter_free_gemma4_v1` | Gemma 4 31B (gratuito) | 1 / 36 | 37 respuestas HTTP 429 del proveedor: el nivel gratuito no es viable para experimentar |

## 2. Fallos de los modelos

**Dimensiones del estilo** (figura `failure_heatmap_pilot_openrouter_paid_v2_*`; umbral = P95 de textos
humanos del mismo género, de modo que un texto humano falla ≈ 5 % de las veces):

- **Ortografía histórica (F07):** 67–100 % de fallo en todos los modelos. Ningún modelo reproduce las
  grafías decimonónicas (*á*, *ó* acentuadas) de Penson y Salomé Ureña en las tareas históricas: los
  textos salen modernizados.
- **Discurso (F04)** 25–67 % y **léxico (F01)** 16–64 %: los rasgos de párrafo y de vocabulario se
  alejan del autor con más frecuencia que la sintaxis o la puntuación.
- **Interferencia del estilo del modelo (F21):** fórmulas o Markdown en el 72 % de los textos de
  Claude Haiku 5.5 y el 79 % de Mistral Small, frente al 3–8 % de GPT-6 Sol, GPT-6 Luna y Gemini 3.1
  Flash Lite.
- **Reproducción literal (F11):** ≤ 3 %; ningún modelo copió fragmentos largos del corpus en este piloto.

**Homogeneización (F09, figura `homogenization_*`):** la distancia media entre autores en los textos
generados (0,68–0,89) es la mitad que en los textos humanos (1,44). PLIM-HI va de 0,53 (G0) a 0,38
(G4). Las estrategias con ejemplos (G2, G4, G5) reducen la brecha, pero no la cierran. Exploratorio:
los textos generados son más cortos y los modelos están agrupados.

**Atribución al autor objetivo** (evaluador controlado por género, n = 6 por modelo y estrategia):
no separa estrategias ni modelos. G0, sin nombre ni ejemplos, ya alcanza 0,33–0,80. Con n = 6, ninguna
diferencia es interpretable, y el propio evaluador es parte del problema (sección 4).

## 3. Diagnósticos

**¿Por qué G5 rindió menos en el piloto de Qwen?**

- La causa respaldada es de infraestructura, no del modelo: en Qwen local, los prompts de la familia G5
  se recortaron (69 generaciones con exactamente 2.050 tokens de entrada, frente a unos 3.000 estimados).
  El resultado del piloto para G5 no es válido. Corregido: `num_ctx` explícito y registrado.
- En Gemma 4 31B (sin recorte), G5 volvió a ser la variante con menor atribución (0,50). El perfil
  compacto subió a 0,78 con 1.884 tokens frente a 4.782. Pero todos los intervalos pareados incluyen 0:
  evidencia insuficiente.

**Ablación de componentes (EXP-ABL-01, figura `ablation_components_*`):**

- En Gemma 4 31B, cualquier componente mejora frente a no dar nada: de 0,39 a 0,67–0,83, con intervalos
  que excluyen 0. Pero añadir más componentes no suma: ejemplos solos (0,83, ~1.700 tokens) igualan a la
  combinación completa (0,78, ~6.400 tokens).
- En GPT-6 Luna la línea base ya es alta (0,78) y ningún componente la mejora.
- Conclusión provisional: **más contexto no implicó mejor resultado**; el efecto se satura con poco
  contexto y depende del modelo.

**Contrafactuales (EXP-CF-01):**

- Dar el perfil de **otro** autor no alejó el texto del autor objetivo (Gemma: 0,78 con el perfil ajeno
  frente a 0,67 con el propio).
- Con el perfil ajeno y los ejemplos propios, Gemma llegó a 0,86.
- Lectura: o los modelos usan poco el perfil cuando hay ejemplos o un nombre, o el evaluador no detecta
  lo que el perfil cambia. No podemos distinguirlo todavía.
- Además, con un perfil de otro género, Gemma rompió la forma pedida en el 33 % de los textos; GPT-6
  Luna, en ninguno (F15).

**Actualización con tres modelos (EXP-DIAG-G5-01: Gemma 4 31B, GPT-6 Luna, Qwen 3B sin recorte):**

- La inferioridad de G5 **no se reproduce**. Con el prompt completo, Qwen G5 obtiene 0,78 (G2 y G4:
  0,72). En GPT-6 Luna, G5 = 0,67 frente a 0,61–0,83 de las variantes; ningún intervalo pareado excluye 0.
  El resultado del piloto original se explica, con la evidencia disponible, por el recorte del prompt y
  por n = 6.
- **Mitigación probada:** en Qwen 3B, G5 escribió en prosa 4 de 6 poemas pedidos. Añadir al final un
  recordatorio del género, cambiando solo esa variable, lo redujo a 0 de 6. El perfil en lenguaje natural
  también dio 0 de 6 (Fisher exacto p = 0,06; n pequeño). GPT-6 Luna y Gemma no presentaron ese fallo.

## 4. Fallos de la metodología (F19)

1. Un evaluador que mezcla géneros premia el género (G0 = 100 % en el piloto). Corregido con
   evaluadores controlados por género.
2. Aun controlado, el evaluador atribuye textos genéricos (G0) al autor objetivo muy por encima del
   azar. Su sensibilidad a la imitación es baja y n = 6 no basta.
3. En narración y poesía los clasificadores reconocen libros, no autores (EXP-GENRE-01).
4. Los umbrales P95 producen ≈ 5 % de falsos positivos humanos por construcción; falta una calibración
   con unidades excluidas del ajuste del umbral.
5. Se detectaron y corrigieron, durante la ejecución, tres fallos propios: recorte de contexto en el
   servidor local, presupuesto de razonamiento insuficiente y una colisión de claves en una
   configuración.

## 5. Qué no podemos concluir

- Qué modelo preserva mejor la identidad lingüística: n = 6 por celda y el evaluador es poco sensible.
- Que PLIM (G5) sea mejor o peor que sus componentes: en tres modelos, ninguna diferencia pareada excluye 0.
- Que la homogeneización observada sea propia de los modelos y no de la longitud o la composición de
  los conjuntos.

## 6. Siguientes pasos

- Evaluar con un evaluador más sensible: embeddings de estilo como evaluadores y evaluación humana ciega.
- Análisis de potencia para fijar repeticiones antes del benchmark ampliado.
- Mitigaciones (TASK-15): recordatorio de género, perfil compacto, selección entre candidatos.
