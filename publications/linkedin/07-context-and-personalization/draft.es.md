El ADN lingüístico humano en la era de la IA · Parte 07/10
Más información no siempre significa mejores resultados

La intuición dice que, si le damos a un modelo un perfil lingüístico, ejemplos auténticos y fragmentos recuperados por similitud, imitará mejor al autor. Lo medimos.

Diseñamos una ablación: ocho condiciones sin el nombre del autor, añadiendo o quitando un componente cada vez (perfil, ejemplos, recuperación estilística). Dos modelos de familias distintas, 18 textos por condición.

Con Gemma 4 31B, dar cualquier componente mejoró la atribución al autor frente a no dar nada, y el intervalo de confianza de esa mejora excluye el cero. Pero sumar componentes no añadió nada: los ejemplos solos (unos 1.700 tokens) rindieron igual o algo mejor que la combinación completa (unos 6.400). Con GPT-6 Luna, la línea base ya era alta y ningún componente la mejoró.

Probamos también casos contrafactuales. Dar el perfil de otro autor no alejó el texto del autor objetivo. Con el perfil ajeno y los ejemplos propios, Gemma alcanzó su atribución más alta entre los contrafactuales. Y con un perfil de otro género, Gemma rompió la forma pedida en un tercio de los textos; GPT-6 Luna, en ninguno.

¿Qué falló? No lo sabemos todavía, y lo decimos así. Las hipótesis abiertas son la saturación del contexto, que el modelo use poco el perfil cuando tiene ejemplos, o que nuestro evaluador no vea lo que el perfil cambia. Ninguna está demostrada.

Límites: solo dos modelos, 6 combinaciones de autor y tarea, y un evaluador que reconoce al autor incluso en textos genéricos. Una réplica local está en curso.

Lección práctica: antes de combinar técnicas de personalización, mide cada una por separado y cuenta los tokens. Más contexto cuesta más y puede no aportar nada.

¿Cuánto contexto le das a un modelo antes de comprobar si lo usa?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Brown et al. (2020), arXiv:2005.14165; Salemi et al. (2024), doi:10.18653/v1/2024.acl-long.399

#LLM #Personalización #RAG #IngenieríaDePrompts #InteligenciaArtificial #Estilometría
