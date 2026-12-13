#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
# wip1104: makes the BERLIN SPOTS pack (4 presets, 1 pattern of 32 steps each) from the sound recipes below.
#   python3 tools/gen_berlin_pack.py [OUT_DIR]        (default packs/berlin-spots)
# 1. writes the 4 presets as .mtpreset in Microtonic's own save style (to tools/packs_src/berlin-spots/, so they can be opened in Microtonic too)
# 2. converts them with the page converter (web/fm1tools.js, needs node) = the same bytes the editor makes
# 3. adds what a .mtpreset cannot hold: the CHOKE group (hats), the SIDECHAIN, and the 'TFX4' trailer (reverb, delay, the tracks' reverb /
#    delay / chorus sends, the compressor at its factory values), then writes packs/berlin-spots/NN_name.tnp + NN_name.json
# The sounds are in Microtonic units (Hz, ms, semitones, dB), the pattern strings are 32 steps (1/16): # = hit.
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "packs", "berlin-spots")
SRC = os.path.join(ROOT, "tools", "packs_src", "berlin-spots")

def V(**k):
    d = dict(wave="Sine", freq=100, atk=0, dcy=200, mod="Decay", mrate=30, mamt=0, nfm="HP", nff=5000, nfq=1.0, nenv="Exp", nat=0, nd=100,
             osc=100, dist=0, eqf=1000, eqg=0, lvl=-6, pan=0, ov=25, nv=25, mv=25)
    d.update(k); return d

def steps(*on, n=32):
    s = ["-"] * n
    for i in on: s[i] = "#"
    return "".join(s)

def pat(**tracks):                       # track number -> (hits, accents, fills) ; missing = empty
    out = []
    for v in range(1, 9):
        t = tracks.get("t%d" % v, ((), (), ()))
        out.append((steps(*t[0]), steps(*t[1]), steps(*t[2])))
    return out

# ------------------------------------------------------------------------------------------------------------------------------
# 1  SCHLESISCHES TOR = TECHNO, 135 bpm.  A minor: bass A1 55 Hz, stab A3 220 Hz.
techno = dict(
  file="01_Schlesisches_Tor", name="Schlesisches Tor", style="Techno", bpm=135, swing=0,
  voices=[
    V(freq=46, dcy=420, mrate=48, mamt=34, nff=2500, nd=12, osc=90, dist=26, eqf=70, eqg=4, lvl=6.400000095367432, ov=8, nv=8, mv=8),                     # 1 kick: deep, long, hard click
    V(wave="Triangle", freq=210, dcy=70, mrate=20, mamt=6, nfm="BP", nff=1900, nfq=0.9, nenv="Mod", nat=20, nd=210, osc=22, lvl=0.5, pan=0),   # 2 clap
    V(wave="Saw", freq=2600, dcy=40, mod="Noise", mrate=5000, mamt=20, nff=8000, nfq=0.9, nd=44, osc=35, dist=8, lvl=-6.5, pan=-18),   # 3 closed hat
    V(wave="Saw", freq=2600, dcy=300, mod="Noise", mrate=5000, mamt=20, nff=7000, nfq=0.9, nd=300, osc=30, dist=8, lvl=-2.700000047683716, pan=20),   # 4 open hat
    V(wave="Triangle", freq=1250, dcy=34, mrate=14, mamt=-10, nfm="BP", nff=3200, nfq=2.5, nd=40, osc=70, dist=12, lvl=-2.700000047683716, pan=30),        # 5 rim / tick
    V(wave="Triangle", freq=55, dcy=200, mrate=18, mamt=7, nfm="LP", nff=300, nd=60, osc=96, dist=34, eqf=110, eqg=3, lvl=2.200000047683716, pan=0, ov=8, nv=8, mv=8),       # 6 rumble bass (A1)
    V(wave="Saw", freq=220, atk=1, dcy=130, mod="Sine", mrate=6, mamt=1.2, nfm="LP", nff=900, nd=60, osc=94, dist=18, eqf=1800, eqg=2, lvl=-1.2999999523162842, pan=-15),   # 7 stab (A3)
    V(wave="Triangle", freq=90, dcy=900, mod="Noise", mrate=40, mamt=14, nfm="BP", nff=700, nfq=3, nenv="Linear", nat=60, nd=1100, osc=20, lvl=-10.199999809265137, pan=0),   # 8 dark atmos hit
  ],
  pattern=pat(
    t1=(range(0, 32, 4), (0, 16), ()),
    t2=((4, 12, 20, 28, 31), (28,), (31,)),
    t3=(range(1, 32, 2), (3, 11, 19, 27), ()),
    t4=(range(2, 32, 4), (), ()),
    t5=((3, 10, 13, 19, 26, 29), (10, 26), ()),
    t6=((2, 3, 6, 10, 11, 14, 18, 19, 22, 26, 27, 30), (2, 18), ()),
    t7=((3, 6, 11, 14, 19, 22, 27), (11, 27), ()),
    t8=((0, 24), (0,), ())),
  choke=(), boost=0, duck=(), sc_int=0,
  fx=dict(sx=1.9, rv=dict(dec=100, tone=42, hpf=72, lvl=88), dl=dict(time=7, fdbk=62, tone=44, lvl=82, hpf=70, tape=1, wear=70, ping=0),
          rsend={2: 30, 4: 18, 5: 26, 7: 34, 8: 100}, dsend={2: 10, 5: 36, 7: 56}, csend={7: 20}, lowcut={3: 60, 4: 60}))

