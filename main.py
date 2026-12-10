"""The funniest thing a phone would say (make.fun bounty).

Writes one text to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
one line spoken by the phone itself, in the phone's own voice.

Deterministic: no network, no clock, no randomness. The line itself is
one constant at the top, so it is easy to change.
"""
import os
from pathlib import Path

# One scene (3 a.m. doomscroll at 1% battery), one twist: the phone
# does not beg for a charger — it chooses to die mid-video, on purpose.
# The punch lands on the last three words.
TEXT = (
    "It's 3 a.m., I'm at 1%, and you're still scrolling — so when I "
    "die mid-video, just know I chose this."
)


# The bounty scores one short text: 1 to 200 characters, not only
# whitespace. Fail loudly instead of submitting an invalid entry.
MIN_TEXT_LENGTH = 1
MAX_TEXT_LENGTH = 200


def validate_text(text: str) -> str:
    """Return text unchanged, or raise if it cannot be scored."""
    if not MIN_TEXT_LENGTH <= len(text) <= MAX_TEXT_LENGTH:
        raise ValueError(
            f"entry text must be {MIN_TEXT_LENGTH}-{MAX_TEXT_LENGTH} "
            f"characters, got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry text must not be only whitespace")
    return text


def main() -> None:
    validate_text(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
