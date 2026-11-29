# ADR-0001: Base del repositorio, licencias y almacenamiento del corpus

- Estado: propuesto (requiere aprobación del propietario para las licencias)
- Fecha: 2026-11-29

## Contexto
El repositorio remoto estaba vacío. Hay que fijar la estructura, las licencias y qué datos
se versionan.

## Decisión
- Estructura de la sección 20 del protocolo, más `profiles/` y `.github/`.
- Licencias **propuestas**: Apache-2.0 para el código (`LICENSE`), CC BY 4.0 para la
  documentación científica original (`LICENSE-docs`). No se aplican a textos históricos,
  datasets externos ni modelos de terceros.
- Los textos del corpus **no** se versionan en v0.1.0. Se versionan los manifiestos con
  SHA-256 y URL de origen. Los textos de dominio público podrán publicarse más adelante
  como dataset con su propia ficha y licencia.
- Almacenamiento MVP: archivos locales (JSONL/CSV); DuckDB/Parquet y pgvector cuando el
  volumen lo justifique.

## Consecuencias
Un tercero reproduce el corpus descargando las fuentes listadas en el manifiesto y
comprobando los hashes. La descarga automatizada completa queda en el backlog.
