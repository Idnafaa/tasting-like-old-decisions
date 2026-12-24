"""The refill text: an empty desk mug texts its owner at 3 PM.

The message is assembled beat by beat, the way the mug would
type it: a small hello, the evidence of neglect, one plea,
and a promise. It lands in /output/entry.txt as plain text.
"""

import os

BEATS = (
    "hi. it's your mug. 3pm.",
    "i'm empty, the desk plant is judging me,",
    "and i've started tasting like old decisions.",
    "refill? i'll hold your whole afternoon together.",
)

MAX_CHARS = 158  # the brief asks for under 159 characters


def compose() -> str:
    message = " ".join(BEATS)
    if len(message) > MAX_CHARS:
        raise ValueError(f"text is {len(message)} chars, max {MAX_CHARS}")
    return message


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(compose())


if __name__ == "__main__":
    main()
