"""Houseplant's One-Line Complaint: Comedy Sprint entry.

Writes the houseplant's one-line text message to /output/entry.txt.
Gate (RULES.txt): UTF-8 text of 1 to 160 characters, not only whitespace.
"""

import os

ENTRY = (
    "Your phone's been charged seven times this week. "
    "I've been watered zero. "
    "Guess which one of us can walk to the sink."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert 1 <= len(ENTRY) <= 160, f"entry must be 1-160 characters, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be one line"
    assert ENTRY == ENTRY.strip(), "no leading/trailing whitespace may waste the gate"
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
