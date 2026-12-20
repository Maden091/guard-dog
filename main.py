import os
import re
from pathlib import Path

JOKE_LINE = "I bit the burglar's pant leg just to steer him toward the brisket."


def validate_entry(text: str) -> str:
    if not text:
        raise ValueError("Entry must not be empty.")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("Entry must be a single line without tabs.")
    if text != text.strip():
        raise ValueError("Entry must not have leading or trailing whitespace.")
    if "  " in text:
        raise ValueError("Entry must not contain consecutive spaces.")
    if len(text) > 140:
        raise ValueError(f"Entry exceeds 140 characters ({len(text)}).")
    if re.search(r"https?://|www\.|\b[a-z0-9-]+\.(?:com|org|net|io|fun)\b", text, re.IGNORECASE):
        raise ValueError("Entry must not contain URLs.")
    words = text.split()
    if not (12 <= len(words) <= 14):
        raise ValueError(f"Entry must be 12-14 words, got {len(words)}.")
    return text


def resolve_output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if not output_dir:
        output_dir = "/output"
    target_dir = Path(output_dir)
    target_dir.mkdir(parents=True, exist_ok=True)
    return target_dir / "entry.txt"


def main() -> None:
    line = validate_entry(JOKE_LINE)
    output_path = resolve_output_path()
    output_path.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
