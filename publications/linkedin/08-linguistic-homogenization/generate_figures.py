"""Regenerate the figures and figure_data.json of part 08 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = parts.part08_data()
    metas = [parts.part08(lang, data) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "08-linguistic-homogenization", data, metas)


if __name__ == "__main__":
    main()
