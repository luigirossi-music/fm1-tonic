/* SPDX-License-Identifier: GPL-3.0-only */
/* Backup and restore of the project over USB (tools/x0x_backup.py, web/backup/index.html), after Polly's
 * (fm1-polly firmware/src/backup.c). The project is storage.c's OBJ_SET, OBJ_SOUND and the packed stream OBJ_PAT0,
 * OBJ_PAT1, OBJ_SONG, OBJ_MOTION (project.c), each as stored, its format word first, so a backup of a project an
 * older X0X saved loads as project.c loads it. Not the panel's calibration (OBJ_PANEL: it belongs to the unit), not
 * the break loops in the sample slots (re-load them from their WAVs). Over the update's SysEx framing (ota.c:
 * F0 pack7(00 59 cmd len24 body ~sum(body)) F7); cmds 0x41..0x43 (ota.c has 0x11 and 0x30; editor.c its own
 * header, F0 7D 46 4C).
 *
 * The image (the backup file, .x0b, little-endian):
 *   head  "X0XB", u16 version 1, u16 count 6, u32 flags (bit 0: changes not yet saved left out: taken while
 *         playing, or their save failed), u32 CRC-32 of the 12 bytes before
 *   6 records, in object order (0 1 2 3 5 6): u16 object id, u16 length, u32 CRC-32 of the payload, the payload
 *         (length 0: the object absent; a restore makes it absent)
 *   tail  u32 CRC-32 of everything before
 * (CRC-32: zlib's, as storage.c's st_crc32.) Another firmware's backup (Polly's "PLYB"), another version or count:
 * refused (RS_E_HEAD) before anything is written.
 *
 * Backup (cmd 0x42 from the host, body "X0XB"): the device streams the image from its main loop, one frame at a
 * time (cmd 0x42, body: u32 offset + up to BU_CHUNK bytes; 161 wire bytes, 54 packets: it fits the SysEx TX ring
 * whole, so a frame never waits and the notes between frames go out as ever), then cmd 0x43 (u32 length, u32 CRC-32
 * of the whole image, u8 status, u8 flags). It plays on meanwhile (only reads of the flash). Stopped, what is not
 * saved yet is saved first; the saves wait until the stream ends. Each object is checked (st_current) at its turn
 * and its payload read from the flash frame by frame (the copy stays put: no save while it streams).
 *
 * Restore (cmd 0x41, body: u32 the image's length, u32 its CRC-32): refused while playing (STOP FIRST). Else the
 * device pulls the image with read requests (ota_read; addresses are the image's offsets) and
 *   1. checks the head, then each record: its id, its length, its payload's CRC-32, the image's CRC-32 (the tail and
 *      the host's), the length;
 *   2. stages each object as it comes into the copy storage.c would save it to next (the other of its A/B pair:
 *      erased, the payload programmed RS_CHUNK bytes at a time as they arrive, its CRC-32 checked, read back and
 *      checked again) WITHOUT its header: storage.c's header is the commit
 *      record of a copy, so a copy without one does not exist for st_load: the current project stays in charge;
 *   3. everything received and verified (a cut cable, a changed byte, a refused write: stops here, nothing changed):
 *      asks on the screen, RESTORE FROM USB? SEL yes / HOME no (60 s: no), stopped only;
 *   4. yes: commits. A journal record (RS_REC, in the update's staging area, unused but by an update) lists the 6
 *      headers to write; written and read back first, then the headers, then the record erased. A power loss after
 *      the record is valid is finished at the next boot (rs_boot: the headers written again, idempotent on NOR);
 *      before it, nothing happened. So the project changes whole or not at all.
 *   5. the project reloaded as at power-on (rs_reload); the result to the host: a read of RS_OK_ADDR, or
 *      RS_FAIL_ADDR | code. RS_ASK_ADDR is read just before the question (the host says so).
 * RAM (the pool): a frame's buffers, a 512-byte piece of a restore, the staging list; the flash does the rest.
 *
 * Hooks (main_fm1.c on the device, tests/backup_test.c on the host):
 *   rs_fetch(addr, p, n)  the image's bytes from the host (ota_read)                 0 = ok
 *   rs_note(addr)         a read of a reply address (ota_read of 8 bytes)           0 = the host answered
 *   rs_playing()          the sequencer plays (or a stop is pending)
 *   rs_begin()            a backup to restore: the screen is ours (then rs_show(pct))
 *   rs_show(pct)          progress 0..100
 *   rs_ask()              the question on the screen: 1 yes, 0 no (HOME, 60 s, playing)
 *   rs_reload()           the project from the flash again
 *   rs_rec_erase() rs_rec_prog(off, p, n) rs_rec_read(off, p, n)   the journal record's sector (RS_REC)
 *   bu_room()             a frame fits the TX ring now (it is empty): 1; not yet: 0; USB gone (unplugged,
 *                         suspended, not configured): -1, the backup given up
 *   bu_send(p, n)         one F0..F7 message to the host
 *   bu_flush()            stopped: what is unsaved saved (SAVE's save)
 *   bu_unsaved()          changes not saved yet (after bu_flush: its save failed)
 *   bu_hold(on)           the saves held (1) / free again (0)
 * and storage.c's st_read / st_erase / st_prog, st_current, st_sector; ota.c's ota_now_ms for the stall limit
 * (BU_STALL_MS without a frame going out: the backup given up, the saves free again). */
