from pathlib import Path

MAX_ENTRY_LENGTH = 140

ENTRY = (
    "Nothing makes you question your memory like typing your mum's "
    "birthday, your first cat, and 'Password1!' into a box that still says no."
)


def _validate_entry(entry: str) -> None:
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line without embedded line breaks.")
    if not 1 <= len(entry) <= MAX_ENTRY_LENGTH:
        raise ValueError(
            f"Entry must be 1-{MAX_ENTRY_LENGTH} characters long, got {len(entry)}."
        )


def main(output_path: str | Path = Path("/output/entry.txt")) -> Path:
    _validate_entry(ENTRY)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{ENTRY}\n", encoding="utf-8")
    return path


if __name__ == "__main__":
    main()
