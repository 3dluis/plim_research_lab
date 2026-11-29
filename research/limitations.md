# Limitaciones conocidas (v0.1.0)

Se actualiza con cada fase. Cada limitación indica qué conclusión impide.

1. **Seis autores, cuatro procesables.** Bosch y Balaguer están bloqueados por derechos de
   autor. Las conclusiones de las fases 2–4 se refieren a los autores de dominio público y
   no se extienden a los autores del siglo XX.
2. **Autor y género confundidos.** Cada autor del corpus inicial escribe sobre todo en un
   género (poesía, tradición narrativa, ensayo, documento político). Una atribución alta
   puede deberse al género (H9). Mientras no haya más de un género por autor, la
   diferenciación no puede interpretarse como evidencia de idiolecto.
3. **Pocas obras por autor.** Con pocas obras, la evaluación por exclusión de obra completa
   tiene poca potencia y los IC por bootstrap agrupado son anchos o indefinidos.
4. **Edición y OCR.** Las ediciones digitalizadas difieren en ortografía, tipografía y
   errores de reconocimiento. Parte de la señal estilométrica puede ser editorial.
5. **Rasgos sintácticos aproximados.** Sin análisis de dependencias, la complejidad
   sintáctica se aproxima con marcadores de superficie.
6. **Tamaño de fragmento.** Se usan fragmentos de 1.000 palabras; Eder (2015) recomienda
   muestras de 2.500–5.000 palabras para Delta. Los fragmentos cortos reducen la exactitud.
7. **Preentrenamiento no verificable.** No puede afirmarse que las obras de prueba estén
   ausentes del preentrenamiento de los LLM comerciales.
8. **Perfil del investigador provisional.** Una sola muestra de procedencia no confirmada.
9. **Textos del corpus no versionados.** La reproducción exige volver a descargar las fuentes
   listadas en el manifiesto; las URL pueden cambiar.
10. **Ortografía de la edición.** La memoria de Hostos de 1872 escribe *i* por *y*. Las
    palabras más frecuentes son sensibles a esa convención, y la atribución por Delta de esa
    obra falla (`results/reports/phase2_interpretation.md`).
11. **Pocas permutaciones.** Con 20 permutaciones el p mínimo es 0,048 y no sobrevive a la
    corrección por comparaciones múltiples.
