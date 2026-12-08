#!/usr/bin/env python3
"""Calibration sweep presets (wip967, piece 1).

Makes one .mtpreset per swept knob. All 8 drums are the same neutral sound and ONLY the swept knob differs
from drum 1 to drum 8. Patterns a..h are CHAINED and each plays ONE hit of ONE drum on step 1:
pattern a = drum 1, b = drum 2 ... h = drum 8, so one "Export Pattern To Audio File" of the chain from
pattern a gives 8 windows of WINDOW seconds, one hit each (window k = drum k+1).

Also writes, for each preset, NAME.params = the 21 normalised engine parameters (+ pan) of the 8 drums
(a port of the web page's .mtpreset import, plain float maths) for tests/host/sweep_render.c, and manifest.json.

usage: sweep_gen.py [outdir=sweep_out] [--tempo 40]
"""
import json, math, os, sys

KEYS = ["OscWave", "OscFreq", "OscAtk", "OscDcy", "ModMode", "ModRate", "ModAmt", "NFilMod", "NFilFrq", "NFilQ",
        "NEnvMod", "NEnvAtk", "NEnvDcy", "Mix", "DistAmt", "EQFreq", "EQGain", "Level", "OscVel", "NVel", "ModVel"]

# neutral drum, Microtonic units (Hz, ms, %, dB). Mix: 100 = oscillator only, 0 = noise only (as the .mtpreset import: Rostoma kick = Mix 96)
BASE = dict(OscWave="Sine", OscFreq=200, OscAtk=0, OscDcy=400, ModMode="Decay", ModRate=100, ModAmt=0,
            NFilMod="LP", NFilFrq=2000, NFilQ=1, NEnvMod="Exp", NEnvAtk=0, NEnvDcy=300, Mix=100, DistAmt=0,
            EQFreq=1000, EQGain=0, Level=0, OscVel=0, NVel=0, ModVel=0)
NOISE = dict(Mix=0, NFilMod="LP", NFilFrq=4000, NFilQ=1, NEnvDcy=400)     # noise only (osc silent)

# wip993: voices 5, 7 and 8 of factory preset 08 (his Microtonic units, from tnp_to_mtpreset.py), used by the ablation sweeps
V8 = dict(OscWave="Triangle", OscFreq=20.0, OscAtk=545.1998, OscDcy=8480.1722, ModMode="Decay", ModRate=10.0, ModAmt=-96.0, NFilMod="HP", NFilFrq=20.0, NFilQ=1.3278,
          NEnvMod="Mod", NEnvAtk=3110.105, NEnvDcy=10000.0, Mix=47.8, DistAmt=0.0, EQFreq=426.4289, EQGain=40.0, Level=-20.3032, OscVel=28.7022, NVel=27.3259, ModVel=0.0)
V5 = dict(OscWave="Triangle", OscFreq=280.9411, OscAtk=0.2722, OscDcy=56.4673, ModMode="Decay", ModRate=48.1687, ModAmt=71.2145, NFilMod="HP", NFilFrq=3688.5648, NFilQ=0.3665,
          NEnvMod="Lin", NEnvAtk=0.2068, NEnvDcy=44.2828, Mix=65.7, DistAmt=30.9773, EQFreq=954.4794, EQGain=12.3079, Level=10.0, OscVel=54.4594, NVel=53.7636, ModVel=16.3699)
V7 = dict(OscWave="Saw", OscFreq=1467.361, OscAtk=0.0024, OscDcy=91.923, ModMode="Sine", ModRate=1877.0428, ModAmt=24.6757, NFilMod="HP", NFilFrq=1290.1588, NFilQ=0.2653,
          NEnvMod="Exp", NEnvAtk=0.101, NEnvDcy=39.2276, Mix=47.4, DistAmt=10.7027, EQFreq=6884.9917, EQGain=23.9792, Level=-7.9568, OscVel=65.1774, NVel=40.0397, ModVel=35.938)

