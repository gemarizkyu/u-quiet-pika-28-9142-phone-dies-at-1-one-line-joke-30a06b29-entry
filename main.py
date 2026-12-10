"""Phone Dies at 1%: One-Line Joke Contest.

Writes one original one-line joke to /output/entry.txt.

The joke: a phone dies at 1% in the middle of a text to Mom, so her
last message is "I love y" -- and now she thinks she is only loved
75%. The moment is instantly recognisable (the last percent, the
goodbye text cut short mid-word), the turn is unexpected (the
truncated "I love y" is re-read as a percentage of love), it stays
warm and self-recognising (nobody is mocked; the joke is on the
sender and the dying battery), and it lands in one breath.

Deterministic: no clock, no randomness, no network, no model calls.
The same input always produces the same file, so the replay matches
the live run byte for byte.
"""

from pathlib import Path

LINE = (
    "My phone died at 1% mid-text, so Mom's last message from me is "
    "'I love y' \u2014 she now thinks I love her 75%."
)


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not 1 <= len(line) <= 140:
        raise ValueError(
            f"entry line is {len(line)} characters, must be 1-140"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if not line.strip():
        raise ValueError("entry line must not be only whitespace")


def main() -> None:
    validate(LINE)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    # Write exactly the line, no trailing newline: the file holds one
    # line of 1-140 characters and nothing else. The em dash joins the
    # setup (the phone dying mid-text) to the punchline (Mom's 75%
    # reading of "I love y") so the turn lands inside one breath.
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