# 2  KOTTI = 80's DISCO, 118 bpm.  D minor: bass D2 73.4 Hz + D3 146.8 Hz (octave bounce), strings D4 293.7 Hz.
disco = dict(
  file="02_Kotti", name="Kotti", style="80s disco", bpm=118, swing=10,
  voices=[
    V(freq=58, dcy=250, mrate=34, mamt=24, nff=2500, nd=10, osc=94, dist=8, eqf=90, eqg=3, lvl=9.5, ov=8, nv=8, mv=8),                           # 1 kick: round, short
    V(wave="Triangle", freq=185, dcy=95, mrate=25, mamt=10, nfm="BP", nff=2300, nfq=0.8, nenv="Exp", nd=190, osc=34, dist=6, lvl=2.0999999046325684, pan=0),    # 2 snare + clap
    V(wave="Saw", freq=2800, dcy=34, mod="Noise", mrate=5000, mamt=20, nff=7500, nfq=0.9, nd=38, osc=35, dist=8, lvl=-8.0, pan=-22),   # 3 closed hat
    V(wave="Saw", freq=2800, dcy=260, mod="Noise", mrate=5000, mamt=20, nff=6800, nfq=0.9, nd=270, osc=30, dist=8, lvl=-3.5999999046325684, pan=22),   # 4 open hat
    V(wave="Triangle", freq=260, dcy=260, mrate=170, mamt=26, nfm="BP", nff=2500, nfq=1.5, nd=40, osc=92, dist=10, lvl=0.20000000298023224, pan=-35),        # 5 syndrum tom (falling)
    V(wave="Triangle", freq=73.42, dcy=185, mrate=14, mamt=5, nfm="LP", nff=300, nd=40, osc=98, dist=12, eqf=150, eqg=2, lvl=4.300000190734863, pan=0, ov=8, nv=8, mv=8),      # 6 bass low (D2)
    V(wave="Triangle", freq=146.83, dcy=120, mrate=10, mamt=3, nfm="LP", nff=400, nd=40, osc=98, dist=14, eqf=300, eqg=2, lvl=1.600000023841858, pan=0, ov=8, nv=8, mv=8),     # 7 bass high (D3)
    V(wave="Saw", freq=293.66, atk=70, dcy=1500, mod="Sine", mrate=5.5, mamt=0.6, nfm="LP", nff=2000, nd=500, osc=96, dist=4, eqf=3000, eqg=2, lvl=-13.699999809265137, pan=0),   # 8 strings (D4)
  ],
  pattern=pat(
    t1=(range(0, 32, 4), (0, 16), ()),
    t2=((4, 12, 20, 28), (4, 20), ()),
    t3=([i for i in range(32) if i % 4 != 2], range(0, 32, 4), ()),
    t4=(range(2, 32, 4), (), ()),
    t5=((15, 30, 31), (31,), (30,)),
    t6=((0, 4, 7, 8, 12, 16, 20, 23, 24, 28), (0, 16), ()),
    t7=((2, 6, 10, 13, 18, 22, 26, 29), (), ()),
    t8=((0, 16), (0,), ())),
  choke=(), boost=0, duck=(8,), sc_int=40,
  fx=dict(sx=1.7, rv=dict(dec=82, tone=72, hpf=60, lvl=86), dl=dict(time=5, fdbk=42, tone=60, lvl=78, hpf=60, tape=0, wear=40, ping=0),
          rsend={2: 46, 5: 34, 8: 40, 4: 12}, dsend={5: 44, 2: 10}, csend={8: 100, 7: 24, 6: 10}, lowcut={3: 70, 4: 70}))