#ifndef BU_POOL
#define BU_POOL X0X_POOL
#endif
#define RS_REQ 0x41u                                  /* the host's requests (ota.c framing) */
#define BU_REQ 0x42u
#define BU_END 0x43u
#define RS_OK_ADDR 0xC0000000u
#define RS_ASK_ADDR 0xC1000000u
#define RS_FAIL_ADDR 0xCF000000u
#define BU_MAGIC 0x42583058u                          /* "X0XB" */
#define BU_VERSION 1u
#define BU_NOBJ 6u                                    /* the settings, the sound, the packed stream's four */
#define BU_HEAD 16u
#define BU_REC 8u
#define BU_CHUNK 128u                                 /* a backup frame's data */
#define BU_STALL_MS 2000u                             /* no frame out for this long: the backup given up */
#define BU_MAXIMG (BU_HEAD + BU_NOBJ * (BU_REC + ST_PAYLOAD_MAX) + 4u)
#define RS_REC 0x000E1000u                            /* the journal record: the update's staging area's 2nd sector */
#define RS_REC_MAGIC 0x31523058u                      /* "X0R1" */
enum { RS_E_SIZE = 1, RS_E_FETCH, RS_E_HEAD, RS_E_OBJ, RS_E_CRC, RS_E_TOTAL, RS_E_ERASE, RS_E_PROG, RS_E_VERIFY,
       RS_E_PLAYING, RS_E_NO, RS_E_COMMIT };

static int rs_fetch(uint32_t addr, uint8_t *dst, uint32_t n);
static int rs_note(uint32_t addr);
static int rs_playing(void);
static void rs_begin(void);
static void rs_show(uint32_t pct);
static int rs_ask(void);
static void rs_reload(void);
static int rs_rec_erase(void);
static int rs_rec_prog(uint32_t off, const void *src, uint32_t n);
static int rs_rec_read(uint32_t off, void *dst, uint32_t n);
static int bu_room(void);
static int bu_send(const uint8_t *p, uint32_t n);
static void bu_flush(void);
static int bu_unsaved(void);
static void bu_hold(int on);

#define RS_CHUNK 512u                                 /* a restore's read: one piece of a payload */
static uint8_t rs_buf[RS_CHUNK] __attribute__((aligned(4)));   /* wip740: RAM (bss), not the pool: the pool needs 8 KB spare */

static uint32_t bu_rd16(const uint8_t *p) { return (uint32_t)p[0] | (uint32_t)p[1] << 8; }
static uint32_t bu_rd32(const uint8_t *p) { return bu_rd16(p) | bu_rd16(p + 2) << 16; }
static void bu_wr16(uint8_t *p, uint32_t v) { p[0] = (uint8_t)v; p[1] = (uint8_t)(v >> 8); }
static void bu_wr32(uint8_t *p, uint32_t v) { bu_wr16(p, v); bu_wr16(p + 2, v >> 16); }
static uint32_t bu_obj(uint32_t i)                    /* record i's object: all of plat.h's but OBJ_PANEL */
{
    static const uint8_t O[BU_NOBJ] = {OBJ_SET, OBJ_SOUND, OBJ_PAT0, OBJ_PAT1, OBJ_SONG, OBJ_MOTION};
    return O[i];
}

static uint32_t bu_crc(uint32_t c, const uint8_t *p, uint32_t n)   /* zlib's crc32(c, p, n): chains */
{
    static const uint32_t T[16] = {
        0x00000000u, 0x1DB71064u, 0x3B6E20C8u, 0x26D930ACu, 0x76DC4190u, 0x6B6B51F4u, 0x4DB26158u, 0x5005713Cu,
        0xEDB88320u, 0xF00F9344u, 0xD6D6A3E8u, 0xCB61B38Cu, 0x9B64C2B0u, 0x86D3D2D4u, 0xA00AE278u, 0xBDBDF21Cu};
    c = ~c;
    while (n--) {
        c ^= *p++;
        c = (c >> 4) ^ T[c & 15u];
        c = (c >> 4) ^ T[c & 15u];
    }
    return ~c;
}

