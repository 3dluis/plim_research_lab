"""Regenerate the figures and figure_data.json of part 06 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = parts.part06_data()
    metas = [parts.part06(lang, data) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "06-first-llm-experiment", data, metas)


if __name__ == "__main__":
    main()
