#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — judged-artifact entry.

Gate: write one UTF-8 text of 1-500 characters to
$MAKEFUN_OUTPUT_DIR/entry.txt (grader: /output/entry.txt).
Brief: one short, simple DIY iced matcha latte in grams, from ceremonial
matcha, water, milk and sweetener, with plain whisking and layering steps
and one sharp temperature or ratio tip. Judge weighs, in order: on-brief,
clear balanced gram quantities, short/simple with no extra ingredients,
clear whisking/layering order, one specific accurate tip.

Three ORIGINAL candidates drafted in this session:

A. "4g ceremonial matcha, 60g water at 75C, 180g cold milk, 10g honey,
   120g ice. Sift and whisk matcha with water 20 seconds. Stir honey into
   milk, pour over ice, pour matcha on top. Tip: 75C, never boiling."
   Rejected as written: honey stirred into cold milk barely dissolves,
   so a careful home barista judge could mark the method down.

B. "3g ceremonial matcha, 45g water at 80C, 150g milk, 8g sugar syrup,
   100g ice. Whisk matcha and water until frothy, sweeten the milk, layer
   over ice. Tip: keep matcha:milk at 1:50 so it stays green, not milky."
   Rejected: accurate and tidy, but 3g reads mild against 150g milk plus
   melting ice, and the ratio tip only restates the recipe instead of
   teaching the one thing that prevents bitterness.

C. "5g ceremonial matcha cold-whisked into 190g milk with 12g agave,
   30g water, poured over 140g ice in three layers."
   Rejected: cold-whisking in milk clumps more, skips the proper whisking
   step the brief asks for, and 5g is harsh for most home drinkers.

Winner (below): A's memorable 4-60-180 frame with its one flaw fixed —
the 10g honey goes into the warm whisked matcha, where it actually
dissolves, before layering over cold milk and ice. One tip only (75C),
no garnish, no extra ingredients, every quantity in grams.
"""

import os
import stat
import sys

# Final entry (396 chars): 4-60-180 frame, honey dissolved in the warm
# whisk, numbered whisk-then-layer order, exactly one temperature tip.
ENTRY = (
    "4g ceremonial matcha, 60g water at 75°C, 180g cold whole milk, "
    "10g honey, 120g ice. "
    "1) Sift matcha into a bowl, add water, whisk in fast W strokes "
    "20 seconds until frothy; whisk in honey while warm so it dissolves. "
    "2) Pour milk over ice in a tall glass. "
    "3) Slowly pour matcha over the milk for a green layer; "
    "stir before drinking. "
    "Tip: 75°C water keeps matcha sweet—boiling water turns it bitter."
)

MAX_CHARS = 500


def build_entry() -> str:
    """Return the judged recipe text, stripped of stray whitespace."""
    return " ".join(ENTRY.split())


def validate(text: str) -> None:
    """Fail loudly rather than write an entry the gate would reject."""
    if not text:
        raise ValueError("entry text is empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    # Brief essentials: every ingredient in grams, whisking, layering, tip.
    for needle in ("4g ceremonial matcha", "60g water", "180g cold whole milk",
                   "10g honey", "120g ice", "whisk", "layer", "Tip: 75°C"):
        if needle not in text:
            raise ValueError(f"entry is missing required detail: {needle!r}")
    text.encode("utf-8")  # raises if not encodable


def output_path() -> str:
    """Where the grader expects entry.txt (MAKEFUN_OUTPUT_DIR, else /output)."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = build_entry()
    validate(text)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    # Grader reads /output as another user: keep the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