/* ------------------------------------------------------------- backup --- */
enum { BU_S_HEAD, BU_S_REC, BU_S_BODY, BU_S_TAIL, BU_S_END };
static struct {
    uint8_t on, state, i, flags, err;
    uint32_t off, crc;                                /* bytes sent, their CRC-32 */
    uint32_t last;                                    /* ota_now_ms() of the start / the last frame out */
    const uint8_t *p;                                 /* the segment being sent (0: the flash, from src) */
    uint32_t src, n, len;
    uint8_t seg[BU_HEAD];
} bu BU_POOL;

static uint8_t bu_msg[6 + 4 + BU_CHUNK + 1] BU_POOL, bu_wire[2 + ((6 + 4 + BU_CHUNK + 1) * 8 + 6) / 7] BU_POOL;

static int bu_frame(uint32_t cmd, const uint8_t *body, uint32_t n)   /* ota.c's framing, any body to BU_CHUNK + 4 */
{
    uint32_t i, s = 0, w;
    bu_msg[0] = 0;
    bu_msg[1] = 0x59;
    bu_msg[2] = (uint8_t)cmd;
    bu_msg[3] = (uint8_t)n;
    bu_msg[4] = (uint8_t)(n >> 8);
    bu_msg[5] = 0;
    for (i = 0; i < n; i++) {
        bu_msg[6 + i] = body[i];
        s += body[i];
    }
    bu_msg[6 + n] = (uint8_t)~s;
    bu_wire[0] = 0xF0;
    w = 1u + ota_pack7(bu_msg, 7u + n, bu_wire + 1);
    bu_wire[w++] = 0xF7;
    return bu_send(bu_wire, w);
}

/* the next segment of the image into bu.p / bu.n (bu.p 0: bu.n bytes of the flash at bu.src); 0 at the end */
static int bu_next(void)
{
    st_hdr_t h;
    int c;
    switch (bu.state) {
    case BU_S_HEAD:
        bu_wr32(bu.seg, BU_MAGIC);
        bu_wr16(bu.seg + 4, BU_VERSION);
        bu_wr16(bu.seg + 6, BU_NOBJ);
        bu_wr32(bu.seg + 8, bu.flags);
        bu_wr32(bu.seg + 12, bu_crc(0, bu.seg, 12));
        bu.p = bu.seg;
        bu.n = BU_HEAD;
        bu.state = BU_S_REC;
        bu.i = 0;
        return 1;
    case BU_S_REC:
        if (bu.i == BU_NOBJ) {                        /* the tail: the CRC of everything before (all sent) */
            bu_wr32(bu.seg, bu.crc);
            bu.p = bu.seg;
            bu.n = 4;
            bu.state = BU_S_TAIL;
            return 1;
        }
        bu.len = 0;                                   /* the object as st_load sees it (none, or damaged: absent) */
        c = st_current(bu_obj(bu.i), &h);             /* (its payload checked against its CRC-32) */
        if (c >= 0 && h.len <= ST_PAYLOAD_MAX) {
            bu.len = h.len;
            bu.src = st_sector(bu_obj(bu.i), (uint32_t)c) + ST_PAYLOAD_OFF;
        }
        bu_wr16(bu.seg, bu_obj(bu.i));
        bu_wr16(bu.seg + 2, bu.len);
        bu_wr32(bu.seg + 4, bu.len ? h.crc : 0u);         /* (the CRC-32 of nothing: 0) */
        bu.p = bu.seg;
        bu.n = BU_REC;
        bu.state = BU_S_BODY;
        return 1;
    case BU_S_BODY:
        bu.p = 0;
        bu.n = bu.len;
        bu.state = BU_S_REC;
        bu.i++;
        return 1;
    default:
        bu.state = BU_S_END;
        return 0;
    }
}

/* the host asked for a backup (again: from the start) */
static void bu_start(void)
{
    if (!rs_playing())
        bu_flush();
    bu.on = 1;
    bu.state = BU_S_HEAD;
    bu.flags = (uint8_t)(bu_unsaved() != 0);
    bu.err = 0;
    bu.off = bu.crc = 0;
    bu.n = 0;
    bu.last = ota_now_ms();
    bu_hold(1);
}

static void bu_stop(void)
{
    bu.on = 0;
    bu_hold(0);
}

