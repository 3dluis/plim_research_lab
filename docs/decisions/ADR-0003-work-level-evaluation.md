# ADR-0003: Evaluación por obra (LOWO) y split por work_id

- Estado: aceptado
- Fecha: 2026-11-29

## Contexto
Los fragmentos de una misma obra comparten tema, personajes, edición y OCR. Una validación
cruzada por fragmento sobreestima la atribución.

## Decisión
Split por `work_id`; atribución con exclusión de obra completa; bootstrap agrupado por
obra; nula por permutación de etiquetas a nivel de obra. Los autores con una sola obra se
excluyen de los pliegues de evaluación (siguen en entrenamiento).

## Consecuencias
Intervalos más anchos y exactitudes menores, pero interpretables. Con pocas obras por autor,
la potencia es baja; se informa.
