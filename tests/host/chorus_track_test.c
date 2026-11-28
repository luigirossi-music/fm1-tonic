/* SPDX-License-Identifier: GPL-3.0-only */
/* wip739: each track's own CHORUS send (tonic.c snd_cho, pot TN_POT_CSND) and its input into the fxbus chorus:
 * send 0 = nothing on the chorus bus and the dry mix untouched (bit for bit), send on = a signal on the bus that
 * follows the track, the bus alone (master send 0) makes a wet chorus (left != right), no bus = no wet, the pot clamps. */
#include <math.h>
#include <stdio.h>
#include <string.h>
#include "dsp/tonic.h"
#include "dsp/fxbus.h"
static int fails;
#define CHECK(c, ...) do { if (!(c)) { fails++; printf("  FAIL: "); printf(__VA_ARGS__); printf("\n"); } else { printf("  ok   "); printf(__VA_ARGS__); printf("\n"); } } while (0)
static tonic_t T, U;
static fxbus_t F;
static int16_t dl[88200];
static float L0[256], R0[256], L1[256], R1[256], C1[256], Z[256], OL[256], OR[256];
int main(void)
{
    double bus = 0, wl = 0, wr = 0, dif = 0;
    int b, i, same = 1;
    tonic_init(&T, 44100); tonic_init(&U, 44100);
    tonic_set_pot(&U, 2, TN_POT_CSND, 100);
    tonic_set_pot(&U, 5, TN_POT_CSND, 999);
    CHECK(U.snd_cho[2] == 100 && U.snd_cho[5] == 127 && U.snd_cho[0] == 0, "pot sets the track's send, clamps at 127, others stay 0");
    tonic_trigger(&T, 2, 127); tonic_trigger(&U, 2, 127);
    fxbus_init(&F, dl, 88200);
    memset(Z, 0, sizeof Z);
    for (b = 0; b < 40; b++) {
        memset(L0, 0, sizeof L0); memset(R0, 0, sizeof R0); memset(L1, 0, sizeof L1); memset(R1, 0, sizeof R1); memset(C1, 0, sizeof C1);
        tonic_render_sends(&T, L0, R0, 0, 0, 0, 1.0f, 256);
        tonic_render_sends(&U, L1, R1, 0, 0, C1, 1.0f, 256);
        for (i = 0; i < 256; i++) {
            if (L0[i] != L1[i] || R0[i] != R1[i]) same = 0;
            bus += fabs(C1[i]);
        }
        fxbus_process_st(&F, L1, R1, Z, Z, C1, OL, OR, 256);
        for (i = 0; i < 256; i++) { wl += fabs(OL[i] - L1[i]); wr += fabs(OR[i] - R1[i]); dif += fabs((OL[i] - L1[i]) - (OR[i] - R1[i])); }
    }
    CHECK(same, "the dry mix is bit for bit the same with the chorus send on");
    CHECK(bus > 1e-3, "the track puts a signal on the chorus bus (sum %.4f)", bus);
    CHECK(wl > 1e-3 && wr > 1e-3, "the bus alone (master send 0) gives a wet chorus on both sides (%.4f / %.4f)", wl, wr);
    CHECK(dif > 1e-3, "left and right wet differ (%.4f)", dif);
    {   /* send 0: the bus stays silent */
        double s0 = 0;
        tonic_set_pot(&U, 2, TN_POT_CSND, 0);
        for (b = 0; b < 8; b++) {
            memset(C1, 0, sizeof C1); memset(L1, 0, sizeof L1); memset(R1, 0, sizeof R1);
            tonic_render_sends(&U, L1, R1, 0, 0, C1, 1.0f, 256);
            if (b >= 2) for (i = 0; i < 256; i++) s0 += fabs(C1[i]);
        }
        CHECK(s0 == 0.0, "send 0: the chorus bus is silent again");
    }
    {   /* no bus (null) and a silent bus give the very same output: the chorus stays idle, nothing is added */
        double w = 0;
        fxbus_t G, H; static int16_t dg[88200], dh[88200];
        float OL2[256], OR2[256];
        fxbus_init(&G, dg, 88200); fxbus_init(&H, dh, 88200);
        for (b = 0; b < 600; b++) {
            fxbus_process_st(&G, L0, R0, Z, Z, 0, OL, OR, 256);
            fxbus_process_st(&H, L0, R0, Z, Z, Z, OL2, OR2, 256);
            for (i = 0; i < 256; i++) w += fabs(OL[i] - OL2[i]) + fabs(OR[i] - OR2[i]);
        }
        CHECK(w == 0.0, "no chorus bus = a silent chorus bus, bit for bit (idle path)");
    }
    printf("%s\n", fails ? "FAILED" : "ALL OK");
    return fails ? 1 : 0;
}
