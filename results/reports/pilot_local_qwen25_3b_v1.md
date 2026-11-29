# EXP-PILOT-LOCAL-01: piloto local con un modelo de pesos abiertos

- Fecha de ejecución: 2026-11-29
- Configuración: `configs/experiments_pilot_local.yaml`
- Métricas: `results/metrics/generated_eval_pilot_local_qwen25_3b_v1.json`
- Figura: `results/figures/pilot_local_strategies_{es,en}.png` (datos en el CSV de igual nombre)
- Estado: **prueba técnica de la tubería**. No es una prueba confirmatoria de H2–H8.

## Diseño

| Elemento | Valor |
|---|---|
| Generador | `qwen2.5:3b-instruct-q4_K_M` en Ollama 0.33.0, *digest* `357c53fb659c5076de1d65ccb0b397446227b71a42be9d1603d46168015c9e4b`, Qwen Research License |
| Parámetros | temperatura 0,7 · top-p 0,9 · máx. 900 tokens · semilla 20261129 |
| Autores y género | Hostos (ensayo), Penson (narración), Salomé Ureña (poesía) |
| Tareas | 1 de proximidad histórica (A) + 1 de transferencia moderna (B) por autor |
| Estrategias | G0–G5, 1 repetición → 36 generaciones |
| Ejemplos (G2, G4, G5) | 3 fragmentos del split `train`; G2 al azar con semilla fija; G4/G5 por proximidad estilística |
| Evaluadores | Cosine Delta (palabras funcionales y MFW), SVM de n-gramas de caracteres, regresión logística de rasgos; ajustados solo con textos humanos (fragmentos de 500 palabras) |
| Coste | 0 USD; 53.925 tokens de entrada, 18.231 de salida, 350 s de generación |

Ninguna generación falló ni fue rechazada. Las generaciones se guardan sin modificar en
`datasets/generated/pilot_local_qwen25_3b_v1/`, con su SHA-256 y la etiqueta obligatoria de
texto generado por IA.

## Resultados (n = 6 por estrategia)

| Estrategia | Atribución al autor objetivo (palabras funcionales) | (n-gramas de caracteres) | Distancia media entre autores | Verso en tareas de poesía | n-grama literal más largo |
|---|---|---|---|---|---|
| G0 | 1,00 | 1,00 | 0,93 | 2/2 | 5 |
| G1 | 0,83 | 1,00 | 0,80 | 2/2 | 5 |
| G2 | 0,83 | 1,00 | 0,95 | 2/2 | 5 |
| G3 | 0,83 | 1,00 | 0,83 | 1/2 | 6 |
| G4 | 0,67 | 1,00 | 0,95 | 2/2 | 6 |
| G5 | 0,67 | 1,00 | 0,74 | 0/2 | 5 |
| Textos humanos | — | — | 1,44 | — | — |

## Lectura

1. **El evaluador mide el género, no la imitación.** G0 no menciona al autor ni le da
   ejemplos, y aun así el 100 % de sus textos se atribuye al autor «correcto». Como cada autor
   aporta un solo género, un ensayo cualquiera se parece más a Hostos que a una poesía de
   Salomé Ureña. Con este corpus, la tasa de atribución no permite comparar estrategias. Hacen
   falta autores de control del mismo género (en curso) para que la pregunta sea medible.
2. **Ninguna estrategia supera a G0** en las medidas disponibles. Con un modelo de 3B
   parámetros, un ejemplo por celda y el sesgo de género del punto 1, esto no permite
   concluir que las estrategias no funcionen.
3. **Las generaciones se parecen más entre sí que los autores reales.** La distancia media
   entre autores es de 0,74–0,95 en los textos generados, frente a 1,44 en los humanos. Esa
   dirección es la que predice H6 (homogeneización). Los centroides generados salen de 2 textos
   por autor y estrategia, frente a decenas de fragmentos humanos, así que la diferencia es
   exploratoria.
4. **El perfil estructurado perjudicó la forma poética.** Las 8 generaciones de poesía sin
   perfil salieron en verso. De las 4 que recibieron el perfil (G3, G5), 3 salieron en prosa.
   Una explicación posible es que un perfil JSON de unos 1.400 tokens desplace la instrucción
   de género en un modelo pequeño. Es una hipótesis para el benchmark con modelos mayores, no
   una conclusión.
5. **Sin reproducción literal.** La secuencia compartida más larga con el corpus del autor
   es de 5–6 palabras, compatible con expresiones comunes.

## Limitaciones

Un solo modelo pequeño, una repetición y dos tareas por autor. Los textos generados (unas
300–360 palabras) son más cortos que los fragmentos con los que se ajustaron los
evaluadores. No se evaluaron todavía la conservación del contenido ni la consistencia
factual. Hostos tiene una obra reservada para prueba; Penson y Salomé Ureña no tienen ninguna.

## Qué cambia por esto

Antes de gastar en modelos comerciales hay que (a) añadir autores de control del mismo género
y época, para que la atribución mida autor y no género, y (b) incluir el cumplimiento de
género como métrica obligatoria. La tubería completa —prompts, registro inmutable, evaluación
y figuras— funciona de punta a punta sin coste.

## Reevaluación con evaluadores controlados por género (evaluador v2, 2026-11-29)

Archivo: `results/metrics/generated_eval_pilot_local_qwen25_3b_v1_evalv2.json`. La evaluación v1
se conserva sin cambios. Cada texto compite solo con autores de su género: Hostos, Lugo y
Tejera (ensayo); Penson, Palma, Angulo Guridi y Galván (narración); Ureña, Pérez,
Avellaneda, Gautier y Deligne (poesía). El azar medio en estos tres grupos es de unos 0,26.

| Estrategia | Palabras funcionales | MFW | n-gramas de caracteres | Rasgos |
|---|---|---|---|---|
| G0 | 0,50 | 0,33 | 0,50 | 0,33 |
| G1 | 0,33 | 0,50 | 0,67 | 0,33 |
| G2 | 0,50 | 0,67 | 0,83 | 0,33 |
| G3 | 0,50 | 0,50 | 0,83 | 0,33 |
| G4 | 0,50 | 0,67 | 0,83 | 0,33 |
| G5 | 0,33 | 0,67 | 0,50 | 0,50 |

Al controlar el género, G0 deja de acertar por defecto y queda cerca del azar. Con n-gramas
de caracteres, las estrategias con ejemplos o perfil (G2, G3, G4) se sitúan por encima de G0
(0,83 frente a 0,50). Con n = 6 por estrategia, una diferencia de 0,33 equivale a dos textos,
así que es una señal para el benchmark y no un resultado. A partir de ahora el evaluador
controlado por género es la medida principal; el de géneros cruzados queda como referencia.
