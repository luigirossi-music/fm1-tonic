/* SPDX-License-Identifier: GPL-3.0-only */
/* X0X app: the project (everything that is saved) and the app-level entry points.
 * Included by the unity build after gfx.c, so drawing helpers are in scope. */
#pragma once
#include <stdint.h>
#include "plat.h"
#include "engine.h"
#include "../seq/pattern.h"
#include "../seq/sequencer.h"
#include "../seq/motion.h"
#include "../dsp/breaks.h"
#include "../dsp/fxbus.h"            /* FX_* param indices (the send pages) */

#ifndef X0X_VERSION                     /* a release build passes its own (tools/build.py --release) */
#define X0X_VERSION "DEV"
#endif
#ifndef TONIC_VERSION                   /* the version the welcome screen shows (one source for all of them: a later job) */
#define TONIC_VERSION "V0.9"
#endif
#define PROJ_MAGIC 0x50305830u           /* "0X0P" */
#define PROJ_FORMAT 1u
#define PROJ_STEREO 2u
#define PROJ_SND_REV 8u                  /* 1: the 909 SD has a DECAY pot (index 3; LEVEL.. moved up one);
                                          * 2: the master's one-knob COMP and FILTER, the delay's TAPE;
                                          * 3: the 909 BD has sends (REV, DLY at 8, 9; PAN moved to 10);
                                          * 4: the 808 BD too (REV, DLY at 7, 8; PAN moved to 9);
                                          * 5: the break's FILTER (pot 2, 64 = off; was unused, 0);
                                          * 6: Tonic replaces the 909 (22 pots a voice, sound_t has its 16-bit store;
                                          *    older sounds do not load: their size differs);
                                          * 7: the master FILTER has a TYPE (HPF / BP / LPF) and 0 = closed: the old 64 = off is reset;
                                          * 8 (wip227): the compressor is reset to THRESHOLD 0.0 dB, MAKEUP 0.0 dB once (clean-up) */