# name: (base overrides, swept key, 8 values or a list of 8 override dicts)
SWEEPS = {
 "osc_freq":   (dict(OscDcy=600),                       "OscFreq", [40, 80, 160, 320, 640, 1280, 2560, 5120]),
 "osc_decay":  (dict(),                                 "OscDcy",  [20, 50, 120, 300, 700, 1500, 2500, 3500]),
 "osc_attack": (dict(OscDcy=600),                       "OscAtk",  [0, 0.3, 1, 3, 10, 30, 100, 300]),
 "osc_wave":   (dict(OscDcy=600), None, [dict(OscWave=w, OscFreq=f) for f in (100, 1000) for w in ("Sine", "Triangle", "Saw")] + [dict(OscWave="Saw", OscFreq=3000), dict(OscWave="Triangle", OscFreq=3000)]),
 "mod_amt":    (dict(OscDcy=600, ModRate=100),          "ModAmt",  [-96, -48, -12, 0, 12, 24, 48, 96]),
 "mod_rate_decay": (dict(OscDcy=800, ModAmt=48),        "ModRate", [5, 10, 25, 60, 150, 400, 1000, 3000]),
 "mod_rate_sine":  (dict(OscDcy=800, ModAmt=24, ModMode="Sine"), "ModRate", [2, 5, 10, 25, 50, 100, 250, 1000]),
 "mod_rate_noise": (dict(OscDcy=800, ModAmt=24, ModMode="Noise"), "ModRate", [10, 30, 100, 300, 1000, 3000, 10000, 20000]),
 "nfil_freq_lp": (dict(NOISE, NFilMod="LP"),            "NFilFrq", [50, 120, 300, 700, 1500, 3500, 8000, 16000]),
 "nfil_freq_bp": (dict(NOISE, NFilMod="BP", NFilQ=3),   "NFilFrq", [50, 120, 300, 700, 1500, 3500, 8000, 16000]),
 "nfil_freq_hp": (dict(NOISE, NFilMod="HP"),            "NFilFrq", [50, 120, 300, 700, 1500, 3500, 8000, 16000]),
 "nfil_q":     (dict(NOISE, NFilMod="BP", NFilFrq=1000), "NFilQ",  [0.3, 0.7, 1.5, 4, 10, 30, 100, 500]),
 "nenv_decay_exp": (dict(NOISE),                        "NEnvDcy", [10, 30, 80, 200, 500, 1000, 2000, 3500]),
 "nenv_decay_lin": (dict(NOISE, NEnvMod="Lin"),         "NEnvDcy", [10, 30, 80, 200, 500, 1000, 2000, 3500]),
 "nenv_attack": (dict(NOISE, NEnvDcy=800),              "NEnvAtk", [0, 0.5, 2, 8, 30, 100, 300, 1000]),
 # wip976: the third envelope mode's real spelling in a .mtpreset is unknown (Microtonic falls back to Exp for a name it does not know): 4 candidates x 2 decays; the ones that sound different from Exp are the real name
 "nenv_mode":  (dict(NOISE), None, [dict(NEnvMod=("Lin" if n == "Linear" else "Mod"), NEnvName=n, NEnvDcy=d) for d in (300, 1000) for n in ("Modulated", "Mod", "Ring", "Linear")]),
 "mix":        (dict(NOISE, NFilFrq=4000, NEnvDcy=400, OscDcy=400), "Mix", [0, 15, 30, 45, 60, 75, 90, 100]),
 "dist":       (dict(OscFreq=100, OscDcy=500),          "DistAmt", [0, 5, 10, 20, 40, 60, 80, 100]),
 "eq_freq":    (dict(NOISE, NFilFrq=20000, NFilQ=0.1, EQGain=20, Level=-12), "EQFreq", [60, 150, 400, 1000, 2500, 5000, 9000, 14000]),
 "eq_gain":    (dict(NOISE, NFilFrq=20000, NFilQ=0.1, EQFreq=1000, Level=-12), "EQGain", [-40, -24, -12, -6, 6, 12, 24, 40]),
 "level":      (dict(),                                 "Level",   [-40, -24, -12, -6, 0, 3, 6, 8]),
 "vel_osc_normal":   (dict(),                           "OscVel",  [0, 25, 50, 75, 100, 125, 150, 200]),      # wip972: 22-25, velocity amount 0-200 %
 "vel_osc_accent":   (dict(),                           "OscVel",  [0, 25, 50, 75, 100, 125, 150, 200]),
 "vel_noise_normal": (dict(NOISE),                      "NVel",    [0, 25, 50, 75, 100, 125, 150, 200]),
 "vel_noise_accent": (dict(NOISE),                      "NVel",    [0, 25, 50, 75, 100, 125, 150, 200]),
 "nenv_mod":   (dict(NOISE, NEnvMod="Mod"),             "NEnvDcy", [10, 30, 80, 200, 500, 1000, 2000, 3500]),
 "nenv_mod_atk": (dict(NOISE, NEnvMod="Mod", NEnvDcy=1000), "NEnvAtk", [0.3, 1, 3, 10, 30, 100, 300, 1000]),     # wip979: Mod with an attack (in the 26 sweep the attack was 0 and Mod sounded exactly like Exp)     # wip978: the third noise envelope, native file format
 # wip980: ONE BIG BATCH (his rule: many presets per trip, no guessing). 28-32 = the Mod noise envelope from every side
 "nenv_mod_atk_300": (dict(NOISE, NEnvMod="Mod", NEnvDcy=300, Level=-6), "NEnvAtk", [0.3, 1, 3, 10, 30, 100, 200, 300]),
 "nenv_mod_dcy_atk10":  (dict(NOISE, NEnvMod="Mod", NEnvAtk=10, Level=-6),  "NEnvDcy", [10, 30, 80, 200, 500, 1000, 2000, 3500]),
 "nenv_mod_dcy_atk100": (dict(NOISE, NEnvMod="Mod", NEnvAtk=100, Level=-6), "NEnvDcy", [150, 300, 500, 800, 1000, 1500, 2500, 3500]),
 "nenv_mod_mix":   (dict(NEnvMod="Mod", NEnvAtk=10, NEnvDcy=1000, OscDcy=1000, NFilMod="LP", NFilFrq=4000, Level=-6), "Mix", [0, 15, 30, 45, 60, 75, 90, 100]),
 "nenv_mod_filters": (dict(NOISE, NEnvMod="Mod", NEnvAtk=30, NEnvDcy=1000, Level=-6), None, [dict(NFilMod=m, NFilFrq=f, NFilQ=q) for m, f, q in (("LP", 500, 1), ("LP", 4000, 1), ("LP", 16000, 1), ("BP", 1000, 3), ("BP", 4000, 3), ("HP", 1000, 1), ("HP", 4000, 1), ("LP", 4000, 10))]),
 # 33-35 = attack checks (Linear attack; long osc / noise attack for the curve fit)
 "nenv_lin_atk":   (dict(NOISE, NEnvMod="Lin", NEnvDcy=1000), "NEnvAtk", [0.3, 1, 3, 10, 30, 100, 300, 1000]),
 "osc_atk_long":   (dict(OscDcy=3500), "OscAtk", [30, 60, 100, 200, 300, 500, 1000, 2000]),
 "nenv_exp_atk_long": (dict(NOISE, NEnvDcy=3500), "NEnvAtk", [30, 60, 100, 200, 300, 500, 1000, 2000]),
 # 36-37 = velocity amount of the pitch modulation (normal and accented hit)
 "vel_mod_normal": (dict(OscDcy=600, ModAmt=48), "ModVel", [0, 25, 50, 75, 100, 125, 150, 200]),
 "vel_mod_accent": (dict(OscDcy=600, ModAmt=48), "ModVel", [0, 25, 50, 75, 100, 125, 150, 200]),
 # wip981: 38-39 = random (Noise) pitch mod, long tail so the statistics converge (one-pole / interpolated / 2-pole decision), and its amount
 "mod_noise_long": (dict(OscDcy=4000, ModAmt=12, ModMode="Noise", Level=-6), "ModRate", [5, 10, 30, 100, 300, 1000, 3000, 10000]),
 "mod_noise_amt":  (dict(OscDcy=4000, ModRate=100, ModMode="Noise", Level=-6), "ModAmt", [3, 6, 12, 24, 36, 48, 72, 96]),
 # wip986: 40 = noise filter at VERY LOW Q (0.1; sweep 12 stopped at 0.3) for LP / BP / HP and two cutoffs; 41 = distortion 60 % at different oscillator pitches (the sub-bass / DC part)
 "nfil_q_low":  (dict(NOISE, Level=-6), None, [dict(NFilMod=m, NFilFrq=f, NFilQ=q) for m, f, q in (("LP", 500, 0.1), ("LP", 4000, 0.1), ("LP", 16000, 0.1), ("BP", 1000, 0.1), ("BP", 4000, 0.1), ("HP", 1000, 0.1), ("HP", 4000, 0.1), ("LP", 4000, 0.2))]),
 "dist_osc":    (dict(OscDcy=500, DistAmt=60, Level=-6), "OscFreq", [40, 80, 160, 320, 640, 1280, 2560, 5120]),
 "eq_gain_osc":   (dict(OscWave="Saw", OscFreq=300, OscDcy=500, Level=-12, EQFreq=1000), "EQGain", [-38, -24, -12, 0, 6, 12, 24, 40]),
 "eq_gain_noise": (dict(NOISE, NFilFrq=4000, NFilQ=1, NEnvDcy=500, Level=-12, EQFreq=1000), "EQGain", [-38, -24, -12, 0, 6, 12, 24, 40]),
 "eq_gain_both":  (dict(OscWave="Saw", OscFreq=300, OscDcy=500, Mix=50, NFilMod="LP", NFilFrq=4000, NFilQ=1, NEnvDcy=500, Level=-12, EQFreq=1000), "EQGain", [-38, -24, -12, 0, 6, 12, 24, 40]),
 "eq_gain_low":   (dict(OscWave="Saw", OscFreq=300, OscDcy=500, Mix=50, NFilMod="LP", NFilFrq=4000, NFilQ=1, NEnvDcy=500, Level=-12, EQFreq=430), "EQGain", [-38, -24, -12, 0, 6, 12, 24, 40]),
 "dist_mix":      (dict(OscFreq=73, OscDcy=500, Mix=70, NFilMod="LP", NFilFrq=780, NFilQ=1.2, NEnvDcy=180, Level=-6), "DistAmt", [0, 10, 20, 30, 41, 60, 80, 100]),
 "level_hi":      (dict(OscFreq=200, OscDcy=500, Mix=50, NFilMod="LP", NFilFrq=4000, NFilQ=1, NEnvDcy=500), "Level", [0, 4, 6, 8, 9, 10, dict(Level=10, Mix=0), dict(Level=10, Mix=100)]),
# wip992 (batch 11): THE BOOST-VOICE HUNT. 8 drums, ALL with EQ +40 dB @ 426 Hz (as voice 8 of preset 08), drum k = drum 1 + ONE more feature of that voice.
 # 1 baseline (saw 300 Hz + LP noise 4000, Level -12, velocity amounts 0), 2 = OscVel 29 / NVel 27 (normal hit), 3 = same, ACCENTED hit, 4 = Level -20,
 # 5 = HP noise 3688 Hz Q 0.37, 6 = distortion 31, 7 = triangle 20 Hz decay 8.5 s, 8 = noise envelope Mod, attack 3110 ms, decay 10000 ms.
 # The drum whose loud level differs from drum 1 (ours minus Microtonic) by about 9 dB is the cause of the 7.5 .. 10.3 dB gap of voices 5 / 7 / 8 of 08.
 "eq40_features": (dict(OscWave="Saw", OscFreq=300, OscDcy=500, Mix=50, NFilMod="LP", NFilFrq=4000, NFilQ=1, NEnvDcy=500, Level=-12, EQFreq=426, EQGain=40), None,
                    [dict(), dict(OscVel=29, NVel=27), dict(OscVel=29, NVel=27), dict(Level=-20), dict(NFilMod="HP", NFilFrq=3688, NFilQ=0.37), dict(DistAmt=31),
                     dict(OscWave="Triangle", OscFreq=20, OscDcy=8500), dict(NEnvMod="Mod", NEnvAtk=3110, NEnvDcy=10000)]),
 # wip993 (batch 12): FOUR presets in ONE trip. 49 = what rings after a strong EQ boost (batch 11 drum 1 had a 412 Hz tail of -6 dB / s that no other drum had),
 # 50 = voice 8 of preset 08 taken apart (drum 1 = the real voice, every other drum = it without one feature), 51 = voices 5 and 7 of 08 the same way,
 # 52 = distortion x EQ grid (the EQ now comes after the distortion).
 "eq_ring":  (dict(OscWave="Saw", OscFreq=300, OscDcy=500, Mix=50, NFilMod="LP", NFilFrq=4000, NFilQ=1, NEnvDcy=500, Level=-12, EQFreq=426, EQGain=40), None,
              [dict(), dict(Level=-24), dict(Level=-36), dict(Level=0), dict(EQGain=24), dict(EQGain=12), dict(EQFreq=2000), dict()]),
 "v8_ablation": (V8, None, [dict(), dict(EQGain=0), dict(OscAtk=0), dict(ModAmt=0), dict(NFilMod="LP", NFilFrq=4000, NFilQ=1), dict(Mix=0), dict(Mix=100), dict(NEnvMod="Exp")]),
 "v5v7_ablation": (V5, None, [dict(), dict(EQGain=0), dict(NEnvMod="Exp"), dict(Level=0), dict(V7), dict(V7, EQGain=0), dict(V7, DistAmt=0), dict(V7, NFilMod="LP", NFilFrq=4000, NFilQ=1)]),
 "dist_eq_order": (dict(OscFreq=100, OscDcy=500, Mix=70, NFilMod="LP", NFilFrq=780, NFilQ=1.2, NEnvDcy=180, Level=-6, EQFreq=426, EQGain=40), None,
              [dict(DistAmt=10), dict(DistAmt=60), dict(DistAmt=100), dict(DistAmt=31, EQGain=12), dict(DistAmt=31, EQGain=24), dict(DistAmt=31, EQFreq=695, EQGain=-17), dict(DistAmt=60, EQFreq=10100, EQGain=-38), dict(DistAmt=31, EQGain=0)]),
}
NATIVE = {"nenv_mod", "nenv_mod_atk", "nenv_mod_atk_300", "nenv_mod_dcy_atk10", "nenv_mod_dcy_atk100", "nenv_mod_mix", "nenv_mod_filters", "nenv_lin_atk", "osc_atk_long", "nenv_exp_atk_long", "vel_mod_normal", "vel_mod_accent",
          "mod_amt", "mod_rate_decay", "mod_rate_sine", "mod_rate_noise", "mod_noise_long", "mod_noise_amt", "dist", "nfil_q_low", "dist_osc", "eq_freq", "eq_gain", "eq_gain_osc", "eq_gain_noise", "eq_gain_both", "eq_gain_low", "dist_mix", "level_hi", "eq40_features", "eq_ring", "v8_ablation", "v5v7_ablation", "dist_eq_order"}   # wip978: written in Microtonic's OWN file format (MicrotonicPresetV3 with colons, quotes and units), as his saved file: 'NEnvMod: "Mod"' is the real third mode
