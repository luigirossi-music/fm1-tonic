/* SPDX-License-Identifier: MPL-2.0
 * Copyright (C) 2026 Kerem Kilic (Ellic Studio)
 * Copyright (C) 2026 Adrien Tibi (Recursive Field Instruments)
 * Ported from Melodee; source revisions and MPL permission: see NOTICE.
 * wip1017 (USB host U3): the model of the SIE and of the devices (docs/bsp_ref/usb_host_test.c, felucca-bsp) used against OUR usb.c
 * (firmware/src/usb.c with usb_host.c): a fake keyboard-class MIDI device on the port. What is tested here: the host's input
 * reaches our ring (clock, start / stop, notes), the clock out / notes out ring reaches the device's OUT endpoint (24 clocks per beat),
 * a session that ends flushes the ring and tells the main loop (usb_midi_lost_take), a new session counts a link. It does not test the
 * controller (the register sequences need a bench). Build: see tests/run_tests.sh ('usb_host_wire'). */
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include "../../firmware/hal/fm1_usb.h"

/* ------------------------------------------------------- the devices --- */
enum { KBD, HUB, STICK, NDEV };
typedef struct {
    uint8_t addr, cfg, alt, present, in_default;
    uint8_t cls, mps0;
    const uint8_t *cfgd;
    uint16_t cfglen;
    uint8_t ports;                      /* hub: downstream devices by port (1-based), 0 = empty */
    uint8_t port_dev[8], port_pow[8], port_en[8], port_chg[8];
    uint32_t seen_set_cfg, seen_set_if, seen_probe;
} dev_t_;
static dev_t_ dev[NDEV];
static uint8_t kbd_cfg[128], stick_cfg[64], hub_cfg[32];
static uint16_t kbd_cfg_len;
static int root;                        /* the device on the root port, -1 none */
static uint8_t str_on;                  /* the devices answer string requests (the keyboard has a product string) */
static const char *str_product = "Test Keys 25";
static uint32_t str_reads;              /* the keyboard's product string read */
static dev_t_ *dflt;                    /* the device answering at address 0 */

static uint16_t build_kbd_cfg(uint8_t *d, int with_out)
{
    static const uint8_t body[] = {
        9, 4, 0, 0, 0, 1, 1, 0, 0,                      /* IF0 audio control */
        9, 0x24, 1, 0, 1, 9, 0, 1, 1,
        9, 4, 1, 0, 2, 1, 3, 0, 0,                      /* IF1 MIDI streaming, two endpoints */
        7, 0x24, 1, 0, 1, 0x41, 0,
        6, 0x24, 2, 1, 1, 0,
        9, 0x24, 3, 1, 3, 1, 2, 1, 0,
        9, 5, 0x02, 2, 64, 0, 0, 0, 0,                  /* OUT first, as many devices list it */
        5, 0x25, 1, 1, 1,
        9, 5, 0x81, 2, 64, 0, 0, 0, 0,                  /* EP1 IN bulk */
        5, 0x25, 1, 1, 3,
    };
    uint16_t n = 9u + sizeof body;
    static const uint8_t head[9] = {9, 2, 0, 0, 2, 1, 0, 0x80, 50};
    memcpy(d, head, 9);
    memcpy(d + 9, body, sizeof body);
    if (!with_out) {
        memmove(d + 58, d + 72, n - 72u);              /* remove OUT and its class-specific descriptor */
        n -= 14;
        d[31] = 1;
    }
    d[2] = (uint8_t)n;
    d[3] = (uint8_t)(n >> 8);
    return n;
}

