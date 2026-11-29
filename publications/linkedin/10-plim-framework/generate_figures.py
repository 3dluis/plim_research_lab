"""Regenerate the conceptual card of part 10 (no experimental data)."""

from plim.publications import parts


def main() -> None:
    metas = [parts.part10(lang) for lang in ("es", "en")]
    parts.write_figure_data(parts.PUB / "10-plim-framework", {"kind": "conceptual"}, metas)


if __name__ == "__main__":
    main()
