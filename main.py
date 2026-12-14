#!/usr/bin/env python3
"""Product photo prompt formula, plus one mug that proves it works."""

import os

ENTRY = """FORMULA: Studio e-commerce photo of [product: material + color], centered on [background], lit by [lighting], shot at [angle] with [lens], [style]; true color, crisp detail, soft shadow, no hands, no text, no props.
EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, centered on warm-white seamless paper, lit by soft window light from the left with a white bounce card right, shot at a 45-degree three-quarter angle with an 85mm lens at f/8, clean minimal catalog style; true color, crisp glaze, soft shadow, no hands, no text, no props."""
CHAR_LIMIT = 780
WORD_LIMIT = 120


def gate(text):
    if not text or text.strip() != text:
        raise SystemExit("entry is empty or padded")
    if len(text) > CHAR_LIMIT:
        raise SystemExit("entry exceeds 780 characters")
    if len(text.split()) >= WORD_LIMIT:
        raise SystemExit("entry must stay under 120 words")
    return text


def main():
    text = gate(ENTRY)
    dest = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(dest, exist_ok=True)
    with open(os.path.join(dest, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)
    print(len(text), "chars,", len(text.split()), "words, one mug, zero props")


if __name__ == "__main__":
    main()
