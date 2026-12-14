#!/usr/bin/env python3
"""One Formula, Same Face -- make.fun entry.

Writes one reusable AI image formula (face lock + style/light lock +
slot template + the same character in three scenes + a pass/fail
quality checklist) to <output>/entry.txt, 992 characters, inside the
gate's 1-1000. Deterministic, no network, no randomness, standard
library only.

Outside the grader's sandbox, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""

import os
from pathlib import Path

ENTRY = """SAME-FACE FORMULA: locks verbatim; slots only.
FACE LOCK Mara Venn,34: long oval face, olive skin, nose freckles; wide-set grey-green eyes 1 eye apart, low straight brows; narrow bridge, small upturned nose; thin upper/full lower lip; mole left cheek under eye; widow's-peak hairline, black chin-length bob, centre part.
STYLE+LIGHT LOCK: matte gouache, dry-brush grain, no photo/gloss/3D; only ink#1E2A32 teal#2E6E6A ochre#D9A441 cream#F2E8D5 rust#B4552D; warm 3200K key upper-left 45deg, shadows right, teal rim right edge, soft contrast.
TEMPLATE [FACE]+[STYLE+LIGHT]+{scene}+{pose=3/4,gaze camera}+{wardrobe=cream coat}+{camera=85mm waist-up}; same ref/seed; swap FACE=new character.
SCENES (same mole/bob/eyes/key): 1 dawn market, ochre umbrella. 2 rainy train, rust scarf, reading. 3 dusk rooftop, ink/teal city.
CHECK fail=redo slot only: mole left? eye gap/colour? peak+bob? lips? shadows right, teal rim? 5 colours only, no palette creep? matte grain, 5 fingers, no extra limbs/text?"""

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    os.chmod(out_dir / "entry.txt", 0o644)

if __name__ == "__main__":
    main()
