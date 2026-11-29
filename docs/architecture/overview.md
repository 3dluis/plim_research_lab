# Arquitectura PLIM

```mermaid
flowchart LR
  subgraph Sources[Fuentes]
    BNPHU[BNPHU / AGN] --- IA[Internet Archive / HathiTrust]
    IA --- WS[Wikisource / Cervantes / BNE]
  end
  Sources -->|descarga + SHA-256| RAW[(datasets/raw\ninmutable)]
  RAW --> GATE{Gate de derechos\nplim/copyright}
  GATE -- bloqueado --> CAT[Solo catálogo]
  GATE -- permitido --> DIP[(diplomatic)] --> NORM[(normalized)]
  NORM --> SPLIT[Split por obra\n60/20/20]
  SPLIT --> TRAIN[(train)]
  SPLIT --> HELD[(validation / test\ninmutable)]
  TRAIN --> FEAT[LinguisticFeatureExtractor]
  FEAT --> PROF[Linguistic Identity Profile\nJSON versionado]
  TRAIN --> RAG[Style RAG\nsemántico + estilístico]
  PROF --> GEN[Estrategias G0–G5]
  RAG --> GEN
  GEN --> PROV[Interfaz LLMProvider\nmock / APIs / locales]
  PROV --> GENS[(datasets/generated\ninmutable + etiqueta IA)]
  GENS --> EVAL[StyleEvaluationEngine]
  HELD --> EVAL
  EVAL --> STATS[Estadística\nbootstrap por obra, Holm]
  STATS --> REP[results/ + dashboard]
```

## Flujo de evaluación de textos humanos (fase 2)

```mermaid
sequenceDiagram
  participant M as Manifiesto
  participant P as Pipeline
  participant C as Clasificadores
  M->>P: documentos permitidos
  P->>P: fragmentos de 1.000 palabras (500 en verso)
  loop por cada obra
    P->>C: entrenar con las demás obras
    C->>P: predecir fragmentos de la obra excluida
  end
  P->>P: nula por permutación (etiquetas por obra)
  P->>P: results/metrics/attribution_lowo*.json
```

## Componentes

| Módulo | Responsabilidad | Estado v0.1 |
|---|---|---|
| `plim/provenance` | manifiesto, SHA-256, validación | implementado |
| `plim/copyright` | gate local y gate para proveedores externos | implementado |
| `plim/preprocessing` | capas diplomática/normalizada, segmentación, duplicados, split | implementado |
| `plim/linguistics` | rasgos léxicos, sintácticos de superficie, puntuación, discursivos, poéticos | implementado (sin spaCy) |
| `plim/stylometry` | Delta de Burrows, Cosine Delta, distancias, JSD, Wasserstein | implementado |
| `plim/evaluation` | atribución LOWO, nula por permutación | implementado |
| `plim/statistics` | bootstrap agrupado, permutación, Holm, d de Cohen | implementado |
| `plim/profiles` | perfiles con IC por obra | implementado |
| `plim/retrieval` | Style RAG local (TF-IDF + rasgos) | implementado, sin embeddings densos |
| `plim/generation`, `plim/providers` | G0–G5, runner con registro, caché, presupuesto | implementado con proveedor mock |
| `plim/integrity` | registro de inmutabilidad | implementado |
| `plim/embeddings` | LUAR/STAR/StyleDistance | pendiente (v0.4.0) |
| `dashboard/` | Streamlit | mínimo |
