#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""docs/card.png (wip1102): the picture of the Firmware Hub card = ONLY the firmware's screen, the OSCILLATOR page (A / B slider on top),
as the host simulator draws it (240 x 240), enlarged to 640 x 640. Nothing else on the card.
  host/build_host.sh, then build/host/x0x_host SCRIPT OUTDIR with 'tap ENV' and 'shot env.png' in the script, then
  tools/make_card.py OUTDIR/env.png [OUT.png]"""
import sys
from pathlib import Path
from PIL import Image
SRC = Path(__file__).resolve().parents[1]
def main(screen, out):
    im = Image.open(screen).convert("RGB")
    assert im.size == (240, 240), im.size
    im.resize((640, 640), Image.LANCZOS).save(out, optimize=True)
    print("card:", out)
if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else str(SRC / "docs" / "card.png"))
