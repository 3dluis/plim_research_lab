El ADN lingüístico humano en la era de la IA · Parte 06/10

Le pedimos a un modelo pequeño que escribiera como Hostos, Penson y Salomé Ureña. Lo más revelador fue lo que hizo sin que se lo pidiéramos.

El piloto: un modelo de pesos abiertos de 3.000 millones de parámetros (Qwen 2.5), ejecutado en local, sin coste, con seis estrategias. G0 solo da el tema; G1 nombra al autor; G2 añade tres fragmentos auténticos; G3, un perfil lingüístico medido; G4, fragmentos recuperados por similitud estilística; G5 combina perfil y fragmentos. 36 textos, 6 por estrategia.

Primer resultado: G0, sin nombre ni ejemplos, ya se «atribuía» al autor correcto en todos los casos con tres de los cuatro evaluadores. El evaluador reconocía el género (un ensayo se parece a Hostos), no la imitación. Corregimos el evaluador para que cada texto compitiera solo con autores de su mismo género. Así, G0 bajó a 0,33–0,50, cerca del azar, y G2, G3 y G4 llegaron a 0,83 con n-gramas de caracteres. Con 6 textos por estrategia, esa diferencia equivale a dos textos: es una señal, no una conclusión.

Dos fallos del modelo que registramos:
• Formato: de los 4 poemas pedidos con el perfil estructurado (G3 y G5), 3 salieron en prosa; sin perfil, 0 de 8.
• Diversidad: los textos generados se parecían más entre sí (distancia entre autores 0,74–0,95) que los originales (1,44).

G5, que combina todo, no fue la mejor estrategia en este piloto. Investigamos varias causas posibles: sobrecarga de contexto, instrucciones en conflicto, un modelo demasiado pequeño o simple azar con una muestra mínima. Ninguna está demostrada todavía. Una réplica con un modelo de 31.000 millones de parámetros está pendiente de completarse.

Sin copia literal: la secuencia compartida más larga con las obras originales fue de 5–6 palabras.

¿Qué esperarías de un modelo más grande?

Datos y código: github.com/3dluis/plim_research_lab

Referencias: Wang et al. (2025), doi:10.18653/v1/2025.findings-emnlp.532; Mikros (2025), doi:10.1093/llc/fqaf035

#LLM #ModelosAbiertos #Personalización #Estilometría #InteligenciaArtificial #EvaluaciónDeModelos
