#!/usr/bin/env python3
"""An excuse for eating the last cookie, in at most 120 characters.

The joke reframes the crime as a rescue: the cookie was not stolen,
it was saved from spending Christmas alone, so the eater is owed
thanks rather than blame. Denial, noble motive, and a cheeky
"you're welcome" all have to land inside the character cap, which
is why the length is counted exactly the way the judge counts it --
after whitespace normalisation, on the final single line.

The validated text is written to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output) and read back to prove the bytes landed.
"""
import os
from pathlib import Path

MAX_CHARS = 120

LINE = "I didn't eat the last cookie, I rescued it from being left alone on Christmas, so you're welcome."


def normalize(text: str) -> str:
    """Collapse whitespace runs so counts match what the judge sees."""
    return " ".join(text.split())


def char_count(text: str) -> int:
    """Count characters of the final line, the brief's unit of length."""
    return len(text)


def word_count(text: str) -> int:
    """Count whitespace-separated words, for a sanity check on density."""
    return len(text.split())


def headroom_chars(text: str) -> int:
    """Characters to spare under the cap; negative breaks the brief."""
    return MAX_CHARS - char_count(text)


def validate(text: str) -> str:
    """Enforce the brief: non-empty, one line, <=120 chars, no links."""
    assert text, "entry must not be empty"
    assert "\n" not in text and "\r" not in text, "must be one line"
    assert headroom_chars(text) >= 0, (
        f"entry is {char_count(text)} chars, cap is {MAX_CHARS}"
    )
    assert word_count(text) >= 10, "excuse needs denial, motive and payoff"
    assert "http" not in text.lower(), "no links"
    assert text == normalize(text), "entry must have single spaces only"
    return text


def write_entry(text: str) -> Path:
    """Write entry.txt and read it back to prove the bytes landed."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(text + "\n", encoding="utf-8")
    assert path.read_text(encoding="utf-8") == text + "\n"
    return path


def main() -> None:
    text = validate(normalize(LINE))
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