static void devices_init(void)
{
    static const uint8_t stick[] = {9, 2, 32, 0, 1, 1, 0, 0x80, 50, 9, 4, 0, 0, 2, 8, 6, 0x50, 0,
                                    7, 5, 0x81, 2, 64, 0, 0, 7, 5, 0x02, 2, 64, 0, 0};
    static const uint8_t hub[] = {9, 2, 25, 0, 1, 1, 0, 0xE0, 50, 9, 4, 0, 0, 1, 9, 0, 0, 0,
                                  7, 5, 0x81, 3, 1, 0, 12};
    memset(dev, 0, sizeof dev);
    kbd_cfg_len = build_kbd_cfg(kbd_cfg, 1);
    memcpy(stick_cfg, stick, sizeof stick);
    memcpy(hub_cfg, hub, sizeof hub);
    dev[KBD] = (dev_t_){.present = 1, .cls = 0, .mps0 = 64, .cfgd = kbd_cfg, .cfglen = kbd_cfg_len};
    dev[HUB] = (dev_t_){.present = 1, .cls = 9, .mps0 = 64, .cfgd = hub_cfg, .cfglen = 25, .ports = 4};
    dev[STICK] = (dev_t_){.present = 1, .cls = 0, .mps0 = 8, .cfgd = stick_cfg, .cfglen = 32};
    root = -1;
    dflt = 0;
}

/* --------------------------------------------------- the SIE and bus --- */
static uint8_t regs[8][32], common[16], index_reg, rsp[512];
static uint32_t rsp_len, rsp_pos, ep_cnt[5];
static void *ep_radr[5];
static void *ep_tadr[5];
static uint32_t USB_CON0, line_state;
static uint8_t bus_dead;                /* nothing answers (cable pulled) */
static uint8_t ep0_timeout;             /* SETUP stays busy until the driver's deadline */
static uint32_t slow_until;              /* nothing answers before this many root resets (a device slow after a reset) */
static uint8_t devctl_ls;               /* the device is low speed */
static uint32_t ctl_requests, setup_requests, rx_toggle_clears;
static uint32_t tx_toggle_clears, off_count;
static uint32_t root_resets, host_attaches, port_resets[8];
static uint32_t wire[512], wire_n;
static dev_t_ *pend_dev;
static uint8_t pend_addr;
static uint8_t rx_q[8][64];
static uint8_t rx_n[8];
static uint32_t rx_head, rx_tail;

static dev_t_ *by_addr(uint8_t a)
{
    int i;
    if (a == 0)
        return dflt;
    for (i = 0; i < NDEV; i++)
        if (dev[i].present && dev[i].addr == a && !dev[i].in_default)
            return &dev[i];
    return 0;
}

static void bus_reset(void)
{
    int i;
    root_resets++;
    for (i = 0; i < NDEV; i++) {
        dev[i].addr = 0;
        dev[i].cfg = 0;
        memset(dev[i].port_pow, 0, sizeof dev[i].port_pow);
        memset(dev[i].port_en, 0, sizeof dev[i].port_en);
        memset(dev[i].port_chg, 0, sizeof dev[i].port_chg);
    }
    dflt = root >= 0 ? &dev[root] : 0;
}

static int hub_port_dev(dev_t_ *h, uint32_t port)
{
    return port >= 1 && port <= h->ports ? (int)h->port_dev[port] - 1 : -1;
}

