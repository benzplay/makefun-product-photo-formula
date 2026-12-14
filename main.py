#!/usr/bin/env python3
"""The Product Photo Prompt Formula — a make.fun entry.

One fill-in prompt formula plus one filled example: every photographic
decision is a slot, so a new product drops in with a few word swaps.
Standard library only; the entry lands in the output file.
"""

import os

ENTRY = """FORMULA: Studio e-commerce photo of [product: material + color], centered on [background], lit by [lighting], shot at [angle] with [lens], [style]; true color, crisp detail, soft shadow, no hands, no text, no props.
EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, centered on warm-white seamless paper, lit by soft window light from the left with a white bounce card right, shot at a 45-degree three-quarter angle with an 85mm lens at f/8, clean minimal catalog style; true color, crisp glaze, soft shadow, no hands, no text, no props."""

LIMIT = 780
WORD_LIMIT = 120  # task says under 120 words in all


def checked(text):
    """Keep the entry inside the gate: 1-780 characters, under 120 words."""
    if text.strip() != text or not text.strip():
        raise ValueError("the entry needs no padding and no emptiness")
    if len(text) > LIMIT:
        raise ValueError(f"the gate stops at {LIMIT} characters")
    if len(text.split()) >= WORD_LIMIT:
        raise ValueError(f"the task stops under {WORD_LIMIT} words")
    return text


def main():
    entry = checked(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(f"{entry}\n[{len(entry)} chars, {len(entry.split())} words]")


if __name__ == "__main__":
    main()