#define X0X_MO_MARK 0x4D4F4231u              /* "MOB1" */
typedef struct {
    uint32_t magic, format;
    uint8_t palette, keyled, clk_out, notes_out;   /* keyled: 0 off, 1 keys and the buttons' glow, 2 keys only */
    uint16_t bpm_x10;
    uint8_t accent_q7, keysound;         /* black drum keys sound: 0 = only when stopped or recording, 1 = always */
    uint8_t autosave_off;                /* 0: save by itself while stopped and idle (ui.c autosave) */
    uint8_t rsv_bright;                  /* was the screen's brightness (removed: always full); unused */
    uint8_t stereo;                      /* the pans the sound has: 0 none (saved mono), 1 the parts', 2 the
                                          * drum voices' too (PROJ_STEREO); a load centres what is missing */
    uint8_t snd_rev;                     /* the sound's layout (PROJ_SND_REV): 0 = before the 909 SD's DECAY */
    uint8_t midi_ch[5];                  /* each part's MIDI channel (in and out): 0 = its default (an older
                                          * project), 1-16, 17 = OFF */
    uint8_t out_loud;                    /* 1: the output 6 dB hotter (the codec's full scale) */
    uint8_t usb_full;                    /* 1: USB audio at full level, the MASTER knob for the FM-1's own outputs */
    uint8_t one_core;                    /* 1: the second core stays off (GLO > 2ND CORE, or after it crashed
                                          * beside it); applies at the next power-on. Older projects: 0, two */
    uint8_t autoscroll;                  /* 1: SEQ > AUTOSCROLL: the step page follows the playhead (older projects: 0) */
    uint8_t zoom_off;                    /* 1: a turned knob shows no zoom (GLO > ZOOM KNOB = NO); 0 (also older projects): zoom */
    uint8_t beat_off;                    /* 1 (default since wip234, also older projects that never stored it): the 4 / 4 beat lights (white keys 1 5 9 13) are off (GLO > 4/4 LED = OFF); 0: on */
    uint8_t classic;                     /* wip302: GLO > SYSTEM > TONIC ENGINE: 0 = ENHANCED (default, also older projects), 1 = CLASSIC (only the 21 Microtonic parameters count: the extras get greyed out and switched off in a LATER step; today the flag is only stored) */
    uint8_t preset_cur;                  /* wip309: the preset place loaded last + 1 (1-8 factory, 9-40 user 1-32; 0 = none), kept over power-off so QUICK SAVE still knows its place (older projects: 0) */
    uint8_t name_manual;                 /* wip324: GLO > PROJECT > NAME PROJECTS: 0 = GENERATE (default, also older projects), 1 = MANUAL (the name screen is a letter editor) */
    uint8_t choke;                       /* wip335: the CHOKE group (bit v = Tonic track v), kept by the autosave too (older projects: 0 = none) */
    uint8_t sc_int, sc_in, sc_mask;      /* wip353: the SIDECHAIN (intensity 0-127, input track 0-7, ducked tracks bit v): kept by the autosave and the presets (older projects: 0, track 1, none) */
    uint8_t cc_mode, cc_base;            /* wip386: GLO > CC MODE (0 OFF default, also older projects; 1 SELECTED TRACK, 2 CHANNELS, 3 BOTH) and CC CH BASE (0-8 = the first channel of the 8-channel block, 1-9 on the screen) */
    uint8_t gacc;                        /* wip612: GLO > GLOBAL ACCENT: 0 = 100 % (default, also older projects), else the percent - 9 (1..91 = 10..100 %): how much of its boost the TOTAL accent row keeps */
    uint8_t swing_pp;                    /* wip700: GLO > SWING: 0 = GLOBAL (default, also older projects: one swing for every pattern), 1 = PER PATTERN */
    uint8_t cho_send;                    /* wip736: the master CHORUS send (SENDS K3), 0-127 (0 = off, also older projects): kept by the autosave and the presets (TFX4) */
    uint8_t lite;                        /* wip818 (1.9.4): GLO > SCREEN COLOUR for GRIGIOTONIC and NEROTONIC: 0 = not set (an older project: the colour is read from the old THEME value, see ui_init), else colour + 1 (1 ROSSO, 2 ARANCIO, 3 GIALLO, 4 VERDE, 5 BLU = the default blue, 6 VIOLA) */
    uint8_t perf_num;                    /* wip844 / wip871 (1.9.6): GLO > PERFORM LOOK, STORED INVERTED: 0 = SQUARES (the default, also older projects: pattern pads), 1 = NUMBER (the big pattern number) */
    /* wip850 (1.9.6) A / B MORPH, the saved tail. mo_mark sits on a 4-byte boundary at the old end, so an older payload (shorter) leaves ALL of
     * it zero: mo_mark != X0X_MO_MARK = 'no B yet' (B = A, slider 0, selector A, set after the sound is loaded in project.c). NEVER grow sound_t. */
    uint32_t mo_mark;                    /* X0X_MO_MARK when the fields below were saved */
    uint8_t mo_sel;                      /* wip875: ONE BIT PER TRACK (bit v): the sound the sound pages show and edit for track v, 0 = A, 1 = B; the track plays that sound at the LEFT end of the A / B slider (B: the slider is reversed for it) */
    uint8_t mo_pos;                      /* the morph slider 0..127 (0 = A, 127 = B), saved exactly where it was left */
    uint8_t mo_rsv[2];
    uint16_t mo_other[8][21];            /* the sound (A or B) that is NOT shown (TN_VOICES x TN_NPARAMS exact 16-bit values) */
    uint8_t mo_p1[8];                    /* wip883 (1.9.6): per track, POINT 1 = the lower slider position (nearest A), 0..127, default 0. Its values = the SHOWN sound (proj.sound) */
    uint8_t mo_q2[8];                    /* wip883: per track, POINT 2 = the higher slider position (nearest B) STORED INVERTED (127 - p2), so a zero payload (older files) = p2 127. Its values = mo_other. Always p1 <= p2 */
} settings_t;

/* the song and the motion lanes: one blob, split across OBJ_SONG and OBJ_MOTION */
typedef struct {
    song_t song;
    lane_t lane[NLANE];
} arrange_t;

typedef struct {
    settings_t set;
    sound_t sound;
    pattern_t pat[NPAT];
    arrange_t arr;
    int8_t note[NPAT_NOTE][NTRK_NOTE][NSTEPS];   /* wip252 ARP: the semitones of the hit on step s of a Tonic track (0 = the voice's own pitch);
                                                  * last in the project so an older saved project (shorter) still loads, with no notes */
} project_t;

