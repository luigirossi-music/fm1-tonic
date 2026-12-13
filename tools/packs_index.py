#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# wip1070 (J20d-1): the PACKS of the editor. packs/<folder>/pack.json {title, color, order?: [file names]} + the presets (.tnp) of the pack
# (+ optional <stem>.json {name} beside a preset) -> checks everything and writes packs/index.json (what the editor page reads).  Run: python3 tools/packs_index.py [packs_dir]
# Preset title on the screen: the 'name' of its json if there is one, else the file name without 'NN_' and '.tnp', underscores = spaces.
# wip1103: pack.json may also hold "hidden": true (not listed) ; a cover.jpg beside the presets is listed as "cover" (tools/cover_color.py makes it and the colour).
# wip1104: pack.json may hold "rank": a number (1 = first); the packs are listed by rank, then by folder name (until the votes exist this is their order in the editor).
# Order: pack.json 'order' (file names) first, then the other files by name.  A pack with no preset is an error.  Colour = #rgb or #rrggbb.
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kits_index import tnp_check

def title_of(stem):
    return re.sub(r"^\d+[_ ]", "", stem).replace("_", " ").strip() or stem

def build(root):
    packs, errs = [], []
    for folder in sorted(os.listdir(root)):
        d = os.path.join(root, folder)
        if not os.path.isdir(d): continue
        try:
            meta = json.load(open(os.path.join(d, "pack.json"), encoding="utf-8"))
        except Exception as e:
            errs.append(f"{folder}: no readable pack.json ({e})"); continue
        title, color = str(meta.get("title", "")).strip(), str(meta.get("color", "")).strip()
        if not title: errs.append(f"{folder}: pack.json lacks a title"); continue
        if not re.fullmatch(r"#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})", color): errs.append(f"{folder}: pack.json colour must be #rgb or #rrggbb, got {color!r}"); continue
        files = sorted(f for f in os.listdir(d) if f.endswith(".tnp"))
        order = meta.get("order") or []
        bad = [f for f in order if f not in files]
        if bad: errs.append(f"{folder}: order names files that are not there: {', '.join(bad)}"); continue
        files = list(dict.fromkeys(order + files))
        presets, ok = [], True
        for fn in files:
            stem = fn[:-4]; b = open(os.path.join(d, fn), "rb").read()
            try: npat, bpm = tnp_check(b)
            except ValueError as e: errs.append(f"{folder}/{fn}: {e}"); ok = False; continue
            name = title_of(stem)
            jp = os.path.join(d, stem + ".json")
            if os.path.exists(jp):
                try: name = str(json.load(open(jp, encoding="utf-8")).get("name") or name)
                except Exception as e: errs.append(f"{folder}/{stem}.json: {e}"); ok = False; continue
            presets.append({"name": name, "file": folder + "/" + fn, "bpm": bpm, "patterns": npat, "bytes": len(b)})
        if ok and not presets: errs.append(f"{folder}: the pack has no .tnp preset"); ok = False
        if ok and meta.get("hidden") is True: continue   # wip1103: "hidden": true = checked but not shown in the editor (the files stay)
        if ok:
            pk = {"id": folder, "title": title, "color": color, "presets": presets, "_rank": meta.get("rank", 1000) if isinstance(meta.get("rank", 1000), (int, float)) else 1000}
            if os.path.exists(os.path.join(d, "cover.jpg")): pk["cover"] = folder + "/cover.jpg"   # wip1103: the catalogue picture
            packs.append(pk)
    packs.sort(key=lambda pk: (pk["_rank"], pk["id"]))
    for pk in packs: del pk["_rank"]
    return {"packs": packs}, errs

if __name__ == "__main__":
    root = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "packs")
    idx, errs = build(root)
    for e in errs: print("ERROR", e, file=sys.stderr)
    if errs: sys.exit(1)
    with open(os.path.join(root, "index.json"), "w", encoding="utf-8") as f: json.dump(idx, f, indent=1); f.write("\n")
    print("packs/index.json:", len(idx["packs"]), "pack(s),", sum(len(p["presets"]) for p in idx["packs"]), "preset(s)")
