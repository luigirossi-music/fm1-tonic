#!/usr/bin/env python3
"""ish_make.py NAME  (wip995) - build one 'ish' preset (808ish, 909ish, ...) in BOTH file kinds from ONE definition in Microtonic units:
   ish/NAME.mtpreset  (Microtonic, the file format of tests/fixtures/Rostoma...)   and   ish/NAME.tnp  (FM1 Tonic, TNP1 = what tools/tnp_pack makes).
   Voices: dict in Microtonic units (same keys as sweep_gen.BASE). Patterns: 16-char strings, '#' = hit. Levels are balanced by rendering (--balance)."""
import sys, os, struct, math, subprocess
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "fidelity"))
import sweep_gen as sg

def V(**k):
    d = dict(sg.BASE); d.update(k); return d

# ---------------------------------------------------------------- 909ish
NAME909 = "909ish"; TEMPO = 125; SWING = 0; FILL = 4.0
VOICES909 = [
 # 1 BD: sine 50 Hz, fast 24 semitone drop, a little saturation, short click
 ("BD ish", V(OscWave="Sine", OscFreq=50, OscDcy=480, ModMode="Decay", ModRate=38, ModAmt=24, Mix=91, NFilMod="BP", NFilFrq=2600, NFilQ=0.8, NEnvDcy=9, DistAmt=22, OscVel=22, NVel=20), 0),
 # 2 SD: triangle body + bright noise
 ("SD ish", V(OscWave="Triangle", OscFreq=185, OscDcy=115, ModMode="Decay", ModRate=14, ModAmt=7, Mix=42, NFilMod="BP", NFilFrq=3200, NFilQ=0.5, NEnvDcy=210, DistAmt=10, OscVel=22, NVel=25), 0),
 # 3 CP: band-passed noise, short attack, room tail
 ("CP ish", V(Mix=0, NFilMod="BP", NFilFrq=1250, NFilQ=1.4, NEnvMod="Exp", NEnvAtk=1.5, NEnvDcy=260, DistAmt=15, NVel=25), 6),
 # 4 CH: metallic (saw with random pitch mod) + high noise, short
 ("CH ish", V(OscWave="Saw", OscFreq=2600, OscDcy=36, ModMode="Noise", ModRate=5000, ModAmt=20, Mix=35, NFilMod="HP", NFilFrq=7500, NFilQ=0.9, NEnvDcy=40, DistAmt=8, OscVel=20, NVel=22), 24),
 # 5 OH: the same, long
 ("OH ish", V(OscWave="Saw", OscFreq=2600, OscDcy=320, ModMode="Noise", ModRate=5000, ModAmt=20, Mix=30, NFilMod="HP", NFilFrq=6500, NFilQ=0.9, NEnvDcy=340, DistAmt=8, OscVel=20, NVel=22), -24),
 # 6 LT / 7 HT: sine toms with a pitch drop and a click
 ("LT ish", V(OscWave="Sine", OscFreq=90, OscDcy=380, ModMode="Decay", ModRate=70, ModAmt=14, Mix=94, NFilMod="BP", NFilFrq=1200, NFilQ=1.0, NEnvDcy=12, DistAmt=5, OscVel=22, NVel=20), -18),
 ("HT ish", V(OscWave="Sine", OscFreq=150, OscDcy=260, ModMode="Decay", ModRate=55, ModAmt=12, Mix=94, NFilMod="BP", NFilFrq=1500, NFilQ=1.0, NEnvDcy=12, DistAmt=5, OscVel=22, NVel=20), 18),
 # 8 RS: rim shot, two short bursts of tone + band noise
 ("RS ish", V(OscWave="Triangle", OscFreq=520, OscDcy=40, ModMode="Decay", ModRate=6, ModAmt=10, Mix=55, NFilMod="BP", NFilFrq=1900, NFilQ=1.8, NEnvDcy=35, DistAmt=0, OscVel=22, NVel=22), 12),
]
# target peak of one NORMAL hit of each voice, dBFS (balanced by rendering): kick up front, hats behind
TARGET909 = [-3.0, -1.0, -3.0, -8.0, -7.0, -6.0, -6.0, -6.0]
# four patterns: (trigger rows, accent rows, fill rows) as 16-step strings, voice 1..8 = BD SD CP CH OH LT HT RS
def pat(*rows): return rows
PAT909 = [
 # a: the four-on-the-floor groove
 dict(BD="#---#---#---#---", SD="----------------", CP="----#-------#---", CH="-#-#-#-#-#-#-#-#", OH="--#---#---#---#-", LT="----------------", HT="----------------", RS="----------------",
      ac=dict(BD="#---------------", CH="---#-------#---", OH="--#-------#---#-")),
 # b: the same with a kick pick-up, a rim shot and a snare ghost
 dict(BD="#---#---#---#-#-", SD="--------------#-", CP="----#-------#---", CH="#-#-#-#-#-#-#-#-", OH="---------------#", LT="----------------", HT="----------------", RS="-----#--#---#---",
      ac=dict(BD="#-------#-------", CH="#---#---#---#---", OH="---------------#", RS="-----#----------")),
 # c: break: no hats, snare + toms
 dict(BD="#-------#-------", SD="----#-------#-#-", CP="----#-------#---", CH="----------------", OH="----------------", LT="--------#-#-----", HT="------#---------", RS="--#---#---------",
      ac=dict(SD="----#-------#---", LT="--------#-------", HT="------#---------")),
 # d: turn-around fill: snare roll and tom run, the clap gets a fill ratchet on the last step
 dict(BD="#---#---#---#---", SD="----#---#-#-#-##", CP="----#-------#--#", CH="#-#-#-#-#-#-----", OH="--------------#-", LT="------------#-#-", HT="----------#-#---", RS="----------------",
      ac=dict(SD="----#---#-----##", CP="----#-------#---", LT="------------#---", HT="----------#-----"), fill=dict(CP="---------------#")),
]
ORDER = ["BD", "SD", "CP", "CH", "OH", "LT", "HT", "RS"]

