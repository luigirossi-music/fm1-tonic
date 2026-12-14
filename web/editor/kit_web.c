/* SPDX-License-Identifier: GPL-3.0-only */
/* wip1048 (J8b1): the SMALL PLAYER of the editor's Kits section. The Tonic engine only (no UI, no project, no flash, no lz / ext_spot),
 * plus a small .tnp loader of its own (the reference is firmware/src/app/project.c: project_preset_unpack; same fields, same order)
 * and four calls for the page:
 *
 *   kit_buf()            where the page writes the .tnp bytes (KIT_BUF_SIZE bytes)
 *   kit_load(n)          n bytes in kit_buf(): 0 = ok, < 0 = not a TNP1 file (like project_preset_unpack: -1 / -2 / -3)
 *   kit_play()           from step 1 of pattern a through the kit's patterns a .. the last one that has a hit, in order (wip1157: each pattern 2 times, then the next), again and again (a demo loop:
 *                        the FM-1's own free-play chain would run on through the empty patterns up to h before it loops, and the chain flags are not used)
 *   kit_stop()           stop and let the voices fade
 *   kit_render(n)        n frames (1..KIT_MAX_RENDER) of stereo float into kit_left() / kit_right() (-1 .. 1), returns n
 *   kit_playing(), kit_pattern(), kit_step()   what plays now (0 / 1, 0-based pattern, 0-based step) for the page's light
 *
 * What it plays: the Tonic as the kit file holds it (the SHOWN sound: sound B and the A / B slider are not in the player), the kit's
 * own tempo, swing, step rate, mutes, choke group, sidechain, the compressor / reverb / delay / chorus / shelving cuts / sends of the
 * trailers TFX1..TFX6, and (wip1141) the ARP NOTES of the place's second spot 'TEX2' when the file carries one after the preset (the same checks as the
 * FM-1's project_ext_unpack: pair mark = CRC-32 of the preset part, raw length, CRC of the raw bytes; a bad one = no notes, as on the FM-1).
 * NOT in the player: song and motion lanes (the demo loop ignores the song; no file of the packs has lanes yet).
 * Built for the browser by tools/make_pages.py (emcc, like web/emu/build.sh: -O2 -ffp-contract=off, STANDALONE_WASM); on the host
 * (tests/host/kit_web_test.sh) with plain gcc and the same sources. */
#include <stdint.h>
#include <string.h>
#include "app/engine.h"
#include "app/tnp.h"
#include "app/lz.c"                           /* wip1141: the FM-1's own unpacker of the second spot (static functions, no other file) */

#ifdef __EMSCRIPTEN__
#define KIT_API __attribute__((used, visibility("default")))
#else
#define KIT_API
#endif

#define KIT_BUF_SIZE 8192u              /* wip1141: the preset (TNP_SIZE(16) + TNP_FX6_LEN = 3835 at most) + its second spot 'TEX2' (21..3840 bytes) */
#define KIT_MAX_RENDER 1024

/* ---- the platform: what engine.c asks of it. Nothing here is a real device: no MIDI, no second core, a fixed full master. ---- */
uint32_t plat_master(void) { return 4096; }                 /* the MASTER pot at full: Q12 gain 1.0 */
uint32_t plat_cycles(void) { return 0; }                    /* the performance counters of the PERF screen: not used */
int plat_midi_in(uint32_t *pkt) { (void)pkt; return 0; }
void plat_midi_out(uint32_t pkt) { (void)pkt; }
int plat_midi_lost(void) { return 0; }
uint32_t plat_midi_links(void) { return 0; }
int plat_cpu2_run(void (*fn)(uint32_t), uint32_t arg) { (void)fn; (void)arg; return 0; }   /* 0: the caller does the job itself */
int plat_cpu2_wait(void) { return 0; }
int plat_slot_zones(int k) { (void)k; return 0; }                 /* the user sample slots of the break engine: none */
const uint8_t *plat_slot(int k, int z, uint32_t *nsamples, uint32_t *rate, char name[9]) { (void)k; (void)z; (void)nsamples; (void)rate; (void)name; return 0; }

