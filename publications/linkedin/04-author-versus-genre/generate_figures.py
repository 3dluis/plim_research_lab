"""Regenerate the figures and figure_data.json of part 04 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = parts.part04_data()
    metas = [parts.part04(lang, data) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "04-author-versus-genre", data, metas)


if __name__ == "__main__":
    main()