# 3  OSTBAHNHOF = MINIMAL TECHNO, 128 bpm.  Sparse, small sounds, lots of space (delay + reverb).  Sub A1 55 Hz, blip A5 880 Hz.
minimal = dict(
  file="03_Ostbahnhof", name="Ostbahnhof", style="Minimal techno", bpm=128, swing=0,
  voices=[
    V(freq=52, dcy=190, mrate=26, mamt=26, nff=3000, nd=8, osc=96, dist=10, eqf=80, eqg=2, lvl=9.5, ov=8, nv=8, mv=8),                            # 1 kick: tight, round
    V(wave="Triangle", freq=1100, dcy=26, mrate=10, mamt=-8, nfm="BP", nff=2800, nfq=2.0, nd=34, osc=62, dist=8, lvl=-0.10000000149011612, pan=-12),          # 2 rim click
    V(wave="Saw", freq=3200, dcy=22, mod="Noise", mrate=5000, mamt=16, nff=9000, nfq=0.9, nd=24, osc=30, dist=4, lvl=-9.199999809265137, pan=-20),   # 3 closed hat (tiny)
    V(wave="Saw", freq=3000, dcy=170, mod="Noise", mrate=5000, mamt=16, nff=8000, nfq=0.9, nd=180, osc=30, dist=4, lvl=-4.099999904632568, pan=24),   # 4 open hat
    V(freq=330, dcy=130, mrate=60, mamt=9, nfm="BP", nff=900, nfq=2, nd=25, osc=96, lvl=-0.0, pan=34),                                     # 5 conga-like perc
    V(freq=55, dcy=150, mrate=12, mamt=8, nfm="LP", nff=200, nd=20, osc=100, dist=22, eqf=100, eqg=3, lvl=4.699999809265137, pan=0, ov=8, nv=8, mv=8),                      # 6 sub bass (A1)
    V(wave="Triangle", freq=880, dcy=55, mrate=16, mamt=3, nfm="HP", nff=6000, nd=20, osc=98, lvl=-6.400000095367432, pan=-30),                           # 7 blip (A5)
    V(wave="Saw", freq=5500, dcy=60, mod="Noise", mrate=900, mamt=12, nfm="BP", nff=6500, nfq=1.2, nenv="Linear", nat=12, nd=90, osc=0, lvl=-9.199999809265137, pan=12),   # 8 shaker
  ],
  pattern=pat(
    t1=(range(0, 32, 4), (0, 16), ()),
    t2=((7, 10, 15, 23, 26), (10,), ()),
    t3=((2, 6, 10, 18, 22, 26, 13, 29), (2, 18), ()),
    t4=((14, 30), (), ()),
    t5=((5, 11, 20, 27), (11,), ()),
    t6=((2, 6, 11, 14, 18, 22, 27, 30), (2, 18), ()),
    t7=((3, 9, 13, 19, 25, 29), (3, 19), ()),
    t8=(range(1, 32, 4), (), ())),
  choke=(), boost=0, duck=(), sc_int=0,
  fx=dict(sx=2.2, rv=dict(dec=92, tone=48, hpf=76, lvl=100), dl=dict(time=4, fdbk=58, tone=46, lvl=106, hpf=74, tape=1, wear=55, ping=1),
          rsend={2: 34, 5: 28, 7: 30, 8: 36, 4: 16}, dsend={2: 36, 5: 48, 7: 76, 8: 18}, csend={7: 34, 5: 12}, lowcut={3: 70, 4: 70, 8: 60}))

