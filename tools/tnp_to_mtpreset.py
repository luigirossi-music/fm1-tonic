#!/usr/bin/env python3
"""tnp_to_mtpreset.py IN.tnp [OUT.mtpreset]  (wip986) - FM1 Tonic preset (TNP1) -> Microtonic .mtpreset (his own saved-file format).
The reverse of tools/tnp_pack.c: the 21 pots of each voice are turned back into Microtonic units (the inverse of sweep_gen.params())."""
import sys, struct, math, os
def hz(p): return 20.0 * 1000.0 ** p
def dec_ms(p): return 1000.0 * 10 ** (3 * p - 2)
def atk_ms(p): return 0.0 if p <= 0 else 1000.0 * p * 10 ** ((12 * p - 7) / 5)
def lvl_db(p):
    m = max(p, 1e-4); return 60 * m - 49 - 1 / m
def third(p, a, b, c): return a if p < 1/3 else b if p < 2/3 else c
def num(v, u=""): return '"%s%s"' % (repr(round(float(v), 4)), (" " + u) if u else "")
def drum(i, P, pan, name):
    wave = third(P[0], "Sine", "Triangle", "Saw"); mm = third(P[4], "Decay", "Sine", "Noise")
    rate = (dec_ms(P[5]), "ms") if mm == "Decay" else (P[5] * 2000.0, "Hz") if mm == "Sine" else (hz(P[5]), "Hz")
    rows = [("Name", '"%s"' % name), ("Modified", "true"), ("OscWave", '"%s"' % wave), ("OscFreq", num(hz(P[1]), "Hz")),
            ("OscAtk", num(atk_ms(P[2]), "ms")), ("OscDcy", num(dec_ms(P[3]), "ms")), ("ModMode", '"%s"' % mm),
            ("ModRate", num(rate[0], rate[1])), ("ModAmt", num((P[6] - 0.5) * 192.0, "sm")),
            ("NFilMod", '"%s"' % third(P[7], "LP", "BP", "HP")), ("NFilFrq", num(hz(P[8]), "Hz")), ("NFilQ", '"%r"' % round(0.1 * 10 ** (5 * P[9]), 4)),
            ("NStereo", '"Off"'), ("NEnvMod", '"%s"' % third(P[10], "Exp", "Linear", "Mod")), ("NEnvAtk", num(atk_ms(P[11]), "ms")),
            ("NEnvDcy", num(dec_ms(P[12]), "ms")), ("Mix", '"%.1f / %.1f"' % ((1 - P[13]) * 100, P[13] * 100)), ("DistAmt", '"%r"' % round(P[14] * 100, 4)),
            ("EQFreq", num(hz(P[15]), "Hz")), ("EQGain", num(P[16] * 80 - 40, "dB")), ("Level", num(lvl_db(P[17]), "dB")), ("Pan", '"%.1f"' % ((pan - 64) / 64.0 * 100)),
            ("Output", '"A"'), ("Choke", '"Off"'), ("OscVel", '"%r%%"' % round(P[18] * 200, 4)), ("NVel", '"%r%%"' % round(P[19] * 200, 4)), ("ModVel", '"%r%%"' % round(P[20] * 200, 4))]
    return '\t\t"%d": {\r\n' % i + "".join("\t\t\t%s: %s\r\n" % kv for kv in rows) + "\t\t}\r\n"
def main():
    b = open(sys.argv[1], "rb").read(); assert b[:4] == b"TNP1"
    total, tempo, swing, npat, rate, mutes, fill, mast = struct.unpack_from("<HHBBBBHh", b, 4)
    name = b[16:40].split(b"\0")[0].decode("latin1")
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.splitext(sys.argv[1])[0] + ".mtpreset"
    rates = ["1/16", "1/16T", "1/32", "1/8T"]
    t = 'MicrotonicPresetV3: {\r\n\tTempo: "%s bpm"\r\n\tPattern: "a"\r\n\tStepRate: "%s"\r\n\tSwing: "%.1f%%"\r\n\tFillRate: "%.1fx"\r\n\tMastVol: "%.1f dB"\r\n' % (repr(tempo / 10.0), rates[rate], swing, fill / 100.0, mast / 10.0)
    t += "\tMutes: { " + ", ".join('"On"' if mutes >> v & 1 else '"Off"' for v in range(8)) + " }\r\n\tDrumPatches: {\r\n"
    for v in range(8):
        o = 40 + v * 44; P = [x / 65535.0 for x in struct.unpack_from("<21H", b, o)]
        t += drum(v + 1, P, b[o + 42], "%s %d" % (name[:10], v + 1))
    t += "\t}\r\n\tPatterns: {\r\n"
    po = 40 + 8 * 44
    for pi, letter in enumerate("abcdefghijkl"):
        if pi < min(npat, 12):
            o = po + pi * 196; ln, ch = b[o], b[o + 1]
        else: ln, ch = 16, 0
        t += "\t\t%s: {\r\n\t\t\tLength: %d\r\n\t\t\tChained: %s\r\n" % (letter, ln, "true" if ch else "false")
        for v in range(8):
            if pi < min(npat, 12):
                w = struct.unpack_from("<6I", b, po + pi * 196 + 4 + v * 24)
                s = lambda a, c: "".join("#" if (a, c)[ (k >> 5) ] >> (k & 31) & 1 else "-" for k in range(ln))
                tr, ac, fi = s(w[0], w[1]), s(w[2], w[3]), s(w[4], w[5])
            else: tr = ac = fi = "-" * ln
            t += '\t\t\t"%d": {\r\n\t\t\t\tTriggers: "%s"\r\n\t\t\t\tAccents:  "%s"\r\n\t\t\t\tFills:    "%s"\r\n\t\t\t}\r\n' % (v + 1, tr, ac, fi)
        t += "\t\t}\r\n"
    t += "\t}\r\n}\r\n"
    open(out, "w", newline="").write(t); print(out, "tempo", tempo / 10.0, "patterns", npat)
main()
