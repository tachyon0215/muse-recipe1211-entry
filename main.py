"""Write the one-line recipe entry to the output directory."""

import os
from pathlib import Path

ENTRY_TEXT = (
    "300g king oyster mushrooms, 2 Tbsp butter, 1 tsp soy—score crosshatch, "
    "sear untouched 4 min/side in the butter till gold: meaty, caramelised, "
    "steak-like luxury."
)


def validated_text() -> str:
    """Return the entry text after checking it against the gate rules."""
    text = ENTRY_TEXT.strip()
    if not text:
        raise ValueError("entry text must not be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must be a single line")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry text must be between 1 and 160 characters")
    return text


def main() -> None:
    text = validated_text()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    if target.read_text(encoding="utf-8") != text:
        raise RuntimeError("written entry does not match the validated text")


if __name__ == "__main__":
    main()
