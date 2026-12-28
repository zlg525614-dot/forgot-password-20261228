from __future__ import annotations

from pathlib import Path

ENTRY = "Nothing makes you question your memory like typing your mum's birthday, your first cat, and 'Password1!' into a box that still says no."
MAX_ENTRY_LENGTH = 140


def _validate_entry(entry: str | None = None) -> str:
    text = ENTRY if entry is None else entry
    if "\n" in text or "\r" in text or (text and text.splitlines() != [text]):
        raise ValueError("ENTRY must be a single line with no embedded line breaks.")
    if not (1 <= len(text) <= MAX_ENTRY_LENGTH):
        raise ValueError(
            f"ENTRY must be 1-{MAX_ENTRY_LENGTH} characters, got {len(text)}."
        )
    return text


def main(output_path: str | Path = Path("/output/entry.txt")) -> None:
    entry = _validate_entry(ENTRY)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{entry}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
