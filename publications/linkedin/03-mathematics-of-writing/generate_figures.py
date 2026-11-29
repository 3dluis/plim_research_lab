"""Regenerate the figures and figure_data.json of part 03 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = parts.part03_data()
    metas = [parts.part03(lang, data) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "03-mathematics-of-writing", data, metas)


if __name__ == "__main__":
    main()
