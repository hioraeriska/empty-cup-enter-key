"""Entry: one text message from an empty coffee mug at 3 PM."""

from pathlib import Path

TEXT = (
    "Empty since 12:04, so I've taken your good pen and I'm sitting "
    "on Enter. Every blank email from here is yours. Coffee. Now. \u2014 Mug"
)


def main() -> None:
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
