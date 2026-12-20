"""Emit the funniest one-line alarm clock text after the fifth snooze."""

from pathlib import Path
import os
import re

ALARM_LINE = "After snooze five, I filed for divorce and got custody of your coffee."

MAX_CHARS = 140
MIN_WORDS = 12
MAX_WORDS = 14
URL_PATTERN = re.compile(
    r"(?:https?://|www\.|\b[a-z0-9-]+\.(?:com|org|net|io|co|fun)\b)",
    re.IGNORECASE,
)


def validate_line(text: str) -> str:
    """Ensure the output line satisfies contest constraints."""
    if not text or text != text.strip():
        raise ValueError("Line must be non-empty without edge whitespace.")
    if any(ch in text for ch in ("\n", "\r", "\t")) or "  " in text:
        raise ValueError("Line must be a single clean line without extra spaces.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("Line must not contain control characters.")
    if len(text) > MAX_CHARS:
        raise ValueError(f"Line exceeds {MAX_CHARS} characters ({len(text)}).")
    if URL_PATTERN.search(text):
        raise ValueError("Line must not contain URLs.")
    words = text.split()
    if not (MIN_WORDS <= len(words) <= MAX_WORDS):
        raise ValueError(
            f"Line must have {MIN_WORDS}-{MAX_WORDS} words (got {len(words)})."
        )
    return text


def get_output_path() -> Path:
    """Resolve entry.txt inside MAKEFUN_OUTPUT_DIR or /output."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def write_entry(line: str) -> Path:
    """Persist the validated line to entry.txt and return its path."""
    output_file = get_output_path()
    output_file.write_text(line + "\n", encoding="utf-8")
    return output_file


def main() -> None:
    line = validate_line(ALARM_LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