/* the main loop: the next frame when the ring has room for it (one frame a pass) */
static void bu_step(void)
{
    uint8_t b[4 + BU_CHUNK];
    uint32_t n = 0;
    int r;
    if (!bu.on)
        return;
    r = bu_room();
    if (r <= 0) {                                     /* a cut cable: the ring never drains; USB gone: at once */
        if (r < 0 || ota_now_ms() - bu.last > BU_STALL_MS)
            bu_stop();
        return;
    }
    while (n < BU_CHUNK && !bu.err) {
        uint32_t k;
        if (!bu.n) {
            if (!bu_next())
                break;
            continue;
        }
        k = bu.n < BU_CHUNK - n ? bu.n : BU_CHUNK - n;
        if (bu.p) {
            for (uint32_t j = 0; j < k; j++)
                b[4 + n + j] = bu.p[j];
            bu.p += k;
        } else {
            if (st_read(bu.src, b + 4 + n, k))
                bu.err = 1;                           /* (the end frame says so) */
            bu.src += k;
        }
        bu.crc = bu_crc(bu.crc, b + 4 + n, k);
        bu.n -= k;
        n += k;
    }
    if (n && !bu.err) {
        bu_wr32(b, bu.off);
        bu_frame(BU_REQ, b, 4u + n);                  /* (a frame lost on a cable cut: the host sees the gap) */
        bu.off += n;
        bu.last = ota_now_ms();
        return;
    }
    bu_wr32(b, bu.off);                               /* the end: the length and the whole image's CRC-32 */
    bu_wr32(b + 4, bu.crc);
    b[8] = bu.err;
    b[9] = bu.flags;
    bu_frame(BU_END, b, 10);
    bu_stop();
}

/* ------------------------------------------------------------ restore --- */
typedef struct {
    uint16_t obj, copy;
    uint32_t seq, len, crc;
} rs_ent_t;
static struct {
    uint32_t magic, n;
    rs_ent_t e[BU_NOBJ];
    uint32_t crc;
} rs_rec __attribute__((aligned(4))) BU_POOL;

static void rs_head(const rs_ent_t *e, st_hdr_t *h)   /* the header storage.c would write: the copy's commit */
{
    h->magic = ST_MAGIC;
    h->type = e->obj;
    h->slot = e->copy;
    h->seq = e->seq;
    h->len = e->len;
    h->crc = e->crc;
    h->rsv[0] = h->rsv[1] = 0xFFFFFFFFu;
    h->hcrc = st_crc32(h, sizeof *h - 4u);
}

/* object e->obj's payload, e->len bytes at the image's offset pos, fetched piece by piece into the copy its next save
 * would take, without its header (so not there yet for st_load); the seq that will make it current. *c: the image's
 * CRC-32 so far, the payload added */
static int rs_stage(rs_ent_t *e, uint32_t pos, uint32_t *c)
{
    st_hdr_t h;
    int cur = st_current(e->obj, &h);
    uint32_t base, off, k, pc = 0;
    e->copy = (uint16_t)(cur == 0 ? 1u : 0u);
    e->seq = cur < 0 ? 1u : h.seq + 1u;
    base = st_sector(e->obj, e->copy);
    if (st_erase(base))
        return RS_E_ERASE;
    for (off = 0; off < e->len; off += RS_CHUNK) {
        uint32_t n = e->len - off > RS_CHUNK ? RS_CHUNK : e->len - off;
        if (rs_fetch(pos + off, rs_buf, n))
            return RS_E_FETCH;
        pc = bu_crc(pc, rs_buf, n);
        *c = bu_crc(*c, rs_buf, n);
        for (k = 0; k < n; k += 256u)
            if (st_prog(base + ST_PAYLOAD_OFF + off + k, rs_buf + k, n - k > 256u ? 256u : n - k))
                return RS_E_PROG;
    }
    if (pc != e->crc)
        return RS_E_CRC;
    if (st_read(base, &h, sizeof h))
        return RS_E_VERIFY;
    for (off = 0; off < sizeof h; off++)              /* its header still erased: the copy not there */
        if (((const uint8_t *)&h)[off] != 0xFFu)
            return RS_E_VERIFY;
    for (off = 0, pc = 0; off < e->len; off += RS_CHUNK) {   /* read back */
        uint32_t n = e->len - off > RS_CHUNK ? RS_CHUNK : e->len - off;
        if (st_read(base + ST_PAYLOAD_OFF + off, rs_buf, n))
            return RS_E_VERIFY;
        pc = bu_crc(pc, rs_buf, n);
    }
    return pc == e->crc ? 0 : RS_E_VERIFY;
}

static int rs_rec_valid(void)
{
    return rs_rec.magic == RS_REC_MAGIC && rs_rec.n == BU_NOBJ &&
           rs_rec.crc == bu_crc(0, (const uint8_t *)&rs_rec, sizeof rs_rec - 4u);
}

/* the staged copies' headers (the record's), each written unless already there; 0 = all there */
static int rs_heads(void)
{
    int rc = 0;
    for (uint32_t i = 0; i < BU_NOBJ; i++) {
        st_hdr_t h, f;
        const rs_ent_t *e = &rs_rec.e[i];
        uint32_t base = st_sector(e->obj, e->copy);
        rs_head(e, &h);
        if (st_read(base, &f, sizeof f))
            rc = -1;
        else if (memcmp(&f, &h, sizeof h) && st_prog(base, &h, sizeof h))
            rc = -1;
    }
    for (uint32_t i = 0; i < BU_NOBJ; i++) {          /* each the current copy now */
        st_hdr_t h;
        const rs_ent_t *e = &rs_rec.e[i];
        if (st_current(e->obj, &h) != (int)e->copy || h.seq != e->seq || h.crc != e->crc || h.len != e->len)
            rc = -1;
    }
    return rc;
}