ACCENT_DRUMS = {"eq40_features": {2}}      # wip992: only these drums (0-based) play an ACCENTED hit inside a mixed preset
ACCENT = {"vel_osc_accent", "vel_noise_accent", "vel_mod_accent"}      # these presets play an ACCENTED hit (Accents row '#'), rendered at velocity 127


def clamp01(x): return 0.0 if x < 0 else 1.0 if x > 1 else x
def hz_p(hz): return clamp01(math.log(hz / 20.0) / math.log(1000.0))
def dec_p(ms): return clamp01((math.log10(ms / 1000.0) + 2.0) / 3.0)
def atk_p(ms):
    if ms <= 0: return 0.0
    sec, lo, hi = ms / 1000.0, 0.0, 1.0
    for _ in range(40):
        m = (lo + hi) / 2
        probe = 0 if m == 0 else m * 10 ** ((12 * m - 7) / 5)
        if probe < sec: lo = m
        else: hi = m
    return clamp01((lo + hi) / 2)
def lvl_p(db):
    lo, hi = 0.0001, 1.0
    for _ in range(60):
        m = (lo + hi) / 2
        if 60 * m - 49 - 1 / m < db: lo = m
        else: hi = m
    return clamp01((lo + hi) / 2)


def params(d):
    """21 normalised engine parameters of one drum (Microtonic units -> 0..1), same as the web page import"""
    P = [0.0] * 21
    P[0] = {"Sine": 0, "Triangle": .5, "Saw": 1}[d["OscWave"]]
    P[1] = hz_p(d["OscFreq"]); P[2] = atk_p(d["OscAtk"]); P[3] = dec_p(d["OscDcy"])
    P[4] = {"Decay": 0, "Sine": .5, "Noise": 1}[d["ModMode"]]
    r = d["ModRate"]
    P[5] = dec_p(r) if d["ModMode"] == "Decay" else clamp01(r / 2000.0) if d["ModMode"] == "Sine" else hz_p(r)
    P[6] = clamp01(d["ModAmt"] / 192.0 + 0.5)
    P[7] = {"LP": 0, "BP": .5, "HP": 1}[d["NFilMod"]]
    P[8] = hz_p(d["NFilFrq"]); P[9] = clamp01(math.log10(d["NFilQ"] / 0.1) / 5.0)
    P[10] = {"Exp": 0, "Lin": .5, "Mod": 1}[d["NEnvMod"]]
    k = 1.0   # wip976: NO x1.5 for Lin: the web import scales only when NEnvMod comes BEFORE NEnvAtk / NEnvDcy in the file, and in a real (alphabetical) file it comes after
    P[11] = atk_p(d["NEnvAtk"] * k); P[12] = dec_p(d["NEnvDcy"] * k)
    P[13] = clamp01(1 - d["Mix"] / 100.0); P[14] = clamp01(d["DistAmt"] / 100.0)
    P[15] = hz_p(d["EQFreq"]); P[16] = clamp01((d["EQGain"] + 40) / 80.0); P[17] = lvl_p(d["Level"])
    P[18] = clamp01(d["OscVel"] / 200.0); P[19] = clamp01(d["NVel"] / 200.0); P[20] = clamp01(d["ModVel"] / 200.0)
    return P


