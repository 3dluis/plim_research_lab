# Contribuir a PLIM Research Lab

## Flujo

1. Rama desde `develop` (`feature/*`, `research/*`, `experiment/*`, `publication/*`).
2. Instalar: `uv venv -p 3.12 .venv && uv pip install -e ".[dev]" && .venv/bin/pre-commit install --hook-type pre-commit --hook-type commit-msg`.
3. Antes de abrir un PR: `pytest`, `ruff`, `mypy`, `scripts/repository_quality_gate.py`,
   `plim integrity verify`.
4. PR hacia `develop`. `main` solo recibe releases revisadas.

## Commits

[Conventional Commits](https://www.conventionalcommits.org/): `feat:`, `fix:`, `docs:`,
`test:`, `research:`, `experiment:`, `chore:`, `ci:`, `refactor:`. El mensaje describe el
cambio. No se añaden firmas promocionales ni trailers de coautoría que no correspondan a
contribuciones reales; el Quality Gate los rechaza.

## Reglas de contenido

- Ningún texto protegido por derechos de autor entra en el repositorio.
- Ningún resultado se publica sin el comando que lo reproduce y el archivo de datos que lo
  respalda.
- Los textos de los autores y las generaciones de los LLM no se editan nunca. Un texto
  derivado es un archivo nuevo con referencia al hash del original.
- Los comentarios de código explican decisiones, algoritmos, restricciones y fundamentos.
- Los cambios metodológicos se registran como ADR en
  `docs/decisions/`.
