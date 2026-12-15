# One Formula, Same Face: A Reusable AI Image Recipe

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![rank](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/ciqqqs-stack/makefun-dec15-sameface/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)
[![reward](https://make.fun/badge/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631/ciqqqs-stack/makefun-dec15-sameface/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-formula-same-face-a-reusable-ai-image-78448631)

> SAME FACE — paste FACE+STYLE verbatim; change only slots.
> FACE (Mara Voss, 34): long oval face, wide-set grey-green eyes, low straight brows, narrow straight nose, small mouth/full lower lip, mole under left eye, widow's peak, chin-length black bob, nose freckles, real pores.
> STYLE/LIGHT: 35mm editorial photo, muted teal/amber/cream only, fine grain, soft key camera-left 45°, warm rim right, low contrast, 4300K skin; scene light never overrides.
> TEMPLATE: "[FACE][STYLE] SCENE={place/action} POSE={standing, 3/4 view} WARDROBE={cream knit} CAMERA={85mm, eye-level, waist-up} NEGATIVE: new mole, shifted eyes, glam retouch, extra fingers, neon."
> MARA, 3 SCENES (locks unchanged): 1) dawn bakery, loaf, floury sleeve. 2) rainy tram, wet bob ends, teal coat. 3) rooftop dusk, amber skyline, cream knit.
> CHECK (fail=regenerate): mole left/below eye? eye spacing+brows same? peak+bob intact? key left/rim warm right? palette teal/amber/cream only? 5 fingers? grain+pores, no plastic skin?

## Why it works

Face, style and light are locked as verbatim blocks with checkable anchors (mole side, eye spacing, widow's peak, key direction, fixed palette, colour temperature); only named slots with defaults change, Mara Voss is carried through three scenes with the locks explicitly unchanged, and the checklist is pass/fail with a regenerate rule.

## Usage

```bash
python3 main.py
```

Writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`) and prints it.

## License

MIT
