#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""wip1096: draws docs/img/fm1-tonic-panel.svg (the panel picture of the manual) in the REAL unit's shape and look,
the same geometry as the emulator page (web/emu/index.html, viewBox 1000 x 590): grey body, blue arcs / dots / stripes,
black knobs, dark rubber buttons and keys. Static (no lit states). Same words as before.
    python3 tools/gen_tonic_panel.py
"""
import math, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
o = []
def add(s): o.append(s)
def txt(x, y, t, size, fill, w=700): add(f'<text x="{x}" y="{y}" text-anchor="middle" font-size="{size}" font-weight="{w}" fill="{fill}">{t}</text>')
def rect(x, y, w, h, rx, fill, extra=""): add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" {extra}/>')

add('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 590" role="img" aria-label="The FM1 Tonic panel with its labels: knobs, buttons, black keys (TRACK 1-8, ACCENT, FILL, FUNC) and white keys (STEP 1-16)" font-family="Arial, Helvetica, sans-serif">')
add('<defs><linearGradient id="bg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfd0cf"/><stop offset="1" stop-color="#b2b3b2"/></linearGradient>'
    '<radialGradient id="kn" cx=".38" cy=".32" r=".8"><stop offset="0" stop-color="#4a4a4c"/><stop offset=".55" stop-color="#161617"/><stop offset="1" stop-color="#050505"/></radialGradient>'
    '<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset=".6" stop-color="#a6a7a6"/><stop offset="1" stop-color="#8c8d8c"/></radialGradient>'
    '<linearGradient id="rub" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4d5056"/><stop offset="1" stop-color="#2c2e33"/></linearGradient>'
    '<linearGradient id="btn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4b4e55"/><stop offset="1" stop-color="#2d2f34"/></linearGradient>'
    '<clipPath id="bc"><rect x="8" y="8" width="984" height="572" rx="48"/></clipPath></defs>')
rect(6, 12, 988, 576, 52, "#000", 'opacity=".14"')
rect(4, 4, 992, 580, 52, "#dcdddc")
rect(8, 8, 984, 572, 48, "url(#bg)")
add('<g clip-path="url(#bc)">')
for cx, cy, r in ((30, 470, 46), (985, 520, 48)): add(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#9fb3c8" opacity=".5"/>')
def stripe(a, b, c, d): add(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}" stroke="#7ea2cb" stroke-width="4" opacity=".9"/>')
for i in range(4): stripe(12 + 8 * i, 40, 40 + 8 * i, 12); stripe(944 + 8 * i, 12, 972 + 8 * i, 40)
for i in range(3): stripe(14 + 9 * i, 574, 42 + 9 * i, 552)
for i in range(7): add(f'<circle cx="26" cy="{70 + 15 * i}" r="3.2" fill="#5aa9e6" opacity="{.45 if i % 3 == 1 else .95}"/>')
for i in range(14): add(f'<circle cx="974" cy="{70 + 18 * i}" r="3.2" fill="#5aa9e6" opacity="{.45 if i % 4 == 1 else .8}"/>')
add('</g>')
TR = "#2c2e32"
rect(55, 236, 172, 48, 12, TR); rect(521, 158, 396, 130, 16, TR)
rect(250, 29, 250, 250, 30, "#0b0b0c"); rect(254, 33, 242, 242, 26, "none", 'stroke="#3a3a3d" stroke-width="2"')
def env_shot():
    """the REAL ENV page (the OSCILLATOR page, ENV button): docs/img/pages/shot-env.png, or made by the host simulator (sh host/build_host.sh first)"""
    import subprocess, tempfile
    f = ROOT / "docs" / "img" / "pages" / "shot-env.png"
    h = ROOT / "build" / "host" / "x0x_host"
    if not f.exists() and h.exists():
        t = pathlib.Path(tempfile.mkdtemp()); sc = t / "env.x0x"
        sc.write_text("wait 300\ntap ENV\nwait 400\nshot env_page.png\n")
        subprocess.run([str(h), str(sc), str(t)], check=True, capture_output=True)
        f.write_bytes((t / "env_page.png").read_bytes())
    if not f.exists(): return None
    try:      # 128 colours, about 10 KB instead of 170 KB: the manual carries this picture six times
        import io; from PIL import Image
        b = io.BytesIO(); Image.open(f).convert("RGB").quantize(colors=128, dither=Image.FLOYDSTEINBERG).save(b, "PNG", optimize=True); return b.getvalue()
    except ImportError:
        return f.read_bytes()
png = env_shot()
if png:      # the firmware's real screen (240 x 240) inside the black frame
    import base64
    add('<clipPath id="scr"><rect x="262" y="41" width="226" height="226" rx="14"/></clipPath>')
    add(f'<image x="262" y="41" width="226" height="226" clip-path="url(#scr)" href="data:image/png;base64,{base64.b64encode(png).decode()}"/>')
    # the bezel goes IN FRONT of the screen: a black ring with a rounded window, so the picture's corners are cut round
    add('<path fill-rule="evenodd" fill="#0b0b0c" d="M280 29H470A30 30 0 0 1 500 59V249A30 30 0 0 1 470 279H280A30 30 0 0 1 250 249V59A30 30 0 0 1 280 29Z M276 41H474A14 14 0 0 1 488 55V253A14 14 0 0 1 474 267H276A14 14 0 0 1 262 253V55A14 14 0 0 1 276 41Z"/>')
    add('<rect x="261" y="40" width="228" height="228" rx="15" fill="none" stroke="#3a3a3d" stroke-width="2"/>')
else:
    txt(375, 150, "SCREEN", 22, "#9fb4d8"); txt(375, 178, "TRACK n  PAGE NAME", 12, "#7d8fb0", 600); txt(375, 200, "4 big values = KNOB 1 2 3 4", 11, "#7d8fb0", 600)

def knob(x, y, r, name, sub, below=False):
    R = r + 10; dx, dy = R * .9397, R * .342
    d = f"M {x - dx:.1f} {y - dy:.1f} A {R} {R} 0 0 1 {x + dx:.1f} {y - dy:.1f}"
    add(f'<path d="{d}" fill="none" stroke="#8fd0f5" stroke-width="6" stroke-linecap="round" opacity=".35"/><path d="{d}" fill="none" stroke="#4fb3ea" stroke-width="2.4" stroke-linecap="round"/>')
    add(f'<circle cx="{x}" cy="{y}" r="{r + 6}" fill="url(#halo)"/><circle cx="{x}" cy="{y}" r="{r}" fill="url(#kn)" stroke="#0d0d0e" stroke-width="1.5"/>'
        f'<circle cx="{x}" cy="{y}" r="{r * .72:.1f}" fill="none" stroke="#2b2b2d" stroke-width="1.2"/>'
        f'<line x1="{x}" y1="{y}" x2="{x}" y2="{y - r * .8:.1f}" stroke="#7cc8f4" stroke-width="3.4" stroke-linecap="round"/>')
    ny, sy = (y + r + 18, y + r + 30) if below else (y - r - 32, y - r - 20)
    txt(x, ny, name, 13, "#26282b"); txt(x, sy, sub, 8.8, "#444a52", 600)
knob(90, 92, 24, "MASTER", "VOLUME"); knob(190, 92, 24, "SELECT", "PAGE / STEP PAGE")
knob(90, 176, 24, "PRESETS", "PRESET (30)", True); knob(190, 176, 24, "ALGORITHM", "2nd PAGE / VOICE", True)
for i in range(4): knob(565 + 108 * i, 91, 22, f"KNOB {i + 1}", f"VALUE {i + 1}")

TEAL, BLUE, PURPLE, GREYB, BROWN, GREEN, REDB = "#45b3bd", "#6f93e0", "#b080d8", "#8a90a0", "#d9a040", "#5cc464", "#ff6a60"
def button(x, y, edge, lines, size, sub):
    add(f'<rect x="{x}" y="{y + 2}" width="60" height="56" rx="10" fill="#16171a" opacity=".6"/><rect x="{x}" y="{y}" width="60" height="56" rx="10" fill="url(#btn)" stroke="{edge}" stroke-width="1.6"/>'
        f'<rect x="{x + 3}" y="{y + 2}" width="54" height="20" rx="8" fill="#fff" opacity=".07"/>')
    if len(lines) == 2: txt(x + 30, y + 18, lines[0], size, "#fff"); txt(x + 30, y + 30, lines[1], size, "#fff")
    else: txt(x + 30, y + 26, lines[0], size, "#fff")
    txt(x + 30, y + 49, sub, 9, edge)
R1 = [("FX", TEAL, ["MIX /", "SENDS"], 10.6), ("SEL", BLUE, ["PITCH", "MOD"], 10.6), ("ENV", BLUE, ["OSCILLATOR"], 7.6),
      ("LFO", BLUE, ["NOISE"], 10.6), ("EDIT", BLUE, ["NOISE", "ENV"], 10.6), ("GLO", PURPLE, ["MASTER /", "MIXER"], 9.4)]
R2 = [("HOME", TEAL, ["MIX 2 /", "PERFORM"], 10.6), ("SAVE", GREYB, ["SAVE"], 10.6), ("ARP", BROWN, ["KEYBOARD"], 9.2),
      ("SEQ", BROWN, ["STEPS"], 10.6), ("PLAY", GREEN, ["PLAY /", "STOP"], 10.6), ("REC", REDB, ["RECORD"], 10.6)]
for i, (n, c, l, s) in enumerate(R1): button(529 + 64 * i, 164, c, l, s, n)
for i, (n, c, l, s) in enumerate(R2): button(529 + 64 * i, 226, c, l, s, n)
for x, top, n in ((62, "NO / DOWN", "OCT-"), (144, "YES / UP", "OCT+")):
    add(f'<rect x="{x}" y="242" width="76" height="36" rx="9" fill="url(#btn)" stroke="#5a5d64" stroke-width="1.4"/>')
    txt(x + 38, 257, top, 11, "#fff"); txt(x + 38, 270, n, 9, "#aeb4bf", 600)
for x, c, t in ((84, BLUE, "SOUND OF THE TRACK"), (276, TEAL, "MIX AND EFFECTS"), (438, PURPLE, "GLOBAL"), (536, BROWN, "SEQUENCER")):
    rect(x, 558, 14, 14, 3, c); add(f'<text x="{x + 20}" y="569.5" font-size="13" font-weight="700" fill="#26282b">{t}</text>')

rect(44, 307, 912, 243, 22, TR)
pitch = (912 - 24) / 16; kw = pitch * .8; sw = max(3, kw * .14)
for i in range(16):
    x = 44 + 12 + (i + .5) * pitch
    add(f'<rect x="{x - kw / 2:.2f}" y="412" width="{kw:.2f}" height="90" rx="{kw / 2:.2f}" fill="#16171a" opacity=".6"/>'
        f'<rect x="{x - kw / 2:.2f}" y="410" width="{kw:.2f}" height="90" rx="{kw / 2:.2f}" fill="url(#rub)" stroke="#17181b" stroke-width="1.6"/>'
        f'<rect x="{x - sw / 2:.2f}" y="{410 + kw * .4:.2f}" width="{sw:.2f}" height="{90 - kw * .8:.2f}" rx="{sw / 2:.2f}" fill="#6f93e0"/>')
    txt(f"{x:.2f}", 518, str(i + 1), 15, "#fff")
BK = [("#3b82d6", "#8dbcf0")] * 8 + [("#1c3f9a", "#6f8fe0"), ("#e0b000", "#ffe066"), ("#c0281c", "#ff8a80")]
for k, a in enumerate([0, 1, 2, 4, 5, 7, 8, 9, 11, 12, 14]):
    x = 44 + 12 + (a + 1) * pitch; t = 316
    add(f'<rect x="{x - kw / 2:.2f}" y="{t + 2}" width="{kw:.2f}" height="82" rx="{kw / 2:.2f}" fill="#16171a" opacity=".6"/>'
        f'<rect x="{x - kw / 2:.2f}" y="{t}" width="{kw:.2f}" height="82" rx="{kw / 2:.2f}" fill="url(#rub)" stroke="{BK[k][1]}" stroke-width="1.6"/>'
        f'<rect x="{x - sw / 2:.2f}" y="{t + 9}" width="{sw:.2f}" height="17" rx="{sw / 2:.2f}" fill="{BK[k][0]}"/>')
    xs = f"{x:.2f}"
    if k < 8: txt(xs, t + 45, "TRACK", 9.5, "#d6dae2"); txt(xs, t + 72, str(k + 1), 26, "#fff")
    elif k == 8: txt(xs, t + 50, "ACCENT", 9.2, "#fff")
    else: txt(xs, t + 51, "FILL" if k == 9 else "FUNC", 12, "#fff")
rect(52, 403, 896, 141, 12, "none", 'stroke="#8c919b" stroke-width="1.5"')
txt(500, 536, "WHITE KEYS = TRIGS / PATTERNS", 14, "#cfd3da")
add('</svg>')
(ROOT / "docs" / "img" / "fm1-tonic-panel.svg").write_text("\n".join(o) + "\n")
print("docs/img/fm1-tonic-panel.svg written")
