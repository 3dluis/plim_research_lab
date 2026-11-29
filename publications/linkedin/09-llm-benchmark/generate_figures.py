"""Regenerate the figures and figure_data.json of part 09 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = parts.part09_data()
    metas = [parts.part09(lang, data) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "09-llm-benchmark", data, metas)


if __name__ == "__main__":
    main()
