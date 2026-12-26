"""Competition entry generator for One Sentence: The Lie You Tell Yourself Every Morning."""

from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MIN_CHARS = 1
MAX_CHARS = 240

ENTRY = (
    'At 6:56 I wipe the steam off around the curled sticky note saying "Call Mom" '
    "and tell myself I'll sound less tired at six, though I re-taped it in April."
)


def validate_entry(text: str) -> str:
    """Ensure the entry is valid UTF-8, non-blank, and within length bounds."""
    if not isinstance(text, str):
        raise TypeError("Entry must be a string.")
    text.encode("utf-8")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace only.")
    length = len(text)
    if not (MIN_CHARS <= length <= MAX_CHARS):
        raise ValueError(
            f"Entry length {length} is outside allowed range [{MIN_CHARS}, {MAX_CHARS}]."
        )
    return text


def write_entry(output_path: Path, text: str) -> Path:
    """Validate and write the single-sentence entry as UTF-8."""
    validated = validate_entry(text)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(validated, encoding="utf-8", newline="\n")
    return output_path


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if len(args) > 1:
        print("Usage: python3 main.py [output_path]", file=sys.stderr)
        return 2
    target = Path(args[0]) if args else DEFAULT_OUTPUT
    write_entry(target, ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
