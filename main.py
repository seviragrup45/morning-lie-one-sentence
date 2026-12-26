"""Entry generator for One Sentence: The Lie You Tell Yourself Every Morning."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Sequence


DEFAULT_DESTINATION = Path("/output/entry.txt")
MIN_CHARACTERS = 1
MAX_CHARACTERS = 240
ENCODING = "utf-8"

MORNING_LIE = (
    "At 6:52 I slide the pink shutoff notice back under the toaster and tell "
    "myself I'll pay it once Dave sends his half, though his keys haven't left "
    "the hook since March."
)


@dataclass(frozen=True)
class GatePolicy:
    min_chars: int = MIN_CHARACTERS
    max_chars: int = MAX_CHARACTERS
    encoding: str = ENCODING


@dataclass(frozen=True)
class EntryPayload:
    text: str
    char_count: int
    byte_count: int


def inspect_payload(raw_text: str, policy: GatePolicy) -> EntryPayload:
    """Validate text against the competition gate and return measured metadata."""
    if not isinstance(raw_text, str):
        raise TypeError("Entry text must be a string.")
    if not raw_text.strip():
        raise ValueError("Entry text cannot be empty or whitespace only.")
    encoded = raw_text.encode(policy.encoding)
    char_count = len(raw_text)
    if char_count < policy.min_chars or char_count > policy.max_chars:
        raise ValueError(
            f"Entry length {char_count} is outside [{policy.min_chars}, {policy.max_chars}]."
        )
    return EntryPayload(text=raw_text, char_count=char_count, byte_count=len(encoded))


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Write the competition entry sentence to a UTF-8 text file."
    )
    parser.add_argument(
        "output",
        nargs="?",
        default=DEFAULT_DESTINATION,
        type=Path,
        help=f"Destination file path (default: {DEFAULT_DESTINATION}).",
    )
    return parser


def emit_entry(destination: Path, payload: EntryPayload, policy: GatePolicy) -> Path:
    """Create parent directories if needed and write the validated payload."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with destination.open("w", encoding=policy.encoding, newline="\n") as handle:
        handle.write(payload.text)
    return destination


def run(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    policy = GatePolicy()
    payload = inspect_payload(MORNING_LIE, policy)
    emit_entry(args.output, payload, policy)
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
