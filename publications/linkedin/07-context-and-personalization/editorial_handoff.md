# Entrega editorial · Parte 07/10

| Campo | Valor |
|---|---|
| Título (es) | ¿Más contexto significa una mejor personalización? |
| Título (en) | Does more context mean better personalisation? |
| Estado editorial | WAITING_FOR_EVIDENCE |
| Commit de referencia | b568a9e |

No hay borrador: la evidencia disponible no basta. Este documento se completará cuando
existan resultados.

## Evidencia disponible

- Señal exploratoria del piloto local: con perfil estructurado, 3 de 4 poemas salieron en prosa (generated_eval_pilot_local_qwen25_3b_v1_evalv2.json).
- G5 (más contexto) no superó a G2–G4 en el piloto (n = 6).

## Investigación pendiente

Ablaciones de contexto: número y calidad de ejemplos, perfil JSON frente a lenguaje natural, orden de instrucciones, longitud del prompt, recuperación semántica frente a estilística, eliminación de componentes del perfil (diagnósticos LIFA, en diseño en el hilo principal).

## Regla editorial específica

No atribuir causalidad a la cantidad de contexto sin un diseño que la aísle.

## Eje transversal (análisis de fallos)

El borrador deberá explicar qué intentamos, qué ocurrió, qué falló (modelo o metodología),
la evidencia, las causas investigadas, las mitigaciones y la lección para la comunidad.