# ---------------------------------------------------------------- 808ish
NAME808 = "808ish"; TEMPO808 = 100; SWING808 = 0; FILL808 = 4.0
VOICES808 = [
 # 1 BD: long sine boom, slow gentle drop, soft click
 ("BD ish", V(OscWave="Sine", OscFreq=46, OscDcy=900, ModMode="Decay", ModRate=60, ModAmt=12, Mix=96, NFilMod="BP", NFilFrq=1800, NFilQ=0.8, NEnvDcy=6, DistAmt=6, OscVel=22, NVel=18), 0),
 # 2 SD: two-tone body (triangle) + snappy noise
 ("SD ish", V(OscWave="Triangle", OscFreq=190, OscDcy=140, ModMode="Decay", ModRate=20, ModAmt=5, Mix=40, NFilMod="HP", NFilFrq=2200, NFilQ=0.6, NEnvDcy=190, DistAmt=4, OscVel=22, NVel=25), 0),
 # 3 CP: band-passed noise, soft attack, longer tail
 ("CP ish", V(Mix=0, NFilMod="BP", NFilFrq=1100, NFilQ=1.2, NEnvMod="Exp", NEnvAtk=3, NEnvDcy=320, DistAmt=8, NVel=25), 6),
 # 4 CH: metallic, thin and short
 ("CH ish", V(OscWave="Saw", OscFreq=3300, OscDcy=30, ModMode="Noise", ModRate=6500, ModAmt=24, Mix=40, NFilMod="HP", NFilFrq=8500, NFilQ=0.8, NEnvDcy=34, DistAmt=4, OscVel=20, NVel=22), 24),
 # 5 OH: the same, long
 ("OH ish", V(OscWave="Saw", OscFreq=3300, OscDcy=420, ModMode="Noise", ModRate=6500, ModAmt=24, Mix=35, NFilMod="HP", NFilFrq=7500, NFilQ=0.8, NEnvDcy=440, DistAmt=4, OscVel=20, NVel=22), -24),
 # 6 LT / 7 HT: round sine toms, softer drop than the 909ish ones
 ("LT ish", V(OscWave="Sine", OscFreq=80, OscDcy=520, ModMode="Decay", ModRate=45, ModAmt=9, Mix=97, NFilMod="BP", NFilFrq=1000, NFilQ=1.0, NEnvDcy=8, DistAmt=2, OscVel=22, NVel=18), -18),
 ("HT ish", V(OscWave="Sine", OscFreq=130, OscDcy=400, ModMode="Decay", ModRate=40, ModAmt=8, Mix=97, NFilMod="BP", NFilFrq=1300, NFilQ=1.0, NEnvDcy=8, DistAmt=2, OscVel=22, NVel=18), 18),
 # 8 RS: clave-like: short high sine tone
 ("RS ish", V(OscWave="Sine", OscFreq=2400, OscDcy=45, ModMode="Decay", ModRate=2, ModAmt=2, Mix=92, NFilMod="BP", NFilFrq=3000, NFilQ=1.5, NEnvDcy=6, DistAmt=0, OscVel=22, NVel=20), 12),
]
TARGET808 = [-5.5, -4.0, -6.0, -11.0, -10.0, -8.0, -8.0, -9.0]   # the kick is at its Level limit (+10 dB): the others sit 2 dB lower
PAT808 = [
 # a: the slow groove
 dict(BD="#-----#---#-----", SD="--------#-------", CP="--------#-------", CH="#-#-#-#-#-#-#-#-", OH="------------#---", LT="----------------", HT="----------------", RS="----------------",
      ac=dict(BD="#---------------", SD="--------#-------", CH="#---#---#---#---")),
 # b: kick pick-up, clave off-beats
 dict(BD="#-----#---#---#-", SD="--------#-------", CP="--------#-----#-", CH="#-#-#-#-#-#-#-#-", OH="--------------#-", LT="----------------", HT="----------------", RS="--#-----#--#----",
      ac=dict(BD="#-------#-------", SD="--------#-------", CH="#---#---#---#---")),
 # c: break: no hats, toms and clap
 dict(BD="#-----#---------", SD="--------#-------", CP="--------#-------", CH="----------------", OH="----------------", LT="----------#-#---", HT="------------#-#-", RS="--#-------#-----",
      ac=dict(SD="--------#-------", LT="----------#-----", HT="------------#---")),
 # d: turn-around fill: tom run, clap ratchet on the last step
 dict(BD="#-----#---#-----", SD="--------#-#-#-##", CP="--------#-----#-", CH="#-#-#-#-#-#-----", OH="--------------#-", LT="----------#-#---", HT="------------#-#-", RS="----------------",
      ac=dict(SD="--------#-----##", CP="--------#-------", LT="----------#-----", HT="------------#---"), fill=dict(CP="---------------#")),
]
KITS = {NAME909: (VOICES909, TARGET909, PAT909, TEMPO, SWING, FILL),
        NAME808: (VOICES808, TARGET808, PAT808, TEMPO808, SWING808, FILL808)}

