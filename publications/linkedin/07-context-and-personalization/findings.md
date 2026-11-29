# Hallazgos · Parte 07 (exploratorios; cifras en `evidence.md`)

1. **Dar algo ayuda, dar más no suma (Gemma 4 31B):** cualquier componente mejora frente a nada; combinarlos no supera a los ejemplos solos.
2. **Dependencia del modelo:** en GPT-6 Luna ningún componente mejora una línea base ya alta.
3. **El perfil apenas orienta:** el perfil de otro autor no aleja el texto del autor objetivo; los ejemplos parecen dominar, o el evaluador no ve el efecto del perfil.
4. **Conflicto de instrucciones (F15):** un perfil de otro género hizo que Gemma rompiera la forma pedida en un tercio de los textos.
5. **G5 en Gemma:** menor atribución entre sus variantes, pero con intervalos que incluyen 0 (evidencia insuficiente).

Ninguna causa está demostrada. La réplica local (Qwen, `num_ctx` corregido) está pendiente.