/* a SETUP packet to `d`: fill rsp, return 1 if answered, 0 if stalled */
static int answer(dev_t_ *d, const uint8_t *s)
{
    uint8_t rt = s[0], rq = s[1];
    uint16_t val = (uint16_t)(s[2] | s[3] << 8), idx = (uint16_t)(s[4] | s[5] << 8), len = (uint16_t)(s[6] | s[7] << 8);
    uint32_t n = 0;
    rsp_len = rsp_pos = 0;
    ctl_requests++;
    if (rt == 0x80 && rq == 6 && (val >> 8) == 1) {
        d->seen_probe++;
        uint8_t dd[18] = {18, 1, 0x00, 0x02, d->cls, 0, 0, d->mps0, 0x09, 0x12, 1, 0, 0, 1, 1, 2, 0, 1};
        memcpy(rsp, dd, 18);
        n = 18;
    } else if (rt == 0x80 && rq == 6 && (val >> 8) == 2) {
        memcpy(rsp, d->cfgd, d->cfglen);
        n = d->cfglen;
    } else if (rt == 0x80 && rq == 6 && (val >> 8) == 3 && str_on) {   /* strings: languages, then iProduct (2) */
        uint32_t i;
        if ((val & 0xFFu) == 0) {
            static const uint8_t langs[4] = {4, 3, 0x09, 0x04};
            memcpy(rsp, langs, 4);
            n = 4;
        } else if ((val & 0xFFu) == 2 && idx == 0x0409 && d == &dev[KBD]) {
            for (i = 0; str_product[i]; i++) {
                rsp[2 + 2 * i] = (uint8_t)str_product[i];
                rsp[3 + 2 * i] = str_product[i] == '\x01' ? 0x20 : 0;   /* (\x01: a non-ASCII character, U+2001) */
            }
            rsp[0] = (uint8_t)(2 + 2 * i);
            rsp[1] = 3;
            n = rsp[0];
            str_reads++;
        } else {
            return 0;
        }
    } else if (rt == 0xA0 && rq == 6 && val == 0x2900 && d->ports) {
        uint8_t hd[9] = {9, 0x29, d->ports, 0, 0, 10, 0, 0, 0xFF};
        memcpy(rsp, hd, 9);
        n = 9;
    } else if (rt == 0x00 && rq == 5) {
        pend_dev = d;                                   /* takes effect after the status stage */
        pend_addr = (uint8_t)val;
    } else if (rt == 0x00 && rq == 9) {
        d->cfg = (uint8_t)val;
        d->seen_set_cfg++;
    } else if (rt == 0x01 && rq == 11) {
        d->alt = (uint8_t)val;
        d->seen_set_if++;
    } else if (rt == 0x23 && rq == 3 && d->ports) {
        int c = hub_port_dev(d, idx);
        if (val == 8)
            d->port_pow[idx] = 1;
        if (val == 4 && d->port_pow[idx]) {
            port_resets[idx]++;
            d->port_en[idx] = 1;
            d->port_chg[idx] |= 0x10;
            if (c >= 0) {
                dev[c].addr = 0;
                dev[c].in_default = 1;
                dflt = &dev[c];
            }
        }
    } else if (rt == 0x23 && rq == 1 && d->ports) {
        if (val == 16)
            d->port_chg[idx] &= (uint8_t)~1u;
        if (val == 20)
            d->port_chg[idx] &= (uint8_t)~0x10u;
    } else if (rt == 0xA3 && rq == 0 && d->ports) {
        int c = hub_port_dev(d, idx);
        uint32_t st = (c >= 0 && d->port_pow[idx] ? 1u : 0u) | (d->port_en[idx] ? 2u : 0u) | 0x100u;
        rsp[0] = (uint8_t)st;
        rsp[1] = (uint8_t)(st >> 8);
        rsp[2] = d->port_chg[idx];
        rsp[3] = 0;
        n = 4;
    } else {
        return 0;
    }
    rsp_len = n < len ? n : len;
    return 1;
}

static void deliver_rx(void)            /* an IN request is pending on EP1 and the keyboard has something */
{
    dev_t_ *d;
    if (regs[1][20] & 1u || !(regs[1][20] & 0x20u))
        return;
    if (bus_dead) {
        regs[1][20] = 0x04;
        return;
    }
    d = by_addr(common[0]);
    if (!d || d != &dev[KBD] || rx_head == rx_tail)
        return;
    assert(ep_radr[1]);                                 /* the host code gave EP1 its buffer */
    memcpy(ep_radr[1], rx_q[rx_tail % 8], rx_n[rx_tail % 8]);
    regs[1][22] = rx_n[rx_tail % 8];
    regs[1][23] = 0;
    rx_tail++;
    regs[1][20] = 1;
}