def fmt(v):
    return v if isinstance(v, str) else (str(int(v)) if float(v).is_integer() else repr(round(float(v), 6)))

def mt_text(name, tempo, swing, fill, voices, pats):
    L = "MicroTonicPresetV3: {\r\n\tFillRate = %s\r\n\tMastVol = 0\r\n\tName = \"%s (%d)\"\r\n\tPattern = a\r\n\tStepRate = 1/16\r\n\tSwing = %s\r\n\tTempo = %d\r\n" % (fmt(fill), name, tempo, fmt(swing), tempo)
    L += "\tMutes: { Off, Off, Off, Off, Off, Off, Off, Off }\r\n\tDrumPatches: {\r\n"
    for i, (nm, d, pan) in enumerate(voices, 1):
        rows = [("DistAmt", d["DistAmt"]), ("EQFreq", d["EQFreq"]), ("EQGain", d["EQGain"]), ("Level", d["Level"]), ("Mix", d["Mix"]), ("ModAmt", d["ModAmt"]),
                ("ModMode", d["ModMode"]), ("ModRate", d["ModRate"]), ("ModVel", d["ModVel"]), ("NEnvAtk", d["NEnvAtk"]), ("NEnvDcy", d["NEnvDcy"]),
                ("NEnvMod", {"Lin": "Linear"}.get(d["NEnvMod"], d["NEnvMod"])), ("NFilFrq", d["NFilFrq"]), ("NFilMod", d["NFilMod"]), ("NFilQ", d["NFilQ"]),
                ("NStereo", "Off"), ("NVel", d["NVel"]), ("Name", '"%s"' % nm), ("OscAtk", d["OscAtk"]), ("OscDcy", d["OscDcy"]), ("OscFreq", d["OscFreq"]),
                ("OscVel", d["OscVel"]), ("OscWave", d["OscWave"]), ("Output", "A"), ("Pan", pan)]
        L += "\t\t%d: {\r\n" % i + "".join("\t\t\t%s = %s\r\n" % (k, fmt(v)) for k, v in rows) + "\t\t}\r\n"
    L += "\t}\r\n\tPatterns: {\r\n"
    for pi, letter in enumerate("abcdefghijkl"):
        p = pats[pi] if pi < len(pats) else None
        L += "\t\t%s: {\r\n\t\t\tChained = %s\r\n\t\t\tLength = 16\r\n" % (letter, "true" if (p and pi < len(pats) - 1) else "false")
        for v, k in enumerate(ORDER, 1):
            tr = p[k] if p else "-" * 16; ac = (p.get("ac", {}).get(k, "-" * 16) if p else "-" * 16); fi = (p.get("fill", {}).get(k, "-" * 16) if p else "-" * 16)
            L += "\t\t\t%d: {\r\n\t\t\t\tAccents = %s\r\n\t\t\t\tFills = %s\r\n\t\t\t\tTriggers = %s\r\n\t\t\t}\r\n" % (v, ac, fi, tr)
        L += "\t\t}\r\n"
    return L + "\t}\r\n}\r\n"