# 4  WARSCHAUER STR = FUNKY HOUSE, 122 bpm, swing.  A minor: bass A1 55 Hz + C2 65.4 Hz, chord stab E4 329.6 Hz.
funky = dict(
  file="04_Warschauer_Str", name="Warschauer Str", style="Funky house", bpm=122, swing=18,
  voices=[
    V(freq=55, dcy=270, mrate=36, mamt=27, nff=2500, nd=10, osc=93, dist=10, eqf=80, eqg=3, lvl=9.5, ov=8, nv=8, mv=8),                           # 1 kick
    V(wave="Triangle", freq=200, dcy=60, mrate=18, mamt=6, nfm="BP", nff=1700, nfq=0.9, nenv="Mod", nat=15, nd=170, osc=18, lvl=-1.5, pan=0),    # 2 clap
    V(wave="Saw", freq=2700, dcy=36, mod="Noise", mrate=5000, mamt=20, nff=7800, nfq=0.9, nd=40, osc=35, dist=8, lvl=-8.0, pan=-24),   # 3 closed hat
    V(wave="Saw", freq=2700, dcy=280, mod="Noise", mrate=5000, mamt=20, nff=6800, nfq=0.9, nd=290, osc=30, dist=8, lvl=-3.5999999046325684, pan=24),   # 4 open hat
    V(wave="Triangle", freq=760, dcy=130, mrate=8, mamt=-2, nfm="BP", nff=2400, nfq=3, nd=30, osc=88, dist=14, lvl=-4.599999904632568, pan=32),            # 5 cowbell
    V(wave="Saw", freq=55, dcy=190, mrate=14, mamt=6, nfm="LP", nff=300, nd=50, osc=97, dist=22, eqf=130, eqg=3, lvl=0.20000000298023224, pan=0, ov=8, nv=8, mv=8),             # 6 bass (A1)
    V(wave="Saw", freq=65.41, dcy=150, mrate=12, mamt=5, nfm="LP", nff=300, nd=50, osc=97, dist=22, eqf=140, eqg=3, lvl=0.5, pan=0, ov=8, nv=8, mv=8),           # 7 bass 2 (C2)
    V(wave="Saw", freq=329.63, atk=2, dcy=210, mod="Sine", mrate=5, mamt=0.8, nfm="LP", nff=1500, nd=80, osc=95, dist=8, eqf=2200, eqg=3, lvl=-7.599999904632568, pan=-10),  # 8 chord stab (E4)
  ],
  pattern=pat(
    t1=(range(0, 32, 4), (0, 16), ()),
    t2=((4, 12, 20, 28, 31), (4, 20), (31,)),
    t3=([i for i in range(1, 32, 2) if i not in (7, 23)], (1, 9, 17, 25), ()),
    t4=(range(2, 32, 4), (), ()),
    t5=((3, 10, 14, 19, 26, 30), (10, 26), ()),
    t6=((0, 3, 6, 10, 16, 19, 22, 26), (0, 16), ()),
    t7=((8, 14, 24, 30), (), ()),
    t8=((2, 5, 10, 18, 21, 26, 29), (10, 26), ())),
  choke=(), boost=0, duck=(6, 7, 8), sc_int=62,
  fx=dict(sx=2.0, rv=dict(dec=70, tone=60, hpf=68, lvl=84), dl=dict(time=5, fdbk=48, tone=52, lvl=80, hpf=66, tape=1, wear=50, ping=0),
          rsend={2: 26, 5: 20, 8: 38, 4: 14}, dsend={8: 44, 5: 22}, csend={8: 72, 7: 14}, lowcut={3: 70, 4: 70}))