static int csr0_rx_kept;                                /* EP0 as the device's: writing 0 clears SentStall only */
static void mock_write(uint32_t r, uint32_t v)
{
    if (r == 14) {
        index_reg = (uint8_t)v;
    } else if (csr0_rx_kept && index_reg == 0 && r == 17 && !v) {
        regs[0][17] &= 1u;                              /* the device's SentStall cleared: RxPktRdy stays */
    } else if (r == 1 && (v & 8u)) {                    /* POWER: bus reset */
        bus_reset();
        common[r] = (uint8_t)v;
    } else if (r < 16) {
        common[r] = (uint8_t)v;
    } else if (index_reg == 0 && r == 17 && ep_radr[0]) { /* EP0 CSR, host (the host code gave EP0 its buffer) */
        dev_t_ *d = by_addr(common[0]);
        if (v == 0x0A) {
            setup_requests++;
            uint8_t s[8];
            memcpy(s, ep_radr[0], 8);
            if (ep0_timeout)
                regs[0][17] = 2;
            else if (bus_dead || !d || root_resets < slow_until || !answer(d, s))
                regs[0][17] = 0x10;                     /* no answer */
            else
                regs[0][17] = 0;
        } else if (v == 0x20) {
            uint32_t mps = d && d->mps0 ? d->mps0 : 8u, n = rsp_len - rsp_pos;
            if (n > mps)
                n = mps;
            memcpy(ep_radr[0], rsp + rsp_pos, n);
            rsp_pos += n;
            regs[0][22] = (uint8_t)n;
            regs[0][17] = 1;
        } else if (v == 0x60) {
            regs[0][22] = 0;
            regs[0][17] = bus_dead || !d ? 0x10 : 1;
            if (pend_dev) {
                pend_dev->addr = pend_addr;
                pend_dev->in_default = 0;
                if (pend_dev == dflt)
                    dflt = 0;
                pend_dev = 0;
            }
        } else if (v == 0x42) {
            regs[0][17] = bus_dead || !d ? 0x10 : 0;
        } else {
            regs[0][17] = (uint8_t)v;
        }
    } else if (index_reg == 1 && r == 17) {
        if (v & 0x40u) tx_toggle_clears++;
        regs[1][17] = v & 1u ? 3u : 0u;               /* TXPKTRDY/FIFONotEmpty until an explicit ACK */
    } else if (index_reg == 1 && r == 20) {
        if (v == 0x20) {
            regs[1][20] = 0x20;
            deliver_rx();
        } else if (v == 0x10) {
            regs[1][20] &= (uint8_t)~1u;
        } else if (v == 0x80) {
            rx_toggle_clears++;                         /* ClrDataTog with nothing else */
            regs[1][20] = 0;
        } else {
            regs[1][20] = (uint8_t)v;
        }
    } else {
        regs[index_reg][r] = (uint8_t)v;
    }
}
static uint8_t last_read;
static void mock_rd(uint32_t r) { last_read = (uint8_t)r; }
static uint32_t mock_dt(void)
{
    uint32_t r = last_read;
    if (r == 15)
        return devctl_ls ? 0x20u : 0x40u;
    return r < 16 ? common[r] : regs[index_reg][r];
}
static void mock_enable(uint32_t eps) { (void)eps; }
static void mock_txbuf(uint32_t ep, void *p) { ep_tadr[ep] = p; }
static void mock_rxbuf(uint32_t ep, void *p) { ep_radr[ep] = p; }
static void mock_send(uint32_t ep, void *p, uint32_t n) { ep_tadr[ep] = p; ep_cnt[ep] = n; }
static void mock_ep0_send(void *p, uint32_t n) { mock_send(0, p, n); }
static void mock_ep0_buf(void *p) { ep_radr[0] = p; }
static void mock_nop(void) {}
static void mock_off(void) { off_count++; USB_CON0 = 0; }
static void mock_attach(void *p) { (void)p; }
static void mock_host_attach(void *p) { host_attaches++; ep_radr[0] = p; USB_CON0 = 0x25; }
static uint32_t mock_one(void) { return 1; }
static uint32_t mock_zero(void) { return 0; }
static uint32_t mock_line(void) { return line_state; }
static void fm1_delay_ms(uint32_t ms) { (void)ms; }

