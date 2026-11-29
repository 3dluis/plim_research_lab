# EXP-GENRE-01: atribución dentro de un mismo género, con autores de control

- Fecha: 2026-11-29 · Estado: exploratorio (Enmienda 1, ADR-0004)
- Datos: `results/metrics/phase2c_genre_controlled.json` · Comando: `plim analysis genre`
- Figura: `results/figures/phase2c_genre_controlled_{es,en}.png` (valores en el CSV de igual nombre)

## Por qué este experimento

En la fase 2 cada autor aportaba un solo género, de modo que separar autores equivalía a
separar géneros. Aquí cada autor objetivo compite solo con autores de su mismo género y de
su época (Américo Lugo y Emiliano Tejera frente a Hostos; Ricardo Palma, Javier Angulo
Guridi y Manuel de Jesús Galván frente a Penson; José Joaquín Pérez, Gertrudis Gómez de
Avellaneda, José Gautier Benítez y Gastón F. Deligne frente a Salomé Ureña).

## Diseño

- Fragmentos de unas 1.000 palabras en prosa y 500 en verso; solo textos del género del grupo.
- Unidad excluida en cada pliegue: la obra, cuando el autor tiene al menos dos obras de 10
  fragmentos o más; si no, los capítulos declarados (Penson) o cinco bloques contiguos del
  libro (unidades dependientes). Las obras menores son unidades propias.
- **Nula por libro:** reasigna las etiquetas de autor a libros completos. Si el clasificador
  solo reconociera libros, esta nula alcanzaría la misma exactitud que el valor observado.
  Exacta en ensayo (140 asignaciones) y narración (60). En poesía (1.260 asignaciones) se usa
  una Monte Carlo restringida de 199 asignaciones con semilla fija.

## Resultados

| Grupo | Configuración | Exactitud equilibrada | Media de la nula por libro | p |
|---|---|---|---|---|
| Ensayo | palabras funcionales / Cosine Delta | 0,899 | 0,523 | 0,043 (exacta) |
| Ensayo | rasgos / regresión logística | 0,814 | 0,519 | 0,043 (exacta) |
| Narración | palabras funcionales / Cosine Delta | 0,796 | 0,794 | 0,500 (exacta) |
| Narración | rasgos / regresión logística | 0,732 | 0,810 | 0,800 (exacta) |
| Poesía | palabras funcionales / Cosine Delta | 0,840 | 0,732 | 0,065 (Monte Carlo) |
| Poesía | rasgos / regresión logística | 0,916 | 0,870 | 0,245 (Monte Carlo) |

Sin prueba de permutación, n-gramas de caracteres con SVM: 0,953 (ensayo), 0,817 (narración) y
0,995 (poesía).

## Lectura

1. **En narración y poesía, las exactitudes altas no superan a la nula por libro.** Una
   exactitud de 0,80–0,92 parece buena, pero un clasificador que solo reconoce libros obtiene
   prácticamente lo mismo. Con este corpus, la señal medida en esos dos géneros es la del libro
   (edición, OCR, tema, personajes), no la del autor.
2. **En ensayo aparece una señal de autor más allá del libro,** con p = 0,043 en las dos
   configuraciones probadas. Tras la corrección de Holm por dos comparaciones (p ajustada =
   0,086) no alcanza el umbral de 0,05. El p mínimo posible con 140 asignaciones depende de las
   asignaciones empatadas, así que este resultado está cerca del límite que permite el diseño.
3. **Hostos sigue siendo difícil de reconocer en su obra chilena.** Con palabras funcionales,
   la memoria de 1872 obtuvo 0 % de aciertos (4 % con MFW). La sensibilidad ortográfica de la
   fase 2 se reproduce con autores de control.
4. **Ricardo Palma es el autor peor reconocido** (exhaustividad de 0,26–0,45 con los métodos de
   palabras): sus dos libros, separados por veinte años, no se reconocen entre sí mejor que
   frente a otros narradores. La variación dentro de un autor puede ser tan grande como la
   variación entre autores.
5. **El poema de Salomé Ureña de 1887** (único texto suyo independiente del libro de 1880)
   no se atribuyó a ella en ninguna configuración. Es un solo fragmento de unas 450 palabras,
   así que no permite generalizar.

## Limitaciones

Pocas obras independientes por autor (solo Hostos, Lugo, Palma y Pérez tienen más de una), y
las de Lugo de 1916 y 1922 son breves. Lugo fue discípulo de Hostos. Varias ediciones de
control tienen OCR deficiente. La nula por libro es conservadora cuando un autor tiene un
solo libro. Se probaron dos configuraciones por grupo, fijadas antes de ver estos resultados.

## Qué cambia por esto

Con los datos actuales no puede afirmarse que el método reconozca la identidad lingüística
individual en narración ni en poesía. Medir si un LLM imita a Penson o a Salomé Ureña exige
primero un evaluador capaz de reconocerlos en obras que no ha visto. Ensayo es el único
género donde hoy existe esa base, todavía débil. Por eso el benchmark de modelos debería
empezar por el ensayo y tratar narración y poesía como exploratorias hasta ampliar el corpus.
