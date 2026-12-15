#!/usr/bin/env python3
"""One Formula, Same Face - make.fun entry (program/v1).

Writes the selected reusable AI image formula to /output/entry.txt.
Standard library only, deterministic, no network.
"""
import os
import sys

TEXT = """'Same Mara': copy FACE+STYLE+LIGHT every run; fill only slots.
FACE Mara Voss,34: long oval face, high cheekbones, tapered jaw; wide-set almond hazel eyes one eye-width apart, straight dark brows; narrow nose, small full lips, mole on left cheekbone; ivory skin, freckles across nose; copper-red wavy bob, centre part.
STYLE: photoreal cinematic portrait, 85mm, shallow depth, 35mm grain, teal-and-amber palette only, matte skin, no filter.
LIGHT: warm key 45deg camera-left, 3200K, soft falloff; cool rim behind right shoulder; 3:1 contrast; catchlight at 10 o'clock.
TEMPLATE: [FACE][STYLE][LIGHT] + {SCENE:dawn market} {POSE:three-quarter} {WARDROBE:navy coat} {CAMERA:eye-level close-up}; swap FACE to reuse for anyone.
SCENES, locks unchanged: 1) market with oranges; 2) rainy tram window; 3) library ladder, laughing.
CHECK - any NO = reject/rerun: mole left? eye spacing/shape same? centre-part bob? key left, rim right? palette teal/amber only? skin textured, not plastic? 5 fingers/hand?"""


REQUIRED = ("FACE", "STYLE", "LIGHT", "TEMPLATE", "SCENES", "CHECK")
SLOTS = ("{SCENE:", "{POSE:", "{WARDROBE:", "{CAMERA:")


def validate(text):
    """Gate: UTF-8 text of 1 to 1000 characters, not whitespace-only.
    Also fail locally if a section or slot the judge requires is missing,
    so a truncated edit can never be submitted silently."""
    if not text.strip():
        raise ValueError("entry is whitespace-only")
    if len(text) + 1 > 1000:  # +1 for the trailing newline written below
        raise ValueError(f"entry is {len(text) + 1} characters, over the 1000 gate cap")
    text.encode("utf-8")
    for section in REQUIRED:
        if section not in text:
            raise ValueError(f"missing required section: {section}")
    for slot in SLOTS:
        if slot not in text:
            raise ValueError(f"missing template slot: {slot}")
    return True


def main():
    validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT + "\n")
    print(f"wrote {path} ({len(TEXT) + 1} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