static pattern_t pats[NPAT];
static song_t song;                                         /* empty (len 0): no song */
static lane_t lanes[NLANE];                                 /* no motion */
static sound_t snd;
static int8_t notes[NPAT_NOTE][NTRK_NOTE][NSTEPS];          /* no step has a note: every hit at the voice's own pitch */
static uint8_t inbuf[KIT_BUF_SIZE] __attribute__((aligned(4)));
static float outl[KIT_MAX_RENDER], outr[KIT_MAX_RENDER];
static int ready, loaded, last_pat;

static uint32_t rd16(const uint8_t *p) { return (uint32_t)p[0] | (uint32_t)p[1] << 8; }

KIT_API uint8_t *kit_buf(void) { return inbuf; }
KIT_API float *kit_left(void) { return outl; }
KIT_API float *kit_right(void) { return outr; }
KIT_API int kit_playing(void) { return seq.playing ? 1 : 0; }
KIT_API int kit_pattern(void) { return seq.ppat[TRK_DRUM]; }
KIT_API int kit_step(void) { return eng_step[TRK_DRUM]; }
KIT_API int kit_loaded(void) { return loaded; }
KIT_API int kit_notes(void)                                 /* wip1141: how many steps have an ARP note (0 = the file had no second spot, or a bad one) */
{
    int n = 0;
    uint32_t i;
    const int8_t *z = &notes[0][0][0];
    for (i = 0; i < sizeof notes; i++)
        n += z[i] != 0;
    return n;
}

static void flush(void)                                     /* one silent frame: the engine takes every queued command (the queue holds 1024) */
{
    int32_t t[2];
    engine_render(t, 1);
}

/* ---- wip1141: the second spot 'TEX2' (firmware/src/app/ext_spot.c): lz stream of song_t + lane_t[NLANE] + the ARP notes (project_t.arr + project_t.note) ---- */
typedef struct { song_t song; lane_t lane[NLANE]; } kit_arr_t;     /* = x0x.h arrange_t */
#define EXT_HDR 20u
#define EXT_RAW_LEN ((uint32_t)(sizeof(kit_arr_t) + sizeof notes))
typedef char ext_raw_len_is_20484[(EXT_RAW_LEN == 20484u) ? 1 : -1];
static uint8_t ext_raw[EXT_RAW_LEN];
typedef struct { const uint8_t *p; uint32_t left; } ext_src_t;
static int ext_get(void *ctx) { ext_src_t *s = ctx; return s->left ? (s->left--, *s->p++) : -1; }
static uint32_t rd32(const uint8_t *p) { return (uint32_t)p[0] | (uint32_t)p[1] << 8 | (uint32_t)p[2] << 16 | (uint32_t)p[3] << 24; }
static uint32_t kit_crc32(const uint8_t *p, uint32_t n)          /* zlib CRC-32, 4 bits per step: the same as project.c crc32_of */
{
    static const uint32_t T[16] = {0x00000000u, 0x1DB71064u, 0x3B6E20C8u, 0x26D930ACu, 0x76DC4190u, 0x6B6B51F4u, 0x4DB26158u, 0x5005713Cu,
                                   0xEDB88320u, 0xF00F9344u, 0xD6D6A3E8u, 0xCB61B38Cu, 0x9B64C2B0u, 0x86D3D2D4u, 0xA00AE278u, 0xBDBDF21Cu};
    uint32_t c = 0xFFFFFFFFu;
    while (n--) {
        c ^= *p++;
        c = (c >> 4) ^ T[c & 15u];
        c = (c >> 4) ^ T[c & 15u];
    }
    return ~c;
}
/* the ARP notes of the second spot (b + main, n - main bytes) onto notes[]; 0 = loaded, -1 = none / damaged / another preset's (notes stay empty) */
static int ext_notes(const uint8_t *b, uint32_t n, uint32_t mainlen)
{
    const uint8_t *e = b + mainlen;
    uint32_t en = n - mainlen, plen;
    ext_src_t s;
    lz_src_t src;
    if (n <= mainlen || en < EXT_HDR || e[0] != 'T' || e[1] != 'E' || e[2] != 'X' || e[3] != '2' || rd32(e + 4) != EXT_RAW_LEN || rd32(e + 16) != kit_crc32(b, mainlen))
        return -1;
    plen = rd32(e + 12);
    if (plen > en - EXT_HDR)
        return -1;
    s.p = e + EXT_HDR;
    s.left = plen;
    src.get = ext_get;
    src.ctx = &s;
    if (lz_decompress(&src, ext_raw, EXT_RAW_LEN) || kit_crc32(ext_raw, EXT_RAW_LEN) != rd32(e + 8))
        return -1;
    memcpy(notes, ext_raw + sizeof(kit_arr_t), sizeof notes);
    return 0;
}

