"""Entry script for World's Worst Guard Dog: The Snack Heist."""

import os
from pathlib import Path

ENTRY_LINE = "Toss me one garlic-butter breadstick and I'll bite Dad for yelling at you."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(f"{ENTRY_LINE}\n", encoding="utf-8")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