/* boot: a commit cut short (a power loss after its record was written) finished: 1; 0 none; -1 failed */
static int rs_boot(void)
{
    uint8_t b[4];
    uint32_t i;
    int rc;
    if (rs_rec_read(0, &rs_rec, sizeof rs_rec))
        return -1;
    if (!rs_rec_valid()) {
        for (i = 0; i < 4u; i++)                     /* a record half written or half erased: nothing to do; gone */
            b[i] = ((const uint8_t *)&rs_rec)[i];
        if (bu_rd32(b) != 0xFFFFFFFFu)
            rs_rec_erase();
        return 0;
    }
    for (i = 0; i < BU_NOBJ; i++)                     /* (a record of objects storage.c does not have: ignored) */
        if (rs_rec.e[i].obj != bu_obj(i) || rs_rec.e[i].copy > 1u || rs_rec.e[i].len > ST_PAYLOAD_MAX) {
            rs_rec_erase();
            return 0;
        }
    rc = rs_heads();
    if (rc == 0)
        rs_rec_erase();
    return rc ? -1 : 1;
}

/* every object staged: the record, the headers, the record gone. 0 = the new set is current */
static int rs_commit(void)
{
    uint32_t off;
    rs_rec.magic = RS_REC_MAGIC;
    rs_rec.n = BU_NOBJ;
    rs_rec.crc = bu_crc(0, (const uint8_t *)&rs_rec, sizeof rs_rec - 4u);
    if (rs_rec_erase())
        return RS_E_ERASE;
    for (off = 0; off < sizeof rs_rec; off += 256u) {
        uint32_t n = sizeof rs_rec - off > 256u ? 256u : sizeof rs_rec - off;
        if (rs_rec_prog(off, (const uint8_t *)&rs_rec + off, n))
            return RS_E_PROG;
    }
    {   /* read back: a record that is not whole commits nothing (the old set stays) */
        uint32_t want = rs_rec.crc;
        if (rs_rec_read(0, &rs_rec, sizeof rs_rec) || !rs_rec_valid() || rs_rec.crc != want) {
            rs_rec_erase();
            return RS_E_VERIFY;
        }
    }
    if (rs_heads())                                   /* (the record stays: the next boot tries again) */
        return RS_E_COMMIT;
    rs_rec_erase();
    return 0;
}

/* the host's restore request: the image of len bytes, CRC-32 crc. Returns 0 (restored) or RS_E_*; the host is told
 * either way (rs_note); *begun: the screen was taken (a backup was coming) */
static int restore_rx(uint32_t len, uint32_t crc, int *begun_out)
{
    uint8_t hd[BU_HEAD];
    uint32_t c, pos, i;
    int rc = 0, begun = 0;
    if (rs_playing()) {
        rc = RS_E_PLAYING;
        goto out;
    }
    if (len < BU_HEAD + BU_NOBJ * BU_REC + 4u || len > BU_MAXIMG) {
        rc = RS_E_SIZE;
        goto out;
    }
    if (rs_fetch(0, hd, BU_HEAD)) {
        rc = RS_E_FETCH;
        goto out;
    }
    if (bu_rd32(hd) != BU_MAGIC || bu_rd16(hd + 4) != BU_VERSION || bu_rd16(hd + 6) != BU_NOBJ ||
        bu_rd32(hd + 12) != bu_crc(0, hd, 12)) {
        rc = RS_E_HEAD;
        goto out;
    }
    rs_begin();
    begun = 1;
    rs_show(0);
    c = bu_crc(0, hd, BU_HEAD);
    pos = BU_HEAD;
    for (i = 0; i < BU_NOBJ; i++) {
        rs_ent_t *e = &rs_rec.e[i];
        uint8_t r[BU_REC];
        if (rs_fetch(pos, r, BU_REC)) {
            rc = RS_E_FETCH;
            goto out;
        }
        c = bu_crc(c, r, BU_REC);
        pos += BU_REC;
        e->obj = (uint16_t)bu_rd16(r);
        e->len = bu_rd16(r + 2);
        e->crc = bu_rd32(r + 4);
        if (e->obj != bu_obj(i) || e->len > ST_PAYLOAD_MAX || pos + e->len + 4u > len) {
            rc = RS_E_OBJ;
            goto out;
        }
        if ((rc = rs_stage(e, pos, &c)) != 0)
            goto out;
        pos += e->len;
        rs_show((i + 1u) * 90u / BU_NOBJ);
    }
    {
        uint8_t t[4];
        if (rs_fetch(pos, t, 4)) {
            rc = RS_E_FETCH;
            goto out;
        }
        if (bu_rd32(t) != c || pos + 4u != len || bu_crc(c, t, 4) != crc) {
            rc = RS_E_TOTAL;
            goto out;
        }
    }
    if (rs_playing()) {                               /* (started meanwhile: MIDI start) */
        rc = RS_E_PLAYING;
        goto out;
    }
    rs_note(RS_ASK_ADDR);                             /* the host: "confirm on the FM-1" */
    if (!rs_ask()) {
        rc = RS_E_NO;
        goto out;
    }
    if (rs_playing()) {
        rc = RS_E_PLAYING;
        goto out;
    }
    rs_show(95);
    if ((rc = rs_commit()) != 0) {
        if (rc == RS_E_COMMIT)
            rs_reload();                              /* (headers part written: what the flash holds now) */
        goto out;
    }
    rs_reload();
    rs_show(100);
out:
    rs_note(rc ? RS_FAIL_ADDR | (uint32_t)rc : RS_OK_ADDR);
    if (begun_out)
        *begun_out = begun;
    return rc;
}

