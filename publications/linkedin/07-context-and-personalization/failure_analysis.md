# Análisis de fallos · Parte 07

Valores numéricos: `evidence.md` y `figure_data.json` de esta carpeta. Registro: `results/benchmark/failures/registry.jsonl`.
Taxonomía: `research/failure_taxonomy.md`.

## Categorías de fallo que aplican
- F14
- F15
- F19

## Causas demostradas (una variable cambiada o firma inequívoca)
- (no aplica)

## Causas sospechadas (no demostradas)
- saturación del contexto
- el modelo usa poco el perfil si hay ejemplos
- evaluador insensible al perfil

## Factores de confusión
- evaluador con línea base alta
- perfiles de otro autor también son de otro género