#define fm1_usb_ep_enable mock_enable
#define fm1_usb_ep_txbuf mock_txbuf
#define fm1_usb_ep_rxbuf mock_rxbuf
#define fm1_usb_ep_send mock_send
#define fm1_usb_ep0_send mock_ep0_send
#define fm1_usb_ep0_buf mock_ep0_buf
#define fm1_usb_ep4_rxbuf(p) mock_rxbuf(4, p)
#define fm1_usb_ep4_send(p, n) mock_send(4, p, n)
#define fm1_usb_rx_sync mock_nop
#define fm1_usb_sie_on mock_one
#define fm1_usb_sie_done mock_one
#define fm1_usb_sie_wr_start mock_write
#define fm1_usb_sie_rd_start mock_rd
#define fm1_usb_sie_data mock_dt
#define fm1_usb_reset mock_nop
#define fm1_usb_off mock_off
#define fm1_usb_attach mock_attach
#define fm1_usb_host_attach mock_host_attach
#define fm1_usb_line mock_line
#define fm1_usb_sof_take mock_zero


#define RING_PUBLISH() ((void)0)
#define fm1_wdt_feed() (fm1_ms++)                       /* the host code's waits run on this clock */
#define FELUCCA_UAC 0
#define FELUCCA_OTA 0
#define FELUCCA_USB_HOST 1
static volatile uint32_t fm1_ms;
#include "../../firmware/src/usb.c"

static void connect(int which)
{
    devices_init();
    root = which;
    bus_dead = devctl_ls = ep0_timeout = 0;
    slow_until = 0;
    memset(common, 0, sizeof common);
    memset(regs, 0, sizeof regs);
    dflt = 0;
    rx_head = rx_tail = 0;
    mi_r = mi_w = 0;
    mo_r = mo_w = 0;
    wire_n = 0;
    root_resets = host_attaches = 0;
    memset(port_resets, 0, sizeof port_resets);
    if (which == HUB) {
        dev[HUB].port_dev[1] = STICK + 1;               /* port 1: a mass-storage stick, port 3: the keyboard */
        dev[HUB].port_dev[3] = KBD + 1;
    }
    line_state = 2;
    uh.pkts = uh.events = 0;
}

static void host_on(void)
{
    usb_host_switch(1);
    usb_host_task(fm1_ms);
    assert(uh.on && uh.msg == UH_MSG_ON && !usb.up);
    uh.msg = 0;
}

static int enumerate(void)                              /* the main loop until run or give-up */
{
    int k;
    for (k = 0; k < 400 && !uh.run; k++) {
        fm1_ms += 20;
        usb_host_task(fm1_ms);
    }
    return uh.run;
}

static void push_packet(uint32_t pkt)
{
    uint8_t *q = rx_q[rx_head % 8];
    q[0] = (uint8_t)pkt;
    q[1] = (uint8_t)(pkt >> 8);
    q[2] = (uint8_t)(pkt >> 16);
    q[3] = (uint8_t)(pkt >> 24);
    rx_n[rx_head % 8] = 4;
    rx_head++;
}

static void poll_n(int n)
{
    while (n--) {
        usb_poll();
        deliver_rx();
    }
}

static void ack_tx(void)
{
    const uint8_t *p = ep_tadr[1];
    assert(regs[1][17] & 1u);
    assert(ep_cnt[1] && ep_cnt[1] <= uh.out_mps && !(ep_cnt[1] & 3u));
    for (uint32_t i = 0; i < ep_cnt[1]; i += 4u) {
        assert(wire_n < sizeof wire / sizeof wire[0]);
        wire[wire_n++] = (uint32_t)p[i] | (uint32_t)p[i+1] << 8 | (uint32_t)p[i+2] << 16 | (uint32_t)p[i+3] << 24;
    }
    regs[1][17] = 0;                                   /* ACK empties the FIFO and clears TXPKTRDY */
}


static void recover(void)
{
    usb_host_task(fm1_ms);
    assert(!uh.run && !uh.fault && mo_r == mo_w);
}