/* --------------------------------------------------- the user presets --- */
/* The 32 user preset slots (9-40) over USB, for "Back up my presets" (wip183, step B1; B2 will add put / erase).
 * Request from the host (cmd 0x44, body u8 sub + u8 slot 0..31):
 *   sub 1 LIST: the device answers one frame, cmd 0x45: u32 mask (bit n: slot n holds a whole preset), then 32 x u16
 *               the blob's length (0: empty or damaged; slots 22..31 are always 0 since wip654, the frame keeps its 32 entries)
 *   sub 2 GET:  frames cmd 0x46 (u8 slot, u32 offset, up to PG_CHUNK bytes of the TNP1 blob), one a main-loop pass as
 *               the backup does, then cmd 0x47: u8 slot, u32 length, u32 CRC-32 of the blob, u8 status
 *               (0 ok, 1 the slot is empty / damaged / not 0..31, 2 flash read failed or the CRC differs, 3 busy: a
 *               backup or another request is running). The blob is the payload storage.c holds, 1..3840 bytes.
 * The project backup and a restore are not touched (separate state; a request while one runs gets status 3). The
 * saves are held while a GET streams. Only reads of the flash. */
#define PG_REQ 0x44u
#define PG_LIST 0x45u
#define PG_DATA 0x46u
#define PG_END 0x47u
#define PG_CHUNK 120u
#define PG_SUB_XLIST 5u                               /* wip669: sub 5 / 6 = the same lists for the second spots */
#define PG_SUB_XLISTX 6u
#define PG_SUB_LISTX 4u                               /* wip668: sub 4 = LIST of places 1-8 (override slots 32..39): cmd 0x45, body u8 mask (bit n: slot 32 + n) + 8 x u16 lengths = 17 bytes (the 32-entry list is 68) */
#define PG_LISTN 32u                                  /* wip667: the LIST frame always has 32 length entries (the page and the old backups know 32 slots); slots 22..31 are not user places any more (wip654) and answer 0 = empty */
enum { PG_K_NONE, PG_K_LIST, PG_K_GET, PG_K_LISTX };
static int pg_slot_ok(uint32_t slot)                  /* wip668: a user place 9-30 (slot 0..21) or a place 1-8 (slot 32..39) */
{
    return slot < ST_PRESET_N || (slot >= 32u && slot < 40u);
}
/* wip669: the SECOND SPOT of a place (song, motion lanes, ARP notes; project.c ext_spot.c 'TEX2'): the same requests with bit 7 of the slot byte set.
 * Requests: GET (0x44 sub 2, slot | 0x80): frames 0x46 / 0x47 carry the slot byte with bit 7; LIST sub 5 (slots 0..31, as sub 1) and sub 6 (places 1-8, as sub 4);
 * PUT (0x48) and ERASE (0x49) with slot | 0x80. A put needs the 'TEX2' head. */
#define PG_EXT 0x80u
static int pg_info(uint32_t ext, int slot, uint32_t *l, uint32_t *c, uint32_t *a) { return ext ? st_ext_info(slot, l, c, a) : st_preset_info(slot, l, c, a); }
static struct {
    uint8_t kind, slot, status, ext;
    uint32_t off, len, crc, hcrc, src, last;
} bpg BU_POOL;

static void pg_stop(void)
{
    if (bpg.kind == PG_K_GET)
        bu_hold(0);
    bpg.kind = PG_K_NONE;
}

