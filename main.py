#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Entry for the bathroom-mirror note bounty on make.fun. The
program writes one line to /output/entry.txt (program/v1
harness). The gate accepts UTF-8 text of 1 to 140 characters,
not only whitespace.

The note works because it is written from inside the moment it
describes: somebody half-awake, toothpaste already on their
chin, hair doing whatever it wants, being told by the person
who loves them that this exact dishevelled version is still
their favourite view. The comedy is in the inventory -- chin,
hair, revolt -- and the warmth is that none of it is a
complaint. Coffee being on is the practical proof of love a
real household runs on, and the closing "Love you" is left
plain, the way people actually sign sticky notes.
"""

import os

ENTRY = (
    "Morning, gorgeous — toothpaste on your chin, hair in full "
    "revolt, still my favourite view. Coffee's on. Love you."
)

MAX_LEN = 140

# The brief wants a note a real person would stick on the mirror
# for someone they care about: funny on the first read, warm,
# and specific enough to belong to one household. These anchors
# keep any future edit honest -- a rewrite that drops the
# toothpaste on the chin or the coffee already on has dropped
# the mirror and the morning, however sweet the replacement
# sounds. Generic encouragement ("you've got this!") is exactly
# what this note is not.
REQUIRED_ANCHORS = (
    "toothpaste on your chin",  # the mirror-specific sight gag
    "hair in full revolt",      # the second, escalating detail
    "favourite view",           # the turn: dishevelled = loved
    "coffee's on",              # love as a practical household act
    "love you",                 # the plain sticky-note sign-off
)


def validate(entry):
    """Hold the entry to the gate before it is written.

    The gate wants UTF-8 text of 1 to 140 characters, not only
    whitespace. On top of that the note must stay one line --
    readable at a glance on a sticky note, with nothing that
    needs unpacking -- and keep its mirror, morning and warmth
    anchors.
    """
    if not isinstance(entry, str):
        raise TypeError("entry must be a string")
    entry.encode("utf-8")  # raises on content UTF-8 cannot carry
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if entry != entry.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be one line")
    if not 1 <= len(entry) <= MAX_LEN:
        raise ValueError(
            f"entry must be 1-{MAX_LEN} characters, got {len(entry)}"
        )
    lowered = entry.lower()
    missing = [a for a in REQUIRED_ANCHORS if a not in lowered]
    if missing:
        raise ValueError(f"entry is missing anchors: {', '.join(missing)}")
    return entry


def main():
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()
