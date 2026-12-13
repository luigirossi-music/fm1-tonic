#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# wip1045 (J7a): the kit bank. kits/<collection>/<kit>.tnp + kits/<collection>/<kit>.json {name, collection, author, bpm}
# -> checks every kit and writes kits/index.json (what the editor page reads).  Run: python3 tools/kits_index.py [kits_dir]
# Checks (the same size rules as tnpOk in web/fm1tools.js): TNP1, npat 1..16, total == file size == 392 + 196 x npat (+ a known 'TFXn' trailer),
# the tempo in the file == bpm of the json, name / collection / author present, the Classic collection's names end with 'ish'.
import json, os, struct, sys

TRAILERS = {80: b"TFX1", 96: b"TFX2", 112: b"TFX3", 121: b"TFX4", 291: b"TFX5", 307: b"TFX6"}

def tnp_check(b):
    """-> (npat, bpm) or raises ValueError with a plain message"""
    if len(b) < 40 or b[:4] != b"TNP1": raise ValueError("not a FM1 Tonic preset (TNP1)")
    total, tempo = struct.unpack_from("<HH", b, 4); npat = b[9]
    base = 392 + 196 * npat
    # wip1133: a file may be the preset (its length = the u16 at byte 4) followed by the place's second spot 'TEX2' (song, knob moves, ARP notes; 21..3840 bytes, see fm1tools.js splitTnp)
    if total < len(b) and 21 <= len(b) - total <= 3840 and b[total:total + 4] == b"TEX2": b = b[:total]
    if not (1 <= npat <= 16 and total == len(b)): raise ValueError("wrong size field or pattern count")
    if len(b) != base and not (len(b) - base in TRAILERS and b[base:base + 4] == TRAILERS[len(b) - base]): raise ValueError("size does not match a preset")
    return npat, tempo / 10.0

def build(root):
    cols, errs = {}, []
    for col in sorted(os.listdir(root)):
        d = os.path.join(root, col)
        if not os.path.isdir(d): continue
        for fn in sorted(os.listdir(d)):
            if not fn.endswith(".tnp"): continue
            stem, path = fn[:-4], os.path.join(d, fn)
            where = col + "/" + fn
            try:
                meta = json.load(open(os.path.join(d, stem + ".json"), encoding="utf-8"))
            except Exception as e:
                errs.append(f"{where}: no readable {stem}.json ({e})"); continue
            try:
                b = open(path, "rb").read(); npat, tempo = tnp_check(b)
            except ValueError as e:
                errs.append(f"{where}: {e}"); continue
            miss = [k for k in ("name", "collection", "author", "bpm") if k not in meta or meta[k] in ("", None)]
            if miss: errs.append(f"{where}: {stem}.json lacks {', '.join(miss)}"); continue
            if abs(float(meta["bpm"]) - tempo) > 0.05: errs.append(f"{where}: bpm {meta['bpm']} in the json but {tempo} in the file"); continue
            if meta["collection"].lower() == "classic" and not meta["name"].endswith("ish"): errs.append(f"{where}: a Classic name must end with 'ish'"); continue
            cols.setdefault(meta["collection"], []).append({"id": stem, "name": meta["name"], "author": meta["author"], "bpm": meta["bpm"],
                                                              "patterns": npat, "file": col + "/" + fn, "bytes": len(b)})
    return {"collections": [{"name": n, "kits": k} for n, k in sorted(cols.items())]}, errs

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "kits")
    idx, errs = build(root)
    for e in errs: print("ERROR", e, file=sys.stderr)
    if errs: sys.exit(1)
    json.dump(idx, open(os.path.join(root, "index.json"), "w", encoding="utf-8"), indent=1); open(os.path.join(root, "index.json"), "a").write("\n")
    print("kits/index.json:", sum(len(c["kits"]) for c in idx["collections"]), "kit(s) in", len(idx["collections"]), "collection(s)")
