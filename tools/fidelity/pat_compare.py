#!/usr/bin/env python3
"""pat_compare.py MT.wav OURS.wav tempo_bpm [steps=16]  (wip987) - one bar of a pattern: Microtonic export vs FM1 Tonic render.
Prints peak / RMS (L, R, mid, side), RMS per 16th step, 1/2-octave spectrum, onset times (swing check)."""
import sys, numpy as np
sys.path.insert(0, 'tools/fidelity')
from sweep_compare import read_wav, SR
def ld(fn):
    w = read_wav(fn); w = np.asarray(w, float)
    return w if w.ndim == 2 else np.stack([w, w], 1)
def db(x): return 20 * np.log10(max(x, 1e-9))
mt, ou = ld(sys.argv[1]), ld(sys.argv[2]); tempo = float(sys.argv[3]); ns = int(sys.argv[4]) if len(sys.argv) > 4 else 16
n = min(len(mt), len(ou)); mt, ou = mt[:n], ou[:n]
ou = np.clip(ou, -1.0, 1.0)   # wip995: Microtonic hard clips its export at 0 dBFS, so ours is clipped the same way before comparing
print('frames MT %d ours %d' % (len(mt), len(ou)))
for nm, w in (('MT  ', mt), ('ours', ou)):
    r = lambda x: db(np.sqrt((x ** 2).mean()))
    print('%s peak %.1f dB  RMS L %.1f R %.1f  mid %.1f side %.1f' % (nm, db(abs(w).max()), r(w[:, 0]), r(w[:, 1]), r((w[:, 0] + w[:, 1]) / 2), r((w[:, 0] - w[:, 1]) / 2)))
step = 60 / tempo / 4 * SR
print('RMS per step (dB)  step: MT / ours / d')
for s in range(ns):
    a, b = int(s * step), int((s + 1) * step)
    m, o = db(np.sqrt((mt[a:b] ** 2).mean())), db(np.sqrt((ou[a:b] ** 2).mean()))
    print('%2d  %6.1f %6.1f %+5.1f' % (s + 1, m, o, o - m))
ed = [40 * 2 ** (i / 2) for i in range(19)]
def spec(w):
    x = (w[:, 0] + w[:, 1]) / 2; S = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2; f = np.fft.rfftfreq(len(x), 1 / SR)
    return [10 * np.log10(S[(f >= a) & (f < b)].mean() + 1e-20) for a, b in zip(ed[:-1], ed[1:])]
sm, so = spec(mt), spec(ou)
print('band Hz  ' + ' '.join('%5.0f' % a for a in ed[:-1]))
print('MT       ' + ' '.join('%5.0f' % x for x in sm)); print('ours     ' + ' '.join('%5.0f' % x for x in so))
print('d        ' + ' '.join('%+5.0f' % (o - m) for m, o in zip(sm, so)))
# onsets: first sample above a threshold in each step window of the envelope (1 ms frames)
def onsets(w):
    e = np.abs((w[:, 0] + w[:, 1]) / 2); fr = int(0.001 * SR); e = np.array([e[i:i + fr].max() for i in range(0, len(e) - fr, fr)])
    out = []
    for i in range(1, len(e)):
        if e[i] > 0.02 * e.max() and e[i] > 2.5 * e[i - 1] + 1e-3: out.append(i)
    return out
om, oo = onsets(mt), onsets(ou)
print('onsets ms MT  :', om[:24]); print('onsets ms ours:', oo[:24])
