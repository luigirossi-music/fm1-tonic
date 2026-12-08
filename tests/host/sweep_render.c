/* host tool (wip967): render ONE hit of each of the 8 drums of a sweep preset with the Tonic engine.
 * usage: sweep_render NAME.params out.wav window_seconds [velocity=TN_VEL_NORMAL | v1,v2,...,v8 (0 = TN_VEL_NORMAL)]
 * NAME.params (tools/fidelity/sweep_gen.py): 8 lines = 8 drums, 21 normalised parameters + pan pot.
 * out.wav = 8 windows of window_seconds, window k = drum k+1 (stereo 32-bit float, 44.1 kHz), the same
 * layout as one "Export Pattern To Audio File" of the chain a..h of the sweep preset from Microtonic.
 * Each drum is rendered alone from a fresh engine, so a long tail never runs into the next window. */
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
    if (argc < 4) { fprintf(stderr, "usage: sweep_render NAME.params out.wav window_s [vel]\n"); return 1; }
    double win = atof(argv[3]); int vel = TN_VEL_NORMAL, vv[8];
    for (int k = 0; k < 8; k++) vv[k] = 0;
    if (argc > 4 && strchr(argv[4], ',')) { const char *q = argv[4]; for (int k = 0; k < 8 && *q; k++) { vv[k] = atoi(q); while (*q && *q != ',') q++; if (*q == ',') q++; } }   /* wip992: one velocity per drum */
    else if (argc > 4 && argv[4][0]) vel = atoi(argv[4]);
    int W = (int)(win * 44100.0 + 0.5);
    static float P[8][21], pan[8];
    FILE *f = fopen(argv[1], "r"); if (!f) { perror(argv[1]); return 1; }
    for (int v = 0; v < 8; v++) {
        for (int i = 0; i < 21; i++) if (fscanf(f, "%f", &P[v][i]) != 1) { fprintf(stderr, "bad params file\n"); return 1; }
        if (fscanf(f, "%f", &pan[v]) != 1) pan[v] = 0;
    }
    fclose(f);
    float *out = calloc((size_t)W * 8 * 2, 4), *L = calloc(W, 4), *R = calloc(W, 4);
    static tonic_t T;
    for (int v = 0; v < 8; v++) {
        tonic_init(&T, 44100);
        for (int k = 0; k < 8; k++) {
            for (int i = 0; i < 21; i++) tonic_set(&T, k, i, (uint16_t)(P[k][i] * 65535.0f + 0.5f));
            tonic_set_pan(&T, k, (int)(64 + pan[k] * 0.63 + 0.5));
        }
        memset(L, 0, W * 4); memset(R, 0, W * 4);
        tonic_trigger(&T, v, vv[v] ? vv[v] : vel);
        tonic_render_st(&T, L, R, W);
        for (int i = 0; i < W; i++) { out[2 * ((size_t)v * W + i)] = L[i]; out[2 * ((size_t)v * W + i) + 1] = R[i]; }
    }
    wavf(argv[2], out, W * 8);
    printf("%s: 8 windows of %.2f s (%d frames each), velocity %d\n", argv[2], win, W, vel);
    return 0;
}