static void test_wire(int via_hub)
{
    uint32_t links0;
    connect(via_hub ? HUB : KBD);
    links0 = usb_midi_links();
    host_on();
    /* host on, nothing enumerated yet: our device-side output ring stays shut (nothing queued for a device that is not there) */
    midi_out_event(0x0000F80Fu);
    assert(mo_w == mo_r && !usb_out_open());
    assert(enumerate());
    assert(usb_out_open() && !usb.config);
    assert(usb_midi_links() == links0 + 1);             /* a new connection counts */

    /* IN: a clock, start, stop and a note from the device reach OUR input ring as the engine reads them */
    push_packet(0x0000F80Fu);                           /* clock */
    push_packet(0x0000FA0Fu);                           /* start */
    push_packet(0x0000FC0Fu);                           /* stop */
    push_packet(0x643C9009u);                           /* note on ch1 */
    poll_n(10);
    assert(mi_w - mi_r == 4);
    assert(midi_in_q[mi_r % MQ] == 0x0000F80Fu && midi_in_q[(mi_r + 1) % MQ] == 0x0000FA0Fu);
    assert(midi_in_q[(mi_r + 2) % MQ] == 0x0000FC0Fu && midi_in_q[(mi_r + 3) % MQ] == 0x643C9009u);
    mi_r = mi_w;

    /* OUT: the sequencer's clock out (24 x 0xF8 for one beat) and its STOP go to the device's OUT endpoint, in order */
    wire_n = 0;
    midi_out_event(0x0000FA0Fu);                        /* start */
    for (int i = 0; i < 24; i++)
        midi_out_event(0x0000F80Fu);
    midi_out_event(0x0000FC0Fu);                        /* stop */
    assert(mo_w - mo_r == 26);
    usb_poll();
    assert(uh.tx_count && ep_cnt[1] == 64);
    for (int k = 0; k < 8 && mo_r != mo_w; k++) {
        ack_tx();
        usb_poll();
    }
    if (regs[1][17] & 1u)
        ack_tx();
    assert(mo_r == mo_w);
    assert(wire_n == 26);
    assert(wire[0] == 0x0000FA0Fu && wire[25] == 0x0000FC0Fu);
    for (int i = 1; i <= 24; i++)
        assert(wire[i] == 0x0000F80Fu);                 /* 24 clocks per beat */
    /* a note out (note on, note off straight after, as the sequencer sends it) */
    wire_n = 0;
    midi_out_event(0x09u | 0x99u << 8 | 36u << 16 | 100u << 24);
    midi_out_event(0x08u | 0x89u << 8 | 36u << 16);
    usb_poll();
    ack_tx();
    usb_poll();
    assert(wire_n == 2 && wire[0] == (0x09u | 0x99u << 8 | 36u << 16 | 100u << 24) && wire[1] == (0x08u | 0x89u << 8 | 36u << 16));

    /* the cable goes: the output ring is flushed, the main loop is told once */
    midi_out_event(0x0000F80Fu);
    midi_out_event(0x09u | 0x99u << 8 | 36u << 16 | 100u << 24);
    assert(mo_w != mo_r);
    bus_dead = 1;
    line_state = 0;
    poll_n(40);
    assert(!uh.run && uh.fault);
    fm1_ms += 20;
    recover();
    assert(usb_midi_lost_take() == 1 && usb_midi_lost_take() == 0);
    midi_out_event(0x0000F80Fu);                        /* no session: nothing is queued */
    assert(mo_w == mo_r && !usb_out_open());

    /* plugged in again: a second link */
    bus_dead = 0;
    bus_reset();
    line_state = 2;
    assert(enumerate());
    assert(usb_midi_links() == links0 + 2 && usb_out_open());
    uh.msg = 0;

    /* back to a device: the output follows the computer's configuration again, as before */
    usb_host_switch(0);
    usb_host_task(fm1_ms);
    assert(!uh.on && !uh.run);
    mo_r = mo_w;
    midi_out_event(0x0000F80Fu);
    assert(mo_w == mo_r);                               /* usb.config 0: dropped, as always */
    usb.config = 1;
    midi_out_event(0x0000F80Fu);
    assert(mo_w - mo_r == 1);                           /* the computer configured us: queued, as always */
    usb.config = 0;
    mo_r = mo_w;
    uh.msg = 0;
    usb_midi_lost_take();
    printf("USB host wiring %s: clock / start / stop / notes in, clock out 24 per beat + stop + notes out, flush + lost once + link count, device mode unchanged: OK\n",
           via_hub ? "behind a hub" : "direct");
}