/* the .tnp onto the sound and the patterns; the same reading as project_preset_unpack, no project around it */
static int unpack(const uint8_t *b, uint32_t n)
{
    uint32_t npat, i, k, total;
    int v, j, last = 0;
    const uint8_t *fxb = 0;
    int fx2 = 0, fx3 = 0, fx4 = 0, fx5 = 0, fx6 = 0;
    if (n < TNP_SIZE(1) || b[0] != 'T' || b[1] != 'N' || b[2] != 'P' || b[3] != '1')
        return -1;
    npat = b[9];
    if (npat < 1 || npat > TNP_NPAT_MAX || n < TNP_SIZE(npat))
        return -2;
    total = rd16(b + 4);
    if (total != TNP_SIZE(npat)) {                          /* a trailer: TFX1 .. TFX6, told apart by the total length */
        static const struct { uint32_t len; char t; } TR[] = {{TNP_FX_LEN, '1'}, {TNP_FX2_LEN, '2'}, {TNP_FX3_LEN, '3'},
                                                              {TNP_FX4_LEN, '4'}, {TNP_FX5_LEN, '5'}, {TNP_FX6_LEN, '6'}};
        int q, level = 0;
        for (q = 0; q < 6; q++)
            if (total == TNP_SIZE(npat) + TR[q].len)
                level = q + 1;
        if (!level)
            return -2;
        {
            const uint8_t *f = b + TNP_SIZE(npat);
            if (n < TNP_SIZE(npat) + TR[level - 1].len || f[0] != 'T' || f[1] != 'F' || f[2] != 'X' || f[3] != (uint8_t)TR[level - 1].t)
                return -2;
            fxb = f;
        }
        fx2 = level >= 2; fx3 = level >= 3; fx4 = level >= 4; fx5 = level >= 5; fx6 = level >= 6;
    }
    (void)fx5; (void)fx6;                                   /* sound B and the two points are the editor's business, not the player's */
    for (i = 0; i < npat; i++)
        if (b[TNP_HDR + 8u * TNP_VOICE + i * TNP_PAT] < 1 || b[TNP_HDR + 8u * TNP_VOICE + i * TNP_PAT] > NSTEPS)
            return -3;

    for (i = 0; i < NPAT; i++)
        pattern_init(&pats[i]);
    memset(&song, 0, sizeof song);
    memset(lanes, 0, sizeof lanes);
    memset(notes, 0, sizeof notes);
    engine_sound_defaults(&snd);
    for (v = 0; v < TN_VOICES; v++) {
        const uint8_t *o = b + TNP_HDR + (uint32_t)v * TNP_VOICE;
        for (j = 0; j < TN_NPARAMS; j++) {
            uint16_t val = (uint16_t)rd16(o + 2 * j);
            snd.tn16[v][j] = val;
            snd.v[T_909][v][j] = (uint8_t)tonic_val_to_pot(j, val);
        }
        snd.v[T_909][v][TN_POT_PAN] = o[42] > 127 ? 127 : o[42];
        snd.v[T_909][v][TN_POT_RSND] = 0;
        snd.v[T_909][v][TN_POT_DSND] = 0;
        snd.v[T_909][SH_LO_ROW][v] = 0;
        snd.v[T_909][SH_HI_ROW][v] = 0;
        snd.v[T_909][CHO_ROW][v] = 0;
    }
    for (i = 0; i < NPAT; i++) {                            /* the tempo feel is the preset's in every slot */
        pats[i].drum[0].rate = b[10] < NRATES ? b[10] : RATE_16;
        pats[i].swing = b[8] > 100 ? 100 : b[8];
    }
    if (npat > TNP_NPAT_LOAD)
        npat = TNP_NPAT_LOAD;
    for (i = 0; i < npat; i++) {
        const uint8_t *pp = b + TNP_HDR + 8u * TNP_VOICE + i * TNP_PAT;
        dpart_t *d = &pats[i].drum[0];
        d->len = pp[0];
        d->chain = (i < NPAT_TONIC && pp[1]) ? 1 : 0;
        for (v = 0; v < TN_VOICES; v++) {
            const uint8_t *r = pp + TNP_PAT_HDR + 24u * (uint32_t)v;
            for (k = 0; k < NSW; k++) {
                d->hit[v][k] = (uint32_t)rd16(r + 4 * k) | (uint32_t)rd16(r + 4 * k + 2) << 16;
                d->vacc[v][k] = (uint32_t)rd16(r + 8 + 4 * k) | (uint32_t)rd16(r + 8 + 4 * k + 2) << 16;
                d->vfill[v][k] = (uint32_t)rd16(r + 16 + 4 * k) | (uint32_t)rd16(r + 16 + 4 * k + 2) << 16;
            }
        }
    }
    for (i = 0; i < npat; i++) {                            /* the last pattern that has a hit: where the demo loop ends */
        const dpart_t *d = &pats[i].drum[0];
        for (v = 0; v < TN_VOICES; v++)
            for (k = 0; k < NSW; k++)
                if (d->hit[v][k])
                    last = (int)i;
    }
    if (fxb) {
        for (j = 0; j < NPARAMS_MAX; j++) {
            snd.v[T_FX][0][j] = fxb[4 + j];
            snd.v[T_FX][1][j] = fxb[28 + j];
            snd.v[T_MST][0][j] = fxb[52 + j];
        }
        snd.v[T_MIX][PART_909][MX_REV] = fxb[76];
        snd.v[T_MIX][PART_909][MX_DLY] = fxb[77];
        if (fx2)
            for (v = 0; v < TN_VOICES; v++) {
                snd.v[T_909][v][TN_POT_RSND] = fxb[80 + v] > 127 ? 127 : fxb[80 + v];
                snd.v[T_909][v][TN_POT_DSND] = fxb[88 + v] > 127 ? 127 : fxb[88 + v];
            }
        if (fx3)
            for (v = 0; v < TN_VOICES; v++) {
                snd.v[T_909][SH_LO_ROW][v] = fxb[96 + v] > 127 ? 127 : fxb[96 + v];
                snd.v[T_909][SH_HI_ROW][v] = fxb[104 + v] > 127 ? 127 : fxb[104 + v];
            }
        if (fx4)
            for (v = 0; v < TN_VOICES && v < 8; v++)
                snd.v[T_909][CHO_ROW][v] = fxb[113 + v] > 127 ? 127 : fxb[113 + v];
    } else
        engine_fx_defaults(&snd);
    ext_notes(b, n, total);                                 /* wip1141: the ARP notes of the file's second spot, if it has a good one (a plain .tnp: none) */
    return last;                                            /* >= 0: ok, the index of the last pattern with a hit */
}

