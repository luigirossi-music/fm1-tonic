/* host tool (wip987): render pattern a of a FM1 Tonic preset (.tnp, TNP1) with the Tonic engine, one bar, cut at the pattern end
 * (= what Microtonic's "Export Pattern To Audio File" of pattern a gives).
 * usage: pattern_render IN.tnp out.wav [swing_factor=0.5] [only_voice 1..8]
 * swing: odd 16th steps are delayed by swing% * swing_factor of a step (factor to be fitted on the real exports). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include "dsp/tonic.h"
static void wavf(const char *fn, const float *x, int n)
{
    FILE *f = fopen(fn, "wb"); uint32_t sr = 44100, db = n * 8, v; uint16_t s;
    fwrite("RIFF", 1, 4, f); v = 36 + db; fwrite(&v, 4, 1, f); fwrite("WAVEfmt ", 1, 8, f); v = 16; fwrite(&v, 4, 1, f);
    s = 3; fwrite(&s, 2, 1, f); s = 2; fwrite(&s, 2, 1, f); fwrite(&sr, 4, 1, f); v = sr * 8; fwrite(&v, 4, 1, f);
    s = 8; fwrite(&s, 2, 1, f); s = 32; fwrite(&s, 2, 1, f); fwrite("data", 1, 4, f); fwrite(&db, 4, 1, f);
    fwrite(x, 4, 2 * n, f); fclose(f);
}
int main(int argc, char **argv)
{
    if (argc < 3) { fprintf(stderr, "usage: pattern_render IN.tnp out.wav [swing_factor] [only_voice]\n"); return 1; }
    double sf = argc > 3 ? atof(argv[3]) : 0.5; int only = argc > 4 ? atoi(argv[4]) : 0;
    static uint8_t b[4096]; FILE *f = fopen(argv[1], "rb"); if (!f) { perror(argv[1]); return 1; }
    size_t n = fread(b, 1, sizeof b, f); fclose(f);
    if (n < 400 || memcmp(b, "TNP1", 4)) { fprintf(stderr, "not a TNP1 file\n"); return 1; }
    int tempo = b[6] | b[7] << 8, swing = b[8], rate = b[10], mutes = b[11];
    int po0 = 40 + 8 * 44, len = 0, np = 0, pl[12], npat = b[9];
    for (int pi = 0; ; pi++) { int o = po0 + pi * 196; pl[np++] = pi; len += b[o]; if (!b[o + 1] || np >= 12 || pi + 1 >= npat) break; }
    double step = 60.0 / (tempo / 10.0) / 4.0 * (rate == 0 ? 1.0 : rate == 1 ? 2.0 / 3.0 : rate == 2 ? 0.5 : 1.0 / 3.0 * 2.0);
    int N = (int)(step * len * 44100.0 + 0.5);
    static tonic_t T; tonic_init(&T, 44100);
    for (int v = 0; v < 8; v++) {
        for (int i = 0; i < 21; i++) tonic_set(&T, v, i, (uint16_t)(b[40 + v * 44 + 2 * i] | b[40 + v * 44 + 2 * i + 1] << 8));
        tonic_set_pan(&T, v, b[40 + v * 44 + 42]);
    }
    float *L = calloc(N, 4), *R = calloc(N, 4), *out = calloc((size_t)N * 2, 4);
    int pos = 0;
    for (int s = 0; s < len; s++) {
        double t0 = (s + ((s & 1) ? swing / 100.0 * sf : 0.0)) * step;
        int at = (int)(t0 * 44100.0 + 0.5);
        if (at > pos) { tonic_render_st(&T, L + pos, R + pos, at - pos); pos = at; }
        for (int v = 0; v < 8; v++) {
            uint32_t w[6]; int ss = s, k = 0; while (ss >= b[po0 + pl[k] * 196]) { ss -= b[po0 + pl[k] * 196]; k++; }
            memcpy(w, b + po0 + pl[k] * 196 + 4 + v * 24, 24);
            int tr = w[ss >> 5] >> (ss & 31) & 1, ac = w[2 + (ss >> 5)] >> (ss & 31) & 1;
            if (!tr || (mutes >> v & 1) || (only && only != v + 1)) continue;
            tonic_trigger(&T, v, ac ? TN_VEL_ACCENT : TN_VEL_NORMAL);
        }
    }
    if (pos < N) tonic_render_st(&T, L + pos, R + pos, N - pos);
    for (int i = 0; i < N; i++) { out[2 * i] = L[i]; out[2 * i + 1] = R[i]; }
    wavf(argv[2], out, N);
    printf("%s: tempo %.1f swing %d%% len %d steps, %d frames (%.3f s)\n", argv[2], tempo / 10.0, swing, len, N, N / 44100.0);
    return 0;
}
