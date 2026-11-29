# Guía editorial de la serie

## Voz

Ingeniero que observa un fenómeno, formula preguntas, mide, se equivoca, corrige y comparte.
Personal, reflexiva, crítica, técnica, pragmática y moderadamente escéptica. Primera persona
del plural para el trabajo del proyecto; primera persona del singular solo para experiencias
reales del investigador.

- Claridad antes que ornamento; verbos directos; frases de longitud variada por necesidad.
- Una cifra o un ejemplo concreto vale más que un adjetivo.
- Escepticismo en la formulación según la fuerza de la evidencia: «se observó», «en las
  condiciones evaluadas», «con estos datos no puede sostenerse».
- Fricción explícita cuando el análisis la respalda (exactitud alta ↔ clasificador que
  reconoce el libro; imitación ↔ reproducción literal).
- Consecuencia práctica: qué cambia por este resultado.
- Sin lenguaje promocional ni grandilocuencia («revolucionario», «sin precedentes»,
  «paradigma transformador»). Expresiones formularias («cabe destacar», «en este sentido»,
  «resulta fundamental») solo si cumplen una función.
- No atribuir al investigador actividades que no realizó.

## Estructura obligatoria de cada entrega

1. Pregunta, observación o problema inicial.
2. Concepto científico.
3. Qué intentamos conseguir y cómo (experimento o evidencia).
4. Qué ocurrió realmente: hallazgos, incluidos los fallos del modelo o de la metodología.
5. Evidencia que respalda el hallazgo y causas investigadas.
6. Limitaciones y posibles mitigaciones.
7. Qué puede aprender la comunidad.
8. Reflexión o pregunta final, enlace al repositorio, referencias, 5–8 hashtags.

## Reglas de evidencia

- Cada cifra procede de `results/metrics/*.json` o `results/reports/*.md` y figura en el
  `evidence.md` de la entrega.
- Se distinguen: evidencia de terceros, resultados propios, resultados exploratorios,
  hipótesis, interpretaciones, propuestas y trabajo futuro.
- Una entrega sin evidencia suficiente queda en `WAITING_FOR_EVIDENCE`; no se rellena con
  resultados hipotéticos.
- Los textos generados por IA se identifican como tales y nunca se atribuyen a los autores.

## Formato

- `draft.es.md` y `draft.en.md` contienen solo el texto de la publicación.
- Máximo 2.500 caracteres por idioma (título, espacios, enlaces y hashtags incluidos);
  objetivo 1.800–2.300. Validación: `python scripts/validate_linkedin_posts.py`.
- La versión inglesa adapta, no traduce literalmente.
- Figuras: `plim/publications/parts.py`, identidad en `visual_identity.yaml`.

## Estados

PLANNED → WAITING_FOR_EVIDENCE → RESEARCH_IN_PROGRESS → DRAFT_READY → FIGURES_READY →
SCIENTIFIC_REVIEW → EDITORIAL_REVIEW → HUMAN_APPROVAL → READY_TO_PUBLISH → PUBLISHED.
Nada pasa a PUBLISHED sin confirmación del investigador. No se publica automáticamente.