def drum_text(i, d):
    f = lambda v: v if isinstance(v, str) else repr(float(v)) if not float(v).is_integer() else str(int(v))
    rows = [("DistAmt", d["DistAmt"]), ("EQFreq", d["EQFreq"]), ("EQGain", d["EQGain"]), ("Level", d["Level"]),
            ("Mix", d["Mix"]), ("ModAmt", d["ModAmt"]), ("ModMode", d["ModMode"]), ("ModRate", d["ModRate"]),
            ("ModVel", d["ModVel"]), ("NEnvAtk", d["NEnvAtk"]), ("NEnvDcy", d["NEnvDcy"]), ("NEnvMod", d.get("NEnvName") or {"Lin": "Linear"}.get(d["NEnvMod"], d["NEnvMod"])),
            ("NFilFrq", d["NFilFrq"]), ("NFilMod", d["NFilMod"]), ("NFilQ", d["NFilQ"]), ("NStereo", "Off"),
            ("NVel", d["NVel"]), ("Name", '"SW %d"' % i), ("OscAtk", d["OscAtk"]), ("OscDcy", d["OscDcy"]),
            ("OscFreq", d["OscFreq"]), ("OscVel", d["OscVel"]), ("OscWave", d["OscWave"]), ("Output", "A"), ("Pan", 0)]
    return "\t\t%d: {\r\n" % i + "".join("\t\t\t%s = %s\r\n" % (k, f(v)) for k, v in rows) + "\t\t}\r\n"


