/* SPDX-License-Identifier: GPL-3.0-only */
/* wip735: the CHORUS send in fxbus: off = bit for bit as before, on = a wet signal that differs
 * left from right, idle at send 0, ALL FX OFF fades it out, no blow-up. */
#include <math.h>
#include <stdio.h>
#include <string.h>
#include "../../firmware/src/dsp/fxbus.h"

static int fails;
#define CHECK(c, ...) do { if (!(c)) { fails++; printf("  FAIL: "); printf(__VA_ARGS__); printf("\n"); } else { printf("  ok   "); printf(__VA_ARGS__); printf("\n"); } } while (0)
#define N 256
#define BLOCKS 400

static fxbus_t A, B;
static int16_t da[88200], db[88200];
static float in[N], zero[N], oa_l[N], oa_r[N], ob_l[N], ob_r[N];

static void fill(int blk)
{
    for (int i = 0; i < N; i++)
        in[i] = 0.3f * sinf(6.2831853f * 220.0f * (float)(blk * N + i) / 44100.0f);
}

int main(void)
{
    double dl = 0, dr = 0, diffe = 0, peak = 0, maxdiff_off = 0;
    memset(zero, 0, sizeof zero);
    fxbus_init(&A, da, 88200);
    fxbus_init(&B, db, 88200);
    fxbus_set_chorus(&B, 0);
    for (int b = 0; b < 50; b++) {
        fill(b);
        fxbus_process_st(&A, in, in, zero, zero, 0, oa_l, oa_r, N);
        fxbus_process_st(&B, in, in, zero, zero, 0, ob_l, ob_r, N);
        for (int i = 0; i < N; i++)
            maxdiff_off = fmax(maxdiff_off, fabs(oa_l[i] - ob_l[i]) + fabs(oa_r[i] - ob_r[i]));
    }
    CHECK(maxdiff_off == 0.0, "send 0 = bit for bit the old output (max diff %g)", maxdiff_off);
    fxbus_set_chorus(&B, 127);
    for (int b = 0; b < BLOCKS; b++) {
        fill(b);
        fxbus_process_st(&A, in, in, zero, zero, 0, oa_l, oa_r, N);
        fxbus_process_st(&B, in, in, zero, zero, 0, ob_l, ob_r, N);
        if (b >= 200)
            for (int i = 0; i < N; i++) {
                const double wl = ob_l[i] - oa_l[i], wr = ob_r[i] - oa_r[i];
                dl += wl * wl; dr += wr * wr; diffe += (wl - wr) * (wl - wr);
                peak = fmax(peak, fmax(fabs(ob_l[i]), fabs(ob_r[i])));
            }
    }
    CHECK(dl > 1.0 && dr > 1.0, "send 100 %%: a wet signal on both sides (energy L %.2f R %.2f)", dl, dr);
    CHECK(diffe > 0.2 * (dl + dr), "left and right wet differ (the stereo sweep): %.2f of %.2f", diffe, dl + dr);
    CHECK(peak < 1.5, "peak stays sane (%.2f)", peak);
    /* ALL FX OFF fades the chorus out, and at send 0 the line goes idle */
    B.bypass = 1;
    for (int b = 0; b < 40; b++) {
        fill(b);
        fxbus_process_st(&B, in, in, zero, zero, 0, ob_l, ob_r, N);
    }
    B.bypass = 0;
    fxbus_set_chorus(&B, 0);
    for (int b = 0; b < 40; b++) {
        fill(b);
        fxbus_process_st(&A, in, in, zero, zero, 0, oa_l, oa_r, N);
        fxbus_process_st(&B, in, in, zero, zero, 0, ob_l, ob_r, N);
    }
    maxdiff_off = 0;
    for (int i = 0; i < N; i++)
        maxdiff_off = fmax(maxdiff_off, fabs(oa_l[i] - ob_l[i]) + fabs(oa_r[i] - ob_r[i]));
    CHECK(maxdiff_off < 1e-6, "back to send 0: the wet is gone (diff %g)", maxdiff_off);
    CHECK(B.cho_quiet >= FX_CHO_LEN, "idle again at send 0 (quiet %d)", (int)B.cho_quiet);
    printf("%s\n", fails ? "FAILED" : "all ok");
    return fails != 0;
}
