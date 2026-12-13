/* SPDX-License-Identifier: GPL-3.0-only */
/* J8b1 (wip1048): the kit player (web/editor/kit_web.c) on the host, plain gcc, no browser. Driver: tests/host/kit_web_test.sh
 * usage: kit_web_test KIT.tnp OUTDIR
 * checks (printed ok / FAIL): bad files refused, a good one loads; plays a-d and stays on d; not silent, no NaN / inf, peak <= 1;
 * stop fades to silence; play again = the same first bar; the command queue is not overflowed by the sound batch (counted);
 * writes OUTDIR/bar1.f32 (first bar, stereo float) for the comparison with tools/fidelity/pattern_render. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
#include "app/engine.h"
uint8_t *kit_buf(void); float *kit_left(void); float *kit_right(void);
int kit_load(uint32_t n); void kit_play(void); void kit_stop(void); int kit_render(int n);
int kit_playing(void); int kit_pattern(void); int kit_step(void); int kit_loaded(void);

static int fails;
static void ck(const char *name, int cond, const char *info)
{
    printf("%s %s%s%s\n", cond ? "ok  " : "FAIL", name, (!cond && info) ? " " : "", (!cond && info) ? info : "");
    if (!cond) fails++;
}
static float *capture(int secs_frames, int *pat_log, int log_every)   /* renders N frames in 128-frame blocks (an AudioWorklet's), interleaved L R */
{
    float *o = malloc((size_t)secs_frames * 2 * sizeof(float));
    int done = 0, blocks = 0;
    while (done < secs_frames) {
        int n = secs_frames - done > 128 ? 128 : secs_frames - done;
        kit_render(n);
        for (int i = 0; i < n; i++) { o[2 * (done + i)] = kit_left()[i]; o[2 * (done + i) + 1] = kit_right()[i]; }
        done += n;
        if (pat_log && (blocks % log_every) == 0) pat_log[blocks / log_every] = kit_pattern();
        blocks++;
    }
    return o;
}
int main(int argc, char **argv)
{
    if (argc < 3) { fprintf(stderr, "usage: kit_web_test KIT.tnp OUTDIR\n"); return 2; }
    static uint8_t file[8192]; FILE *f = fopen(argv[1], "rb"); if (!f) { perror(argv[1]); return 2; }
    size_t n = fread(file, 1, sizeof file, f); fclose(f);
    uint8_t *buf = kit_buf();
    char info[160];

    /* 1. bad files */
    memcpy(buf, file, n); buf[0] = 'X';
    ck("bad magic refused", kit_load((uint32_t)n) == -1, "");
    memcpy(buf, file, n);
    ck("too short refused", kit_load(100) == -1, "");
    memcpy(buf, file, n); buf[4] ^= 1;
    ck("wrong total length refused", kit_load((uint32_t)n) == -2, "");
    memcpy(buf, file, n); buf[40 + 8 * 44] = 0;
    ck("pattern length 0 refused", kit_load((uint32_t)n) == -3, "");
    ck("nothing loaded after the refusals", kit_loaded() == 0, "");
    kit_play();
    { float *z = capture(4410, 0, 1000); double pk = 0; for (int i = 0; i < 8820; i++) pk = fmax(pk, fabs(z[i])); free(z);
      ck("kit_play with nothing loaded stays silent", pk == 0.0 && !kit_playing(), ""); }

    /* 2. a good one */
    memcpy(buf, file, n);
    ck("good kit loads", kit_load((uint32_t)n) == 0 && kit_loaded(), "");
    ck("stopped after load", !kit_playing(), "");

    /* the sound batch must fit the engine's command queue (CQ 1024): count what engine_apply_sound puts */
    { int cnt = 8 * 21 * 2 /* tonic16 lo + hi */ + 8 * 3 + 4 + 1;   /* + shelving / chorus per voice + master macros */
      for (int t = 0; t < NTARGETS; t++) for (int v = 0; v < engine_nvoices(t) && v < NVOICES_MAX; v++) cnt += engine_nparams(t, v);
      snprintf(info, sizeof info, "apply_sound puts about %d commands", cnt);
      ck("the sound batch fits the 1024-command queue", cnt < 1024, info); printf("     (about %d commands per batch)\n", cnt); }

    /* 3. play 11 s in 128-frame blocks (an AudioWorklet's), 125 bpm = 1.92 s a pattern */
    kit_play();
    const int FR = 44100 * 11, LOGE = 344;                                 /* 344 blocks of 128 = 1 s */
    int pl[16] = {0}; for (int i = 0; i < 16; i++) pl[i] = -1;
    float *a = capture(FR, pl, LOGE);
    ck("playing", kit_playing(), "");
    double pk = 0, rms = 0; int bad = 0;
    for (int i = 0; i < FR * 2; i++) { float x = a[i]; if (!isfinite(x)) bad++; else { pk = fmax(pk, fabs(x)); rms += (double)x * x; } }
    rms = sqrt(rms / (FR * 2));
    snprintf(info, sizeof info, "peak %.3f rms %.4f", pk, rms);
    ck("not silent", pk > 0.1 && rms > 0.01, info);
    ck("no NaN / inf", bad == 0, "");
    ck("no clipping above full scale", pk <= 1.0001, info);
    printf("     peak %.3f rms %.4f\n", pk, rms);
    /* pattern per second (125 bpm: 1.92 s a bar; the log is taken at about 0 s, 1 s, 2 s ...): a b c d a b c d a b c ... */
    { double bpm = (file[6] | (file[7] << 8)) / 10.0, bar = 240.0 / bpm;   /* the tempo is in the file: 125 bpm = 1.92 s a bar, 100 bpm = 2.4 s */
      int okloop = 1, nchk = 0; char seen[64] = ""; 
      for (int k = 0; (k + 0.5) * bar <= 10.5; k++) {                      /* the middle of bar k: pattern k % 4 (a b c d a b ...) */
          int i = (int)((k + 0.5) * bar + 0.5);       /* pl[i] is logged at about i seconds */ if (i < 0) i = 0; if (i > 10) break;
          nchk++; if (pl[i] != k % 4) okloop = 0; snprintf(seen + strlen(seen), sizeof seen - strlen(seen), "%d ", pl[i]); }
      snprintf(info, sizeof info, "%.1f bpm, bars 0.. = %s", bpm, seen);
      ck("the demo loop runs a b c d a b (a to the last pattern with a hit)", okloop && nchk >= 4, info); }

    /* the first bar (125 bpm: 1.92 s = 84672 frames; 100 bpm: 2.4 s) for the fidelity comparison */
    { char fn[300]; snprintf(fn, sizeof fn, "%s/bar1.f32", argv[2]); FILE *o = fopen(fn, "wb"); { double bpm_ = (file[6] | (file[7] << 8)) / 10.0; fwrite(a, sizeof(float), (size_t)(240.0 / bpm_ * 44100 + 0.5) * 2, o); } fclose(o); }
    float *first = malloc((size_t)88200 * 2 * sizeof(float)); memcpy(first, a, (size_t)88200 * 2 * sizeof(float));

    /* 4. stop: the tail dies */
    kit_stop();
    float *t = capture(44100 * 4, 0, 1000);
    double tpk = 0; for (int i = 44100 * 3 * 2; i < 44100 * 4 * 2; i++) tpk = fmax(tpk, fabs(t[i]));
    snprintf(info, sizeof info, "tail peak in the 4th second %.5f", tpk);
    ck("stopped and silent after 3 s", !kit_playing() && tpk < 1e-3, info);
    free(t);

    /* 5. play again: the same first bar (a re-play must not sound different) */
    kit_play();
    float *b = capture(88200, 0, 1000);
    double dmax = 0, dsq = 0; int dfirst = -1; for (int i = 0; i < 88200 * 2; i++) { double d = fabs(b[i] - first[i]); dmax = fmax(dmax, d); dsq += d * d; if (dfirst < 0 && d > 1e-6) dfirst = i / 2; }
    printf("     replay difference: max %.6f, rms %.6f, first differing frame %d\n", dmax, sqrt(dsq / (88200 * 2)), dfirst);
    snprintf(info, sizeof info, "max difference %.6f, rms %.6f", dmax, sqrt(dsq / (88200 * 2)));
    /* not bit-exact on purpose: the noise generators and filters keep running between two plays (as on the FM-1); the rest is the same sound (-65 dB rms below the signal) */
    ck("play, stop, play again = the same first second (rms difference < 0.0005, max < 0.005)", sqrt(dsq / (88200 * 2)) < 5e-4 && dmax < 5e-3, info);
    free(b); free(first); free(a);

    /* 6. load again while playing (the page presses another kit): stops, loads, silent until Play */
    kit_play(); { float *x = capture(22050, 0, 1000); free(x); }
    memcpy(buf, file, n);
    ck("loading while playing is accepted", kit_load((uint32_t)n) == 0, "");
    ck("... and it stopped", !kit_playing(), "");
    printf("%s\n", fails ? "FAILED" : "ALL OK");
    return fails ? 1 : 0;
}
