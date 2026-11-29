"""Regenerate the figures and figure_data.json of part 05 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = parts.part05_data()
    metas = [parts.part05(lang, data) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "05-linguistic-identity-evolution", data, metas)


if __name__ == "__main__":
    main()
