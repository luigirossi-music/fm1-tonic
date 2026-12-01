#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# Makes the text of a GitHub Release (the page the firmware hub's "What's new" link opens) from the files we already
# keep up to date: the block of that version in docs/NEW.md + the list docs/FUTURE_UPDATES.txt.
#   python3 tools/release_notes.py 1.9.4                      -> prints the notes (markdown)
#   python3 tools/release_notes.py 1.9.3 --skip-future "Old skins will be removed"   (leave one Future item out)
#   python3 tools/release_notes.py 1.9.4 -o notes.md          -> writes a file
# Internal tags (DONE, firmware / wip numbers) are taken out: the notes read like the What's new pop-up.
import argparse, os, re, sys

root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ap = argparse.ArgumentParser()
ap.add_argument("version")
ap.add_argument("-o", "--out")
ap.add_argument("--skip-future", action="append", default=[], help="title of a Future updates item to leave out")
a = ap.parse_args()
ver = a.version.lstrip("v")

# ---- this version's block of docs/NEW.md
new = open(os.path.join(root, "docs", "NEW.md"), encoding="utf-8").read().splitlines()
start = None
for i, l in enumerate(new):
    if re.match(r"##\s+FM1 Tonic\s+" + re.escape(ver) + r"\b", l):
        start = i
        break
if start is None:
    sys.exit(f"no '## FM1 Tonic {ver}' block in docs/NEW.md")
date = re.search(r"·\s*(.+)$", new[start])
items = []
for l in new[start + 1:]:
    if l.startswith("## "):
        break
    m = re.match(r"-\s+(DONE|ADDED)\b[^*]*\*\*(.+?)\*\*\s*(.*)$", l)   # only shipped items; NOT IN / DECLARED are internal
    if not m:
        continue
    title = m.group(2).strip().rstrip(".")
    text = re.sub(r"\s*\[[^\]]*\]\s*$", "", m.group(3)).strip()      # drop "[note to self]" at the end
    text = text[:1].upper() + text[1:] if text else ""
    items.append((title, text))
if not items:
    sys.exit(f"the {ver} block of docs/NEW.md has no DONE items")

# ---- future updates
fut = []
for line in open(os.path.join(root, "docs", "FUTURE_UPDATES.txt"), encoding="utf-8"):
    line = line.strip()
    if not line or line.startswith("#") or " | " not in line:
        continue
    t, d = line.split(" | ", 1)
    if t.strip() in a.skip_future:
        continue
    fut.append((t.strip(), d.strip()))

out = [f"## What's new in FM1 Tonic {ver}" + (f" ({date.group(1).strip()})" if date else ""), ""]
out += [f"- **{t}**: {d}" if d else f"- **{t}**" for t, d in items]
if fut:
    out += ["", "## Coming in future updates", ""]
    out += [f"- **{t}**: {d}" for t, d in fut]
out += ["", "---",
        f"FM1 Tonic {ver} for the M-VAVE FM-1. Install it with the web installer: https://luigirossi-music.github.io/fm1-tonic/install/ "
        "(Chrome or Edge, the FM-1 plugged in by USB). Use it at your own risk: custom firmware, not made by M-VAVE.", ""]
text = "\n".join(out)
if a.out:
    open(a.out, "w", encoding="utf-8").write(text)
    print(f"release notes for {ver}: {len(items)} item(s), {len(fut)} future item(s) -> {a.out}")
else:
    print(text)
