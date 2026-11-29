# Matriz comparativa de modelos generadores (PLIM)

- **Fecha de elaboración y de consulta de todas las fuentes:** 2026-11-29.
- **Alcance:** modelos existentes usados **solo mediante prompting**. No se contempla ajuste fino, LoRA ni modificación de pesos.
- **Documento complementario:** [`llm_cost_estimate.md`](llm_cost_estimate.md) (supuestos de tokens, costes por estrategia y por fase, niveles gratuitos).
- **Regla de este documento:** todo ID, precio o licencia procede de una página oficial consultada en la fecha indicada. Donde la página no daba el dato, figura "no verificado" o "no documentado". No se ha hecho ninguna llamada de pago ni se ha creado ninguna cuenta.

Hardware de referencia para la viabilidad local: Apple M4 Pro, 24 GB de memoria unificada, 21 GiB libres en disco (medido con `df -h` el 2026-11-29), Ollama instalado.

## 1. Matriz

Abreviaturas: "Pinning" = posibilidad de fijar una versión inmutable; "Aviso" = plazo mínimo documentado antes de retirar un modelo. Precios en USD por 1M tokens (entrada / salida), tarifa estándar.

### 1.1 Modelos comerciales (pesos cerrados)

| Familia | ID publicado | Disponibilidad | Contexto | Español documentado | Precio ent./sal. | Reproducibilidad | Uso de datos de la API | Fuentes |
|---|---|---|---|---|---|---|---|---|
| GPT (OpenAI) | `gpt-6.2-astra` (insignia; "If you're not sure where to start, use GPT-6.2 Astra") | API OpenAI | 1,05M; salida máx. 128K | No verificado | 8,00 / 40,00 (lote 4,00 / 20,00) | Aviso ≥ 6 meses para modelos GA; **no hay snapshots fechados listados** para GPT-6.x; `seed` no en Responses API según foros (no verificado oficialmente) | "data sent to the OpenAI API is not used to train or improve OpenAI models" salvo opt-in; registros de abuso hasta 30 días | [models](https://developers.openai.com/api/docs/models), [pricing](https://developers.openai.com/api/docs/pricing), [deprecations](https://developers.openai.com/api/docs/deprecations), [your data](https://developers.openai.com/api/docs/guides/your-data) |
| GPT (OpenAI) | `gpt-6.2-sol` | API OpenAI | 1,05M; 128K | No verificado | 2,00 / 10,00 | ídem | ídem | ídem |
| GPT (OpenAI) | `gpt-6-luna` (pequeño; sustituto oficial de `gpt-5-nano`, `gpt-4o-mini`) | API OpenAI | 1,05M; 128K | No verificado | 0,10 / 0,50 | ídem | ídem | ídem |
| Claude (Anthropic) | `claude-fable-5-2` | API Anthropic, Bedrock (`global.anthropic.claude-fable-5-2`), Google Cloud, Foundry | 1M; 128K | Genérico: "All current models support … multilingual capabilities" | 8,00 / 40,00 (lote 4 / 20) | "Every Claude model ID is a pinned snapshot"; retiro no antes del 2027-11-09; aviso ≥ 60 días. **Sin `temperature`/`top_p`/`top_k`** (eliminados en API `2026-10-21`) y sin semilla; razonamiento siempre activo | Por defecto no se entrena con datos comerciales | [overview](https://platform.claude.com/docs/en/about-claude/models/overview), [pricing](https://platform.claude.com/docs/en/about-claude/pricing), [deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations), [privacy](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training) |
| Claude (Anthropic) | `claude-opus-5-5` (modelo recomendado por defecto por Anthropic) | ídem | 1M; 128K | ídem | 4,00 / 20,00 (lote 2 / 10) | Snapshot fijo; retiro no antes del 2027-09-22; razonamiento siempre activo (effort por defecto `medium`) | ídem | ídem |
| Claude (Anthropic) | `claude-sonnet-5-5` | ídem | 1M; 128K | ídem | 2,00 / 10,00 (lote 1 / 5) | Snapshot fijo; retiro no antes del 2027-09-28; razonamiento adaptativo | ídem | ídem |
| Claude (Anthropic) | `claude-haiku-5-5` | ídem | 1M; 128K | ídem | 0,10 / 0,50 (≤100K tokens de prompt; por encima 0,50 / 2,50) | Snapshot fijo; retiro no antes del 2027-10-07 | ídem | ídem |
| Gemini (Google) | `gemini-4-carbon` ("Our most capable reasoning model") | Gemini API (sin nivel gratuito) | 1M (página de modelos) | No verificado | 2,00 / 10,00 hasta 2026-11-30; **4,00 / 20,00 desde 2026-12-01** | Estado estable/preview **no etiquetado** en la página; Google distingue Stable / Preview (aviso ≥ 2 semanas) / Latest (alias que cambia, aviso de 2 semanas). Semilla: no verificado | De pago: "Google doesn't use your prompts or responses to improve our products"; registro limitado para abuso | [pricing](https://aistudio.google.com/docs/pricing), [models](https://aistudio.google.com/docs/models), [terms](https://aistudio.google.com/docs/terms) |
| Gemini (Google) | `gemini-4-hydrogen` | Gemini API; **nivel gratuito disponible** | 1M | No verificado | 1,50 / 7,50 (lote 0,75 / 3,75) | ídem | Gratuito: usado para mejorar productos, con posible revisión humana; de pago: no | ídem |
| Gemini (Google) | `gemini-3.8-flash` | Gemini API; nivel gratuito | no listado | No verificado | 0,75 / 3,75 en 2026; **1,50 / 7,50 desde 2027-01-01** | Etiqueta **Stable** | ídem | ídem |
| Gemini (Google) | `gemini-3.5-flash-lite` | Gemini API; nivel gratuito | no listado | No verificado | 0,30 / 2,50 | Etiqueta **Stable** | ídem | ídem |
| Mistral | `mistral-medium-3-5` (alias `mistral-medium-latest`); `mistral-large-2512` (Large 3) | API Mistral | No verificado | No verificado | **No verificado**: la página de precios solo dice en su FAQ "Mistral Large costs $0.5 /M tokens in and $1.5 /M tokens out" sin indicar versión; lote −50 % | `mistral-large-2512` y `mistral-medium-3-5`: deprecación 2026-10-31, retiro 2027-04-30. IDs de Mistral Large 4 y Small 4 **no mostrados** en la página | No verificado | [models](https://docs.mistral.ai/getting-started/models/), [pricing](https://mistral.ai/pricing) |

### 1.2 Modelos open-weight

| Familia | ID / repositorio | Licencia | Viabilidad local (M4 Pro 24 GB, 21 GiB libres) | Contexto | Español documentado | Acceso API (precio ent./sal.) | Reproducibilidad | Fuentes |
|---|---|---|---|---|---|---|---|---|
| DeepSeek | API `deepseek-flash` → DeepSeek-V4.1-Flash-1017; `deepseek-v4-pro` → DeepSeek-V4-Pro-0813. Repos HF: `deepseek-ai/DeepSeek-V4.1-Flash-1017` (763B), `DeepSeek-V4-Pro-0813` (1,7T) | **No verificada** (la página de la organización en HF no la muestra) | **No** (cientos de miles de millones de parámetros) | 1M; salida máx. 384K (API) | No verificado | DeepSeek: Flash 0,30 / 1,20; Pro 1,32 / 3,96 (fuera de pico −50 %) | Los ID de la API son alias: los nombres retirados (`deepseek-v4-flash`) se sirven con V4.1-Flash-1017 sin error → riesgo de cambio silencioso; el sufijo fechado del repo HF permite identificar la versión | [pricing](https://api-docs.deepseek.com/quick_start/pricing), [HF](https://huggingface.co/deepseek-ai) |
| DeepSeek (datos) | — | — | — | — | — | — | Política de privacidad: puede usar entradas "to train and improve our technology"; opt-out por correo; datos almacenados en la República Popular China. Los términos de la plataforma no lo concretan | [privacy](https://cdn.deepseek.com/policies/en-US/deepseek-privacy-policy.html), [terms](https://cdn.deepseek.com/policies/en-US/deepseek-open-platform-terms-of-service.html) |
| Llama (Meta) | `meta-llama/Llama-3.1-8B-Instruct`; Ollama `llama3.1:8b` | Llama 3.1 Community License (700M MAU, "Built with Llama", AUP; acceso registrado en HF) | **Sí**: 4,9 GB | 128K | **Sí, explícito**: "English, German, French, Italian, Portuguese, Hindi, Spanish, and Thai" | **No verificado**: Llama no aparecía en las filas serverless de Together ni en la tabla de límites de Groq consultadas | Pesos fijos (digest de Ollama); semilla y temperatura controlables | [ficha](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct), [Ollama](https://ollama.com/library/llama3.1) |
| Qwen (Alibaba) | `Qwen/Qwen3-8B` (Ollama `qwen3:8b`), `qwen3:14b` | Apache-2.0 (ficha de 8B) | **Sí**: 5,2 GB / 9,3 GB | 32.768 nativo, 131.072 con YaRN (Ollama: 40K) | "100+ languages and dialects"; español no nombrado | Together: `Qwen3.5 9B` 0,17 / 0,25; Groq lista `qwen/qwen3.8-27b` (precio no publicado) | Pesos fijos; la ficha desaconseja decodificación voraz en modo thinking (T=0,6, TopP 0,95, TopK 20) | [ficha](https://huggingface.co/Qwen/Qwen3-8B), [Ollama](https://ollama.com/library/qwen3), [Together](https://www.together.ai/pricing) |
| Qwen (Alibaba) | `Qwen/Qwen2.5-3B-Instruct` (instalado: `qwen2.5:3b-instruct-q4_K_M`, digest `357c53fb659c`) | **qwen-research** (no Apache) | Ya instalado (1,9 GB) | — | Sí: "29+ languages, including … Spanish" | — | Pesos fijos | [ficha](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) |
| Mistral | `mistralai/Mistral-Small-3.2-24B-Instruct-2506` (Ollama `mistral-small3.2:24b`) | Apache-2.0 | **Muy justo**: 15 GB; deja ~6 GB libres en disco | 128K (Ollama) | Etiqueta "24 languages" sin lista | Versión API `mistral-small-2506` retirada el 2026-07-31 | Pesos fijos; temperatura recomendada 0,15 | [ficha](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506), [Ollama](https://ollama.com/library/mistral-small3.2) |
| Gemma (Google) | `google/gemma-3-12b-it` (Ollama `gemma3:12b`) | Gemma Terms of Use (modif. 2026-04-01; usos prohibidos; Google puede restringir el uso "remotely or otherwise") | **Sí**: 8,2 GB (27B = 17 GB, no cabe junto a otros) | 128K; salida 8.192 | "over 140 languages"; benchmarks multilingües del modelo preentrenado 12B: Global-MMLU-Lite 69,4, WMT24++ 53,9 (ChrF) — no desglosados por español | No verificado | Pesos fijos | [ficha](https://huggingface.co/google/gemma-3-12b-it), [términos](https://gemma.ai/resources/terms/), [Ollama](https://ollama.com/library/gemma3) |
| GPT-OSS (OpenAI) | `openai/gpt-oss-120b` | Apache-2.0 | **No** (117B parámetros totales, 5,1B activos) | No indicado en la ficha | No documentado en la ficha | Together 0,15 / 0,60; Groq (límites del plan Developer: 30 RPM, 1K RPD) | Pesos fijos; reproducible vía alojamiento solo si el proveedor fija la versión | [ficha](https://huggingface.co/openai/gpt-oss-120b), [Together](https://www.together.ai/pricing), [Groq](https://console.groq.com/docs/rate-limits) |

### 1.3 Observaciones transversales

1. **Español:** de las fichas consultadas, solo Llama 3.1 y Qwen2.5 nombran el español explícitamente. Los demás declaran capacidad multilingüe genérica o no la documentan. Ninguna fuente documenta la capacidad de imitar estilo literario histórico en español; esa es justamente la pregunta empírica del estudio.
2. **Muestreo:** Claude 5.x no admite temperatura ni semilla; Qwen y Mistral publican temperaturas recomendadas distintas (0,6–0,7 frente a 0,15). Fijar "una temperatura común" no es posible entre todos los proveedores. Recomendación: usar el valor por defecto o el recomendado de cada modelo, registrarlo y tratarlo como parte de la condición "modelo".
3. **Razonamiento oculto:** Opus 5.5 y Fable 5.2 razonan siempre; Gemini 4 Carbon/Argon son modelos de razonamiento; Qwen3 tiene modo thinking conmutable. Es un confusor (coste, longitud, posible efecto en el estilo) que debe registrarse.
4. **Horizonte temporal:** varios modelos cambian de precio o desaparecen en las próximas semanas (Gemini 4 Carbon sube el 2026-12-01; `gemini-3.8-flash` el 2027-01-01; `gpt-5-nano`/`gpt-5-mini` cierran el 2026-12-11; `gemini-2.5-*` se redirigen el 2026-12-01). Para la Fase 4 conviene elegir modelos con fecha de retiro posterior al fin previsto del estudio (Claude 5.5: no antes de sep–oct 2027).

## 2. Selección representativa propuesta

Criterios: (a) cubrir proveedores y regímenes de acceso distintos (cerrado/abierto, EE. UU./China); (b) gama media para que el coste no domine el diseño, con opción de añadir un insignia; (c) al menos un modelo ejecutable en local; (d) versión fijable y retirada lejana; (e) política de datos compatible con el material *held-out*.

| Rol | Modelo | Justificación | Riesgos |
|---|---|---|---|
| Comercial 1 | `claude-sonnet-5-5` | Snapshot fijo, retiro no antes de 2027-09-28, no entrena con datos comerciales por defecto, precio medio | Sin temperatura/semilla; tokenizador con ~30 % más de tokens |
| Comercial 2 | `gpt-6.2-sol` | Otro proveedor líder, mismo precio de lista que Sonnet 5.5 (comparación de coste neutra), no entrena por defecto | Sin snapshots fechados listados; `seed` no verificado |
| Comercial 3 | `gemini-4-hydrogen` | Tercer proveedor, nivel gratuito para pruebas técnicas, precio medio | Estado stable/preview no etiquetado; nivel gratuito entrena con entradas (usar solo el de pago para datos del estudio) |
| Open-weight alojado | `deepseek-flash` (DeepSeek-V4.1-Flash-1017) **o** `gpt-oss-120B` (Together) | DeepSeek: open-weight de gran escala y de otro ecosistema, muy barato; GPT-OSS: Apache-2.0 verificado | DeepSeek: alias que se redirigen, datos en China, posible entrenamiento con entradas, licencia no verificada. GPT-OSS: español no documentado |
| Local 1 | `llama3.1:8b` | Único con español documentado explícitamente; 4,9 GB; control total de semilla y temperatura | Calidad inferior esperable; licencia con condiciones (atribución, AUP) |
| Local 2 | `gemma3:12b` (o `qwen3:14b`, Apache-2.0) | 140+ idiomas con benchmarks multilingües publicados; 8,2 GB; cabe junto a Llama (≈13 GB en total) | Términos de Gemma con restricciones; rendimiento local ~20–30 t/s (estimado) |
| Insignia opcional | `claude-opus-5-5` o `gpt-6.2-astra` | Medir si la gama alta cambia el resultado | 2–4× el coste; razonamiento siempre activo en Opus 5.5 |

Esta selección es una propuesta; la decisión final corresponde a la persona investigadora y debe registrarse antes de ejecutar (preregistro de modelos y parámetros).

## 3. Diseño de piloto comparativo de bajo coste

**Objetivo:** comprobar el pipeline en todos los modelos candidatos, medir tokens reales (incluido el razonamiento) y obtener una primera señal de diferencias, sin consumir material reservado para la Fase 4.

**Diseño:** 3 autores procesables × 1 tarea × 6 estrategias × 2 repeticiones = **36 generaciones por modelo**.

| Bloque | Modelos | Generaciones | Coste base (800 salida) | +20 % | Sensibilidad (1.200) +20 % |
|---|---|---|---|---|---|
| API (5 modelos) | `claude-sonnet-5-5`, `gpt-6.2-sol`, `gemini-4-hydrogen`, `deepseek-flash`, `gpt-oss-120B` | 180 | 1,15 USD | 1,38 USD | 1,89 USD |
| Local (2 modelos) | `llama3.1:8b`, `gemma3:12b` | 72 | 0 USD | 0 USD | 0 USD |
| Variante mínima (18 gen./modelo, 1 repetición) | los mismos 5 de API | 90 | 0,58 USD | 0,69 USD | 0,94 USD |

Cálculo con los precios de §1 y los tokens medios de `llm_cost_estimate.md` (1.436,7 de entrada). Tiempo local estimado: 72 generaciones × 25–50 s ≈ 0,5–1 h (aproximado; medir). **Presupuesto propuesto: tope de 5 USD** para el bloque API, que cubre de sobra el razonamiento oculto y los reintentos.

**Salvaguardas:** usar en este piloto solo textos de entrenamiento/ejemplo, no el conjunto *held-out*; no usar niveles gratuitos que entrenen con entradas; registrar por generación el ID de modelo devuelto, la fecha, los parámetros y el `usage` completo; pasar la configuración por la revisión de integridad experimental (`experimental-integrity-reviewer`) antes de ejecutar.

## 4. Datos no verificados

- Capacidad en español documentada para GPT-6.x, Gemini 4/3.x, DeepSeek V4.x y GPT-OSS: no consultada o no documentada.
- Licencia de los pesos de DeepSeek V4.x.
- IDs de API, contexto y precios por modelo de Mistral (Large 4, Small 4, Medium 3.5); el único precio publicado ("Mistral Large $0.5/$1.5") no indica versión.
- Precio de Llama alojado en un proveedor gestionado.
- Parámetro de semilla en Gemini y en la Responses API de OpenAI.
- Estado estable/preview de Gemini 4 Hydrogen y Carbon.
- Contexto de `gemini-3.8-flash` y `gemini-3.5-flash-lite`.
