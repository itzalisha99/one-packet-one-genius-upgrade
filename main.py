#!/usr/bin/env python3
"""One Packet, One Genius Upgrade - make.fun entry.

Writes one vivid sentence naming the single best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.

The upgrade: garlic-butter panko. A flavour addition is what every
entry reaches for; a crisp topping is the trick a well-travelled cook
would not think of. Panko, butter and garlic are pantry staples, two
minutes in a pan, and the golden crunch against slippery noodles is
exactly the texture contrast a chef builds a bowl around.
"""

import os

SENTENCE = (
    "Toast panko in garlic butter until it crackles gold, then shower it "
    "over the bowl \u2014 crisp crumbs, slippery noodles, and a broth that "
    "suddenly tastes restaurant-made."
)

# The bounty gate: /output/entry.txt must be UTF-8 text of 1 to 180
# characters, not only white space. Mirror it here so a bad sentence
# fails loudly at build time instead of at grading time.
MIN_CHARS = 1
MAX_CHARS = 180
OUTPUT_PATH = "/output/entry.txt"


def validate(text):
    """Check one candidate sentence against the bounty gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            "entry is %d characters, gate needs %d to %d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count(".") + text.count("!") + text.count("?") != 1:
        raise ValueError("entry must be exactly one sentence")
    return text


def main():
    sentence = validate(SENTENCE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    # Post-write verification: re-read the file and gate it again,
    # so what lands on disk is exactly what was validated.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    validate(written.rstrip("\n"))
    if written != sentence + "\n":
        raise ValueError("written file does not match validated sentence")


if __name__ == "__main__":
    main()
