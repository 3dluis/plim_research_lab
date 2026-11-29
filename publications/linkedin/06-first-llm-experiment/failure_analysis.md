# Análisis de fallos · Parte 06

Valores numéricos: `evidence.md` y `figure_data.json` de esta carpeta. Registro: `results/benchmark/failures/registry.jsonl`.
Taxonomía: `research/failure_taxonomy.md`.

## Categorías de fallo que aplican
- F01
- F02
- F04
- F07
- F11
- F14
- F21

## Causas demostradas (una variable cambiada o firma inequívoca)
- recorte de prompts por la ventana de contexto del servidor local (PLIM-F-000675)

## Causas sospechadas (no demostradas)
- modernización por diseño de la tarea o por el modelo
- estilo propio del modelo (F21)

## Factores de confusión
- los prompts no pedían ortografía de época
- longitud de los textos
- n = 6 por celda
