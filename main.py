#!/usr/bin/env python3
"""One Formula, Same Face: A Reusable AI Image Recipe (draft)."""
import os
from pathlib import Path

ENTRY = 'SAME FACE — paste FACE+STYLE verbatim; change only slots.\nFACE (Mara Voss, 34): long oval face, wide-set grey-green eyes, low straight brows, narrow straight nose, small mouth/full lower lip, mole under left eye, widow\'s peak, chin-length black bob, nose freckles, real pores.\nSTYLE/LIGHT: 35mm editorial photo, muted teal/amber/cream only, fine grain, soft key camera-left 45°, warm rim right, low contrast, 4300K skin; scene light never overrides.\nTEMPLATE: "[FACE][STYLE] SCENE={place/action} POSE={standing, 3/4 view} WARDROBE={cream knit} CAMERA={85mm, eye-level, waist-up} NEGATIVE: new mole, shifted eyes, glam retouch, extra fingers, neon."\nMARA, 3 SCENES (locks unchanged): 1) dawn bakery, loaf, floury sleeve. 2) rainy tram, wet bob ends, teal coat. 3) rooftop dusk, amber skyline, cream knit.\nCHECK (fail=regenerate): mole left/below eye? eye spacing+brows same? peak+bob intact? key left/rim warm right? palette teal/amber/cream only? 5 fingers? grain+pores, no plastic skin?'
MAX_CHARS = 1000


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) + 1 > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, max is {MAX_CHARS} incl. newline")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