def mtpreset(name, drums, tempo, accent=False):
    t = "MicroTonicPresetV3: {\r\n\tFillRate = 4\r\n\tMastVol = 0\r\n\tName = \"%s\"\r\n\tPattern = a\r\n\tStepRate = 1/16\r\n\tSwing = 0\r\n\tTempo = %d\r\n" % (name, tempo)
    t += "\tMutes: { Off, Off, Off, Off, Off, Off, Off, Off }\r\n\tDrumPatches: {\r\n"
    t += "".join(drum_text(i + 1, d) for i, d in enumerate(drums)) + "\t}\r\n\tPatterns: {\r\n"
    for pi, letter in enumerate("abcdefghijkl"):
        t += "\t\t%s: {\r\n\t\t\tChained = %s\r\n\t\t\tLength = 16\r\n" % (letter, "true" if pi < 7 else "false")
        for v in range(8):
            on = (pi == v)
            t += "\t\t\t%d: {\r\n\t\t\t\tAccents = %s\r\n\t\t\t\tFills = %s\r\n\t\t\t\tTriggers = %s\r\n\t\t\t}\r\n" % (
                v + 1, ("#" + "-" * 15) if (on and accent) else "-" * 16, "-" * 16, ("#" + "-" * 15) if on else "-" * 16)
        t += "\t\t}\r\n"
    return t + "\t}\r\n}\r\n"


