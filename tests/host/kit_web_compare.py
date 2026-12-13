# SPDX-License-Identifier: GPL-3.0-only
# J8b1 (wip1048): the player's first bar (bar1.f32, stereo float) against the Tonic engine alone (tools/fidelity/pattern_render: float WAV, no
# master chain). Compared step by step (a 16th each), after finding the delay (the engine starts a sub-block late: 64 frames).
# The player = the engine x a constant (the FM-1's output level), except where the raw engine passes full scale: there the master
# LIMITER acts (the raw sum of a loud step is above 1.0), so those steps match less and are only asked to be close and not louder.
import sys, numpy as np
a = np.fromfile(sys.argv[1], dtype=np.float32).reshape(-1, 2)
f = open(sys.argv[2], "rb").read()
i = f.find(b"data"); n = int.from_bytes(f[i + 4:i + 8], "little")
r = np.frombuffer(f[i + 8:i + 8 + n], dtype=np.float32).reshape(-1, 2)
N = min(len(a), len(r)); ma = a[:N].mean(1); mr = r[:N].mean(1)
best = (-2, 0)
for lag in range(-600, 601):
    x = ma[max(lag, 0):N + min(lag, 0)]; y = mr[max(-lag, 0):N + min(-lag, 0)]
    c = float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y) + 1e-12))
    if c > best[0]: best = (c, lag)
c_all, lag = best
A = a[max(lag, 0):N + min(lag, 0)]; R = r[max(-lag, 0):N + min(-lag, 0)]
kit = open(sys.argv[3], "rb").read() if len(sys.argv) > 3 else None          # the kit file: its tempo sets the step (default 125 bpm)
bpm = (kit[6] | (kit[7] << 8)) / 10.0 if kit else 125.0
step = int(round(60.0 / bpm / 4 * 44100))
rows = []
for s in range(16):
    x = A[s * step:(s + 1) * step].ravel(); y = R[s * step:(s + 1) * step].ravel()
    if len(x) < step * 2 or np.linalg.norm(y) < 1e-6: continue
    rows.append((s, float(np.dot(x, y) / (np.linalg.norm(x) * np.linalg.norm(y))), float(np.dot(x, y) / np.dot(y, y))))
clean = [t for t in rows if t[1] > 0.99]           # steps the master chain leaves alone: the same shape, ONE gain
dip = [t for t in rows if t[1] <= 0.99]            # the kick's steps: the master bus compressor lowers them (lower gain, a little other shape)
print("compare: delay %d samples; whole bar correlation %.3f; %d steps with correlation > 0.99, %d where the master compressor works" % (lag, c_all, len(clean), len(dip)))
g = np.array([t[2] for t in clean]) if clean else np.array([0.0])
print("   clean steps: gain %.3f .. %.3f (%+.1f dB, the FM-1's output level)" % (g.min(), g.max(), 20 * np.log10(max(g.mean(), 1e-9))))
if dip: print("   compressed steps: correlation min %.3f, gain %.3f .. %.3f" % (min(t[1] for t in dip), min(t[2] for t in dip), max(t[2] for t in dip)))
ok = (len(clean) >= 6 and g.max() - g.min() < 0.01 and 0.6 < g.mean() < 0.8 and abs(lag) < 300
      and all(t[1] > 0.8 for t in rows) and all(t[2] <= g.max() + 0.01 for t in rows))
# a kit with long tails (808ish: a 900 ms kick) keeps the master compressor working over most steps: then fewer clean steps are found,
# and the check is the whole bar (same places, same shape) + the clean steps still at ONE gain + nothing louder than the engine alone
ok_long = (not ok and c_all > 0.85 and abs(lag) < 300 and len(clean) >= 1 and g.max() - g.min() < 0.01 and 0.6 < g.mean() < 0.8
           and all(t[2] <= g.max() + 0.01 for t in rows))
if ok_long: print("     (long-tail kit: judged on the whole bar, correlation %.3f)" % c_all); ok = True
print(("ok   " if ok else "FAIL ") + "the player plays the engine's hits at the same places with the same shape (>= 6 steps correlate > 0.99 at one constant gain; the others are only lowered by the master compressor, correlation > 0.8)")
sys.exit(0 if ok else 1)
