#!/usr/bin/env python3
"""Compare a Microtonic export of a sweep preset with the FM1 Tonic render of the same preset (wip967, piece 1).

usage:  sweep_compare.py REF.wav OURS.wav WINDOW_SECONDS [knob-name] [--csv out.csv]
  REF.wav  = Microtonic "Export Pattern To Audio File" of the chain a..h (16/24/32-bit, 44100 Hz)
  OURS.wav = tests/host/sweep_render of the same preset
  window k (k = 0..7) = drum k+1. Both files are cut the same way: window start + each side's own onset.
Per drum it prints: onset, peak, loudness over the first 300 ms, time to fall 40 dB, brightness (spectral
centroid), pitch (strongest line 5-55 ms), and the difference Microtonic -> FM1 Tonic.
Reading the differences: d_loud / d_peak > 0 = FM1 Tonic is LOUDER; t40 x > 1 = FM1 Tonic rings LONGER;
cent x > 1 = FM1 Tonic is BRIGHTER; d_pitch in cents (100 = 1 semitone), > 0 = FM1 Tonic is HIGHER.
"""
import struct, sys, wave
import numpy as np

SR = 44100


def read_wav(fn):
    b = open(fn, "rb").read()
    if b[:4] != b"RIFF" or b[8:12] != b"WAVE": raise SystemExit("%s is not a WAV file" % fn)
    p, fmt, data = 12, None, None
    while p + 8 <= len(b):
        tag, n = b[p:p + 4], struct.unpack("<I", b[p + 4:p + 8])[0]
        if tag == b"fmt ": fmt = struct.unpack("<HHIIHH", b[p + 8:p + 24])
        elif tag == b"data": data = b[p + 8:p + 8 + n]; break
        p += 8 + n + (n & 1)
    if not fmt or data is None: raise SystemExit("%s: no fmt / data chunk" % fn)
    code, ch, sr, _, _, bits = fmt
    if code == 0xFFFE: code = 3 if bits == 32 else 1          # WAVE_FORMAT_EXTENSIBLE: assume float for 32, PCM else
    if sr != SR: raise SystemExit("%s is %d Hz: export at 44100 Hz" % (fn, sr))
    if code == 3 and bits == 32: x = np.frombuffer(data, "<f4").astype(np.float64)
    elif code == 1 and bits == 16: x = np.frombuffer(data, "<i2").astype(np.float64) / 32768
    elif code == 1 and bits == 24:
        a = np.frombuffer(data[: len(data) // 3 * 3], np.uint8).reshape(-1, 3)
        v = a[:, 0].astype(np.int32) | (a[:, 1].astype(np.int32) << 8) | (a[:, 2].astype(np.int32) << 16)
        x = np.where(v >= 1 << 23, v - (1 << 24), v) / float(1 << 23)
    elif code == 1 and bits == 32: x = np.frombuffer(data, "<i4").astype(np.float64) / 2147483648
    else: raise SystemExit("%s: unsupported WAV format (code %d, %d bit)" % (fn, code, bits))
    x = x.reshape(-1, ch)
    return x.mean(1) if ch > 1 else x[:, 0]


def db(v): return 20 * np.log10(max(v, 1e-9))


def metrics(w):
    """w = one window (mono). All times are counted from the onset."""
    a = np.abs(w)
    idx = np.nonzero(a > 3e-4)[0]
    if len(idx) == 0: return None
    o = idx[0]; x = w[o:]
    pk = np.abs(x).max()
    n3 = int(0.3 * SR)
    rms = np.sqrt((x[:n3] ** 2).mean())
    hop = int(0.005 * SR); k = int(0.02 * SR)                       # 20 ms RMS envelope, 5 ms hop
    env = np.array([np.sqrt((x[i:i + k] ** 2).mean()) for i in range(0, max(len(x) - k, 1), hop)])
    ep = env.max(); ip = int(env.argmax())
    below = np.nonzero(env[ip:] < ep * 0.01)[0]                     # -40 dB under the envelope peak
    t40 = (ip + below[0]) * 0.005 if len(below) else (len(env) - 1) * 0.005
    seg = x[: int(0.2 * SR)]; S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)))); f = np.fft.rfftfreq(len(seg), 1 / SR)
    cent = (f * S).sum() / max(S.sum(), 1e-12)
    seg = x[int(0.005 * SR): int(0.055 * SR)]
    if len(seg) > 256:
        S = np.abs(np.fft.rfft(seg * np.hanning(len(seg)), 1 << 16)); f = np.fft.rfftfreq(1 << 16, 1 / SR)
        m = (f > 15) & (f < 20000); f0 = f[m][S[m].argmax()]
    else: f0 = 0.0
    return dict(onset=o / SR * 1000, peak=db(pk), loud=db(rms), t40=t40, cent=cent, f0=f0)


def windows(x, win):
    n = int(round(win * SR))
    return [x[k * n:(k + 1) * n] if (k + 1) * n <= len(x) else np.pad(x[k * n:], (0, max(0, (k + 1) * n - len(x)))) for k in range(8)]


def main():
    a = [s for s in sys.argv[1:] if not s.startswith("--")]
    if len(a) < 3: raise SystemExit(__doc__)
    ref, ours, win = read_wav(a[0]), read_wav(a[1]), float(a[2])
    name = a[3] if len(a) > 3 else ""
    csv = sys.argv[sys.argv.index("--csv") + 1] if "--csv" in sys.argv else None
    wr, wo = windows(ref, win), windows(ours, win)
    print("%s  window %.2f s  (Microtonic %.1f s, FM1 Tonic %.1f s)" % (name, win, len(ref) / SR, len(ours) / SR))
    print("drum | onset ms  mt/ours | peak dB   mt/ours  d | loud dB   mt/ours  d | t40 s   mt/ours  x | cent Hz  mt/ours  x | pitch Hz  mt/ours  d_cents")
    rows = []
    for k in range(8):
        r, o = metrics(wr[k]), metrics(wo[k])
        if r is None or o is None:
            print("  %d  | silent in %s" % (k + 1, "Microtonic" if r is None else "FM1 Tonic")); rows.append([k + 1] + [""] * 15); continue
        cents = 1200 * np.log2(o["f0"] / r["f0"]) if r["f0"] > 0 and o["f0"] > 0 else float("nan")
        print("  %d  | %6.1f %6.1f | %7.1f %7.1f %+5.1f | %7.1f %7.1f %+5.1f | %6.2f %6.2f %5.2f | %7.0f %7.0f %5.2f | %7.1f %7.1f %+6.0f" % (
            k + 1, r["onset"], o["onset"], r["peak"], o["peak"], o["peak"] - r["peak"], r["loud"], o["loud"], o["loud"] - r["loud"],
            r["t40"], o["t40"], o["t40"] / max(r["t40"], 1e-3), r["cent"], o["cent"], o["cent"] / max(r["cent"], 1), r["f0"], o["f0"], cents))
        rows.append([k + 1, r["onset"], o["onset"], r["peak"], o["peak"], r["loud"], o["loud"], r["t40"], o["t40"], r["cent"], o["cent"], r["f0"], o["f0"], o["peak"] - r["peak"], o["loud"] - r["loud"], cents])
    if csv:
        with open(csv, "w") as f:
            f.write("drum,onset_mt,onset_ours,peak_mt,peak_ours,loud_mt,loud_ours,t40_mt,t40_ours,cent_mt,cent_ours,f0_mt,f0_ours,d_peak,d_loud,d_cents\n")
            for r in rows: f.write(",".join(str(v) for v in r) + "\n")


if __name__ == "__main__":
    main()
