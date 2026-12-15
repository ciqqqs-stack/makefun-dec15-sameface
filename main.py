#!/usr/bin/env python3
"""One reusable AI image formula that locks face, style and light.

The trick is separation of concerns: FACE and STYLE blocks are
pasted verbatim every time, only the bracketed slots change, and
the checklist turns "does she still look like Mara?" into concrete
pass/fail questions a reader can run over any generated image.
"""

import os

FORMULA_LINES = [
    "SAME FACE — paste FACE+STYLE verbatim; change only slots.",
    "FACE (Mara Voss, 34): long oval face, wide-set grey-green eyes, "
    "low straight brows, narrow straight nose, small mouth/full lower "
    "lip, mole under left eye, widow's peak, chin-length black bob, "
    "nose freckles, real pores.",
    "STYLE/LIGHT: 35mm editorial photo, muted teal/amber/cream only, "
    "fine grain, soft key camera-left 45°, warm rim right, low "
    "contrast, 4300K skin; scene light never overrides.",
    'TEMPLATE: "[FACE][STYLE] SCENE={place/action} '
    "POSE={standing, 3/4 view} WARDROBE={cream knit} "
    "CAMERA={85mm, eye-level, waist-up} NEGATIVE: new mole, shifted "
    'eyes, glam retouch, extra fingers, neon."',
    "MARA, 3 SCENES (locks unchanged): 1) dawn bakery, loaf, floury "
    "sleeve. 2) rainy tram, wet bob ends, teal coat. 3) rooftop dusk, "
    "amber skyline, cream knit.",
    "CHECK (fail=regenerate): mole left/below eye? eye spacing+brows "
    "same? peak+bob intact? key left/rim warm right? palette "
    "teal/amber/cream only? 5 fingers? grain+pores, no plastic skin?",
]
LIMIT = 1000  # gate: 1-1000 chars, multi-line allowed


def deliver(text):
    """Validate the formula, write it out, echo it."""
    if not text.strip():
        raise SystemExit("formula must not be empty")
    if len(text) + 1 > LIMIT:
        raise SystemExit(f"formula runs {len(text)} chars, limit {LIMIT}")
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    deliver("\n".join(FORMULA_LINES))
