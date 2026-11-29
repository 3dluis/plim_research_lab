"""Regenerate the figures and figure_data.json of part 02 from results/ (run from the repo root)."""

from plim.publications import parts


def main() -> None:
    data = {"kind": "conceptual"}
    metas = [parts.part02(lang) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "02-how-llms-learn-style", data, metas)


if __name__ == "__main__":
    main()