def tnp_bytes(name, tempo, swing, fill, voices, pats):
    HDR, VOICE, PATH, PAT = 40, 44, 4, 4 + 8 * 24
    npat = len(pats); size = HDR + 8 * VOICE + npat * PAT
    out = bytearray(size)
    out[0:4] = b"TNP1"; struct.pack_into("<H", out, 4, size); struct.pack_into("<H", out, 6, int(tempo * 10 + 0.5))
    out[8] = int(swing + 0.5); out[9] = npat; out[10] = 0                      # step rate 1/16
    struct.pack_into("<H", out, 12, int(fill * 100 + 0.5)); struct.pack_into("<h", out, 14, 0)
    out[16:16 + len(name)] = name.encode()[:23]
    for v, (nm, d, pan) in enumerate(voices):
        P = sg.params(d); o = HDR + v * VOICE
        for i, x in enumerate(P): struct.pack_into("<H", out, o + 2 * i, int(x * 65535 + 0.5))
        pn = int(64 + pan * 0.63 + (-0.5 if pan < 0 else 0.5)); out[o + 42] = max(0, min(127, pn))
    bits = lambda s: sum(1 << i for i, c in enumerate(s) if c == "#")
    for pi, p in enumerate(pats):
        o = HDR + 8 * VOICE + pi * PAT; out[o] = 16; out[o + 1] = 1 if pi < npat - 1 else 0
        for v, k in enumerate(ORDER):
            q = o + PATH + 24 * v
            for off, row in ((0, p[k]), (8, p.get("ac", {}).get(k, "-" * 16)), (16, p.get("fill", {}).get(k, "-" * 16))):
                struct.pack_into("<Q", out, q + off, bits(row))
    return bytes(out)

def render_peaks(voices, tmp="/tmp/ish"):
    os.makedirs(tmp, exist_ok=True)
    with open(tmp + "/v.params", "w") as f:
        for nm, d, pan in voices: f.write(" ".join("%.9f" % x for x in sg.params(d)) + " 0\n")
    subprocess.run(["gcc", "-O2", "-I", "firmware/src", "-o", tmp + "/sr", "tests/host/sweep_render.c", "firmware/src/dsp/tonic.c", "firmware/src/dsp/po32/po32_synth.c", "-lm"], check=True)
    subprocess.run([tmp + "/sr", tmp + "/v.params", tmp + "/v.wav", "3"], check=True, stdout=subprocess.DEVNULL)
    import numpy as np
    from sweep_compare import read_wav
    w = np.asarray(read_wav(tmp + "/v.wav"), float); w = w if w.ndim == 1 else w.mean(1)
    n = 3 * 44100
    return [20 * math.log10(max(abs(w[i * n:(i + 1) * n]).max(), 1e-9)) for i in range(8)]

def main():
    os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
    name = sys.argv[1] if len(sys.argv) > 1 else NAME909
    V0, TARGET, PAT, TEMPO_, SWING_, FILL_ = KITS[name]
    voices = [(nm, dict(d), pan) for nm, d, pan in V0]
    for it in range(3):                                    # balance: Level (dB) so one normal hit peaks at TARGET909
        pk = render_peaks(voices)
        for i, (nm, d, pan) in enumerate(voices):
            d["Level"] = round(max(-49.0, min(10.0, d["Level"] + TARGET[i] - pk[i])), 2)
    pk = render_peaks(voices)
    print("peaks dBFS (target):", " ".join("%.1f(%.1f)" % (a, b) for a, b in zip(pk, TARGET)))
    print("levels dB:", [v[1]["Level"] for v in voices])
    os.makedirs("ish", exist_ok=True)
    open("ish/%s (%d).mtpreset" % (name, TEMPO_), "w", newline="").write(mt_text(name, TEMPO_, SWING_, FILL_, voices, PAT))
    open("ish/%s.tnp" % name, "wb").write(tnp_bytes(name, TEMPO_, SWING_, FILL_, voices, PAT))
main()
