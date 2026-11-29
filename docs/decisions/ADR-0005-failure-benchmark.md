# ADR-0005: Línea LIFA, PLIM Failure Benchmark y uso autorizado de OpenRouter

- Estado: aceptado · Fecha: 2026-11-29
- ¿Se conocían resultados afectados? Sí: el piloto local (EXP-PILOT-LOCAL-01, evaluadores v1 y v2).
  Los diagnósticos de G5, la ablación y los contrafactuales se declararon antes de ejecutarse
  (`research/failure_hypotheses.md`, `experiments/failure_diagnostics/`).

## Decisiones

1. **LIFA** (Linguistic Identity Failure Analysis) es una línea transversal. Taxonomía F01–F21
   (`benchmark/configs/failure_taxonomy.yaml`, `research/failure_taxonomy.md`); escala S0–S5
   provisional.
2. **PLIM Failure Benchmark v0.1.0** reutiliza los componentes existentes (runner, proveedores,
   evaluador controlado por género, rasgos). Nuevo: detectores calibrados con textos humanos de unas
   400 palabras (`plim/evaluation/failure_analysis/`), Failure Registry de solo añadido
   (`results/benchmark/failures/registry.jsonl`), catálogo de tareas TASK-01…15, *scorecards* y una
   tabla multidimensional sin puntuación global (`plim benchmark …`).
3. **Condiciones de diagnóstico** separadas de G0–G5: variantes de G5 (EXP-DIAG-G5-01), condiciones
   compuestas de ablación (EXP-ABL-01, etiqueta ABL) y contrafactuales (EXP-CF-01, etiqueta CF). Las
   definiciones originales de G0–G5 no cambian.
4. **Gasto:** el investigador autorizó el saldo de OpenRouter (19 USD) el 2026-11-29
   (`configs/budget.yaml`). Cada ejecución de pago comprueba gasto real acumulado + estimación ≤
   autorizado, y tiene su propio tope.
5. **Configuración uniforme de los modelos con razonamiento:** `reasoning: {effort: low, exclude:
   true}` y 2.500 tokens máximos para todos los modelos de una ejecución. La ejecución
   `pilot_openrouter_paid_v1` se abortó (8 intentos) porque dos modelos agotaron el límite de 900
   tokens en razonamiento oculto; se conserva en el registro.
6. **Concurrencia y cortacircuitos:** concurrencia configurable por ejecución; un modelo se excluye
   del resto de la ejecución tras N fallos técnicos (`max_model_failures`), y la exclusión se registra
   en `run_manifest.jsonl`. Un fallo técnico se distingue de un rechazo y de un fallo lingüístico.
7. **Nivel gratuito descartado para experimentos:** `google/gemma-4-31b-it:free` produjo 1 respuesta
   en 38 intentos por límites de frecuencia del proveedor; se usa el mismo modelo en su endpoint de pago.

## Consecuencias

Los resultados del benchmark son exploratorios hasta registrar el protocolo final (sección 18 del
diseño) con análisis de potencia. El umbral P95 de los detectores produce por construcción ≈ 5 % de
falsos positivos en textos humanos; una calibración con exclusión del umbral queda pendiente.