/* the host's request: sub 1 list, sub 2 get slot */
static void pg_start(uint32_t sub, uint32_t slot)
{
    uint32_t l, c, a;
    if (bu.on || bpg.kind != PG_K_NONE) {              /* busy: a get is told so (status 3); a list is asked again */
        uint8_t b[10];
        if (sub == 2u && bu_room() > 0) {
            b[0] = (uint8_t)slot;
            bu_wr32(b + 1, 0);
            bu_wr32(b + 5, 0);
            b[9] = 3;
            bu_frame(PG_END, b, 10);
        }
        return;
    }
    bpg.slot = (uint8_t)slot;                          /* the wire byte, bit 7 = the second spot */
    bpg.ext = (slot & PG_EXT) && sub == 2u ? 1u : (sub == PG_SUB_XLIST || sub == PG_SUB_XLISTX) ? 1u : 0u;
    slot &= ~PG_EXT;
    bpg.off = bpg.crc = bpg.len = bpg.hcrc = bpg.src = 0;
    bpg.status = 0;
    bpg.last = ota_now_ms();
    if (sub == 1u || sub == PG_SUB_XLIST) {
        bpg.kind = PG_K_LIST;
    } else if (sub == PG_SUB_LISTX || sub == PG_SUB_XLISTX) {
        bpg.kind = PG_K_LISTX;
    } else if (sub == 2u) {
        if (!pg_slot_ok(slot) || pg_info(bpg.ext, (int)slot, &l, &c, &a)) {
            bpg.status = 1;
        } else {
            bpg.len = l;
            bpg.hcrc = c;
            bpg.src = a;
        }
        bpg.kind = PG_K_GET;
        bu_hold(1);
    }
}

/* the main loop: the next frame when the ring has room (one frame a pass) */
static void pg_step(void)
{
    uint8_t b[5 + PG_CHUNK];
    uint32_t i, n;
    int r;
    if (bpg.kind == PG_K_NONE)
        return;
    r = bu_room();
    if (r <= 0) {                                     /* USB gone: at once; a cable cut: after the stall limit */
        if (r < 0 || ota_now_ms() - bpg.last > BU_STALL_MS)
            pg_stop();
        return;
    }
    if (bpg.kind == PG_K_LIST) {
        uint8_t l[4 + 2 * PG_LISTN];
        uint32_t mask = 0, len, crc, addr;
        for (i = 0; i < PG_LISTN; i++) {
            len = 0;
            if (pg_info(bpg.ext, (int)i, &len, &crc, &addr) == 0)
                mask |= 1u << i;
            else
                len = 0;
            bu_wr16(l + 4 + 2 * i, len);
        }
        bu_wr32(l, mask);
        bu_frame(PG_LIST, l, sizeof l);
        pg_stop();
        return;
    }
    if (bpg.kind == PG_K_LISTX) {
        uint8_t l[1 + 2 * 8];
        uint32_t len, crc, addr;
        l[0] = 0;
        for (i = 0; i < 8; i++) {
            len = 0;
            if (pg_info(bpg.ext, (int)(32 + i), &len, &crc, &addr) == 0)
                l[0] |= (uint8_t)(1u << i);
            else
                len = 0;
            bu_wr16(l + 1 + 2 * i, len);
        }
        bu_frame(PG_LIST, l, sizeof l);
        pg_stop();
        return;
    }
    if (!bpg.status && bpg.off < bpg.len) {
        n = bpg.len - bpg.off < PG_CHUNK ? bpg.len - bpg.off : PG_CHUNK;
        if (st_read(bpg.src + bpg.off, b + 5, n)) {
            bpg.status = 2;
        } else {
            bpg.crc = bu_crc(bpg.crc, b + 5, n);
            b[0] = bpg.slot;
            bu_wr32(b + 1, bpg.off);
            bu_frame(PG_DATA, b, 5u + n);
            bpg.off += n;
            bpg.last = ota_now_ms();
            return;
        }
    }
    if (!bpg.status && bpg.crc != bpg.hcrc)
        bpg.status = 2;
    b[0] = bpg.slot;
    bu_wr32(b + 1, bpg.off);
    bu_wr32(b + 5, bpg.crc);
    b[9] = bpg.status;
    bu_frame(PG_END, b, 10);
    pg_stop();
}

/* ------------------------------------------- the user presets: put, erase --- */
/* Step B2 (wip185). PUT (cmd 0x48, body u8 slot + u32 length + u32 CRC-32 of the blob): refused while playing. Like
 * the restore the device pulls the blob with read requests (rs_fetch; addresses are the blob's offsets), TWICE:
 *   1. checks it whole (TNP1 head: magic, npat 1..16, the u16 total == the length == 392 + 196 x npat, or + 80 with the 'TFX1' trailer; the CRC-32)
 *      before anything is written: a bad blob, a cut cable or a wrong CRC leaves the slot as it was;
 *   2. erases the slot, programs the pieces as they arrive (their CRC-32 checked again), the header last, read back.
 *      From the erase on, a cut cable or a power cut loses THAT slot only (32 slots, no A/B copies, as SAVE AS).
 * No question on the FM-1's screen (the page asks before it restores or clears). The result as the restore's: a read
 * of RS_OK_ADDR, or RS_FAIL_ADDR | RS_E_* (SIZE, FETCH, HEAD, CRC, ERASE, PROG, VERIFY, PLAYING; OBJ: slot > 31).
 * ERASE (cmd 0x49, body u8 slot): the slot's sector erased; the answer one frame cmd 0x47 (u8 slot, 0, 0, status:
 * 0 ok, 1 slot > 31, 4 playing (refused), 5 the erase failed). Idempotent: asked again if no answer. */