KIT_API int kit_load(uint32_t n)
{
    const uint8_t *b = inbuf;
    int rc, v;
    uint8_t choke = 0, sc_mask = 0, sc_int, sc_in;
    if (n > KIT_BUF_SIZE)
        return -2;
    if (!ready) {
        engine_init(pats, &song, lanes, &snd);
        engine_notes(pats, &notes[0][0][0]);
        engine_out_loud(1);                                 /* the FM-1's default OUTPUT = LOUD */
        ready = 1;
    }
    seq_stop(&seq);
    flush();
    engine_voices_off();
    flush();
    loaded = 0;
    rc = unpack(b, n);
    if (rc < 0)
        return rc;
    last_pat = rc;
    engine_apply_sound(&snd);
    flush();                                                /* the queue is emptied before the next batch */
    for (v = 0; v < TN_VOICES && v < 8; v++) {
        choke |= (uint8_t)((b[TNP_HDR + (uint32_t)v * TNP_VOICE + 43u] & 1u) << v);
        sc_mask |= (uint8_t)(((b[TNP_HDR + (uint32_t)v * TNP_VOICE + 43u] >> 1) & 1u) << v);
    }
    {
        const uint32_t npat = b[9];
        const uint32_t tot = rd16(b + 4);
        const int has_fx = tot > TNP_SIZE(npat);
        const uint8_t *fxb = b + TNP_SIZE(npat);
        sc_int = has_fx ? (uint8_t)(fxb[78] > 127 ? 127 : fxb[78]) : 0;
        sc_in = has_fx ? (uint8_t)(fxb[79] & 7u) : 0;
    }
    seq.choke = choke;
    engine_tonic_choke(choke);
    engine_tonic_sidechain(sc_in, sc_int, sc_mask);
    engine_set_chorus(0);                                   /* the chorus is a send per track now (CHO_ROW) */
    seq.chain_on = 0;
    seq_chain(&seq, 0, 0);
    seq.vmute = b[11];                                      /* the preset's own mutes (Tonic voices 1-8) */
    seq.vsolo = 0;
    seq.mute = 0;
    seq.bpm = (float)rd16(b + 6) / 10.0f;
    seq.accent_q7 = 88;
    seq.gacc = 30;
    seq.send_clock = 0;
    seq.send_notes = 0;
    flush();
    loaded = 1;
    return 0;
}

