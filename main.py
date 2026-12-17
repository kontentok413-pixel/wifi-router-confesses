"""Emit a one-line confession from a household Wi-Fi router.

Joke design:
- Voice: deadpan, resentful appliance finally speaking up.
- Setup: targets a hyper-specific movie-night ritual (spending 40 minutes
  arguing over what to watch before even pressing play).
- Punchline: cuts the connection at the climax not by accident, but as a
  petty verdict ("because neither of you deserves closure").
- Length: single sentence, 115 characters, readable in under two seconds.
"""

import os
from pathlib import Path

CONFESSION = (
    "You spend forty minutes arguing over what to watch, "
    "so I die at the climax because neither of you deserves closure."
)


def validate_entry(text: str) -> str:
    """Verify the entry is a non-empty single line within 1-280 characters."""
    if not isinstance(text, str):
        raise TypeError(f"Expected str, got {type(text).__name__}")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line with no newline characters.")
    if not text.strip():
        raise ValueError("Entry must not be empty or whitespace-only.")
    length = len(text)
    if not 1 <= length <= 280:
        raise ValueError(f"Entry length must be 1-280 characters, got {length}.")
    return text


def main() -> None:
    entry = validate_entry(CONFESSION)
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(env_dir or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
