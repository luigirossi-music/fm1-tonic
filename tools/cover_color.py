#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# wip1103: the COVER of a pack. python3 tools/cover_color.py <picture> <packs/folder>
#   writes <folder>/cover.jpg (480 x 480, the catalogue picture) and puts the pack colour into <folder>/pack.json:
#   the colour = the average of the pixels of the MOST SEEN colour of the picture (the 40-degree window of hues with most pixels; only colourful pixels count,
#   greys / near black / near white are ignored). Needs Pillow (only for this tool; make_pages.py does not need it).
import colorsys, json, os, sys
from PIL import Image

def dominant(im):
    sm = im.convert("RGB").resize((200, 200), Image.LANCZOS)
    bins = [[0, 0, 0, 0] for _ in range(36)]           # 36 hue steps of 10 degrees: count, r, g, b
    for r, g, b in sm.get_flattened_data() if hasattr(sm, "get_flattened_data") else sm.getdata():
        h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        if s < 0.35 or v < 0.25 or v > 0.97: continue
        f = bins[int(h * 36) % 36]; f[0] += 1; f[1] += r; f[2] += g; f[3] += b
    best = None                                         # the 40 degree window of hues with the most pixels = the most seen colour
    for i in range(36):
        win = [bins[(i + k) % 36] for k in range(4)]
        n = sum(w[0] for w in win)
        if n and (best is None or n > best[0]): best = (n, [sum(w[j] for w in win) / n for j in (1, 2, 3)])
    if best is None: raise SystemExit("no colourful pixels in the picture")
    return "#%02x%02x%02x" % tuple(round(x) for x in best[1])

if __name__ == "__main__":
    if len(sys.argv) != 3: raise SystemExit(__doc__)
    pic, folder = sys.argv[1], sys.argv[2]
    im = Image.open(pic).convert("RGB")
    col = dominant(im)
    side = min(im.size); l, t = (im.width - side) // 2, (im.height - side) // 2
    im.crop((l, t, l + side, t + side)).resize((480, 480), Image.LANCZOS).save(os.path.join(folder, "cover.jpg"), quality=82, optimize=True)
    pj = os.path.join(folder, "pack.json"); meta = json.load(open(pj, encoding="utf-8")); meta["color"] = col
    json.dump(meta, open(pj, "w", encoding="utf-8"), indent=1); open(pj, "a").write("\n")
    print("colour", col, "cover", os.path.getsize(os.path.join(folder, "cover.jpg")), "bytes")