extern project_t proj;

void project_defaults(void);
int project_load(void);                  /* 0 = loaded; else defaults are in place */
int project_autosave(void);              /* the same, but the compressor, reverb and delay are not kept (only SAVE keeps them) */
int project_chain_count(void);   /* wip250: patterns 1-8 flagged CHAINED */
int project_chain_tidy(void);    /* wip250: drop the flags of patterns with no notes; returns how many flags are left */
int project_save(void);                  /* 0 = saved and verified; -7 = too much to fit (nothing written) */
int project_autosave_settings(void);     /* wip321: the settings alone, kept even with AUTOSAVE off: 0 = saved */
int project_save_settings(void);         /* the settings alone (proj.set as it is): 0 = saved */
void project_apply_io(void);             /* the settings into the sequencer and the engine: MIDI, the output */
int project_mem_pct(void);
void project_flash_changed(void);        /* a restore wrote the flash: the next save writes every object */               /* how full the room for patterns, song and motion is, % */

void ui_init(void);
void ui_frame(void);
int ui_midi_seen(int what);            /* wip384 (host tests): 0 = packets the UI took from the MIDI queue, 1 = the last controller number, 2 = its value */
void ui_input_only(void);
void ui_leds_tick(void);                 /* wip615: between the frames: the blinking keys by the clock */
int ui_dirty(void);
void ui_notes_out_apply(uint8_t v);     /* wip1024 (N2): project_apply_io: the loaded NOTES OUT, except that it stays OFF while USB HOST holds it */
void ui_notes_out_prev(uint8_t v);      /* wip1024 (N2): while USB HOST holds it: the state host OFF puts back */
uint8_t ui_notes_out_value(void);      /* wip1022: NOTES OUT as a SAVE must keep it (USB HOST ON forces the live value to OFF) */
void ui_clk_out_apply(uint8_t v);       /* wip1030: project_apply_io: the loaded CLOCK OUT, except that it stays ON while USB HOST holds it */
void ui_clk_out_prev(uint8_t v);        /* wip1030: while USB HOST holds it: the state host OFF puts back */
uint8_t ui_clk_out_value(void);         /* wip1030: CLOCK OUT as a SAVE must keep it (USB HOST ON forces the live value to ON) */
int ui_msmode(void);                  /* wip606: 0 = MUTE mode, 1 = SOLO mode */
int ui_lowbatt(void);                 /* wip605: the LOW BATTERY screen is up */
void ui_say(const char *a, const char *b);
void ui_warn(const char *a, const char *b);   /* ui_say for what did not happen: a screen reader says it whole */
/* backup and restore over USB (backup.c) */
void ui_flush(void);                     /* stopped: the unsaved changes saved now (a backup takes the flash's) */
void ui_hold_saves(int on);              /* 1: no save until 0 (a backup streams the flash) */
void ui_redraw(void);                    /* the whole screen drawn again at the next frame */
void app_restored(void);                 /* a restore wrote the project: loaded again, as at power-on */
int app_load_preset(const uint8_t *b, uint32_t n);   /* a TNP1 preset (tnp.h) as the working project: 0 = loaded, 10 = playing */
int project_preset_unpack(const uint8_t *b, uint32_t n);
uint32_t project_pair_mark(const uint8_t *b, uint32_t n);   /* wip659: the pair mark of a place = the CRC-32 of its main spot's blob */
uint32_t project_ext_pack(uint8_t *out, uint32_t max, uint32_t mark);   /* wip657: the second spot (song + lanes + ARP notes, lz-packed): its length, out = 0 only measures, 0 = more than max; mark = the pair mark (wip659) */
int project_ext_unpack(const uint8_t *b, uint32_t n, uint32_t mark);    /* wip657: 0 = loaded; -1 = none / bad / another pair's mark: song, lanes and notes emptied */
uint32_t project_preset_pack(uint8_t *out, uint32_t max, const char *name, unsigned bpm_x10, unsigned mutes);   /* (mutes: bits 0-7 the muted voices, bits 8-15 the CHOKE group) */   /* the working Tonic project as a TNP1 (patterns 1-8): its length, 0 = no room */
void ui_save_now(void);                  /* tests: what SAVE used to do (the working project to the flash, stopped) */
