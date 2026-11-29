# Estimación de costes de generación con LLM (PLIM)

- **Fecha de elaboración y de consulta de todas las fuentes:** 2026-11-29.
- **Alcance:** coste de las generaciones del estudio (smoke test, piloto de Fase 3, Fase 4) con modelos comerciales, open-weight alojados y ejecución local. No se ha hecho ninguna llamada de pago ni se ha creado ninguna cuenta. Todos los precios proceden de páginas oficiales consultadas en la fecha indicada; donde una página no publicaba el dato, se indica explícitamente.
- **Documento complementario:** [`model_benchmark_matrix.md`](model_benchmark_matrix.md) (matriz comparativa de modelos y diseño de piloto comparativo).
- **Estado:** estimación previa. No sustituye la medición real de `usage` en el smoke test.

## 1. Supuestos de entrada

| Estrategia | Tokens de entrada por generación (aprox. chars/4) | Contenido |
|---|---|---|
| G0 | 100 | instrucción mínima |
| G1 | 120 | instrucción + autor |
| G2 | 1.900 | 3 ejemplos auténticos (~350 palabras c/u) |
| G3 | 1.400 | perfil estructurado |
| G4 | 1.900 | 3 ejemplos recuperados |
| G5 | 3.200 | perfil + ejemplos |
| **Media (estrategias equirrepartidas)** | **1.436,7** | |

- **Salida:** 400–600 palabras ≈ **800 tokens** (caso base); **1.200 tokens** como caso de sensibilidad.
- **Volumen planificado:**

| Fase | Fórmula | Generaciones | Generaciones por modelo |
|---|---|---|---|
| Smoke test | 2 autores × 1 tarea × 6 estrategias × 1 modelo × 1 rep. | 12 | 12 |
| Piloto Fase 3 (diseño completo) | 6 × 5 × 6 × 2 modelos × 2 rep. | 720 | 360 |
| Piloto Fase 3 (solo 3 autores procesables hoy) | 3 × 5 × 6 × 2 × 2 | 360 | 180 |
| Fase 4 | 6 × 10 × 6 × 3 modelos × 3 rep. | 3.240 | 1.080 |

### Advertencias sobre los tokens (incertidumbre alta)