KIT_API void kit_play(void)
{
    if (!loaded)
        return;
    seq_stop(&seq);
    flush();
    if (last_pat > 0) {                                     /* wip1157: several patterns: each one plays 2 times, then the next; after the last, back to a */
        int i;
        memset(&song, 0, sizeof song);
        song.len = (uint16_t)(last_pat + 1);
        for (i = 0; i <= last_pat && i < NSONG; i++) {
            song.bar[i].pat[TRK_DRUM] = (uint8_t)i;
            song.bar[i].mute = (uint8_t)(1u << 5);          /* repeats - 1 = 1: the bar plays 2 times (SONG_REP) */
        }
        seq_chain(&seq, 0, 0);
        seq.song_hold = 0;
        seq.song_on = 1;
        seq.song_start = 0;
        seq.song_pos = 0;
        seq.song_rep = 2;
    } else {
        seq.song_on = 0;
        seq_chain(&seq, 0, last_pat);                       /* one pattern only: it loops itself */
    }
    seq_cue(&seq, 0);                                       /* stopped: now */
    seq_start(&seq);
}

KIT_API void kit_stop(void)
{
    seq_stop(&seq);
    engine_voices_off();
}

KIT_API int kit_render(int n)
{
    int32_t blk[512];
    int done = 0, i;
    if (n < 1)
        return 0;
    if (n > KIT_MAX_RENDER)
        n = KIT_MAX_RENDER;
    if (!ready) {
        memset(outl, 0, (size_t)n * sizeof(float));
        memset(outr, 0, (size_t)n * sizeof(float));
        return n;
    }
    while (done < n) {
        int k = n - done > 256 ? 256 : n - done;
        engine_render(blk, (uint32_t)k);                    /* 24-bit in int32; LOUD = full scale at 2^23 (the host / emulator's own conversion) */
        for (i = 0; i < k; i++) {
            outl[done + i] = (float)blk[2 * i] / 8388608.0f;
            outr[done + i] = (float)blk[2 * i + 1] / 8388608.0f;
        }
        done += k;
    }
    return n;
}