def mtpreset_native(name, drums, tempo, accent_all=False, accent_set=()):
    """Microtonic's own text format (as its saved files): MicrotonicPresetV3, 'Key: "value unit"'."""
    q = lambda v, u: '"%s %s"' % (repr(float(v)), u)
    def dt(i, d):
        rows = [("Name", '"SW %d"' % i), ("Modified", "true"), ("OscWave", '"%s"' % d["OscWave"]), ("OscFreq", q(d["OscFreq"], "Hz")),
                ("OscAtk", q(d["OscAtk"], "ms")), ("OscDcy", q(d["OscDcy"], "ms")), ("ModMode", '"%s"' % d["ModMode"]),
                ("ModRate", q(d["ModRate"], "ms" if d["ModMode"] == "Decay" else "Hz")), ("ModAmt", q(d["ModAmt"], "sm")),
                ("NFilMod", '"%s"' % d["NFilMod"]), ("NFilFrq", q(d["NFilFrq"], "Hz")), ("NFilQ", '"%r"' % float(d["NFilQ"])),
                ("NStereo", '"Off"'), ("NEnvMod", '"%s"' % {"Lin": "Linear"}.get(d["NEnvMod"], d["NEnvMod"])), ("NEnvAtk", q(d["NEnvAtk"], "ms")), ("NEnvDcy", q(d["NEnvDcy"], "ms")),
                ("Mix", '"%.1f / %.1f"' % (d["Mix"], 100.0 - d["Mix"])), ("DistAmt", '"%r"' % float(d["DistAmt"])),
                ("EQFreq", q(d["EQFreq"], "Hz")), ("EQGain", q(d["EQGain"], "dB")), ("Level", q(d["Level"], "dB")), ("Pan", '"0.0"'),
                ("Output", '"A"'), ("Choke", '"Off"'), ("OscVel", '"%r%%"' % float(d["OscVel"])), ("NVel", '"%r%%"' % float(d["NVel"])),
                ("ModVel", '"%r%%"' % float(d["ModVel"]))]
        return '\t\t"%d": {\r\n' % i + "".join("\t\t\t%s: %s\r\n" % kv for kv in rows) + "\t\t}\r\n"
    t = 'MicrotonicPresetV3: {\r\n\tTempo: "%d.0 bpm"\r\n\tPattern: "a"\r\n\tStepRate: "1/16"\r\n\tSwing: "0.0%%"\r\n\tFillRate: "4.0x"\r\n\tMastVol: "0.0 dB"\r\n' % tempo
    t += '\tMutes: { "Off", "Off", "Off", "Off", "Off", "Off", "Off", "Off" }\r\n\tDrumPatches: {\r\n' + "".join(dt(i + 1, d) for i, d in enumerate(drums)) + "\t}\r\n\tPatterns: {\r\n"
    for pi, letter in enumerate("abcdefghijkl"):
        t += "\t\t%s: {\r\n\t\t\tLength: 16\r\n\t\t\tChained: %s\r\n" % (letter, "true" if pi < 7 else "false")
        for v in range(8):
            on = (pi == v)
            accent = accent_all or (v in accent_set)
            t += '\t\t\t"%d": {\r\n\t\t\t\tTriggers: "%s"\r\n\t\t\t\tAccents:  "%s"\r\n\t\t\t\tFills:    "%s"\r\n\t\t\t}\r\n' % (
                v + 1, ("#" + "-" * 15) if on else "-" * 16, ("#" + "-" * 15) if (on and accent) else "-" * 16, "-" * 16)
        t += "\t\t}\r\n"
    return t + "\t}\r\n}\r\n"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    out = args[0] if args else "sweep_out"
    tempo = int(sys.argv[sys.argv.index("--tempo") + 1]) if "--tempo" in sys.argv else 40
    window = 240.0 / tempo                      # 16 steps of 1/16 = 4 beats
    os.makedirs(out, exist_ok=True)
    man = dict(tempo=tempo, window=window, presets={})
    for n, (over, key, vals) in SWEEPS.items():
        drums = []
        for v in vals:
            d = dict(BASE); d.update(over)
            if key and isinstance(v, dict): d.update(v)
            elif key: d[key] = v
            else: d.update(v)
            drums.append(d)
        name = "SWEEP %s (%d)" % (n, tempo)
        fn = "%02d_%s" % (len(man["presets"]) + 1, n)
        open(os.path.join(out, "%s (%d).mtpreset" % (fn, tempo)), "w", newline="").write(mtpreset_native(name, drums, tempo, n in ACCENT, ACCENT_DRUMS.get(n, ())) if n in NATIVE else mtpreset(name, drums, tempo, n in ACCENT))
        with open(os.path.join(out, fn + ".params"), "w") as f:
            for d in drums: f.write(" ".join("%.9f" % x for x in params(d)) + " 0\n")
        man["presets"][fn] = dict(accent=(n in ACCENT), accent_drums=sorted(ACCENT_DRUMS.get(n, ())), knob=key or "modes", values=vals if key else [{k: v for k, v in x.items()} for x in vals])
    json.dump(man, open(os.path.join(out, "manifest.json"), "w"), indent=1)
    print("wrote %d presets to %s (tempo %d, one window = %.2f s, 8 windows = %.1f s)" % (len(SWEEPS), out, tempo, window, 8 * window))


if __name__ == "__main__":
    main()