1. **chars/4 es una aproximación para inglés.** El español suele producir más tokens por palabra que el inglés en los tokenizadores BPE habituales, y los textos históricos (ortografía antigua, nombres propios, signos `¿¡`, tildes) tienden a fragmentarse más. Es razonable esperar que los recuentos reales sean mayores que los de la tabla; la magnitud no está medida.
2. **Tokenizador de Claude:** la página oficial de precios de Anthropic indica que los modelos Claude 4.7 y posteriores usan un tokenizador nuevo que "produce aproximadamente un 30 % más de tokens para el mismo texto" ([pricing](https://platform.claude.com/docs/en/about-claude/pricing)). Esto afecta a todos los Claude 5.x de esta tabla.
3. **Tokens de razonamiento ("thinking").** En Claude Opus 5.5 y Fable 5.2 el razonamiento adaptativo está siempre activo y no se puede desactivar ([models overview](https://platform.claude.com/docs/en/about-claude/models/overview)); se factura como salida. Gemini 4 Carbon/Argon se describen como modelos de razonamiento ([pricing de Gemini](https://aistudio.google.com/docs/pricing)). No he verificado si los GPT-6.x razonan por defecto. **El razonamiento puede superar con creces los 800 tokens visibles.** Regla práctica: cada 1.000 tokens de salida adicionales por generación cuestan, por cada 1.000 generaciones, exactamente el precio de salida del modelo en USD/1M (p. ej. +10 USD por cada 1.000 generaciones en Sonnet 5.5; +20 USD en Opus 5.5). Para acotarlo hay que usar `effort` bajo donde exista y **medir `usage.output_tokens` en el smoke test**.
4. Los costes no incluyen tokens de sistema añadidos por el SDK ni el uso de herramientas (no previsto).

## 2. Precios de lista verificados (USD por 1M tokens)

Acceso: 2026-11-29 en todos los casos. "Lote" = Batch API (asíncrona). Ninguna estimación base aplica lote ni caché.

| Proveedor | Modelo (ID publicado) | Entrada | Salida | Lote (ent./sal.) | Caché (lectura) | Fuente |
|---|---|---|---|---|---|---|
| OpenAI | `gpt-6.2-astra` (insignia recomendada por OpenAI) | 8,00 | 40,00 | 4,00 / 20,00 | 0,40 | [pricing](https://developers.openai.com/api/docs/pricing), [models](https://developers.openai.com/api/docs/models) |
| OpenAI | `gpt-6.2-sol` (gama media) | 2,00 | 10,00 | no consultado | 0,10 | [pricing](https://developers.openai.com/api/docs/pricing) |
| OpenAI | `gpt-6-luna` (pequeño) | 0,10 | 0,50 | no consultado | 0,01 | [pricing](https://developers.openai.com/api/docs/pricing) |
| Anthropic | `claude-fable-5-2` | 8,00 | 40,00 | 4,00 / 20,00 | 0,20 | [pricing](https://platform.claude.com/docs/en/about-claude/pricing) |
| Anthropic | `claude-opus-5-5` | 4,00 | 20,00 | 2,00 / 10,00 | 0,20 | ídem |
| Anthropic | `claude-sonnet-5-5` | 2,00 | 10,00 | 1,00 / 5,00 | 0,10 | ídem |
| Anthropic | `claude-haiku-5-5` (prompts ≤100k tokens) | 0,10 | 0,50 | 0,05 / 0,25 | 0,01 | ídem |
| Google | `gemini-4-carbon` (**desde 2026-12-01**; hasta 2026-11-30: 2,00/10,00) | 4,00 | 20,00 | 2,00 / 10,00 | no consultado | [pricing](https://aistudio.google.com/docs/pricing) |
| Google | `gemini-4-hydrogen` | 1,50 | 7,50 | 0,75 / 3,75 | no consultado | ídem |
| Google | `gemini-3.8-flash` (hasta 2026-12-31; **desde 2027-01-01: 1,50/7,50**) | 0,75 | 3,75 | 0,375 / 1,875 | 0,075 | ídem |
| Google | `gemini-3.5-flash-lite` | 0,30 | 2,50 | 0,15 / 1,25 | 0,03 | ídem |
| DeepSeek | `deepseek-v4-pro` (→ DeepSeek-V4-Pro-0813), hora pico | 1,32 | 3,96 | fuera de pico: 0,66 / 1,98 | 0,044 | [pricing](https://api-docs.deepseek.com/quick_start/pricing) |
| DeepSeek | `deepseek-flash` (→ DeepSeek-V4.1-Flash-1017), hora pico | 0,30 | 1,20 | fuera de pico: 0,15 / 0,60 | 0,006 | ídem |
| Together (open-weight) | `gpt-oss-120B` | 0,15 | 0,60 | no publicado en la fila | — | [pricing](https://www.together.ai/pricing) |
| Together (open-weight) | `Qwen3.5 9B` | 0,17 | 0,25 | no publicado en la fila | — | ídem |

Notas sobre la tabla:

- **Batch API:** descuento oficial del 50 % en Anthropic (entrada y salida), en Gemini ("50 % cost reduction") y en OpenAI para `gpt-6.2-astra` (verificado en la fila). En DeepSeek no hay lote, sino tarifa fuera de pico al 50 % (fuera de 01:00–04:00 y 06:00–10:00 UTC de lunes a viernes; fines de semana y festivos chinos son fuera de pico).
- **Caché de prompts:** en este diseño solo sería útil si el prefijo (instrucción + ejemplos/perfil del autor) se repite de forma idéntica y supera el mínimo cacheable del proveedor; con G0/G1 no aplica. No se incluye en el cálculo base.
- **OpenAI Flex:** la página indica que Flex "se está retirando y no se añadirá a modelos nuevos"; no aparece para los GPT-6.2.
- **Excluidos a propósito:** `gpt-5-nano` y `gpt-5-mini` (cierre el **2026-12-11**, [deprecations](https://developers.openai.com/api/docs/deprecations)); `gemini-2.5-pro`/`gemini-2.5-flash` ("se redirigen automáticamente a otros modelos el 1 de diciembre de 2026"); `claude-sonnet-4-5-20250929` (retiro el 2026-11-30). Su uso rompería la reproducibilidad a días vista.
- **Precios no verificados:** ver §7.

## 3. Coste por generación (USD), por modelo y estrategia

Salida = 800 tokens salvo indicación. La columna "lote/fuera de pico" aplica el 50 % donde está documentado ("n/d" = no documentado).

| Proveedor | Modelo | G0 | G1 | G2 | G3 | G4 | G5 | Media (800) | Media (1.200) | Lote / fuera de pico (800) |
|---|---|---|---|---|---|---|---|---|---|---|
| OpenAI | `gpt-6.2-astra` | 0,03280 | 0,03296 | 0,04720 | 0,04320 | 0,04720 | 0,05760 | 0,04349 | 0,05949 | 0,02175 |
| OpenAI | `gpt-6.2-sol` | 0,00820 | 0,00824 | 0,01180 | 0,01080 | 0,01180 | 0,01440 | 0,01087 | 0,01487 | n/d |
| OpenAI | `gpt-6-luna` | 0,00041 | 0,00041 | 0,00059 | 0,00054 | 0,00059 | 0,00072 | 0,00054 | 0,00074 | n/d |
| Anthropic | `claude-fable-5-2` | 0,03280 | 0,03296 | 0,04720 | 0,04320 | 0,04720 | 0,05760 | 0,04349 | 0,05949 | 0,02175 |
| Anthropic | `claude-opus-5-5` | 0,01640 | 0,01648 | 0,02360 | 0,02160 | 0,02360 | 0,02880 | 0,02175 | 0,02975 | 0,01087 |
| Anthropic | `claude-sonnet-5-5` | 0,00820 | 0,00824 | 0,01180 | 0,01080 | 0,01180 | 0,01440 | 0,01087 | 0,01487 | 0,00544 |
| Anthropic | `claude-haiku-5-5` | 0,00041 | 0,00041 | 0,00059 | 0,00054 | 0,00059 | 0,00072 | 0,00054 | 0,00074 | 0,00027 |
| Google | `gemini-4-carbon` (precio desde 2026-12-01) | 0,01640 | 0,01648 | 0,02360 | 0,02160 | 0,02360 | 0,02880 | 0,02175 | 0,02975 | 0,01087 |
| Google | `gemini-4-hydrogen` | 0,00615 | 0,00618 | 0,00885 | 0,00810 | 0,00885 | 0,01080 | 0,00816 | 0,01115 | 0,00408 |
| Google | `gemini-3.8-flash` (2026) | 0,00308 | 0,00309 | 0,00443 | 0,00405 | 0,00443 | 0,00540 | 0,00408 | 0,00558 | 0,00204 |
| Google | `gemini-3.8-flash` (desde 2027) | 0,00615 | 0,00618 | 0,00885 | 0,00810 | 0,00885 | 0,01080 | 0,00816 | 0,01115 | 0,00408 |
| Google | `gemini-3.5-flash-lite` | 0,00203 | 0,00204 | 0,00257 | 0,00242 | 0,00257 | 0,00296 | 0,00243 | 0,00343 | 0,00122 |
| DeepSeek | `deepseek-v4-pro` (pico) | 0,00330 | 0,00333 | 0,00568 | 0,00502 | 0,00568 | 0,00739 | 0,00506 | 0,00665 | 0,00253 |
| DeepSeek | `deepseek-flash` (pico) | 0,00099 | 0,00100 | 0,00153 | 0,00138 | 0,00153 | 0,00192 | 0,00139 | 0,00187 | 0,00070 |
| Together | `gpt-oss-120B` | 0,00049 | 0,00050 | 0,00076 | 0,00069 | 0,00076 | 0,00096 | 0,00070 | 0,00094 | n/d |
| Together | `Qwen3.5 9B` | 0,00022 | 0,00022 | 0,00052 | 0,00044 | 0,00052 | 0,00074 | 0,00044 | 0,00054 | n/d |

Observación: con 800 tokens de salida, la salida representa entre el 60 % (G5) y el 99 % (G0) del coste en los modelos comerciales; la longitud de salida y el razonamiento oculto pesan más que la estrategia de prompt.

## 4. Totales por fase (USD)

### 4.1 Coste por modelo de la parte que le corresponde de cada fase

(Smoke: 12 generaciones; piloto: 360 por modelo, o 180 con 3 autores; Fase 4: 1.080 por modelo.)

| Modelo | Smoke (12) | Piloto 360/modelo | Piloto 180/modelo | Fase 4 1.080/modelo | Fase 4 1.080 (salida 1.200) |
|---|---|---|---|---|---|
| `gpt-6.2-astra` | 0,52 | 15,66 | 7,83 | 46,97 | 64,25 |
| `gpt-6.2-sol` | 0,13 | 3,91 | 1,96 | 11,74 | 16,06 |
| `gpt-6-luna` | 0,01 | 0,20 | 0,10 | 0,59 | 0,80 |
| `claude-fable-5-2` | 0,52 | 15,66 | 7,83 | 46,97 | 64,25 |
| `claude-opus-5-5` | 0,26 | 7,83 | 3,91 | 23,49 | 32,13 |
| `claude-sonnet-5-5` | 0,13 | 3,91 | 1,96 | 11,74 | 16,06 |
| `claude-haiku-5-5` | 0,01 | 0,20 | 0,10 | 0,59 | 0,80 |
| `gemini-4-carbon` | 0,26 | 7,83 | 3,91 | 23,49 | 32,13 |
| `gemini-4-hydrogen` | 0,10 | 2,94 | 1,47 | 8,81 | 12,05 |
| `gemini-3.8-flash` (2026 / 2027) | 0,05 / 0,10 | 1,47 / 2,94 | 0,73 / 1,47 | 4,40 / 8,81 | 6,02 / 12,05 |
| `gemini-3.5-flash-lite` | 0,03 | 0,88 | 0,44 | 2,63 | 3,71 |
| `deepseek-v4-pro` (pico) | 0,06 | 1,82 | 0,91 | 5,47 | 7,18 |
| `deepseek-flash` (pico) | 0,02 | 0,50 | 0,25 | 1,50 | 2,02 |
| `gpt-oss-120B` (Together) | 0,01 | 0,25 | 0,13 | 0,75 | 1,01 |
| `Qwen3.5 9B` (Together) | 0,01 | 0,16 | 0,08 | 0,48 | 0,59 |

### 4.2 Totales de fase para combinaciones representativas (con margen del 20 % por reintentos/rechazos)

| Fase | Combinación de modelos | Base (800) | Base +20 % | Sensibilidad (1.200) | Sensibilidad +20 % |
|---|---|---|---|---|---|
| Smoke (12) | `claude-sonnet-5-5` | 0,13 | 0,16 | 0,18 | 0,21 |
| Smoke (12) | `claude-haiku-5-5` o local | 0,01 / 0 | 0,01 / 0 | 0,01 / 0 | 0,01 / 0 |
| Piloto (720) | Sonnet 5.5 + GPT-6.2 Sol | 7,83 | 9,39 | 10,71 | 12,85 |
| Piloto (360, 3 autores) | Sonnet 5.5 + GPT-6.2 Sol | 3,91 | 4,70 | 5,35 | 6,43 |
| Piloto (720) | Sonnet 5.5 + DeepSeek Flash | 4,42 | 5,30 | 6,03 | 7,23 |
| Piloto (720) | Haiku 5.5 + GPT-6 Luna | 0,39 | 0,47 | 0,54 | 0,64 |
| Fase 4 (3.240) | Sonnet 5.5 + GPT-6.2 Sol + DeepSeek Flash | 24,99 | 29,99 | 34,15 | 40,98 |
| Fase 4 (3.240) | Sonnet 5.5 + GPT-6.2 Sol + Gemini 4 Hydrogen | 32,29 | 38,75 | 44,17 | 53,01 |
| Fase 4 (3.240) | Opus 5.5 + GPT-6.2 Astra + Gemini 4 Carbon | 93,95 | 112,73 | 128,51 | 154,21 |
| Fase 4 (3.240) | Fable 5.2 + GPT-6.2 Astra + Gemini 4 Carbon | 117,43 | 140,92 | 160,63 | 192,76 |

Con Batch API (donde existe) estos importes se reducen a la mitad. Recuérdese el efecto del razonamiento oculto (§1, punto 3): en Opus 5.5, 1.000 tokens de razonamiento por generación añadirían ≈ 21,6 USD a sus 1.080 generaciones de Fase 4.

## 5. Alternativas gratuitas o locales

### 5.1 Inferencia local en esta máquina

Estado medido el 2026-11-29: Apple M4 Pro, 24 GB de memoria unificada, **21 GiB libres en disco** (`df -h`); Ollama instalado con `qwen2.5:3b-instruct-q4_K_M` (1,9 GB, digest `357c53fb659c`). LM Studio CLI presente sin la aplicación (no evaluado).

| Modelo (etiqueta Ollama) | Descarga | Contexto (Ollama) | Licencia | Español documentado | ¿Cabe? |
|---|---|---|---|---|---|
| `qwen2.5:3b-instruct` (ya instalado) | 1,9 GB | — | **qwen-research** (no Apache) — [ficha HF](https://huggingface.co/Qwen/Qwen2.5-3B-Instruct) | Sí, "29+ idiomas, incluido español" | Sí; útil solo para el smoke test técnico |
| `qwen3:8b` | 5,2 GB | 40K | Apache-2.0 ([ficha Qwen3-8B](https://huggingface.co/Qwen/Qwen3-8B)) | "100+ idiomas"; español no nombrado | Sí |
| `qwen3:14b` | 9,3 GB | 40K | Apache-2.0 (verificado en la ficha de 8B; la de 14B no se consultó) | ídem | Sí |
| `llama3.1:8b` | 4,9 GB | 128K | Llama 3.1 Community License (umbral 700M MAU, "Built with Llama", AUP, acceso con registro en HF) — [ficha](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) | **Sí, explícito** (lista oficial de 8 idiomas incluye Spanish) | Sí |
| `gemma3:12b` | 8,2 GB | 128K | Gemma Terms of Use (modif. 2026-04-01; política de usos prohibidos; Google puede restringir el uso "remotely or otherwise") — [términos](https://gemma.ai/resources/terms/) | "140+ idiomas" (no desglosa español) | Sí |
| `mistral-small3.2:24b` | 15 GB | 128K | Apache-2.0 ([ficha](https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506)) | "24 languages" sin lista | Muy justo: deja ~6 GB de disco y ~9 GB de RAM; no combinable con otros |
| `gemma3:27b` / `qwen3:30b` / `qwen3:32b` | 17 / 19 / 20 GB | — | — | — | **No** con 21 GiB libres |

Fuentes de tamaños: [ollama.com/library/qwen3](https://ollama.com/library/qwen3), [gemma3](https://ollama.com/library/gemma3), [llama3.1](https://ollama.com/library/llama3.1), [mistral-small3.2](https://ollama.com/library/mistral-small3.2).

Combinación que cabe en disco: `qwen3:8b` + `llama3.1:8b` + `gemma3:12b` ≈ 18,3 GB, dejando ~3 GB; demasiado justo. Recomendable: dos modelos (p. ej. `llama3.1:8b` + `gemma3:12b` ≈ 13 GB) o liberar disco.

**Rendimiento esperado (orden de magnitud).** La tabla de referencia de llama.cpp ([discusión #4167](https://github.com/ggml-org/llama.cpp/discussions/4167), build 8e672ef de nov-2023, Llama 2 7B Q4_0) da para M4 Pro (273 GB/s): **≈ 50 tokens/s de generación** y 364–440 tokens/s de procesamiento de prompt. Extrapolación aproximada (no medida; la generación está limitada por ancho de banda y escala de forma inversa al tamaño del modelo): 8B Q4 ≈ 40–45 t/s, 12–14B Q4 ≈ 20–30 t/s. Con 800 tokens de salida y hasta 3.200 de entrada: ≈ 25–50 s por generación → Fase 4 completa (3.240) en un solo modelo local de 12–14B ≈ 1–2 días de cómputo continuo. **Marcar como estimación aproximada**; medir con `llama-bench` u `ollama run --verbose` en el smoke test.

**Coste:** 0 USD en API; solo electricidad y tiempo.

**Advertencia de calidad:** los modelos de 3–14B no son equivalentes a los comerciales de gama alta en imitación estilística; sirven para validar el pipeline y como condición open-weight comparativa, no como sustitutos de los modelos de la Fase 4 sin justificarlo en la pregunta de investigación. Qwen3 tiene modo "thinking": fijar explícitamente el modo (p. ej. sin razonamiento) y registrarlo.

### 5.2 Niveles gratuitos de API

| Servicio | Qué es gratis | Límites | Uso de datos | Fuente |
|---|---|---|---|---|
| Gemini API (Google AI Studio) | Nivel gratuito para `gemini-4-hydrogen`, `gemini-3.8-flash`, `gemini-3.5-flash-lite`, `gemini-3-flash-preview`, otros; **no** para Gemini 4 Carbon/Argon/Neon ni 3.1 Pro | **No publicados en la documentación** (solo visibles en AI Studio): "Limits vary depending on the specific model" — no verificado | **Nivel gratuito: Google usa el contenido para mejorar productos y "human reviewers may read, annotate, and process your API input and output"**; nivel de pago: no se usa para mejorar productos. En EEE/Suiza/Reino Unido solo se pueden ofrecer servicios de pago a usuarios, y allí los términos de datos de pago aplican también a la cuota gratuita | [pricing](https://aistudio.google.com/docs/pricing), [rate limits](https://aistudio.google.com/docs/rate-limits), [términos](https://aistudio.google.com/docs/terms) |
| Groq | Plan gratuito/Developer | Las cifras del plan gratuito no están en la documentación; para el plan Developer (base): `openai/gpt-oss-120b` y `qwen/qwen3.8-27b` 30 RPM, 1K RPD, 8K TPM, 200K TPD. Precios por token: **no publicados** en groq.com/pricing en la fecha de consulta | No verificado | [rate limits](https://console.groq.com/docs/rate-limits), [pricing](https://groq.com/pricing) |
| OpenRouter (modelos `:free`) | Variantes gratuitas de varios modelos | 20 RPM; **50 peticiones/día** si se han comprado <10 créditos, **1.000/día** con ≥10 créditos | Depende del proveedor subyacente; no verificado | [limits](https://openrouter.ai/docs/api/reference/limits) |
| Hugging Face Inference Providers | Usuarios gratuitos: **sin créditos mensuales** (hay que comprar); PRO: 2 USD/mes | — | Según proveedor | [pricing](https://huggingface.co/docs/inference-providers/pricing) |
| Anthropic | "New users receive free credits to test the API" (importe no especificado) | — | Por defecto no entrena con datos comerciales ([privacy](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training)) | [pricing FAQ](https://platform.claude.com/docs/en/about-claude/pricing) |

Capacidad práctica: el smoke test (12 generaciones) cabe en OpenRouter gratuito (50/día) o en Gemini gratuito; el piloto de 720 no cabe en un día de OpenRouter sin créditos.

### 5.3 Implicaciones de los niveles gratuitos para PLIM

1. **Entrenamiento con nuestras entradas.** Aunque los textos de los autores son de dominio público, los prompts contienen además el diseño experimental (perfiles, instrucciones registradas) y, si se usan, fragmentos del conjunto *held-out*. Enviar material *held-out* a un servicio que puede entrenar con él arriesga contaminar versiones futuras de modelos y debilita comparaciones posteriores. Recomendación: en niveles gratuitos, solo material no evaluativo (smoke test técnico).
2. **Revisión humana** en Gemini gratuito: compatible con textos de dominio público, pero debe declararse en la metodología.
3. **Estabilidad del modelo:** los modelos gratuitos y los alias `latest`/`preview` cambian sin aviso largo (Gemini: aliases `latest` con dos semanas de aviso; preview con al menos dos semanas). No usar niveles gratuitos para datos que vayan al análisis final.

### 5.4 Reproducibilidad (resumen; detalle en la matriz)

- **Fijar versión:** Claude: "Every Claude model ID is a pinned snapshot" ([overview](https://platform.claude.com/docs/en/about-claude/models/overview)); retirada de Sonnet/Opus/Haiku 5.5 "no antes de" sep–oct 2027 y aviso mínimo de 60 días. OpenAI: aviso mínimo de 6 meses para modelos GA; **no hay snapshots fechados listados para GPT-6.x**. Gemini: usar modelos "Stable", nunca `latest`. DeepSeek: los alias se redirigen (los nombres antiguos de V4 Flash ya se sirven con V4.1-Flash-1017), es decir, un mismo ID puede cambiar de modelo.
- **Semillas y muestreo:** Anthropic **eliminó `temperature`, `top_p` y `top_k`** en la versión de API `2026-10-21` (error 400) ([deprecations](https://platform.claude.com/docs/en/about-claude/model-deprecations)); no hay semilla, por lo que la variación entre repeticiones es intrínseca y debe tratarse como fuente de varianza (de ahí el valor de las repeticiones). OpenAI: según foros (no documentación oficial), `seed` no existe en la Responses API — **no verificado oficialmente**. Local: control total (semilla, temperatura, digest del peso).
- **Registrar siempre:** ID del modelo devuelto en la respuesta, fecha, versión de API/SDK, parámetros, `usage` completo y, en local, digest de Ollama y versión de Ollama/llama.cpp.

## 6. Recomendación: plan escalonado

| Etapa | Qué | Modelos | Generaciones | Presupuesto |
|---|---|---|---|---|
| 0. Smoke local | Validar el pipeline, registro de `usage`, formato y longitud de salida | `qwen2.5:3b-instruct` (ya instalado) y, opcionalmente, `llama3.1:8b` (4,9 GB) | 12–24 | **0 USD** |
| 1. Nivel gratuito (opcional) | Probar la integración de una API real y medir tokens reales en español | `gemini-4-hydrogen` o `gemini-3.8-flash` gratis; solo material no *held-out* | 12 | **0 USD** |
| 2. Smoke de pago | Medir tokens reales (entrada, salida, razonamiento) en los 2 modelos del piloto | p. ej. `claude-sonnet-5-5` + `gpt-6.2-sol` | 24 | ≈ 0,26 USD; **tope 2 USD** |
| 3. Piloto Fase 3 | 3 autores procesables hoy (360) | mismos 2 modelos | 360 (720 si se completan los 6 autores) | 4,70 USD (+20 %) / 6,43 USD (salida 1.200); completo: 9,39 / 12,85 USD. **Tope sugerido: 25 USD** para absorber razonamiento oculto |
| 4. Fase 4 | Según resultados del piloto | 3 modelos | 3.240 | **30–55 USD** con modelos de gama media; **113–154 USD** con insignias (Opus 5.5 + GPT-6.2 Astra + Gemini 4 Carbon); 141–193 USD con Fable 5.2. Mitad con Batch API |

Estas cifras dependen del recuento real de tokens; tras la etapa 2 se debe recalcular con los `usage` medidos.

**Decisiones que debe tomar la persona investigadora:**

1. **Qué modelos y de qué gama** para el piloto y la Fase 4 (gama media frente a insignias: diferencia de ~3–4× en coste). La elección debe responder a la pregunta de investigación (¿qué hacen los modelos que usa el público? ¿el mejor disponible?), no solo al precio.
2. **Si se admite el razonamiento oculto** (Opus 5.5 y Fable 5.2 no permiten desactivarlo) y con qué `effort`, registrándolo como variable.
3. **Si se acepta la pérdida de control de muestreo** en Claude (sin temperatura ni semilla) o se compensa con más repeticiones.
4. **Política de datos:** si se prohíbe enviar material *held-out* a servicios que entrenan con entradas (niveles gratuitos de Gemini, DeepSeek).
5. **Batch API sí/no:** la mitad de coste a cambio de latencia (hasta horas); no cambia el modelo.
6. **Fijar topes de gasto** en las consolas de los proveedores antes de cualquier ejecución de pago (creación de cuentas y gasto fuera del alcance de este documento).

## 7. Datos no verificados o ambiguos

- Límites del nivel gratuito de Gemini por modelo: no publicados en la documentación; solo en AI Studio (requiere cuenta).
- Límites del plan gratuito de Groq y **precios por token de Groq**: la página de precios no mostraba filas de LLM.
- Precios de lote de `gpt-6.2-sol` y `gpt-6-luna`: no consultados fila a fila (el descuento de lote sí se verificó para `gpt-6.2-astra`).
- Precio de caché de Gemini 4: no consultado.
- Precios de lote en Together: la columna existe pero las filas consultadas no tenían valor.
- Parámetro `seed` en la API de OpenAI: solo fuentes de foro.
- Si los GPT-6.x generan tokens de razonamiento por defecto: no verificado.
- Rendimiento local de modelos de 8–14B en M4 Pro: extrapolado de un benchmark de 7B; no medido.
- Precios de Mistral y de Llama alojado: ver la matriz (no verificados).
