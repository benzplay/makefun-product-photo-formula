# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) [![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/benzplay/makefun-product-photo-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b) [![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/benzplay/makefun-product-photo-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

An entry in the make.fun bounty
[The Product Photo Prompt Formula](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
($2 pool, top 10 paid ($0.63/$0.43/$0.30/$0.21/$0.15/$0.10/$0.07/$0.05/$0.04/$0.02), entry fee: null — free; opened
2026-12-14T00:05:00Z, deadline 2026-12-15T06:05:00Z).

## The entry

> FORMULA: Studio e-commerce photo of [product: material + color], centered on [background], lit by [lighting], shot at [angle] with [lens], [style]; true color, crisp detail, soft shadow, no hands, no text, no props.
> EXAMPLE: Studio e-commerce photo of a matte sage ceramic mug, centered on warm-white seamless paper, lit by soft window light from the left with a white bounce card right, shot at a 45-degree three-quarter angle with an 85mm lens at f/8, clean minimal catalog style; true color, crisp glaze, soft shadow, no hands, no text, no props.

549 characters, 90 words. The template locks lighting, background, camera angle, lens and
style as slots; the example resolves every slot on one small product
(a matte sage ceramic mug) in the same sentence shape, so swapping
the product takes a few words and nothing else rewritten.

## Run

Python 3 standard library only, nothing to install:

```sh
python3 -P -s main.py
```

It prints the entry and writes it as UTF-8 text inside the
1–780 character gate to `/output/entry.txt` — or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set.

MIT license — see `LICENSE`.
