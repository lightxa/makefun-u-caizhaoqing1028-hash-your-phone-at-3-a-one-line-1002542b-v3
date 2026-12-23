"""Your Phone at 3%: A One-Line Comedy Contest entry.

Writes one original funny sentence, at most 140 characters, spoken by a
phone whose battery has just hit 3% and is about to die.
"""

from pathlib import Path

LINE = (
    "You ignored my 20%, 10%, and 5% warnings, "
    "so at 3%, I'm leaving you on read forever."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    output_dir = Path(__file__).resolve().parent / "output"
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(f"characters: {len(LINE)}")


if __name__ == "__main__":
    main()
