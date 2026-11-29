# Análisis de fallos · Parte 09

Valores numéricos: `evidence.md` y `figure_data.json` de esta carpeta. Registro: `results/benchmark/failures/registry.jsonl`.
Taxonomía: `research/failure_taxonomy.md`.

## Categorías de fallo que aplican
- F07
- F13
- F19
- F21

## Causas demostradas (una variable cambiada o firma inequívoca)
- respuestas vacías al agotar el límite de 2.500 tokens (registrado)

## Causas sospechadas (no demostradas)
- razonamiento oculto no controlado por effort: low

## Factores de confusión
- n = 6 por celda
- evaluador poco sensible