PRESETS = [techno, disco, minimal, funky]

# ------------------------------------------------------------------------------------------------------------------------------
def num(v, u=""): return '"%s%s"' % (repr(round(float(v), 4)), (" " + u) if u else "")

def drum_text(i, d):
    d = dict(d)
    mm = d["mod"]; rate = (d["mrate"], "ms") if mm == "Decay" else (d["mrate"], "Hz")
    rows = [("Name", '"v%d"' % i), ("Modified", "true"), ("OscWave", '"%s"' % d["wave"]), ("OscFreq", num(d["freq"], "Hz")), ("OscAtk", num(d["atk"], "ms")),
            ("OscDcy", num(d["dcy"], "ms")), ("ModMode", '"%s"' % mm), ("ModRate", num(rate[0], rate[1])), ("ModAmt", num(d["mamt"], "sm")),
            ("NFilMod", '"%s"' % d["nfm"]), ("NFilFrq", num(d["nff"], "Hz")), ("NFilQ", '"%r"' % d["nfq"]), ("NStereo", '"Off"'), ("NEnvMod", '"%s"' % d["nenv"]),
            ("NEnvAtk", num(d["nat"], "ms")), ("NEnvDcy", num(d["nd"], "ms")), ("Mix", '"%.1f / %.1f"' % (d["osc"], 100 - d["osc"])), ("DistAmt", '"%r"' % float(d["dist"])),
            ("EQFreq", num(d["eqf"], "Hz")), ("EQGain", num(d["eqg"], "dB")), ("Level", num(min(d["lvl"] + d.get("boost", 0), 9.0), "dB")), ("Pan", '"%.1f"' % d["pan"]), ("Output", '"A"'), ("Choke", '"Off"'),
            ("OscVel", '"%r%%"' % float(d["ov"])), ("NVel", '"%r%%"' % float(d["nv"])), ("ModVel", '"%r%%"' % float(d["mv"]))]
    return '\t\t"%d": {\r\n' % i + "".join("\t\t\t%s: %s\r\n" % kv for kv in rows) + "\t\t}\r\n"

def mtpreset_text(p):
    t = 'MicrotonicPresetV3: {\r\n\tTempo: "%s bpm"\r\n\tPattern: "a"\r\n\tStepRate: "1/16"\r\n\tSwing: "%.1f%%"\r\n\tFillRate: "4.0x"\r\n\tMastVol: "0.0 dB"\r\n' % (repr(float(p["bpm"])), p["swing"])
    t += "\tMutes: { " + ", ".join('"Off"' for _ in range(8)) + " }\r\n\tDrumPatches: {\r\n"
    for i, d in enumerate(p["voices"], 1): t += drum_text(i, dict(d, boost=p["boost"]))
    t += "\t}\r\n\tPatterns: {\r\n\t\ta: {\r\n\t\t\tLength: 32\r\n\t\t\tChained: false\r\n"
    for v, (tr, ac, fi) in enumerate(p["pattern"], 1):
        t += '\t\t\t"%d": {\r\n\t\t\t\tTriggers: "%s"\r\n\t\t\t\tAccents:  "%s"\r\n\t\t\t\tFills:    "%s"\r\n\t\t\t}\r\n' % (v, tr, ac, fi)
    return t + "\t\t}\r\n\t}\r\n}\r\n"