#define PG_PUT 0x48u
#define PG_ERASE 0x49u
#define PG_TNP_MIN 588u                               /* 392 + 196 x 1 pattern (tnp.h TNP_SIZE(1)) */

static int pg_tnp_ok(const uint8_t *b, uint32_t len)  /* the head of a TNP1 blob of len bytes */
{
    uint32_t npat;
    if (b[0] != 'T' || b[1] != 'N' || b[2] != 'P' || b[3] != '1')
        return 0;
    npat = b[9];
    return npat >= 1u && npat <= 16u && bu_rd16(b + 4) == len
           && (len == 392u + 196u * npat || len == 392u + 196u * npat + 80u || len == 392u + 196u * npat + 96u || len == 392u + 196u * npat + 112u || len == 392u + 196u * npat + 121u || len == 392u + 196u * npat + 291u || len == 392u + 196u * npat + 307u);   /* wip736: TFX4; wip856: TFX5 (sound B); wip886: TFX6 (the two points) */   /* wip227 / wip242: with or without the TFX1 / TFX2 trailer (tnp.h TNP_FX_LEN, TNP_FX2_LEN; the tag is checked when the preset loads) */
}

static int pg_ext_ok(const uint8_t *b, uint32_t len)  /* wip669: the head of a second spot: 'TEX2' (ext_spot.c; its own CRCs are checked when a place loads) */
{
    return len >= 21u && b[0] == 'T' && b[1] == 'E' && b[2] == 'X' && b[3] == '2';
}

static int preset_put(uint32_t slot, uint32_t len, uint32_t crc)
{
    uint32_t off, c = 0, n, ext = slot & PG_EXT;
    if (rs_playing())
        return RS_E_PLAYING;
    slot &= ~PG_EXT;
    if (!pg_slot_ok(slot))
        return RS_E_OBJ;
    if (len < (ext ? 21u : PG_TNP_MIN) || len > ST_PAYLOAD_MAX)
        return RS_E_SIZE;
    for (off = 0; off < len; off += RS_CHUNK) {       /* 1. fetch and check, write nothing */
        n = len - off > RS_CHUNK ? RS_CHUNK : len - off;
        if (rs_fetch(off, rs_buf, n))
            return RS_E_FETCH;
        if (off == 0 && !(ext ? pg_ext_ok(rs_buf, len) : pg_tnp_ok(rs_buf, len)))
            return RS_E_HEAD;
        c = bu_crc(c, rs_buf, n);
    }
    if (c != crc)
        return RS_E_CRC;
    if (rs_playing())
        return RS_E_PLAYING;
    if (ext ? st_ext_erase((int)slot) : st_preset_erase((int)slot))   /* 2. from here the slot is lost if it stops */
        return RS_E_ERASE;
    for (off = 0, c = 0; off < len; off += RS_CHUNK) {
        uint32_t k;
        n = len - off > RS_CHUNK ? RS_CHUNK : len - off;
        if (rs_fetch(off, rs_buf, n))
            return RS_E_FETCH;
        c = bu_crc(c, rs_buf, n);
        for (k = 0; k < n; k += 256u)
            if ((ext ? st_ext_write : st_preset_write)((int)slot, off + k, rs_buf + k, n - k > 256u ? 256u : n - k))
                return RS_E_PROG;
    }
    if (c != crc)
        return RS_E_CRC;
    return (ext ? st_ext_commit : st_preset_commit)((int)slot, len, crc) ? RS_E_VERIFY : 0;
}

/* the host's put request: 0 = stored; the host is told either way (rs_note) */
static int preset_put_rx(uint32_t slot, uint32_t len, uint32_t crc)
{
    int rc = preset_put(slot, len, crc);
    rs_note(rc ? RS_FAIL_ADDR | (uint32_t)rc : RS_OK_ADDR);
    return rc;
}

/* the host's erase request: the status sent (0 ok, 1 out of range, 4 playing, 5 failed) */
static int preset_erase_rx(uint32_t slot)
{
    uint8_t b[10];
    int st = 0;
    uint32_t wire = slot, ext = slot & PG_EXT;
    slot &= ~PG_EXT;
    if (!pg_slot_ok(slot))
        st = 1;
    else if (rs_playing())
        st = 4;
    else if (ext ? st_ext_erase((int)slot) : st_preset_erase((int)slot))
        st = 5;
    b[0] = (uint8_t)wire;
    bu_wr32(b + 1, 0);
    bu_wr32(b + 5, 0);
    b[9] = (uint8_t)st;
    if (bu_room() > 0)
        bu_frame(PG_END, b, 10);
    return st;
}
