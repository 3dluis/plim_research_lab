# Hallazgos · Parte 06 (exploratorios; cifras en `evidence.md`)

1. **Modernización ortográfica generalizada (F07).** Ningún modelo conservó las grafías decimonónicas de Penson y Salomé Ureña en las tareas históricas.
2. **El discurso y el léxico se alejan del autor más que la puntuación (F04, F01 frente a F02).**
3. **Interferencia del estilo del modelo (F21) muy desigual:** alta en dos modelos, casi ausente en otros tres.
4. **Reproducción literal casi nula (F11)** con el detector actual.
5. **Fallo de infraestructura propio (F14, causa respaldada):** el servidor local recortó prompts largos; el resultado de G5 del piloto Qwen no es válido.

Lectura: medir por dimensiones distingue tipos de fallo que una sola puntuación mezcla. La modernización ortográfica puede deberse al diseño de la tarea (los prompts no la pedían), no solo al modelo.
