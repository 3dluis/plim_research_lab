"""Regenerate the figures and figure_data.json of part 01 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = {"kind": "conceptual"}
    metas = [parts.part01(lang) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "01-human-linguistic-identity", data, metas)


if __name__ == "__main__":
    main()
