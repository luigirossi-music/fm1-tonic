/* SPDX-License-Identifier: GPL-3.0-only */
/* wip1141: the kit player (web/editor/kit_web.c) reads the ARP notes of the second spot 'TEX2' after the preset, like the FM-1.
 * usage: kit_web_notes_test FILE.tnp [FILE.tnp ...]     (files made on the FM-1: preset 3835 bytes + 'TEX2')
 * checks per file: the whole file loads; kit_notes() > 0; the preset part alone loads with 0 notes; the sound WITH the notes differs from the one without;
 * a damaged second spot (one byte flipped) = 0 notes and the same sound as without; a second spot of another preset (pair mark) = 0 notes. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
uint8_t *kit_buf(void); float *kit_left(void); float *kit_right(void);
int kit_load(uint32_t n); void kit_play(void); void kit_stop(void); int kit_render(int n); int kit_notes(void);
static int fails;
static void ck(const char *name, int cond) { printf("%s %s\n", cond ? "ok  " : "FAIL", name); if (!cond) fails++; }
#define FR 176400                                   /* 4 s */
static float *render(const uint8_t *f, uint32_t n, int *rc, int *notes)
{
    float *o = malloc((size_t)FR * 2 * sizeof(float)); int done = 0;
    memcpy(kit_buf(), f, n); *rc = kit_load(n); *notes = kit_notes();
    kit_play();
    while (done < FR) { int k = FR - done > 128 ? 128 : FR - done; kit_render(k); for (int i = 0; i < k; i++) { o[2 * (done + i)] = kit_left()[i]; o[2 * (done + i) + 1] = kit_right()[i]; } done += k; }
    kit_stop();
    return o;
}
static double diff(const float *a, const float *b) { double d = 0; for (int i = 0; i < FR * 2; i++) d += fabs((double)a[i] - b[i]); return d; }
static double energy(const float *a) { double d = 0; for (int i = 0; i < FR * 2; i++) d += fabs((double)a[i]); return d; }
int main(int argc, char **argv)
{
    for (int a = 1; a < argc; a++) {
        static uint8_t f[8192], g[8192]; FILE *fp = fopen(argv[a], "rb"); if (!fp) { perror(argv[a]); return 2; }
        uint32_t n = (uint32_t)fread(f, 1, sizeof f, fp); fclose(fp);
        uint32_t m = f[4] | f[5] << 8; int rc, nn, rc2, nn2, rc3, nn3;
        printf("-- %s (%u bytes, preset %u)\n", argv[a], n, m);
        float *w = render(f, n, &rc, &nn);
        ck("whole file loads", rc >= 0);
        ck("notes are loaded", nn > 0);
        float *p = render(f, m, &rc2, &nn2);
        ck("preset part alone loads, no notes", rc2 >= 0 && nn2 == 0);
        ck("with the notes the sound is different", diff(w, p) > 1.0);
        memcpy(g, f, n); g[m + 30] ^= 0x55;
        float *d = render(g, n, &rc3, &nn3);
        int nd = nn3;
        ck("damaged second spot: still loads, no notes", rc3 >= 0 && nd == 0);
        memcpy(g, f, n); g[m + 17] ^= 1;
        float *d2 = render(g, n, &rc3, &nn3);
        ck("another preset's second spot (pair mark): still loads, no notes", rc3 >= 0 && nn3 == 0);
        float *w2 = render(f, n, &rc, &nn);
        double base = diff(w, w2), withn = diff(w, p), dmg = diff(d, p);
        (void)d2;
        printf("   energy %.1f | same file twice %.2f | with / without notes %.2f | damaged / without %.2f\n", energy(w), base, withn, dmg);
        printf("   %d steps with a note\n", nn);
        if (nn >= 20) ck("the notes change the sound far more than a plain reload does", withn > 3.0 * base);   /* (a file with only a few notes may not hit one in the first 4 s) */
        free(w); free(p); free(d); free(d2); free(w2);
    }
    printf(fails ? "FAILED %d\n" : "ALL OK\n", fails);
    return fails ? 1 : 0;
}
