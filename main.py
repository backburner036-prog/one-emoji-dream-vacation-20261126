"""One Emoji, One Dream Vacation — make.fun entry.

Writes exactly one emoji, a desert island (U+1F3DD U+FE0F), to
/output/entry.txt — no trailing newline, no extra words.
"""

from pathlib import Path

# Desert island + variation selector: 2 Python characters, 7 UTF-8 bytes.
ENTRY = "\U0001F3DD\uFE0F"

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
