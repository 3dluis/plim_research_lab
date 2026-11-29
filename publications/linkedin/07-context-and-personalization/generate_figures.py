"""Regenerate the figures and figure_data.json of part 07 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = parts.part07_data()
    metas = [parts.part07(lang, data) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "07-context-and-personalization", data, metas)


if __name__ == "__main__":
    main()
