# Roadmap

Versionado semántico. Una versión no se declara completa hasta cumplir sus criterios.

| Versión | Alcance | Criterios de aceptación | Estado |
|---|---|---|---|
| v0.1.0 Research Foundation | repositorio, revisión bibliográfica, hipótesis, metodología, catálogo de autores | literatura verificada; protocolo registrado; CI verde; Quality Gate PASS | en revisión (PR) |
| v0.2.0 Historical Corpus | recopilación, autoría, OCR, normalización, manifiestos, licencias | ≥ 3 obras y ≥ 20.000 palabras por autor de dominio público o limitación documentada; reglas de limpieza justificadas; descarga reproducible | iniciado |
| v0.3.0 Stylometry Engine | rasgos, estadística, diferenciación, perfiles, experimentos de sesgo (ortografía, capa, tema, edición) | H1 evaluada con obras independientes; permutaciones que respetan la dependencia; H9 analizada con autores de control | fase 2 y 2b exploratorias |
| v0.4.0 Linguistic Identity Modeling | perfiles estructurados portables, embeddings de estilo como evaluadores, separación contenido/estilo, Style RAG | ablaciones; comparación aleatorio/semántico/estilístico; ningún generador modificado | Style RAG y perfiles v0.1 implementados |
| v0.5.0 LLM Experimentation | benchmark de modelos existentes (comerciales y de pesos abiertos), G0–G5 sin modificar pesos | matriz de modelos con versiones exactas; piloto local; presupuesto aprobado antes de cualquier llamada pagada | piloto local en curso |
| v0.6.0 Scientific Evaluation | estadística, evaluación humana, dashboard | H2–H9 evaluadas; concordancia entre evaluadores | pendiente |
| v1.0.0 Research Release | artículo, LinkedIn, material gráfico, dataset | aprobación humana de todos los entregables | pendiente |

## Línea futura: PLIM-SLM (no iniciada)

Investigación de un modelo de lenguaje pequeño (*Small Language Model*) especializado en
identidad lingüística, que podría encargarse de extraer rasgos, representar estilos, separar
contenido y estilo, evaluar fidelidad, construir perfiles portables y condicionar a otros LLM.

- **Condición de inicio:** limitaciones documentadas de los modelos existentes en v0.5–v0.6
  (por ejemplo, perfiles que los LLM no siguen, evaluadores que confunden género y autor, o un
  coste prohibitivo de condicionar por contexto).
- **Restricción:** no se entrena ni se implementa nada de PLIM-SLM antes de cumplir esa
  condición y de registrar un protocolo propio.
