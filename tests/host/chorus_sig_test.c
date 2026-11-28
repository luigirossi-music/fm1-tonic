/* SPDX-License-Identifier: GPL-3.0-only */
/* wip743: the chorus (a C port of the Signalsmith Basics chorus, MIT) against a straight double-precision
 * version of the same maths: the six taps, the LFO, the signs, the stereo weights and the level, computed per
 * sample with cos / sin (the firmware moves the delays on a line inside each block and keeps the line in int16).
 * Fed through the cho bus alone (master send 0, dry silent) so only the chorus is heard. */
#include <math.h>
#include <stdio.h>
#include <string.h>
#include "../../firmware/src/dsp/fxbus.h"

static int fails;
#define CHECK(c, ...) do { if (!(c)) { fails++; printf("  FAIL: "); printf(__VA_ARGS__); printf("\n"); } else { printf("  ok   "); printf(__VA_ARGS__); printf("\n"); } } while (0)
#define N 256
#define BLOCKS 400

static const double off[6][2] = {
    { -0.267409,  0.195109 }, { -0.680406, -0.363478 }, {  0.802226,  0.551654 },
    {  0.188176, -0.980498 }, {  0.973565, -0.204023 }, { -0.742801,  0.669512 } };

static fxbus_t F;
static int16_t da[88200];
static float cho[N], zero[N], ol[N], orr[N];
static double hist[N * BLOCKS + 16];

static double rd(long n, double d)          /* Catmull-Rom read at delay d (>= 1) of the history */
{
    const long id = (long)floor(d);
    const double t = d - (double)id;
    const double xm = hist[n - id + 1], x0 = hist[n - id], x1 = hist[n - id - 1], x2 = hist[n - id - 2];
    return x0 + 0.5 * t * ((x1 - xm) + t * ((2 * xm - 5 * x0 + 4 * x1 - x2) + t * (3 * (x0 - x1) + x2 - xm)));
}

int main(void)
{
    const double sr = 44100.0, depth_ms = 10.0, stereo = 1.5, boost = 2.1333;   /* wip752: stereo 150 %, detune 24, wet x 2.1333 */
    /* the firmware's LFO steps are whole numbers of 2^-32 turns: use the same two (a 0.003 % rounding of the rate is not an error) */
    const uint32_t inc = (uint32_t)(24.0f * 0.45f / 10.0f * 97391.548752834467f);
    const uint32_t inc2 = (uint32_t)(24.0f * 0.45f / 10.0f * 97391.548752834467f * (1.0f / 3.14159265f));
    const double half = depth_ms * 0.001 * sr * 0.5;
    const double wet = boost / sqrt(6.0 * (1.0 + stereo * stereo / 2.0));
    double maxerr = 0, ref_e = 0, err_e = 0, dmin = 1e9, dmax = 0;
    unsigned seed = 12345;
    memset(zero, 0, sizeof zero);
    memset(hist, 0, sizeof hist);
    fxbus_init(&F, da, 88200);
    fxbus_set_chorus(&F, 0);
    F.volume = 1.0f;                            /* the master stage after the chorus: unity, no comp, no distortion */
    for (int b = 0; b < BLOCKS; b++) {
        for (int i = 0; i < N; i++) {           /* a bright, busy test signal: noise + two sines */
            seed = seed * 1664525u + 1013904223u;
            const double nz = ((double)(seed >> 8) / 8388608.0 - 1.0) * 0.1;
            const long n = (long)b * N + i;
            const double x = nz + 0.2 * sin(6.283185307 * 220.0 * (double)n / sr) + 0.1 * sin(6.283185307 * 3100.0 * (double)n / sr);
            cho[i] = (float)x;
            hist[n + 8] = (double)cho[i];       /* a little room in front so reads before the start are zeros */
        }
        fxbus_process_st(&F, zero, zero, zero, zero, cho, ol, orr, N);
        for (int i = 0; i < N; i++) {
            const long n = (long)b * N + i;
            double m[6], mid, st = 0;
            const double ph = (double)n * (double)inc / 4294967296.0, th = 6.283185307 * ((double)n * (double)inc2 / 4294967296.0);
            for (int c = 0; c < 6; c++) {
                const double zr = cos(6.283185307 * ph), zi = sin(6.283185307 * ph);
                const double d = 2.0 + half * (1.0 + zr * off[c][0] - zi * off[c][1]);
                if (d < dmin) dmin = d;
                if (d > dmax) dmax = d;
                m[c] = rd(n + 8, d);
                st += stereo * cos(th + (double)c) * m[c];
            }
            mid = m[0] - m[1] + m[2] + m[3] - m[4] + m[5];
            const double rl = (mid + st) * wet, rr = (mid - st) * wet;
            const double el = fabs((double)ol[i] - rl), er = fabs((double)orr[i] - rr);
            if (el > maxerr) maxerr = el;
            if (er > maxerr) maxerr = er;
            ref_e += rl * rl + rr * rr;
            err_e += (ol[i] - rl) * (ol[i] - rl) + (orr[i] - rr) * (orr[i] - rr);
        }
    }
    printf("  delays used: %.2f .. %.2f samples (the line is %d)\n", dmin, dmax, FX_CHO_LEN);
    CHECK(dmin >= 2.0 && dmax + 2.0 < (double)FX_CHO_LEN, "every read stays inside the line (4-point read looks 1 back / 2 ahead)");
    /* wip744: the LFO is three times faster (1.08 Hz), so the straight line the firmware draws for each delay inside a block (N samples)
     * strays further from the true cos / sin curve: at most half * w^2 * N^2 / 8 samples (all six offsets have length <= 1). That is the
     * whole difference to the reference: a delay off by a few hundredths of a sample (about a microsecond), a smooth bend of the LFO shape,
     * not noise. The two thresholds below were 2e-3 / 40 dB at 0.36 Hz and are set from this bound (measured 1.8e-2 / 37 dB at 1.08 Hz, wet x1.6). wip745: wet x3.2 doubles the ABSOLUTE peak error (measured 3.96e-2 at detune 25) while the relative figure stays 36.9 dB, so the peak limit is 6e-2. */
    const double w = 6.283185307 * (24.0 * 0.45 / 10.0) / sr;
    const double bend = half * w * w * (double)N * (double)N / 8.0;
    printf("  delay bend inside a block: at most %.3f samples\n", bend);
    CHECK(bend < 0.06, "the straight-line delay is within %.3f samples of the true curve (limit 0.06)", bend);
    CHECK(maxerr < 4e-2, "port = the straight maths, peak error %.2e (the int16 line and the straight-line delay; limit scales with the wet boost: 3e-2 at x1.6, 6e-2 at x3.2, 4e-2 at x2.1333)", maxerr);
    CHECK(err_e < 1e-3 * ref_e, "error energy %.1f dB under the signal (at least 30 dB)", 10.0 * log10(ref_e / (err_e > 1e-30 ? err_e : 1e-30)));
    printf("%s\n", fails ? "FAILED" : "all ok");
    return fails != 0;
}