def trailer(p):
    f = p["fx"]; b = bytearray(121); b[0:4] = b"TFX4"
    fxd = [44, 0, 41, 0, 73, 57, 62, 85, 7, 52, 51, 85, 62, 1, 64, 0]            # FX_VOLUME .. FX_DL_PING at the factory pots (engine_fx_defaults; DL_TYPE = tape)
    rv, dl = f["rv"], f["dl"]
    fxd[4], fxd[5], fxd[6], fxd[7] = rv["dec"], rv["tone"], rv["hpf"], rv["lvl"]
    fxd[8], fxd[9], fxd[10], fxd[11], fxd[12], fxd[13], fxd[14], fxd[15] = dl["time"], dl["fdbk"], dl["tone"], dl["lvl"], dl["hpf"], dl["tape"], dl["wear"], dl["ping"]
    b[4:4 + 16] = bytes(fxd)
    b[28] = 16 + dl["wear"] * 111 // 127 if dl["tape"] else 0                      # T_FX voice 1, pot 0 (project.c: derived from the delay type and wear)
    mst = [127, 4, 105, 63, 0, 127, 0, 0, 0, 127, 20, 1, 0, 0, 0, 0]               # MST_THRESH .. MST_LOCUT at the factory values
    b[52:52 + 16] = bytes(mst)
    b[76] = 0; b[77] = 0; b[78] = p["sc_int"]; b[79] = 0                           # the master sends stay 0 (PERFORM at 0 %); the sidechain listens to track 1 (the kick)
    for v in range(1, 9):
        sx = f.get("sx", 1.0); cl = lambda x: min(127, int(round(x * sx)))
        b[80 + v - 1] = cl(f["rsend"].get(v, 0)); b[88 + v - 1] = cl(f["dsend"].get(v, 0))
        b[96 + v - 1] = f["lowcut"].get(v, 0); b[104 + v - 1] = 0                  # shelving low cut (0 = off), high cut stored 0 = off
        b[113 + v - 1] = cl(f["csend"].get(v, 0))
    b[112] = 0
    return bytes(b)

def convert(texts):
    js = r'''
import fs from "fs";
const src=fs.readFileSync("web/fm1tools.js","utf8");
const m=/\/\/ --- backup protocol: begin[^\n]*\n([\s\S]*?)\/\/ --- backup protocol: end/.exec(src);
const PB=new Function(`"use strict";\n${m[1]}\nreturn PB;`)();
const o=JSON.parse(fs.readFileSync(0,"utf8")); const r=[];
for(const [t,fb] of o){const c=PB.mtpresetToTnp(t,fb); r.push(Buffer.from(c.blob).toString("base64"));}
console.log(JSON.stringify(r));'''
    res = subprocess.run(["node", "--input-type=module", "-e", js, ROOT], input=json.dumps(texts), capture_output=True, text=True, cwd=ROOT)
    if res.returncode: raise SystemExit(res.stderr)
    import base64
    return [base64.b64decode(x) for x in json.loads(res.stdout)]

def main():
    os.makedirs(OUT, exist_ok=True); os.makedirs(SRC, exist_ok=True)
    texts = [mtpreset_text(p) for p in PRESETS]
    for p, t in zip(PRESETS, texts): open(os.path.join(SRC, p["file"][3:] + ".mtpreset"), "w", newline="").write(t)
    blobs = convert([(t, p["name"]) for t, p in zip(texts, PRESETS)])
    for p, b in zip(PRESETS, blobs):
        b = bytearray(b)
        for v in range(8):                                                           # voice spare byte: bit 0 = choke group, bit 1 = ducked by the sidechain
            o = 40 + v * 44 + 43
            if (v + 1) in p["choke"]: b[o] |= 1
            if (v + 1) in p["duck"]: b[o] |= 2
        b += trailer(p)
        b[4] = len(b) & 255; b[5] = len(b) >> 8
        open(os.path.join(OUT, p["file"] + ".tnp"), "wb").write(b)
        json.dump({"name": p["name"]}, open(os.path.join(OUT, p["file"] + ".json"), "w")); 
        print(p["file"], len(b), "bytes,", p["bpm"], "bpm,", p["style"])

if __name__ == "__main__": main()