/* wip1019: the host is TEMPORARY, nobody can stay stuck in it. The main loop is stepped 20 ms at a time. */
static void run_ms(uint32_t ms)
{
    uint32_t end = fm1_ms + ms;
    while ((int32_t)(end - fm1_ms) > 0) {
        fm1_ms += 20;
        usb_host_task(fm1_ms);
    }
}

static void test_auto_off(void)
{
    /* 1. host ON and nothing on the line: still a host at 29 s, a device again after 30 s, the reason kept for the screen */
    connect(KBD);
    line_state = 0;
    assert(usb_host_left() == 30);                      /* wip1020: the countdown of the waiting screen */
    host_on();
    run_ms(10000);
    assert(usb_host_left() == 20);
    run_ms(19000);
    assert(usb_host_left() == 1 && uh.on && uh.want == 1);
    run_ms(2000);
    assert(uh.want == 0 && uh.msg == UH_MSG_AUTO_NOMIDI);
    usb_host_task(fm1_ms);
    assert(!uh.on && uh.msg == UH_MSG_AUTO_NOMIDI);     /* the OFF step does not overwrite the reason */
    assert(usb_host_message() == UH_MSG_AUTO_NOMIDI);
    /* 2. a device that is not MIDI on the line (a stick): NO MIDI is said, and at 30 s it gives up too */
    connect(STICK);
    host_on();
    run_ms(5000);
    assert(uh.on && uh.msg == UH_MSG_NOMIDI);
    uh.msg = 0;
    run_ms(26000);
    assert(uh.msg == UH_MSG_AUTO_NOMIDI && !uh.on);
    usb_host_message();
    /* 3. a session, then the cable out: still a host after 2 s, a device again after 3 s */
    connect(KBD);
    host_on();
    assert(enumerate() && uh.had);
    uh.msg = 0;
    bus_dead = 1;
    line_state = 0;
    poll_n(40);
    fm1_ms += 20;
    usb_host_task(fm1_ms);
    usb_midi_lost_take();
    run_ms(2000);
    assert(uh.on && uh.want == 1);
    run_ms(2000);
    assert(!uh.on && uh.msg == UH_MSG_AUTO_CABLE);
    usb_host_message();
    /* 4. the cable is out for 2 s and goes in again: nothing switches off, the new session starts */
    connect(KBD);
    host_on();
    assert(enumerate());
    uh.msg = 0;
    bus_dead = 1;
    line_state = 0;
    poll_n(40);
    fm1_ms += 20;
    usb_host_task(fm1_ms);
    usb_midi_lost_take();
    run_ms(2000);
    bus_dead = 0;
    bus_reset();
    line_state = 2;
    assert(enumerate() && uh.on);
    run_ms(10000);
    assert(uh.on && uh.run && uh.want == 1);            /* a normal session stays on as long as the cable is in */
    usb_host_switch(0);                                  /* the manual OFF still works */
    usb_host_task(fm1_ms);
    assert(!uh.on && uh.msg == UH_MSG_OFF);
    uh.msg = 0;
    usb_midi_lost_take();
    printf("USB host temporary: 30 s with no device = OFF, cable pulled = OFF after 3 s, a plug back in time and a normal session stay on, manual OFF: OK\n");
}

int main(void)
{
    test_wire(0);
    test_wire(1);
    test_auto_off();
    printf("usb_host_wire: all ok\n");
    return 0;
}
