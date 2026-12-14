# FM1 TONIC

Inspired by Microtonic VST by Sonic Charge, FM1 TONIC is an 8-voice drum synthesizer where every sound is synthesized from scratch, with zero samples involved. It pairs a deep percussion engine with a 1-to-64 step sequencer (featuring accents, fills, and 16 patterns per project), a built-in mixer with level and pan, reverb, delay, and a master compressor. With 30 project places (2 demo presets + 28 places of your own) and a workflow built for live performance, it goes effortlessly from punchy, rhythmic beats to evolving ambient textures.

## Features

**Sound**

- 8-voice drum synthesizer: every track has its own oscillator, pitch mod, noise, mix, EQ and distortion.
- Per-track level and pan, and per-track reverb send and delay send (plus low cut and high cut in the Enhanced engine).
- Enhanced or Classic engine (Classic = only the core sound settings, without the FM1 TONIC extras).
- Track randomizer: a new random sound for the selected track, or for all 8 tracks at once (RANDOM ALL VOICES).
- ALTER: a small change to a sound, for one track or for all 8 at once (RANDOM changes everything, ALTER only a little).
- A / B sound morph: every track keeps two sounds, A and B, and one slider blends all eight tracks between them; each track can be locked to A or B.
- Choke groups (for example closed and open hat).
- Sidechain compressor: one track (the input, for example the kick) turns down the tracks you choose, with a threshold from 0 dB down to -INF.

**Sequencer**

- 64-step sequencer, 16 patterns per project (plus a pattern bank 2, patterns 17-32, as a beta: FUNC + SELECT; a saved project still keeps only patterns 1-16). Fixed length 8, 16, 32 or 64 steps, or a free length of 1 to 64.
- Song mode: bars with repeats (x1 to x16 or LOOP), edited on the SONG screen.
- Global accent (+1 to +10) and per-track accent, fill with retrig (2x, 4x, 8x), and trig % (chance) on every step.
- Parameter lock (limited: 3 knobs per track in each pattern).
- Record automation (limited: 3 knobs per track).
- Live recording, quantized or unquantized. Swing, quantization and tempo.
- Keyboard (ARP): play a track like a keyboard, and record the notes into the steps (a piano roll).
- Copy and paste of a pattern, of one track's sound, of one track's steps in a pattern, and of a pattern on the fly while the song plays.
- Mute and solo (on PERFORM and on the GLO mixer; the mode stays on when you leave the page).
- Hold SEQ (a long press) to stop every sound that is still ringing.
- Undo and redo.

**Mixing and performance**

- Master mixer: level and pan of every track (the red dot marks the centre).
- Master compressor.
- Performance page: 2 master effects (reverb and delay), a low cut and ALL FX OFF, with the playing pattern on a raised pad and the next pattern on a blinking purple pad (GLO > PERFORM LOOK).
- Memory page: how full the project memory is.
- Battery indicator (three stages, top right) and a full-screen LOW BATTERY warning.

**Projects and saving**

- 30 project places: 2 demo presets (places 1 and 2) and 28 of your own.
- Autosave and quick save.
- Name project: GENERATE or MANUAL. Rename project.
- Back up and restore from the web page. Export and import of `.mtpreset` presets.
- Presets work both ways: load `.mtpreset` presets from Patternarium and Microtonic, and export yours back for the Microtonic VST (tested; the sound is very close, not identical).

**Screen, lights and settings**

- 4/4 LED indicator (white keys 1, 5, 9 and 13), key light on or off.
- Value box (a knob you turn shows its name and value in a box), zoom knob (the turned knob grows 35 %), colour theme.
- Output volume NORMAL or LOUD. USB audio.

**MIDI**

- MIDI channel selector, notes out on or off, clock out on or off.
- Two FM-1 in time over one USB-C cable, with no computer (GLO > USB HOST).
- Control changes (CC): 27 sound parameters, per selected track or per MIDI channel.
- Remote panel: play the FM-1's own keys, press its buttons and turn its knobs from an external keyboard, a Digitakt or an Arturia BeatStep Pro.

## 1. The panel

![The FM1 TONIC panel: knobs MASTER, SELECT, PRESETS, ALGORITHM and KNOB 1 to 4; buttons FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT- and OCT+; black keys TRACK 1 to 8, ACCENT, FILL, FUNC; white keys 1 to 16](img/fm1-tonic-panel.svg "")

- **Knobs.** MASTER is the volume. SELECT turns pages (in a list: up and down; on SEQ and ARP: the track). PRESETS picks one of the 30 places. KNOB 1 to 4 set the four values of the page on the screen (the one you turn is enlarged). ALGORITHM turns to a second page, depending on the page (on SEQ and ARP it turns the step page; the page tables say which). A small blue triangle in a bottom corner of the screen means there is a second page behind ALGORITHM: right triangle = turn ALGORITHM right, left triangle = turn it left to go back.
- **Black keys.** 1 to 8 are TRACK 1 to 8, 9 is ACCENT, 10 is FILL, 11 is FUNC.
- **White keys 1 to 16** are the 16 steps of the selected track. A pattern can have up to 64 steps, shown 16 at a time (see SEQ). The keys are white, and the blue line inside each key is its light: it is the only part of the key that lights or blinks (a trig, the playing step, the 4/4 LED).
- **OCT- / OCT+** move the selected track's pitch one octave (on ARP: the keyboard's octave). In a question OCT+ = YES, OCT- = NO. On the SONG screen: OCT- deletes the line, OCT+ adds a line.
- **The top bar (the header).** On most pages it is quiet: on the left the **A / B bar** and on the right the **battery**. The A / B bar is a fat bar that always starts from the middle: the blue fill runs to the left (more of sound A) or to the right (more of sound B), a marker shows where it ends, and a big A and a big B sit on the two sides (the side that sounds is the bright letter). While the sequencer plays the bar pulses with the tempo. **Hold FUNC** to see the three chips: [P1] the playing pattern (in song mode S and the bar number; a pattern waiting to start blinks inside it, for example P1>2), [PATTERN BANK 1 / 2] and [TRACK n] the selected track (in bank 2 the chips are red), together with the tempo, the play symbol and a red REC dot while recording (it blinks like the REC button). The PERFORM and ARP pages keep their full header all the time. A button you press shows its message over the header for a moment. The page name is not written in the bar.

### Contents

1. The panel
  - Complete feature list
2. Signal path
3. Pages, button by button
  - Button combinations
  - Theme cheat sheet
4. Playing
  - Patterns
  - Patterns cheat sheet
  - Copy and paste everything
  - Copy and paste cheat sheet
  - Random and alter
  - Random and alter cheat sheet
  - Record and sequencer mode
  - Song mode
  - Song mode cheat sheet
5. Presets and saving
  - Saving
  - Saving cheat sheet
6. Lights, MIDI and USB
  - Control changes (CC)
7. Install, back up, recover
8. The engine
  - Sound Recipes
9. Credits

---

**Reading the page tables.** Each button has one table, one row per page. Plain text is what the control does by itself. {r:Red} is what it does with **FUNC** held, {o:orange} is what it does with **FILL** held (the Digitakt way).

**What works on every page** (the tables below do not repeat it):

| Keys | What it does |
|---|---|
| Black key 1 to 8 | Selects the track and plays it (also while playing). |
| White key 1 to 16 | The steps: tap = trig on, tap again = off. A pattern has up to 64 steps, shown 16 at a time. |
| White key held + ACCENT / FILL | That step gets an accent / a fill (again = off). |
| ACCENT or FILL held | The trigs of the track that carry that accent / fill blink on the white keys (the other trigs stay lit). |
| {r:FUNC + black key 1 to 8} / {o:FILL + black key 1 to 8} | Mutes the track / solos it (again = back). |
| {r:FUNC + white key} | Changes the pattern (while playing: at the end of the bar). |
| {r:FUNC + ACCENT} / {r:FUNC + FILL} / {r:FUNC + PLAY} | Copies the pattern / pastes it (it asks PASTE PATTERN?) / clears it (it asks CLEAR PATTERN?). OCT+ = yes, OCT- = no. |
| {r:FUNC + black key 1 to 8 held, then ACCENT / FILL / PLAY} | Copies that track's sound / pastes it / clears that track's pattern (it asks). |
| {r:FUNC + SEQ} | Song mode on / off (it asks). |
| {r:FUNC + SELECT} | Pattern bank 1 / 2 (patterns 1-16 / 17-32). Beta. |
| {r:FUNC + ARP} | Deletes the song (it asks). |
| {r:FUNC + SAVE} / {r:FUNC + HOME} | Quick save into the loaded place / renames the project. |
| {r:FUNC + REC} | QUANTIZED REC / UNQUANTIZED REC. |
| ENV + a knob | That knob back to its default. |
| GLO + ACCENT / GLO + FILL | Undo / redo (on every page). |
| REC + PLAY, then keys and knobs | Live recording: black keys 1 to 8 write trigs, the knobs write automation (3 knobs per track). |
| PLAY | Starts and stops the pattern. |
| OCT- / OCT+ | The track's pitch one octave down / up. In a question: NO / YES. On the SONG screen: OCT- deletes the line, OCT+ adds a line. |

Exceptions: on PERFORM, the pattern page and the GLO mixer the black keys are mute buttons; on ARP every key is a keyboard key. They are all in the next list.

**Where the keys do something else.** The keys of the panel (black keys 1 to 8 = tracks, ACCENT, FILL, FUNC, white keys 1 to 16 = steps) and the shortcuts above are true on every page of this manual, except on the pages in this list, where the keys have another job:

| Page | What the keys do there |
|---|---|
| **ARP** | Every key, white and black, is a keyboard key that plays the selected voice. |
| **PERFORM, PATTERN** (SEQ, 2nd press), **GLO MIXER** | Black keys 1 to 8 are mute buttons (solo buttons in SOLO mode), not track select. White keys 1 to 16 pick the next pattern. FUNC and FILL, tapped, switch between MUTE and SOLO mode. |
| **SIDECHAIN** (SENDS, ALGORITHM right) | Black keys 1 to 8 choose which tracks the sidechain compressor turns down. |
| **CHOKE** (EDIT, ALGORITHM right) | Black keys 1 to 8 choose which tracks are in the choke group. |
| **SONG and PATTERNS screens** (song mode) | White keys 1 to 16 write a pattern into the bar. FILL deletes the bar. |
| **Copy-paste mode** (after FUNC + ACCENT) | White keys 1 to 16 are the places to paste into. |
| **FUNC held** | White keys 1 to 16 are patterns 1 to 16 (patterns 17 to 32 in bank 2, see FUNC + SELECT); the keys light where a pattern or a track has notes. |

**Things that exist only on some pages.**

| Page | Keys | What it does |
|---|---|---|
| Sound pages: MIXER, SEL, ENV, LFO, EDIT, VELOCITY | White key held + knob 1 to 4 | **P-lock**: that step gets its own value of the knob. White key held + SAVE + the same knob removes it. A track holds 3 locked knobs per pattern. |
| Every page but PERFORM, the GLO mixer, HOME, SONG, COMP and the lists | White key held + SELECT | That step's **chance**: 5 to 100 %, then 1:2, 2:2, 1:3 ... 8:8. |
| ENV | OCT- / OCT+ | The oscillator frequency one octave down / up. |
| EDIT | {r:FUNC + knob 2}, {r:FUNC, tap EDIT}, EDIT or LFO held + {r:FUNC + ACCENT / FILL / PLAY} | Joins / leaves the choke group; DELETE AUTOMATION?; copies / pastes / resets this page of the track. |
| SEQ | Knobs, SELECT, ALGORITHM, {o:FILL + SEQ} | See the SEQ table in chapter 3. |
| GLO > VELOCITY | {o:FILL + knob 4}; black key 8 held + knob 4 | A new random sound for ALL tracks; ALTER of all tracks (a small change). |
| SEL | {r:FUNC + knob 4}; a track key (black 1 to 8) held + knob 4 | A new random sound for the selected track; ALTER of that track (a small change). |
| GLOBAL (GLO > GLOBAL) | Knob 1 (or HOME held + SELECT) | The tempo. |


### Complete feature list

Everything FM1 Tonic can do, in one place. Chapter 3 explains how.

**The sound engine (8 voices)**

- 8 drum synthesizer voices; every sound is made from scratch, with no samples.
- Oscillator: sine, triangle or saw, 20 Hz to 20 kHz, with attack and decay.
- Pitch mod: decay, sine or random shape, with amount and rate.
- Noise: a filter (low pass, band pass or high pass) with frequency and Q, and a noise envelope (exponential, linear or clap) with attack and decay.
- Oscillator / noise mix, EQ (frequency and gain) and distortion.
- Velocity accents that change the sound: how much velocity moves the oscillator, the noise and the pitch mod.
- Per track: level, pan, low cut and high cut.
- Enhanced or Classic engine (Classic = only the core sound settings).
- A random sound for one track or for all 8 at once; the random never reaches maximum distortion.
- ALTER: a small change to a sound (about 6 % of each range; level, pan, sends and choices are not touched), for one track or for all 8 at once.
- A / B sound morph: two sounds for every track and one slider that blends all eight tracks between them (the slider is the A / B bar in the header); a track can be locked to A or to B.
- Choke groups (a closed hat stops an open hat).
- 13 Sound Recipes as starting points: kick, snare, closed hat, open hat, clap, tom, zap, rimshot, sub bass, conga, clave, synth keys, japan suspense.

**Effects**

- Three send effects, with a send on every track: reverb, delay and chorus.
- Reverb: decay, tone, low cut and return level.
- Delay: time (with triplet and dotted values), feedback, tone, tape wear, low cut, return level and ping-pong.
- Chorus: a wide, full chorus with its own send on every track, shown with blue diamonds.
- Sidechain compressor: one input track (for example the kick) turns down the tracks you choose; threshold from 0 dB down to -INF; a live level display of the input track.
- Master compressor with attack, release, threshold and make-up, and a needle that shows the gain reduction.
- Master low cut.

**Performance**

- PERFORM page: reverb and delay dry / wet, master low cut and ALL FX on / off, the SOUND MORPH slider, and the playing pattern shown on a raised pad (or as a big number: GLO > PERFORM LOOK).
- Hold SEQ (a long press) to fade out every sound that is still ringing.
- Choose the next pattern with the white keys while the song plays.
- Mute and solo (several solos at once) on PERFORM and on the mixer; the mode stays on when you leave the page.
- Copy and paste a pattern on the fly while it plays.
- Play the voices with the black keys while the sequence plays.

**Mixer**

- Master mixer with level and pan of all 8 tracks, a hit animation, and the red mark for pan in the centre.

**Sequencer**

- 64-step sequencer, 16 patterns per project; fixed length of 8, 16, 32 or 64 steps, or a free length of 1 to 64.
- Pattern bank 2 (patterns 17 to 32), as a beta: a saved project still keeps only patterns 1 to 16, so patterns 17 to 32 are lost when you save and load.
- Song mode: bars with repeats (x1 to x16 or LOOP), edited on the SONG screen.
- Accent (global +1 to +10 and per track), fill with retrig (2x, 4x, 8x) and trig % (chance) on every step.
- Parameter lock and recorded automation, limited to 3 knobs per track in each pattern.
- Live recording, quantized or unquantized; quantization, swing (global or per pattern) and tempo.
- Keyboard piano roll: play a track like a keyboard and record the notes into the steps, shown as a piano roll.
- Copy, paste and clear of a pattern, of one track's sound, or of one track's steps in a pattern; clear all patterns; undo and redo.

**Projects and presets**

- 30 project places (2 demo presets and 28 of your own), with autosave and quick save.
- Project names: generated, or typed by hand.
- Back up and restore from the web page.
- `.mtpreset` presets both ways: load them, and export yours back.

**Screen and settings**

- Colour themes, including the Grigiotonic skin with horizontal knobs and the Nerotonic dark skin; the skin colour is chosen apart (SCREEN COLOUR: ROSSO, ARANCIO, GIALLO, VERDE, BLU, VIOLA) and works with both.
- Value box: a knob you turn shows its name and value in a box (K1 and K2 in the bottom half of the screen, K3 and K4 in the top half), the same box the sliders have. With GLO > ZOOM KNOB on YES, the turned K3 or K4 knob also grows 35 % where it sits.
- PERFORM LOOK: the pattern on raised pads (the default) or the big number.
- Memory page: how full the project memory is.
- Battery indicator and a LOW BATTERY warning.
- 4/4 LED, key light, output volume NORMAL or LOUD, USB audio.

**MIDI**

- MIDI channel, notes out and clock out (clock out is ON in a new unit).
- USB HOST: one FM-1 drives another over USB-C: tempo, start and stop.
- Control changes: 27 sound parameters (including CC 114 = chorus send), per selected track or per MIDI channel, and CC 115 = the A / B slider.
- Remote panel: play the FM-1's own keys, press its 14 buttons and turn its knobs from an external MIDI keyboard, a groovebox or a pad controller (Arturia BeatStep Pro).


## 2. Signal path

![The FM1 TONIC engine: each of the 8 tracks has a pitch modulator and oscillator, a noise filter and noise envelope, a mix, a distortion and an EQ, then cuts, level and pan; the 8 tracks go through the sidechain, the master low cut and the compressor to the master volume; reverb, delay and chorus are send effects](img/fm1-engine.svg "The whole signal path. The small word in each box is the button that opens that page.")

Every track makes its sound from scratch with the FM1 TONIC drum engine: a pitch modulator and oscillator, a noise filter and envelope, a mix, a distortion and an EQ, then the track's cuts, level and pan; the 8 tracks go through the sidechain, the master low cut and the compressor to MASTER, with reverb, delay and chorus as send effects. Chapter 8 explains every setting.

**Enhanced and classic.** GLO > settings > Tonic Engine is **enhanced** by default. In **classic** the FM1 TONIC extras (the track cuts, the sends, the sidechain) are greyed out and do nothing, so the sound uses only the settings a `.mtpreset` file can carry. Their values are kept and come back with enhanced. Level and pan stay available in classic. The mode is global, not saved in a preset.

## 3. Pages, button by button

A page with **track** values (knobs 1 to 4 of the sound pages) belongs to the selected track: change track with a black key 1 to 8 and the values change. EDIT or LFO held + {r:FUNC + ACCENT / FILL / PLAY} copies, pastes and resets **this page** of the track (track pages only).

**Back where you left it.** Every button with more than one page (FX, HOME, GLO, SEQ, EDIT) remembers the page you were on. Go to another button's page, then press it again from anywhere: you come back to the page you left, with its SIDECHAIN or CHOKE screen if that was open.

### FX

Press = MIXER → SENDS → MIXER. Hold (half a second) = REVERB. From another button's page, FX returns to the last FX page you left.

| Page | Knob 1 · 2 · 3 · 4 | Also on this page |
|---|---|---|
| **MIXER** (1st press) | OSC / NOISE mix · EQ FREQ (20 Hz-20 kHz) · DIST · EQ GAIN (64 = flat) | White key held + knob: p-lock. SAVE + knob: forgets that lock or motion. |
| **SENDS** | REVERB SEND · DELAY SEND · CHORUS SEND · SIDECHAIN THRESHOLD (in dB, like a compressor's: all the way right = 0.0 dB = the sidechain does nothing, turning left goes down to -59 dB, and the very last step on the left is -INF; turning it opens the SIDECHAIN screen) | ALGORITHM right: also the SIDECHAIN screen (below), where you choose the input. Sends work whatever PERFORM's D/W and ALL FX say. The chorus send shows blue diamonds that come out from behind the middle one as you turn it up. |
| **SIDECHAIN** (SENDS, ALGORITHM right) | THRESHOLD · INPUT (track 1 to 8) | Black keys 1 to 8: blue = turned down by the sidechain, grey = not, purple = the input. The input cannot be turned down. Nothing is turned down until you choose. The blue bar beside the threshold is the live level of the input track (a small mark holds the peak); the purple bar on the right is how much the sidechain turns down now. ALGORITHM left or HOME: back. |
| **REVERB** (hold FX) | DECAY · TONE | ALGORITHM right: REVERB 2. |
| **REVERB 2** | LOW CUT (of what enters the reverb) · RETURN (level in the mix) | ALGORITHM left: back. |
| **DELAY** (hold HOME too) | TIME (1/32 ... 1/2, with T and dotted values) · FEEDBACK · TONE · TAPE (first eighth = clean digital, then tape with more wear) | ALGORITHM right: DELAY 2. |
| **DELAY 2** | LOW CUT · RETURN · PING-PONG (off / on) | ALGORITHM left: back. |

The sidechain is a compressor with a side input: it listens to the input track and turns the chosen tracks down while the input is louder than the threshold (fixed: ratio 4:1, soft knee, attack 1 ms, release 30 ms). A long kick turns them down for long; a muted input turns nothing down; the tracks' sends are turned down too. A normal kick starts to turn them down at about -10 dB and does so strongly from -25 dB down, so most of the work is done in the left three quarters of the knob; at -INF everything the input plays turns them down as much as the compressor can. A red dot shows a track the sidechain turns down, a purple dot the input; the dot follows the real gain reduction (with the knob all the way right nothing is turned down and the dot stays dark). One sidechain for all tracks, saved with the preset (a preset made with an older version keeps its numbers, but it sounds different: the old value was a depth, now it is a threshold).

### HOME

Press = MIXER 2 → PERFORM → MIXER 2. Hold = DELAY.

| Page | Knob 1 · 2 · 3 · 4 | Also on this page |
|---|---|---|
| **MIXER 2** | LEVEL · PAN · LOW CUT (20-663 Hz, never off) · HIGH CUT (20 kHz down to 1 kHz) | The two cuts are greyed in classic. |
| **PERFORM** (2nd press) | REVERB D/W · DELAY D/W (0-100 %, 0 at power-on) · MASTER LOW CUT (20-663 Hz) · ALL FX (right on, left off) | The playing pattern shows on a raised blue pad (P1). When a pattern is cued, the pad slides to the left and a purple pad with the next pattern blinks on the right (with GLO > PERFORM LOOK = NUMBER you see the big number instead, and a purple box that says PATTERN n). The SOUND MORPH slider sits under the pattern, above the knobs. ALGORITHM: moves the SOUND MORPH slider (the A / B bar) in big steps; ACCENT + ALGORITHM: in fine steps. SELECT: goes on to REVERB and DELAY (it does not move the slider). Black keys 1 to 8: mute. White keys 1 to 16: next pattern (in song mode they do nothing: the song decides, and the purple box shows the next bar of the song). {r:FUNC tap}: MUTE mode, or unmute all. {o:FILL tap}: SOLO mode, or clear all solos. No p-locks. |

ALL FX off silences PERFORM's two D/W sends and the master low cut; the tracks' own sends keep working. Mutes and solos are shared by PERFORM, the pattern page and the GLO mixer; solos are not saved and end when a preset loads. The mode you chose (MUTE or SOLO) stays when you leave the page and come back. On the black keys a muted track blinks, a soloed track blinks faster; the white key of the playing pattern blinks slowly; the keys do not flash at a hit on PERFORM, the pattern page and the GLO mixer. The effects pages are global (all tracks share them): on REVERB, DELAY, REVERB 2 and DELAY 2 SELECT walks the four of them; on PERFORM SELECT goes on to REVERB and ALGORITHM moves the SOUND MORPH slider.

### SEL, ENV, LFO, EDIT (the voice pages)

All four are track pages: p-locks and chance work on them.

| Button | Knob 1 · 2 · 3 · 4 | Also on this page |
|---|---|---|
| **SEL** PITCH MOD | SHAPE (DECAY, SINE, RANDOM) · AMOUNT (64 = none) · RATE · RANDOM | FUNC + knob 4 (the purple button): the selected track gets a new random sound (the 21 sound settings only; the random never reaches the maximum distortion, and the higher the track's level is above its default the lower that ceiling (1 for 1), by hand you can still turn it all the way). Knob 4 alone only shows a reminder. **ALTER**: hold a track key (black keys 1 to 8) and turn knob 4: a small change to that track's sound (about 6 % of each range; level, pan, sends and choices stay). While you hold the key the purple button says ALTR instead of RNDM. With the sequencer stopped you hear the altered sound, as with the single random; while the pattern plays you hear it in the pattern. |
| **ENV** OSCILLATOR | WAVE (SINE, TRI, SAW) · FREQUENCY (20 Hz-20 kHz) · ATTACK · DECAY | OCT- / OCT+ move the frequency by an octave. |
| **LFO** NOISE FILTER | MODE (low pass, band pass, high pass) · FREQUENCY · Q · - | |
| **EDIT** NOISE ENVELOPE | MODE (EXP, LIN, CLAP) · CHOKE button · ATTACK · DECAY | {r:FUNC + knob 2 right}: the track joins the choke group; left: leaves. Knob 2 alone only shows a message. ALGORITHM right: the CHOKE screen. {r:FUNC, tap EDIT}: DELETE AUTOMATION? (OCT+ yes, OCT- no). |
| **CHOKE** (EDIT, ALGORITHM right) | - | Black keys 1 to 8: blue = in the group. A hit of one track of the group stops the others at once, like a closed hat stops an open one. ALGORITHM left: back. Saved with the preset. |

DELETE AUTOMATION removes the selected track's p-locks and recorded motion in the playing pattern (other tracks, other patterns and chances stay; undo works). Holding FUNC + EDIT and then pressing ACCENT, FILL or PLAY is the page copy, not a delete.

### GLO

Press = VELOCITY → MIXER → COMP → GLOBAL → SETTINGS → VELOCITY (MEMORY: ALGORITHM right on GLOBAL).

| Page | Knob 1 · 2 · 3 · 4 | Also on this page |
|---|---|---|
| **VELOCITY** | OSC · NOISE · PITCH MOD (how much velocity moves each) · RANDOM ALL | {r:FILL + knob 4}: a new random sound for ALL 8 tracks, safe as the single random (level and pan stay, distortion never at its maximum). Knob 4 alone shows only a reminder. No undo. Track page: p-locks work. The RANDOM ALL button is a diamond (the single RANDOM on SEL is round), so the two cannot be mixed up. **ALTER ALL**: hold black key 8 (track 8) and turn knob 4: a small change to all 8 sounds (the button says ALTR, and nothing plays). |
| **MIXER** | LEVEL of the four tracks shown | Eight tall sliders; SELECT switches tracks 1 to 4 / 5 to 8 and, as the blue hint on the screen says, cycles level / pan (pan centre = red). A hit lights its slider. The keys are the PERFORM ones: {r:FUNC tap}: MUTE mode, or unmute all; {o:FILL tap}: SOLO mode, or clear all solos; black keys 1 to 8 mute (MUTE mode) or solo (SOLO mode) that track, and a track the solo silences is grey; white keys 1 to 16: next pattern (not in song mode). A red dot under a slider = turned down by the sidechain, purple = sidechain input. |
| **COMP** | ATTACK · RELEASE · THRESHOLD · MAKE-UP | Master compressor, ratio 4:1, a needle shows gain reduction. Default: nothing compressed (0.0 dB / 0.0 dB). Kept only by SAVE. |
| **GLOBAL** (GLO, after COMP) | TEMPO · QUANTIZATION (1/8 ... 1/32) · FILL RATE (2x, 4x, 8x) | ALGORITHM right: the MEMORY page. GLO again: the SETTINGS list. The TEMPO is the big number on a raised pad in the middle of the page. Knob 4 is not used. SWING is no longer on this page: it is on SEQ (knob 4), one value for all patterns (unless the SWING setting is PER PATTERN). |
| **MEMORY** (GLOBAL, ALGORITHM right) | - | A battery shows how full the project memory is (patterns, song, motion, ARP notes). Purple from 90 %, FULL at 100 %: a save is then refused. ALGORITHM left: back to GLOBAL. GLO again: the SETTINGS list. |
| **SETTINGS** | list (SELECT moves) | Rows: clock out, notes out, Tonic MIDI channel, USB host, output level, USB audio, key light, 4/4 LED, colour theme (GRIGIOTONIC or NEROTONIC), screen colour, perform look (squares / number), zoom knob, Tonic Engine, name projects, swing, save, autosave, clear pattern, factory reset, performance, cores, about, battery. The non-obvious ones are explained just below. Changes are kept by themselves about a second and a half after you stop touching things (the sequencer must be stopped). |

Random and alter are explained in full, with a cheat sheet, in chapter 4 (Random and alter).

#### GLO settings: the ones that are not obvious

Settings are in the GLO list (SELECT moves up and down, ALGORITHM changes the value). The defaults are in bold.

| Setting | Choices | What it does |
|---|---|---|
| **CLOCK OUT** | OFF / **ON** | ON (the factory setting of a new unit): when the FM-1 runs on its own clock it sends MIDI clock and start / stop, so another unit can follow it. When it follows an outside clock it does not send it on again. |
| **NOTES OUT** | **OFF** / ON | ON: the pattern is sent as MIDI notes. USB HOST ON switches it off by itself (see Connect two FM-1). |
| **USB HOST** | **OFF** / ON | ON: the USB-C socket becomes the host of a second FM-1 (see Connect two FM-1 over USB-C). It is never saved: it is OFF at every power-on. |
| **OUTPUT** | NORMAL / **LOUD** | LOUD (the factory setting) makes the FM-1's outputs 6 dB hotter (the codec's full scale) and adds another 6 dB of gain in front of the master limiter, which keeps the peaks from clipping (with LIMIT on). NORMAL keeps 6 dB of headroom: use it if the sound is too loud, and watch the compressor and the limiter. |
| **USB AUDIO** | **FOLLOWS KNOB** / FULL | FOLLOWS KNOB: the computer receives what the headphones hear, after the MASTER knob. FULL: the computer always receives the full level, and MASTER only changes the FM-1's own outputs (speaker, headphones, line out). Use FULL to record at full level and still monitor quietly. |
| **GLOBAL ACCENT** | **+3**, from +1 to +10 | How strong the accent from the TOTAL accent row (the AC track on SEQ) is: +10 = full (every track that hits on that step plays at full velocity), +3 = three tenths of the boost over a normal step, +1 = one tenth. A track's own accent stays full. Saved with the project. |
| **4/4 LED** | OFF / **ON** | ON (the factory setting): white keys 1, 5, 9 and 13 glow faintly to mark the four beats of the bar (not on PERFORM). |
| **PERFORM LOOK** | **SQUARES** / NUMBER | SQUARES (the default, also for older projects): on the PERFORM page and on the pattern page (SEQ, 2nd press) the pattern is a raised blue pad (P1); when you cue another pattern the pad slides to the left and a purple pad with the next pattern blinks on the right. NUMBER: the big pattern number and a purple box that says PATTERN n. |
| **ZOOM KNOB** | **YES** / NO | YES (the factory setting, also for older projects): the knob you turn on K3 or K4 grows 35 % where it sits, and the turned pan knob of the GLOBAL MIXER grows 90 % too. NO: the knobs keep their size. The value box shows in both cases. K1 and K2 knobs are under the value box (bottom half), so only K3 and K4 show the growth. |
| **NAME PROJECTS** | **GENERATE** / MANUAL | GENERATE makes up the name of a saved project (ALGORITHM = another one). MANUAL: the name screen is a letter editor (see chapter 5). |
| **SWING** | **GLOBAL** / PER PATTERN | GLOBAL (the factory setting): one swing for all patterns; turning SWING on SEQ or on GLOBAL sets it for every pattern. PER PATTERN: each pattern keeps its own swing and the knob changes only the playing pattern. Switching to GLOBAL copies the playing pattern's swing to all patterns; an older project that had different swings loads with the swing of pattern 1 for all. |
| **TONIC ENGINE** | **ENHANCED** / CLASSIC | CLASSIC greys out and silences the FM1 TONIC extras (track cuts, sends, sidechain) so the sound uses only the settings a `.mtpreset` file can carry (chapters 2 and 8). |
| **2ND CORE** | **ON** / OFF | The FM-1's chip has two cores and Tonic shares the sound rendering between them. It takes effect at the next power-on. If the FM-1 ever crashes with two cores it switches itself to OFF; turn it back ON here. |
| **THEME** | **GRIGIOTONIC** / NEROTONIC | The skin: GRIGIOTONIC is the light grey one, NEROTONIC the dark one (black ground, white words). |
| **SCREEN COLOUR** | ROSSO / ARANCIO / GIALLO / VERDE / **BLU** / VIOLA | The light colour of the skin, for GRIGIOTONIC and NEROTONIC: red, orange, yellow, green, blue (the default) or violet. Any skin takes any colour. |

#### Theme cheat sheet

| BUTTONS | WHAT IT DOES |
|---|---|
| {r:GLO} x5 | settings list |
| {r:SELECT} | go to THEME |
| {r:ALGORITHM} | choose the skin |

### SEQ and ARP

| Page | Knob 1 · 2 · 3 · 4 | Also on this page |
|---|---|---|
| **SEQ** (1st press) | FIXED LEN (8, 16, 32, 64) · AUTOSCROLL · FREE LEN (1 to 64) · SWING | White keys: the steps. SEQ and ARP show a big TRACK chip with the selected track (the pattern page, SEQ 2nd press, has none); while recording, a red dot and REC sit in it. ALGORITHM: the step pages (16 at a time; only with AUTOSCROLL off, with AUTOSCROLL on it does nothing here): the page (1-16, 17-32 ...) shows big on the third knob for a moment, then the knob is FREE LEN again. The page never stays on steps that do not exist: if the loop gets shorter than the page you were on, it falls back to the last page the length has. SELECT: the track (1 to 8, then AC = the global accent). Hold a step + ACCENT / FILL: flags (accent = dark blue, fill = yellow, both = green). {r:FUNC + SEQ}: song mode on / off (confirm with OCT+). {o:FILL + SEQ}: the SONG screen. **Hold SEQ** (about 0.6 s): every sound still ringing fades out, the sequencer stops, the page stays. |
| **PATTERN** (SEQ, 2nd press) | SONG ON / OFF | Black keys 1 to 8 mute, white keys 1 to 16 pick the next pattern (not in song mode). A dark key = empty pattern, low light = has notes, slow blink = the current one, fast blink = the next one (cued). {r:FUNC tap} and {o:FILL tap} as on PERFORM. SEQ again: back. |
| **ARP** | FIXED LEN · AUTOSCROLL · PAGE (1-16, 17-32 ...) · OCTAVE (-3 to +3; also OCT- / OCT+) | The SEQ screen, but every key (white and black) plays the selected voice like a keyboard. The C keys (dim) play the voice's own pitch at octave 0. SELECT: the voice (1 to 8). ALGORITHM: the step pages (AUTOSCROLL off), shown on the third knob. AUTOSCROLL is the same setting as on SEQ. With REC + PLAY every key records the hit and its note (patterns 1 to 16); the note length is not recorded, a recorded note plays with the sound's own length. SEQ: back. {r:FUNC + ARP}: delete the song (DELETE SONG?). |

Making a pattern longer copies what is there into the new part (8 to 16 copies steps 1 to 8 into 9 to 16); making it shorter only shortens it.

### PLAY, REC, SAVE

| Button | What it does |
|---|---|
| **PLAY** | Play and stop. PLAY only starts and stops. {r:FUNC + PLAY}: clear the pattern (it asks); keep it held for 1 second and CLEAR PATTERN? turns into CLEAR ALL PATTERNS? (after YES the sequencer goes to pattern 1). |
| **REC** | REC then PLAY: live recording. Every black key 1 to 8 writes a trig of its track at the nearest step; every sound knob you turn is recorded as automation. Not on PERFORM and the pattern page. {r:FUNC + REC}: QUANTIZED REC (default) / UNQUANTIZED REC (the hit keeps its exact timing, inside the step); while playing it also switches recording on. |
| **SAVE** | See chapter 5. {r:FUNC + SAVE}: quick save. {r:FUNC + HOME}: rename. |

### Button combinations

Every combination of buttons and keys, grouped by the button you hold first. Black key 9 is ACCENT, 10 is FILL, 11 is FUNC. {r:Red} = FUNC held, {o:orange} = FILL held. The last column says where it works. **"Every page" means every page except ARP and PERFORM**: on ARP, FUNC, ACCENT and FILL are keyboard keys, and on PERFORM FUNC and FILL are the MUTE and SOLO mode keys, so their combinations do not work there. The one exception is FUNC + PLAY (clear the pattern), which also works on ARP with black key 11 held. GLO + ACCENT / FILL and the combinations made only of buttons and knobs (HOME + SELECT, ENV + a knob ...) do.

**FUNC held (black key 11)**

| Keys | What it does | Where |
|---|---|---|
| {r:FUNC + black key 1 to 8} | Mutes the track (again = unmute). It acts when you let the key go. | Every page |
| {r:FUNC + white key 1 to 16} | Changes to that pattern (while playing: at the end of the bar). | Every page; not on the SONG screen or in song mode (the song decides) |
| {r:FUNC + ACCENT} | Copies the pattern. The screen says PRESS PATTERN TO PASTE / PRESS SEQ TO EXIT, every pattern key blinks (an empty pattern dimmer) and SEQ blinks: press a pattern key and the copy lands there, that pattern becomes the current one. Tap FUNC alone before choosing to stay in the mode for many pastes. SEQ leaves the mode and opens the sequencer page; {r:FUNC + ACCENT} again or any other button leaves it too. | Every page |
| {r:FUNC + FILL} | Pastes the copied pattern when you let FILL go. It asks PASTE PATTERN? (OCT+ = yes, OCT- = no). | Every page |
| {r:FUNC + FILL held + white key} | Pastes the copied pattern into that slot at once (no question). | Every page |
| {r:FUNC + PLAY} | Clears the pattern (it asks CLEAR PATTERN?). It does not start the music. Held for 1 second it turns into CLEAR ALL PATTERNS? (OCT+ = yes; after YES the sequencer goes to pattern 1). | Every page, ARP too (there hold black key 11, a piano key on ARP: PLAY does not start / stop while it is held) |
| {r:FUNC + black key 1 to 8 held, then ACCENT} | Copies that track's sound (not its steps). | Every page |
| {r:FUNC + ACCENT} held, a black key 1 to 8 held, then a white key | Copies that track of that pattern only (the screen says, for example, T3 P5 COPIED) and starts the copy-paste mode: the white keys blink and the screen says PRESS PATTERN TO PASTE. A white key then pastes only that track (steps, accents, fills, late offsets, notes, motion and chance) into that pattern; the other tracks of the pattern stay. | Every page |
| {r:FUNC + black key 1 to 8 held, then FILL} | Pastes the copied sound into that track (mute, volume and pan too; the track is not muted by it). No question. | Every page |
| {r:FUNC + black key 1 to 8 held, then PLAY} | Clears that track's pattern (it asks CLEAR TRACK PATTERN?). | Every page |
| {r:FUNC + EDIT or LFO held, then ACCENT} | Copies this page of the selected track (only its parameters). | Pages that have track parameters (not GLO, HOME, SEQ) |
| {r:FUNC + EDIT or LFO held, then FILL} | Pastes it into the selected track, on the same page. | Pages that have track parameters (not GLO, HOME, SEQ) |
| {r:FUNC + EDIT or LFO held, then PLAY} | Resets this page of the track to its power-on values. No question; undo takes it back. | Pages that have track parameters (not GLO, HOME, SEQ) |
| {r:FUNC + EDIT}, tapped alone | DELETE AUTOMATION?: removes the selected track's p-locks and recorded motion in the playing pattern (it asks). | Every page |
| {r:FUNC + SEQ} | Song mode on / off (it asks: OCT+ = yes). | Every page |
| {r:FUNC + SELECT (turn right / left)} | Switches the patterns the white keys reach: right = bank 2 (patterns 17-32), left = bank 1 (patterns 1-16). The top bar says PATTERN BANK 1 / 2, red in bank 2. Beta: a saved project still keeps only patterns 1-16, so patterns 17-32 are lost when you save and load. | SEQ, ARP, SONG, HOME |
| {r:FUNC + ARP} | DELETE SONG?: deletes the whole song and leaves song mode (it asks). | Every page |
| {r:FUNC + HOME} | Renames the project and saves it in the same place. | Every page |
| {r:FUNC + SAVE} | Quick save into the loaded place. No question. | Every page |
| {r:FUNC + REC} | Cycles QUANTIZED REC / UNQUANTIZED REC. While playing it also switches recording on. | Every page |
| {r:FUNC + OCT- / OCT+} | Nothing. | |
| {r:FUNC + knob 2 (turn right / left)} | The selected track joins / leaves the choke group. | Only EDIT, NOISE ENVELOPE page |
| {r:FUNC + knob 4} | A new random sound for the selected track. | Only SEL (PITCH MOD) |

**FILL held (black key 10)**

| Keys | What it does | Where |
|---|---|---|
| {o:FILL + black key 1 to 8} | Solos that track (another key moves the solo, the same key ends it). | Every page |
| {o:FILL + SEQ} | Back to the SONG screen from any page (in song mode; otherwise NOT IN SONG MODE). | Every page |
| {o:FILL}, pressed and let go alone | Deletes the bar on the cursor (no question). | Only the SONG screen |
| {o:FILL} + a white key held (or FILL first, then white keys) | That step gets a fill (the track plays 2x, 4x or 8x over it); again = off. | Pages where white keys are steps |
| {o:FILL} held | The trigs of the selected track that carry a fill blink on the white keys (the other trigs stay lit). | Pages where white keys are steps |
| {o:FILL + knob 4} | A new random sound for ALL tracks. | Only GLO > VELOCITY |
| {r:FUNC + FILL} | Paste. See the FUNC list above. | |

**ACCENT held (black key 9)**

| Keys | What it does | Where |
|---|---|---|
| White key held + ACCENT (or ACCENT first, then white keys) | That step gets an accent (loud); again = off. | Pages where white keys are steps |
| ACCENT held | The trigs of the selected track that carry an accent blink on the white keys (the other trigs stay lit). | Pages where white keys are steps |
| {r:FUNC + ACCENT} | Copy. See the FUNC list above. | |

**GLO held**

| Keys | What it does | Where |
|---|---|---|
| GLO + ACCENT | Undo. | Every page, ARP too |
| GLO + FILL | Redo. | Every page, ARP too |

**HOME held**

| Keys | What it does | Where |
|---|---|---|
| HOME + SELECT | The tempo. | Every page |
| HOME held alone (half a second) | The DELAY page. | Every page |
| HOME + white key | Nothing. | |

**FX held**

| Keys | What it does | Where |
|---|---|---|
| FX held alone (half a second) | The REVERB page. | Every page |

**ENV held**

| Keys | What it does | Where |
|---|---|---|
| ENV + a knob | That knob goes back to its power-on value. | Pages with knobs |
| ENV + white key | The accent of that step on / off. | Pages where white keys are steps |
| ENV + black key 1 to 8 | Plays that track loud. Recording: the step gets an accent. | Every page |

**SAVE held**

| Keys | What it does | Where |
|---|---|---|
| SAVE + a knob | That knob's recorded motion is forgotten. | Pages with knobs |
| White key held + SAVE + the same knob | Removes that step's p-lock of the knob. | Sound pages |

**A white key held (a step)**

| Keys | What it does | Where |
|---|---|---|
| White key held + knob 1 to 4 | **P-lock**: that step gets its own value of the knob (3 locked knobs per track and pattern). | Sound pages: MIXER, SEL, ENV, LFO, EDIT, VELOCITY |
| White key held + SELECT | That step's chance: 5 to 100 %, then 1:2, 2:2, 1:3 ... 8:8. | Every page but PERFORM, the GLO mixer, HOME, SONG, COMP and the lists |
| White key held + ACCENT / FILL | Accent / fill flag. | See ACCENT and FILL above |

**A black key held (track key 1 to 8)**

| Keys | What it does | Where |
|---|---|---|
| Black key 1 to 8 held + knob 4 | **ALTER**: a small change to that track's sound (the button says ALTR instead of RNDM; with the sequencer stopped you hear it). | Only SEL (PITCH MOD) |
| Black key 8 held + knob 4 | **ALTER ALL**: a small change to all 8 sounds (silent). | Only GLO > VELOCITY |

**Transport and others**

| Keys | What it does | Where |
|---|---|---|
| REC + PLAY, then keys and knobs | Live recording: black keys 1 to 8 write trigs, the knobs write automation. | Not on PERFORM and the pattern page |
| SEQ, held (0.6 s) | Every sound still ringing fades out, the sequencer stops (SOUNDS STOPPED). The page does not change. | Every page |
| ACCENT + ALGORITHM (turn) | The A / B sound morph slider, in fine steps (1 value a click, faster when you turn quickly). On PERFORM ALGORITHM alone moves it in big steps (4 values a click, up to 12 when you turn quickly), and the sound glides between them; on the pattern page SELECT alone does. | Every page |
| OCT- / OCT+ | The selected track's pitch one octave down / up. In a question: NO / YES. On ARP: the keyboard's octave. On the SONG screen: OCT- deletes the line, OCT+ adds a line. | Every page |
| A button held alone (about a second) | A card says what the button does on this page, its combinations included. | Every button except FX and HOME |

## 4. Playing

- **Steps.** Select a track, press a white key to put a step on, press it again to take it off. **Accent** (loud) and **fill** (the track plays four times over that step): hold the white key and press ACCENT and / or FILL (again = flag off), or hold ACCENT / FILL first and press white keys.
- **Patterns.** {r:FUNC + white key} changes the pattern. {r:FUNC + ACCENT} copies, {r:FUNC + FILL} pastes (hold FILL and press a white key to paste into that slot), {r:FUNC + PLAY} clears. Pasting the pattern asks **PASTE PATTERN?** (OCT+ = yes, OCT- = no) and clearing asks CLEAR PATTERN?. With a black key 1 to 8 held as well, they copy, paste and clear that track only; pasting a track's sound or a page, pasting with FILL and a white key, and the copy-paste mode paste at once, with no question.
- **Copy-paste on the fly.** After {r:FUNC + ACCENT} the whole screen says **PRESS PATTERN TO PASTE** and **PRESS SEQ TO EXIT** in big blue letters. Every pattern key blinks (a pattern with notes blinks bright, an EMPTY pattern blinks dimmer, the copied one stays lit) and the **SEQ** button blinks too. Press a pattern key and the copy lands there, that pattern becomes the current one, and the mode ends. To paste in many places, **tap FUNC alone** before choosing: the mode stays and the current pattern does not change. To leave the mode press **SEQ**: it opens the **sequencer page**, not the pattern page (the next SEQ press is normal again). Any other button leaves it too, and so does {r:FUNC + ACCENT} again (the screen says COPY MODE OFF). Hold {r:FUNC + ACCENT} and press a white key = that pattern is the copy. Not available on PERFORM and the pattern page, where FUNC is MUTE mode.
- **A / B sound morph.** One slider blends all tracks between their sound A and sound B (ALGORITHM on PERFORM, SELECT on the pattern page, ACCENT + ALGORITHM elsewhere); each track can be locked to A or B on the NOISE FILTER page, knob 4. See *A / B sound morph and lock*.
- **Stop the sounds.** Hold SEQ for about half a second (a long press) and every sound that is still ringing fades out at once and the sequencer stops (SOUNDS STOPPED). The page does not change, and a short press of SEQ changes the page as before. It saves you from a long, loud sound. SEQ has no help card any more because of this.
- **Alter.** A small change to a sound: on SEL hold a track key (black keys 1 to 8) and turn knob 4, or on GLO > VELOCITY hold black key 8 and turn knob 4 to alter all eight tracks.
- **Mute and solo.** {r:FUNC + black key 1 to 8} mutes (again = unmute). {o:FILL + black key 1 to 8} solos that track (another key moves the solo, the same key ends it). Solos are not saved and end when a preset loads. Not on ARP.
- **P-locks and chance.** Hold a white key and turn a knob on a voice page: that step gets its own value, every other step keeps the sound. While playing, you hear it next time the step comes round. To remove one: hold the step, hold SAVE, turn the same knob. A track holds 3 locked knobs per pattern (the screen says 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK, MOTION FULL when no room is left). Hold a step and turn SELECT: its chance, down from 100 % in 5 % steps, then 1:2, 2:2, 1:3 ... 8:8. While you turn, the chance fills the whole screen (TRIG % and the step), big, so you can read it at once.
- **Chains.** A pattern can be flagged to run into the next one when it ends (after pattern 8 comes 1). A flag only counts on a pattern with notes. A preset with chains loads playing through them (SONG ON); SEQ's pattern page knob 1 turns it off and the pattern loops.
- **Song mode.** {r:FUNC + SEQ}, confirm with OCT+ (OCT- = back). With no song yet, the PATTERNS screen opens: white keys 1 to 16 add patterns, OCT- (or FUNC + a white key) takes the last off, OCT+ is OK. PLAY plays one bar per pattern, looping. The same gesture leaves song mode. On the **SONG screen** (one row per bar) knob 1 = the bar, knob 2 = its pattern, knob 3 = repeats (x1 to x16, then LOOP = until you stop); turning ALGORITHM moves the bar like knob 1; white keys write a pattern into the bar on the cursor and move on (lit = the pattern has notes, dark = empty, the cursor bar's pattern blinks); OCT+ adds a line after the cursor; OCT- or FILL (pressed and let go) deletes the line at once (the last bar deleted = the song is deleted and song mode ends). {r:FUNC + ARP} deletes the whole song.

### Patterns

A **pattern** is one loop of the sequencer: up to 64 steps for each of the 8 tracks, with their accents, fills, p-locks and recorded knob moves. Bank 1 holds patterns 1 to 16; bank 2 holds patterns 17 to 32 (beta: a saved project still keeps only patterns 1 to 16).

**The pattern keys.** Hold FUNC and the white keys 1 to 16 become the patterns 1 to 16 (17 to 32 in bank 2). {r:FUNC + SELECT} turned right or left switches the bank; the top bar says PATTERN BANK 1 / 2, in red in bank 2. On the pattern page (SEQ, 2nd press) the keys show the patterns: a dark key is empty, a low light has notes, a slow blink is the pattern playing now, a fast blink is the next one, waiting for the end of the bar.

**Changing pattern.** While the music plays, the new pattern starts at the end of the bar, so the music never breaks. On PERFORM and on the pattern page the white keys choose the next pattern without FUNC. In song mode the song decides, and these keys do nothing.

**Copy, paste, clear.** {r:FUNC + ACCENT} copies the pattern you are in, {r:FUNC + FILL} pastes the copy into it (it asks first), {r:FUNC + PLAY} clears it (it asks first); keep {r:FUNC + PLAY} held for 1 second and it asks CLEAR ALL PATTERNS? (after YES the sequencer goes to pattern 1). With a black key 1 to 8 held as well, the same three gestures work on that track only.

**Copy one track of a pattern.** Hold {r:FUNC + ACCENT}, hold a track key (black keys 1 to 8) and press a white key (a pattern): that track of that pattern is copied (the screen says, for example, T3 P5 COPIED) and the copy-paste mode starts as for a whole pattern. A white key then pastes only that track (steps, accents, fills, late offsets, notes, motion and chance) into that pattern; the other tracks of the pattern stay.

**Copy-paste on the fly.** {r:FUNC + ACCENT} also starts the copy-paste mode: every pattern key blinks and the screen says PRESS PATTERN TO PASTE. Press a pattern key and the copy lands there at once, with no question. To paste into many patterns, tap FUNC alone before you choose; SEQ leaves the mode. It works while the song plays.

**Not on every page.** On ARP, FUNC, ACCENT and FILL are keyboard keys, and on PERFORM FUNC and FILL are the MUTE and SOLO keys, so these combinations do not work there.

#### Patterns cheat sheet

| BUTTONS | WHAT IT DOES |
|---|---|
| {r:FUNC + white key} | change pattern |
| {r:FUNC + SELECT} (turn) | bank 1 / 2 |
| {r:FUNC + ACCENT} | copy |
| {r:FUNC + FILL} | paste (OCT+ = yes) |
| {r:FUNC + FILL} + white key | paste there at once |
| {r:FUNC + ACCENT}, tap FUNC, pattern keys | paste in many places (SEQ = exit) |
| {r:FUNC + ACCENT} held + white key | that pattern is the copy |
| {r:FUNC + PLAY} | clear (OCT+ = yes) |
| {r:FUNC + PLAY} held 1 s | clear ALL patterns (OCT+ = yes) |
| {r:FUNC + ACCENT} held + black key 1-8 held + white key | copy that track of that pattern (then white keys paste it) |
| {r:FUNC + black key 1-8} held + ACCENT / FILL / PLAY | that track: copy sound / paste / clear pattern |
| White key (PERFORM, pattern page) | next pattern |

### Copy and paste everything

One gesture does it all: {r:FUNC + ACCENT} copies, {r:FUNC + FILL} pastes, {r:FUNC + PLAY} clears. What the gesture touches depends on what you hold as well: nothing = the whole pattern; a track key (black keys 1 to 8) = that track; EDIT or LFO = one page of a track's sound.

**The whole pattern.** {r:FUNC + ACCENT} copies the pattern you are in. {r:FUNC + FILL} pastes it into the pattern you are in (it asks PASTE PATTERN?, OCT+ = yes). To paste into another one at once, hold {r:FUNC + FILL} and press a white key (no question). {r:FUNC + PLAY} clears the pattern (it asks); held for 1 second it asks CLEAR ALL PATTERNS?.

**A pattern as the copy, and many pastes.** Hold {r:FUNC + ACCENT} and press a white key: that pattern is the copy. After a copy the screen says PRESS PATTERN TO PASTE: every pattern key blinks, press one and the copy lands there. Tap FUNC alone to stay in the mode for many pastes; SEQ (it opens the sequencer page) or any other button leaves it. It works while the music plays and while the song plays.

**One track's steps in a pattern.** Hold {r:FUNC + ACCENT}, hold a track key and press a white key: that track of that pattern is copied (the screen says, for example, T3 P5 COPIED) with its steps, accents, fills, late offsets, notes, motion and chance. In the copy-paste mode a white key pastes only that track into that pattern; the other tracks stay. {r:FUNC + track key held, then PLAY} clears the steps of that track in the current pattern (it asks CLEAR TRACK PATTERN?).

**One track's sound.** {r:FUNC + track key held, then ACCENT} copies the sound (all its pages, not the steps). Choose the other track and {r:FUNC + its key held, then FILL} pastes the sound, with mute, volume and pan, no question (the track is not muted by it).

**One page of a sound.** On a sound page hold EDIT or LFO and press {r:FUNC + ACCENT} (copy), {r:FUNC + FILL} (paste into the selected track, same page) or {r:FUNC + PLAY} (back to the power-on values, no question). Only on pages with track values (not GLO, HOME, SEQ).

**Not everywhere, and undo.** On ARP, FUNC, ACCENT and FILL are keyboard keys, and on PERFORM and the pattern page FUNC and FILL are the MUTE and SOLO keys: these combinations do not work there. GLO + ACCENT undoes and GLO + FILL redoes, on every page: a paste or a clear you did not mean can be taken back.

#### Copy and paste cheat sheet

| BUTTONS | WHAT IT DOES |
|---|---|
| {r:FUNC + ACCENT} | copy the pattern |
| {r:FUNC + FILL} | paste (PASTE PATTERN?, OCT+ = yes) |
| {r:FUNC + FILL} held + white key | paste into that pattern at once |
| {r:FUNC + ACCENT}, tap FUNC, pattern keys | paste in many places (SEQ = exit) |
| {r:FUNC + ACCENT} held + white key | that pattern is the copy |
| {r:FUNC + PLAY} | clear the pattern (OCT+ = yes) |
| {r:FUNC + PLAY} held 1 s | clear ALL patterns (OCT+ = yes) |
| {r:FUNC + ACCENT} held + track key held + white key | copy that track of that pattern (then white keys paste it) |
| {r:FUNC + track key} held, then PLAY | clear that track's steps |
| {r:FUNC + track key} held, then ACCENT | copy that track's sound |
| {r:FUNC + other track key} held, then FILL | paste the sound into that track |
| {r:FUNC + EDIT or LFO} held, then ACCENT / FILL / PLAY | copy / paste / reset this page of the track's sound |
| {r:FUNC + EDIT} tapped | DELETE AUTOMATION? (the track's motion) |
| GLO + ACCENT / GLO + FILL | undo / redo |

### Random and alter

Two ways to find new sounds. RANDOM gives a track a whole new sound; ALTER only moves a sound a little (about 6 % of each range).

**Random, one track.** On SEL (the PITCH MOD page) press {r:FUNC + knob 4} (the purple button, RNDM): the selected track gets a new random sound. Only the 21 sound settings change: level, pan and sends stay, and the random never reaches the maximum distortion (the higher the track's level is above its default, the lower that ceiling). With the sequencer stopped you hear the new sound. Knob 4 alone only shows a reminder.

**Random, all 8 tracks.** On GLO > VELOCITY press {o:FILL + knob 4} (the RANDOM ALL button, a diamond; the single RANDOM on SEL is round): all 8 tracks get a new sound, with the same safety (level and pan stay, distortion never at its maximum). Knob 4 alone only shows a reminder.

**Alter, one track.** On SEL hold a track key (black keys 1 to 8) and turn knob 4: a small change to that track's sound (about 6 % of each range; level, pan, sends and choices stay). While you hold the key the purple button says ALTR instead of RNDM. With the sequencer stopped you hear the altered sound; while the pattern plays you hear it in the pattern.

**Alter, all 8 tracks.** On GLO > VELOCITY hold black key 8 (track 8) and turn knob 4: a small change to all 8 sounds (the button says ALTR, and nothing plays).

**Which one.** Use random to find something new, alter to polish a sound you already like.

#### Random and alter cheat sheet

| BUTTONS | WHAT IT DOES |
|---|---|
| {r:SEL}, then {r:FUNC + knob 4} | random sound, this track |
| {r:GLO}, then {o:FILL + knob 4} | random sound, all 8 tracks |
| SEL, hold a track key (black 1-8) + knob 4 | ALTER: a small change, that track |
| GLO, hold black key 8 + knob 4 | ALTER: a small change, all 8 tracks |
| knob 4 alone | reminder only |
### A / B sound morph and lock

Every track keeps **two sounds, A and B**, and one slider morphs all eight tracks between them: at the left end you hear A, at the right end you hear B, and in between a smooth blend.

**The slider.** On the PERFORM page turn the ALGORITHM knob; on the pattern page (SEQ, 2nd press) turn the SELECT knob. On every other page hold ACCENT and turn ALGORITHM. The PERFORM page also shows it as the SOUND MORPH slider under the pattern number. On the other pages the top line shows the slider and the battery; hold FUNC to see the pattern, the bank and the track.

**The A / B bar.** In the header the slider is a fat bar that always starts from the middle: the blue fill runs from the middle to the left (more A) or to the right (more B), a marker shows where it ends, and a big A and B sit on the two sides (the side that sounds is the bright letter). While the sequencer plays the bar pulses with the tempo. It follows how fast you turn: turned slowly it moves 1 value a click (fine control), turned quickly it speeds up, so you cross the whole bar in a few clicks.

**Make your B sound.** Put the slider at the right end and edit. If the slider is on one of the two sounds, you change that sound. Anywhere else, the older of the two sounds moves to where the slider is, and the other knobs of the track keep what you hear, so nothing jumps. LEVEL, PAN and the SENDS are not morphed, and a setting you choose (a wave shape, for example) switches at the half.

**A / B IDENTICAL, ALTER B?** If you move the slider while sound B is still the same as sound A on every track, the FM-1 asks **ALTER B?** (the screen says A / B IDENTICAL), so that B is not a copy of A by mistake. OCT+ = yes: sound B of all eight tracks gets a small variation (the same size as ALTER: about 6 % of each range; level, pan, sends and choices stay), sound A and the slider stay where they are, so you can morph at once. OCT- (or HOME) = no: the slider moves anyway. The question comes every time you move the slider while A and B are the same, but after it has come it waits 15 seconds before it can come again, whatever you answered. If even one setting of one track in B is different from A, the question does not come. The MIDI CC 115 never asks.

**Lock a track.** On the NOISE FILTER page (LFO button) knob 4 is the lock of the selected track: turn right for OPEN, then A, then B (turn left to go back; ENV held + turn = OPEN). A locked track ignores the slider and plays its own A or its own B, and what you edit goes to that sound only. The other tracks keep following the slider. The lock is saved with each pattern, so changing pattern brings the locks of the new pattern at once. Clearing a pattern clears its locks.

**Saving.** Both sounds are saved with the project, the autosave, the backups and every SAVE AS preset. The locks are not part of a SAVE AS preset. Older projects and presets load as they were.

### Record and sequencer mode

There are two ways to put notes into a pattern: **step entry** (you place steps one by one, the music can be stopped or playing) and **live recording** (you play the keys and turn the knobs while the pattern runs). This part is the step sequencer. Live recording follows below.

#### The step sequencer

The sequencer has 16 patterns per project, plus a second bank of 16 (patterns 17 to 32, a beta: {r:FUNC + SELECT} switches the bank, the top bar says PATTERN BANK 1 / 2; a saved project still keeps only patterns 1-16). Each pattern has 8 tracks, and every track has up to 64 steps. The white keys 1 to 16 are the 16 steps of the page you see; the black keys 1 to 8 are the tracks.

| You want to | You do |
|---|---|
| Pick a track | Black key 1 to 8 (it also plays the track). On the SEQ page SELECT picks the track too (1 to 8, then AC = the global accent). On the ARP page SELECT picks the voice. |
| Put a step on or take it off | White key. |
| Make a step loud (**accent**) | Hold the white key and press ACCENT (again = off). Or hold ACCENT first, then press white keys. Accent = dark blue. |
| Make a step a **fill** | Hold the white key and press FILL (again = off). Or hold FILL first, then press white keys. Fill = yellow, accent and fill together = green (red in Grigiotonic). A filled step plays several times inside its step; GLO > FILL RATE sets how many (2x, 4x or 8x; four times unless you change it). |
| Give a step a **chance** | Hold the white key and turn SELECT: from 100 % down in 5 % steps, then 1:2, 2:2, 1:3 ... 8:8. |
| Give a step its own sound value (**p-lock**) | Hold the white key and turn a knob on a sound page. See Live recording below for the full explanation. |
| Change the pattern length | SEQ page, knob 1 = FIXED LEN (8, 16, 32 or 64 steps), knob 3 = FREE LEN (any length from 1 to 64). |
| See the other steps | ALGORITHM turns the step pages (1-16, 17-32 ...). The page shows big on the third knob for a moment. With AUTOSCROLL on, the page follows the playing step (ALGORITHM does nothing then). A page the pattern does not have is never shown. |
| Make the groove swing | SEQ page, knob 4 = SWING (0 = straight, 100 = a heavy shuffle). Swing is global by default: one value for all patterns (set the GLO setting SWING to PER PATTERN to give each pattern its own). GLOBAL > SWING is the same control. |
| Change the step length | GLO > QUANTIZATION: the grid of the pattern, 1/8 to 1/32. A finer grid means shorter steps. |
| Change pattern | {r:FUNC + white key 1 to 16}: it changes at the end of the bar while playing. |
| Copy, paste, clear | {r:FUNC + ACCENT} copies, {r:FUNC + FILL} pastes, {r:FUNC + PLAY} clears. With a black key held as well, only that track. See chapter 4, Patterns. |
| Play a track like a keyboard | The ARP page: every key plays the selected voice. With REC + PLAY the keys record the hit and its note (see Live recording). |

On the lit keys: white keys show the steps of the selected track and the playing step flips; the lights are explained at the end of chapter 4.

#### Live recording

Live recording writes what you play while the pattern runs: the trigs of the black keys and the moves of the knobs.

1. Press **REC**. The screen says RECORD ON: KEYS + KNOBS (REC again: RECORD OFF).
2. Press **PLAY**. Nothing is written while the sequencer is stopped. {r:FUNC + REC} while playing switches recording on at once.
3. Play. Every black key 1 to 8 writes a trig of its track, and every sound knob you turn is recorded as automation, into the pattern that is playing. It works on every page except PERFORM and the pattern page, where the black keys are mute buttons.

Recording only adds: a trig you play is put on, but no existing trig is taken off. To remove steps, press their white keys; {r:FUNC + PLAY} clears the pattern.

**Quantized and unquantized.** {r:FUNC + REC} switches between the two (the screen says QUANTIZED REC or UNQUANTIZED REC).

| | QUANTIZED REC (default) | UNQUANTIZED REC |
|---|---|---|
| Where the trig goes | On the nearest step: if you hit less than half a step before the next one, it goes to the next step. The step length is GLO > QUANTIZATION. | On the step that is playing when you hit. |
| Timing | Exactly on the step. | The step stays on the grid, but it remembers how late inside the step you hit, and plays it that late. A hit under about 1.5 % of a step late is kept on the grid. Up to 96 such hits are remembered. |
| REC light | Steady while stopped, blinking with the beat while playing. | Two fast blinks then one slow, over and over. |

**Accents.** Hold ENV and hit a black key: that step is recorded with an accent. (The key plays loud too.)

**The ARP page.** Every key plays the selected voice at a pitch (the C keys are the voice's own pitch), and the sound plays its own length. With REC + PLAY the key records the trig and its note (NOTE +3 shows on the screen), but not the length: the step plays the sound's own length. The notes are kept for patterns 1 to 16, one note per track per step.

**Automation: recording a knob.** Turn a sound knob of a voice page while recording and playing:

- The steps you turn it on get its value. A pause of up to 4 steps between two written steps is filled with a straight line, so a slow sweep has no holes. The steps you did not touch keep what they had.
- While you turn, you hear the knob. Next time round you hear the recorded values; the knob moves between steps smoothly.
- If you turn the knob while playing but not recording, your value wins for one pass and the recording stays.
- **Limit: 3 knobs per track in each pattern.** The screen says 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK when you turn a fourth. MOTION FULL means the whole project has no room left for more. The chance of a step does not count in the 3.

**Automation or p-lock?** They are the same thing stored in the same place and they share the same 3 knobs per track and pattern. A **p-lock** is one step: hold a white key and turn a knob (playing or stopped), and only that step gets the value. **Automation** is a recorded move over many steps.

| You want to | You do |
|---|---|
| Record on, then play | REC, then PLAY |
| Record on while playing | {r:FUNC + REC} |
| Quantized / unquantized | {r:FUNC + REC} again |
| Record a trig | Black key 1 to 8 (ARP: any key, with its note) |
| Record an accent | Hold ENV, black key |
| Record a knob | Turn a sound knob |
| P-lock one step | Hold the white key, turn a knob |
| Forget a knob's recorded moves and locks in this pattern | SAVE held, turn that knob |
| Remove one step's lock of a knob | Hold the step, hold SAVE, turn the same knob |
| Delete the selected track's p-locks and recorded moves in the playing pattern | {r:FUNC + EDIT}, tapped alone (it asks) |
| Put a step's chance | Hold the white key, turn SELECT |

### Song mode

Song mode plays your patterns in a chosen order, one bar after another. A song is a list of **bars**: each bar says which pattern plays and how many times (x1 to x16, or LOOP). A song has up to 192 bars and is saved with the project (it uses project memory, see GLO > MEMORY).

#### Enter and leave song mode

| You want to | You do |
|---|---|
| Enter song mode | **Stop** the music first (the screen says STOP FIRST otherwise). {r:FUNC + SEQ}, then **OCT+** to confirm (OCT- or HOME cancels). |
| ... when the song already has bars | The SONG screen opens and the song starts playing from bar 1. |
| ... when there is no song yet | The **PATTERNS screen** opens: white keys 1 to 16 add patterns to the song, one after another (the same pattern as often as you like). OCT- takes the last one off (with none left: cancel). **OCT+** makes the song: one bar per pattern, and you are on the SONG screen. Then PLAY. |
| Leave song mode | {r:FUNC + SEQ} again, **OCT+** to confirm (EXIT SONG MODE?). The music stops and you are back on the patterns. |
| Delete the whole song | {r:FUNC + ARP}, OCT+ = yes (DELETE SONG?). Song mode ends. With no song the screen says NO SONG YET. |

#### The SONG screen: edit the song

The SONG screen shows five bars at a time, one row per bar: the bar number, the pattern (P1, P2 ...), and the repeat (x2 ... or LOOP). The row after the last bar says END. It has one page of knobs:

| Knob | What it does |
|---|---|
| **1 BAR** | Moves the cursor to a bar. |
| **2 PATTERN** | The pattern of the bar on the cursor (a bar on END becomes a new bar). |
| **3 REPEAT** | How many times the bar plays: x1 to x16, then **LOOP**: the bar plays again and again until you stop, and the song never goes on to the next bar. |
| **ALGORITHM** (turn) | Moves the cursor to a bar, like knob 1 (it stops at bar 1 and at END, it does not wrap round). |

| You want to | You do |
|---|---|
| Write a pattern into the bar | White key 1 to 16 = pattern 1 to 16 into every track of the bar on the cursor, and the cursor moves to the next bar. On the END row it adds a bar. So you can write a whole song by pressing white keys. |
| Delete a bar | Press **OCT-**, or press **FILL** and let it go: the bar on the cursor is deleted at once (no question). The last bar deleted = the song is deleted and song mode ends. |
| Add a bar | **OCT+**: a new line right after the cursor, with the same patterns as the line before it (a LOOP line is copied as a plain line), and the cursor moves onto it. On the END row it adds a line at the end. A full song (192 bars) says SONG FULL. On this screen OCT- / OCT+ do not change the octave. |
| See which patterns are filled | The 16 white keys show the patterns: **lit** = the pattern has notes, **dark** = empty, and the pattern of the bar on the cursor **blinks**. |
| Hear a pattern | The black keys 1 to 8 play their track (and record with REC + PLAY, as on HOME). They do not edit the song. |
| Go back to the SONG screen from another page | {o:FILL + SEQ}. (Outside song mode: NOT IN SONG MODE.) |
| Change the pattern while the song plays | You cannot: in song mode the song decides ({r:FUNC + white key} does nothing, and neither do the white keys on PERFORM, the pattern page and the GLO mixer). Edit the bar instead. |

#### Playing the song

- **PLAY** starts from the bar on the cursor (from bar 1 if the cursor is on END). A bar with a repeat plays that many times. After the last bar the song starts again from bar 1. While playing, the top bar shows the bar number.
- **SONG ON / OFF.** On the pattern page (SEQ, 2nd press) knob 1 is SONG ON / OFF. OFF pauses the advance: the bar that is playing loops. ON: the song moves on.
- **PERFORM in song mode** (HOME, 2nd press): the big number is the pattern playing now, and a purple box that blinks says **PATTERN n**: the pattern the song plays at the end of this bar (the next bar; the same bar again with a repeat, LOOP or SONG OFF; bar 1 after the last bar). The box only shows when that pattern is different from the one playing, and not while stopped or recording. The white keys do nothing there.
- The patterns inside the bars play as they are: step pages, lengths, p-locks and automation of each pattern are heard. Copy and paste of patterns work while the song plays (see Copy-paste on the fly).
- The SONG screen shows no value box: the turned cell is only highlighted.

#### Song mode cheat sheet

| What | Buttons |
|---|---|
| **SONG MODE ENTER** | {r:FUNC + SEQ} (then OCT+ = yes) |
| **SONG MODE EXIT** | {r:FUNC + SEQ} again (then OCT+ = yes) |
| **SONG MODE EDIT** | {o:FILL + SEQ} |
| **IN SONG MODE EDIT: ADD A ROW** | **OCT+** |
| **IN SONG MODE EDIT: DELETE A ROW** | **OCT-** |
| **SONG MODE DELETE** | {r:FUNC + ARP} (then OCT+ = yes) |

## 5. Presets and saving

**Presets work both ways.** The FM-1 loads `.mtpreset` presets from **Patternarium** and from **Microtonic**, and the presets you make on the FM1 TONIC can be exported back to `.mtpreset` and used in the **Microtonic VST**. This was tested: the exported presets open and play in Microtonic. The sound is very, very close to the original, not identical. Import and export are on the web page (the backup page: "Restore my presets" and "Export my presets as .mtpreset"). The song and notes of a place are not part of a `.mtpreset`. What the FM1 TONIC added (ARP notes, late hits, track cuts and sends, compressor, reverb, delay, mute) has no place in a `.mtpreset` and is left out.

Turn **PRESETS** through the 30 places: 01 and 02 are demo presets, 03 to 30 are yours (an empty place loads with sounds and no pattern: 03 to 08 have their own sounds, 09 sounds like 01, 10 like 02, and so on in rotation). A question asks first: OCT+ loads it, OCT- keeps your sound. Loading is refused while playing.

### Saving

- **SAVE** shows ONE screen, SAVE HERE?: the place number and the project's name. **SELECT** picks another spot (1 to 30; amber shows who would be replaced, or EMPTY PLACE). **ALGORITHM** makes another made-up name (with NAME PROJECTS on MANUAL it opens the letter editor). **OCT+** saves, **OCT-** cancels, HOME leaves. If nothing was loaded since power-on, SAVE starts at the first empty place with a made-up name.
- {r:FUNC + SAVE} quick-saves into the loaded place without asking for a slot, also while playing. An empty place saves at once as UNTITLED 01, 02 ...; a full one asks OVERWRITE SLOT? (OCT+ yes).
- {r:FUNC + HOME} renames the loaded project (ALGORITHM = another name, OCT+ saves, OCT- or HOME cancels). With NAME PROJECTS set to MANUAL (GLO settings) the name screen becomes a letter editor: knob 4 cycles the characters, OCT+ (the screen says OK) takes the letter, OCT- deletes the last one, then press SAVE (8 letters at most; the screen shows PRESS SAVE and TURN KNOB 4 in big letters).
- **What is saved.** With AUTOSAVE ON, your working project is saved 4 seconds after you stop touching things, except the compressor, the reverb and the delay: those are kept only by SAVE, inside the preset. PERFORM always starts clean at power-on (D/W 0 %, master low cut 20 Hz, ALL FX on). AUTOSAVE is OFF at the factory: press SAVE (or FUNC + SAVE) to keep your patterns. The settings are still kept by themselves, and so are the sound, the two A / B sounds and the slider (a moment after you change them), so a power cut does not lose them: only the patterns wait for SAVE. Turn AUTOSAVE ON in GLO > SETTINGS if you want the project kept by itself. Factory settings: clock out and notes out off, Tonic MIDI channel 10, remote MIDI channel off, CC mode off (CC CH BASE 1-8), output LOUD, USB audio follows knob, 4/4 LED on, theme GRIGIOTONIC (grey; TONIC is the dark blue one), name projects GENERATE, Tonic Engine ENHANCED, 2nd core ON. A new unit or a FACTORY RESET gets them; a unit that already holds a saved project keeps its own settings.

**Back up, restore and clear (web page).** *Back up my presets* downloads one zip with one file per place, `01_name.tnp` to `30_name.tnp`; the song, the recorded knob moves and the ARP notes of a place are inside the same file, so one place is always one file. *Restore my presets* takes that zip, single `.tnp` files or `.mtpreset` files and writes each into the place in its file name (or into the first empty place); a file without a song part also clears the old song and notes of that place. Numbers 31 to 40 of old backups are skipped with a message. *Clear all places* empties places 1 to 30 and works only after a backup was downloaded. Press STOP on the FM-1 first: it refuses while playing.

#### Saving cheat sheet

| What | Buttons |
|---|---|
| **SAVE (it asks SAVE HERE?)** | **SAVE** |
| **IN SAVE HERE?: OTHER SPOT** | **SELECT** |
| **IN SAVE HERE?: OTHER NAME** | **ALGORITHM** |
| **IN SAVE HERE?: SAVE** | **OCT+** |
| **IN SAVE HERE?: CANCEL** | **OCT-** (or **HOME**) |
| **QUICK SAVE (loaded place)** | {r:FUNC + SAVE} |
| **RENAME THE PROJECT** | {r:FUNC + HOME} |
| **LOAD A PLACE** | **PRESETS** knob, then **OCT+** |

## 6. Lights, MIDI and USB

- **Lights.** PLAY lights on every 4th step (red while recording). REC: off when not recording; steady while stopped (quantized) and blinking with the beat while playing; two fast and one slow blinks for unquantized. The button of the current page is lit. White keys show the selected track's steps (the playing step flips); 1, 5, 9 and 13 can glow faintly (GLO > 4/4 LED). Black keys 1 to 8: the selected track bright (blinking when muted), tracks with notes dim, and while playing a track's key blinks for each of its hits (not on ARP, PERFORM, the pattern page and the GLO mixer, where the black keys show mute and solo and stay steady). With FUNC held the keys show which patterns and tracks have notes; the playing pattern's key blinks slowly, a muted track's key faster and a soloed track's key fastest (by the clock, so they stay even whatever the screen is doing). On the SONG screen the white keys show the patterns (see Song mode).
- **Battery.** The top right corner of the screen shows the battery in three stages: 3 green segments = full, 2 amber, 1 = one red segment that blinks (nearly empty); 3 blue segments = powered over USB. The stage goes down at once and comes up only after it has stayed up for 3 seconds. When it falls to stage 1 a full-screen **LOW BATTERY (PLUG YOUR DEVICE)** message appears: plug in, or press **HOME** to close it. The music keeps playing under it, and until you press HOME the keys, buttons and knobs are not heard. It comes back only after the battery has been higher again (or on USB) and falls to stage 1 once more.
- **MIDI.** Over USB or the TRS MIDI IN, channel 10 by default plays the voices with General MIDI drum notes in voice order: 36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51 (velocity = loudness). An incoming clock is followed; Start, Stop and Continue control the pattern. If the clock stops arriving for half a second while the FM-1 is playing (a pulled cable, a master that died without a Stop), the FM-1 stops and says CLOCK LOST: STOPPED; it starts again on the next Start or with PLAY. GLO settings: TONIC MIDI CH (or OFF), REMOTE MIDI CH (or OFF, see below), CC MODE and CC CH BASE (control changes, see below), CLOCK OUT (clock and start / stop), NOTES OUT (the pattern as notes).
- **Remote panel.** GLO > REMOTE MIDI CH (OFF by default) makes a second MIDI channel play the FM-1's own keys. The 27 keys of the panel are the 27 notes from F3 to G5 (MIDI notes 53 to 79, middle C = 60), laid out like a piano keyboard: the first key, F3, is note 53, the last, G5, is note 79. A note on presses the key, a note off lets it go, so a long note holds the key down. Everything a key does on the panel works the same: black keys 1 to 8 select or mute the tracks, white keys 1 to 16 are the steps or the patterns, and the black keys 9, 10 and 11 are ACCENT (note 73), FILL (note 75) and FUNC (note 78; they also answer to notes 96, 95 and 94, see Remote panel: buttons and knobs). A chord is fine in any note order: ACCENT, FILL and FUNC are always applied first, so FUNC + ACCENT + a white key works when the three notes arrive together. All Notes Off (controller 123) lets every key go. Notes on the remote channel do not play the voices; give it a channel different from TONIC MIDI CH. Notes outside 53 to 79 are ignored.

| Key | Notes |
| --- | --- |
| White keys 1 to 16 | 53, 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79 |
| Black keys 1 to 8 (tracks) | 54, 56, 58, 61, 63, 66, 68, 70 |
| Black key 9 = ACCENT, 10 = FILL, 11 = FUNC | 73, 75, 78 |

### Control changes (CC)

A control change turns a knob from outside: the CC number is the **parameter** (the same numbers for every track) and the **track** is picked in one of two ways. GLO > **CC MODE** chooses (OFF by default: nothing reacts to CC until you switch it on):

| CC MODE | What it does |
| --- | --- |
| OFF | Every control change is ignored. |
| SELECTED | A CC on the Tonic's channel (TONIC MIDI CH) moves the parameter of the **selected** track. |
| CHANNELS | A block of 8 channels, one per track: the first channel of GLO > **CC CH BASE** is track 1, the next track 2, and so on (base 1 = channels 1-8). Any track can be moved at any time, with no need to select it first. |
| BOTH | Both together. If the Tonic's channel is inside the block, the block wins on that channel. |

Notes still play the voices on TONIC MIDI CH and the remote panel keeps its own channel, so give the block channels that those two do not use (the default block 1-8 leaves 10 and 11 free). A CC moves the value as the knob does, so the screen, SAVE and the autosave follow; it does not open the big dial, it does not lock a step and it is not recorded. A CC 0-127 is the knob's 0-127; a three-way switch (waveform, filter mode, envelope mode) splits the range in three. In the CLASSIC engine the extras (low cut, high cut, reverb send, delay send, chorus send) ignore CC like their greyed knobs.

**CC per parameter** (the same numbers for every track):

| CC | Parameter | CC | Parameter |
| --- | --- | --- | --- |
| 7 | LEVEL | 29 | NOISE FILTER FREQ |
| 10 | PAN | 30 | NOISE ENV MODE |
| 20 | OSC WAVE | 31 | NOISE ENV ATTACK |
| 21 | OSC FREQ | 102 | NOISE ENV DECAY |
| 22 | OSC ATTACK | 103 | MIX |
| 23 | OSC DECAY | 104 | DIST |
| 24 | PITCH MOD SHAPE | 105 | EQ FREQ |
| 25 | PITCH MOD AMOUNT | 106 | EQ GAIN |
| 26 | PITCH MOD RATE | 107 | VELOCITY OSC |
| 27 | NOISE FILTER MODE | 108 | VELOCITY NOISE |
| 28 | NOISE FILTER Q | 109 | VELOCITY PITCH MOD |
| 110 | LOW CUT | 112 | REVERB SEND |
| 111 | HIGH CUT | 113 | DELAY SEND |
| 114 | CHORUS SEND | 115 | A / B SLIDER (the whole kit) |

CC 115 is the A / B sound morph slider (0 = A, 127 = B). It is one slider for all eight tracks, so it works on any track or channel that the CC mode accepts, and the sound glides to the new place, so a stepped controller does not make zipper noise.

### Remote panel: buttons and knobs (CC and notes per button and knob)

The remote panel (GLO > REMOTE MIDI CH) also has the **14 buttons** and the **7 knobs** of the FM-1, so a controller with pads and knobs can press and turn everything. These messages are heard **only on the remote channel**, and only when REMOTE MIDI CH is not OFF. They do not need CC MODE. A pad press is exactly the press of the button: a tap, a held button and every button combination work as on the panel (hold a pad and press a key, FUNC + a button, and so on), and a button pressed from a pad changes the page as the real one does. The lights go back too: while the remote channel is on, the FM-1 sends a note on (lit) or note off (dark) for every button light that changes, on the same note as the pad, so a controller that lights its pads from MIDI shows which button is lit and which one blinks.

**Notes and CC per button** (note on or CC 64-127 = pressed, note off or CC 0-63 = let go):

| Button | Note | CC | Button | Note | CC |
| --- | --- | --- | --- | --- | --- |
| FX | 80 | 80 | SAVE | 87 | 87 |
| SEL | 81 | 81 | ARP | 88 | 88 |
| ENV | 82 | 82 | SEQ | 89 | 89 |
| LFO | 83 | 83 | PLAY | 90 | 90 |
| EDIT | 84 | 84 | REC | 91 | 91 |
| GLO | 85 | 85 | OCT- | 92 | 92 |
| HOME | 86 | 86 | OCT+ | 93 | 93 |

**FUNC, ACCENT and FILL** are the black keys 11, 9 and 10 of the panel, so they can be pressed in three ways:

| Key | Note (a key of the panel) | Note | CC |
| --- | --- | --- | --- |
| ACCENT | 73 | 96 | 96 |
| FILL | 75 | 95 | 95 |
| FUNC | 78 | 94 | 94 |

The notes and CC 94 to 96 are in the order ACCENT, FILL, FUNC from the top. The lights of ACCENT, FILL and FUNC go out on notes 96, 95 and 94.

**CC per knob** (the knobs have no value of their own: a controller turns them):

| Knob | Absolute CC (0-127) | Relative CC |
| --- | --- | --- |
| SELECT | 70 | 60 |
| ALGORITHM | 71 | 61 |
| PRESET | 72 | 62 |
| K1 | 73 | 63 |
| K2 | 74 | 64 |
| K3 | 75 | 65 |
| K4 | 76 | 66 |

- **Absolute.** Send the knob of a controller as it is (0-127). The first value only tells the FM-1 where the knob is, so nothing jumps when you switch on; after that every change of the value is a turn of the FM-1 knob. K1 to K4 move one step for each step of the controller, so a full turn of a controller knob goes across the whole 0-127 range of an FM-1 knob. SELECT, ALGORITHM and PRESET choose between a few things, so they need 4 steps of the controller for one click.
- **Relative.** The controller sends 64 for no turn, 65 for one click to the right, 63 for one click to the left (the mode called Relative #1 on Arturia controllers). Use this if you want the knob to have no end.
- The knobs work on every page and in every question, like the real ones (the PRESET knob chooses the preset in a question, ACCENT + ALGORITHM moves the A / B slider, and so on). Any page's knob labels (K1 to K4) are the same as on the panel.
- All Notes Off (controller 123) on the remote channel lets every key and every button go.

### Connect two FM-1 over USB-C (USB HOST)

Two FM-1 can play in time with only one USB-C cable between them and no computer. The first one, the **master**, becomes the USB host and sends its clock; the second one, the **follower**, needs nothing set: it follows the tempo and the start and stop like it does for a DAW. This was tried between two FM-1 units; other USB MIDI devices have not been tried.

You need a USB-C cable and a **powered** USB hub or powered adapter between the two FM-1: the FM-1 does not give 5 V on its USB-C socket.

1. On the master: nothing to set. USB HOST = ON (next step) switches CLOCK OUT ON by itself.
2. On the master: GLO settings, USB HOST = ON. The whole screen says **PLUG USB-C INTO THE OTHER FM-1** and counts down from 30 seconds. OCT- cancels.
3. Plug the follower in (through the powered hub or adapter). When the master finds it the screen says **MIDI FOUND** and you are back in the list.
4. Press PLAY on the master: the follower follows the tempo and starts and stops with it. If the master was already playing when the cable went in, stop it and start it again.

**The rules**

- **It switches itself off, so nobody stays stuck.** USB HOST is never saved: it is OFF at every power-on. If nothing is found for 30 seconds the master says **NO MIDI: HOST OFF** and the row goes back to OFF.
- **Backup, restore and update need USB HOST OFF.** While it is ON the connection to the computer is gone: put the row back to OFF, or switch the FM-1 off and on.
- **Cable pulled.** About 3 seconds after the cable goes, the master shows a whole-screen **HOST OFF, CABLE REMOVED** that stays until you press OCT- (or HOME); the music keeps playing under it. The follower stops by itself after half a second without a clock and says **CLOCK LOST: STOPPED**, so nothing keeps playing on its own in a live set.
- **NOTES OUT.** Switching USB HOST ON switches CLOCK OUT ON (the master must send the clock) and NOTES OUT OFF, so no stray notes go to the other FM-1. When USB HOST goes off CLOCK OUT comes back as it was; if you change CLOCK OUT yourself while USB HOST is ON, your choice stays. When USB HOST goes off (the row, OCT-, the 30 seconds, the cable) NOTES OUT comes back as it was: OFF stays OFF, ON comes back ON. If you change NOTES OUT yourself while USB HOST is ON, your choice stays and nothing changes it afterwards. A SAVE keeps the value from before the host. Loading a project or a preset does not turn NOTES OUT back on under the host, and a factory reset puts it to its default, OFF.

### Connect a Digitakt or Digitone

The USB socket of the FM-1 and the one of the Digitakt or Digitone are both "device" sockets, so they cannot talk to each other. Use the MIDI OUT (5-pin) of the Digitakt or Digitone into the TRS MIDI IN of the FM-1, with a 5-pin to 3.5 mm TRS MIDI adapter (type A or B: if nothing arrives, try the other type).

1. On the FM-1: GLO settings, TONIC MIDI CH = 10 (the voices) and REMOTE MIDI CH = 11 (the panel), or any two different channels.
2. On the Digitakt or Digitone: use two MIDI tracks and set their channels to those two numbers. The first plays the voices with the drum notes (36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51). The second is the remote panel: draw the notes of the table above in its step grid or piano roll.
3. A MIDI track plays up to 4 notes in one step, with one length for all of them: the note length is how long the keys are held, so a long note for FUNC with other notes on later steps is FUNC + those keys, and a chord of FUNC + ACCENT + a white key is one step.
4. To move the sound from the Digitakt's or Digitone's CC lanes: set GLO > CC MODE = CHANNELS, make one MIDI track per Tonic track on channels 1 to 8 (or from CC CH BASE) and assign its CC lanes to the numbers of the table above; each MIDI track has only so many CC lanes (16 on the Digitakt II, fewer on the first Digitakt), so pick the parameters you want to automate on each track.
5. To follow the Digitakt's or Digitone's tempo and start / stop, switch on its MIDI clock and transport out; the FM-1 follows an incoming clock.

### Connect an Arturia BeatStep Pro

The BeatStep Pro has 16 knobs and 16 pads, and in **Control mode** (the CONTROL button) every knob and every pad can be set to send any MIDI message you like. Set them with Arturia's **MIDI Control Center** program (the menu names can be a little different in other versions). The FM-1 has more controls than the Pro has knobs, so the idea is to choose: put the controls you use most on the 16 knobs and the 16 pads, and play the rest on the FM-1 itself.

Connect the Pro to the FM-1 with MIDI: the 5-pin MIDI OUT of the Pro into the TRS MIDI IN of the FM-1, with a 5-pin to 3.5 mm TRS MIDI adapter (type A or B: if nothing arrives, try the other type). To get the pad lights back, the FM-1's MIDI OUT must also go to the MIDI IN of the Pro (the lights are optional). The USB sockets of the two are both "device" sockets and cannot talk to each other, unless you use a computer or a USB MIDI host box between them.

1. On the FM-1: GLO settings, REMOTE MIDI CH = 11 (or any channel that is not TONIC MIDI CH). If you also want knobs for sound parameters, set CC MODE = SELECTED (the Tonic's channel, TONIC MIDI CH = 10, moves the parameters of the **selected** track) or CHANNELS (one channel per track).
2. On the Pro, in the MIDI Control Center, with the Control mode set: for each **pad** choose the type NOTE (or CC), the channel 11 and the note (or CC number) of the table *Notes and CC per button*; choose MOMENTARY (the button is pressed while you hold the pad). For each **knob** choose the type CC and the channel 11, and the CC number of the table *CC per knob* (absolute), or the numbers 60 to 66 in relative mode.
3. For the knobs of sound parameters (the other CC table, *CC per parameter*), give the knob the channel of the Tonic (10 in SELECTED mode) or the channel of the track (CHANNELS mode) and the CC of the parameter.
4. Send the settings to the Pro, switch it to Control mode and try: a pad for ENV, then the knob of K1.

**A suggested layout.** The pad or knob that is on the panel is called by its name, so the Pro becomes a copy of the FM-1:

| What | On the Pro | Messages (channel 11) |
| --- | --- | --- |
| 6 or 7 knobs: K1, K2, K3, K4, ALGORITHM, SELECT (and PRESET) | 6 or 7 of the 16 knobs | CC 73 to 76, 71, 70 (and 72) |
| Your most important parameters, for example MIX, DIST, OSC FREQ, NOISE FILTER FREQ, REVERB SEND, DELAY SEND, A / B SLIDER | the other 9 or 10 knobs | the CC of *CC per parameter*, on the channel of the Tonic (CC MODE SELECTED) |
| The buttons FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT-, OCT+ | pads | notes 80 to 93 |
| ACCENT, FILL, FUNC | pads | notes 96, 95, 94 |

That is 17 pads for 16 places: leave out the one you use least (the Pro's own PLAY and STOP buttons send MIDI start and stop, which the FM-1 follows if you switch on its clock, see the Digitakt step 5, so PLAY and REC can be left on the FM-1 itself), or use the keys FUNC, ACCENT and FILL from a second controller or from the FM-1.

- A pad press does what the panel does: press the pad of ENV, then turn the knob that is K1 and it moves the parameter that K1 moves on the ENV page. Press the pad again and you are on the second page, as with the button.
- Hold the pad of FUNC (or FILL) and press another pad to use a button combination. The pads can be momentary, not toggle: the FM-1 reads "down" and "up" of the pad.
- The FM-1 does not send the knobs back. If the knobs of the Pro have rings or lights, they do not follow the FM-1.

### Connect a MIDI keyboard

GLO > USB HOST is made for a second FM-1 (next section); USB keyboards have not been tried with it. Use a keyboard with a 5-pin MIDI OUT (with a 5-pin to TRS adapter into the TRS MIDI IN), or send a USB keyboard through a computer or a USB MIDI host box to the FM-1's USB socket.

1. On the FM-1: GLO settings, REMOTE MIDI CH = the channel the keyboard sends on (1 is the usual one).
2. Play the notes F3 to G5 (53 to 79). Hold one key for FUNC (note 78, F#5), ACCENT (note 73, C#5) or FILL (note 75, D#5) and press the others: copy, paste, pattern change, mute and solo work as on the panel. A 49-key keyboard covers the whole panel; on a smaller one, move it with the octave buttons.

- **USB audio.** The same cable carries what the headphones hear, after MASTER, as a 2-channel 44.1 kHz input, with no driver (GLO > USB AUDIO = FULL sends the full level whatever MASTER says). The first moment after an app opens it can click.

## 7. Install, back up, recover

- **Try it:** the [emulator](https://luigirossi-music.github.io/fm1-tonic/emu/) runs the same code in the browser.
- **Install or update:** open the [web installer](https://luigirossi-music.github.io/fm1-tonic/install/) in Chrome or Edge, connect the FM-1 with a USB data cable, press Install and do not unplug it while it writes. Another firmware does not keep your project: save it to a file first. "Back to the stock firmware" at the bottom of the same page puts M-VAVE's firmware back. Installing other firmware is at your own risk.
- **Back up:** the [backup page](https://luigirossi-music.github.io/fm1-tonic/backup/) saves the project to an `.x0b` file (Back up), loads it back (Restore: stop the FM-1, then answer RESTORE FROM USB? with SEL), exports presets as `.mtpreset` files, and backs up / restores places 1 to 30, one `.tnp` file per place (its song and notes inside). Command line: `python3 tools/x0x_backup.py backup my-song.x0b` (also `restore`, `info`).
- **If something goes wrong:** hold OCT- and OCT+ for five seconds = update mode; hold them while switching on = hardware calibration. After a crash a red CRASH screen restarts the FM-1; if it crashes twice at start it enters SAFE MODE (no sound, USB works: reinstall from the installer; PLAY tries a normal start). If even that fails, the Mac rescue script in `tools/fm1_rescue.sh` puts M-VAVE's firmware back (it checks every file it writes; running it again is safe).
- **If an update is refused.** If the FM-1 will not change firmware (for example with "Back to the stock firmware"), its update screen shows FAILED, an error number with a short reason (for example ERROR -5 HEAD DIFFERS) and the step where it stopped, for 8 seconds, and then the FM-1 starts FM1 TONIC again. ERROR -5 means the start area (the "head") of your FM-1 is not the one of the firmware you are going to. For this error the screen also shows the first byte that differs, how many bytes differ and both checksums (CRC), for 40 seconds. Note these numbers if you ask for help.
- **A custom bootloader.** If you put a custom bootloader on the FM-1 (for example m-bootloader, with M-Flasher), going back to M-VAVE's official firmware from the web page can be refused with ERROR -5 HEAD DIFFERS. Put M-VAVE's stock bootloader back first (in M-Flasher: FLASH BOOTLOADER, then STOCK (FROM .FWSC) with the official package), then go back to the stock firmware. On the author's FM-1 this made everything work again.
- **Newer FM-1 units.** Some newer FM-1s have another flash chip (ID B36014 instead of 856014). FM1 TONIC accepts both, so saving, presets, backup and restore work on them too (not yet tested on a unit with the new chip).
- **Full text** of the install, backup, rescue and parameter chapters: `docs/reference/MANUAL_full_wip381.md`.

## 8. The engine

Each of the 8 tracks is a complete drum synthesizer: the FM1 TONIC engine, nothing sampled. The 8 tracks are identical and each has the same **27 settings**, kept per track and saved with the preset. This chapter is the reference for all of them. Where a setting lives is written as button · knob.

```
pitch mod ─► OSCILLATOR ─┐
                         ├─► MIX ─► EQ ─► DIST ─► LEVEL ─┐
NOISE ─► filter ─► env ──┘                               │
          ┌──────────────────────────────────────────────┘
          └─► LOW CUT ─► HIGH CUT ─┬─► PAN ─► master
                                   └─► REVERB / DELAY / CHORUS SEND
```

A hit rings until its envelopes die away. A new hit on the same track cuts the one still ringing (drums are monophonic), and a track in the choke group is cut by the others (3 ms fade).

**The knobs are curves, not straight lines.** Frequencies, times and Q are exponential: the middle of the knob is not the middle of the value. On the screen frequencies show in Hz or kHz, the pitch mod AMOUNT in semitones (sm) and pan as L / C / R, the OSC/NOISE MIX as two percentages (100.00/00.00 = oscillator only, 00.00/100.00 = noise only); every other knob shows a plain number 0 to 127. Use this table to see what those numbers mean.

| Knob | 0 | 32 | 64 | 96 | 127 |
|---|---|---|---|---|---|
| **Frequency** (oscillator, noise filter, EQ) | 20 Hz | 114 Hz | 650 Hz | 3.7 kHz | 20 kHz |
| **Decay** (oscillator, noise, pitch-mod drop) | 10 ms | 57 ms | 0.33 s | 1.8 s | 10 s |
| **Attack** (oscillator, noise) | 0 | 20 ms | 0.16 s | 1 s | 5 s |
| **Filter Q** | 0.1 | 1.8 | 33 | 600 | 10000 |

A decay is the time the sound takes to fall to silence (60 dB down).

### Oscillator: the tone

| Setting | Where | Range | What it does |
|---|---|---|---|
| **WAVE** | ENV · knob 1 | SINE, TRI, SAW | SINE is pure and soft, TRI hollow, SAW bright and buzzy. |
| **FREQUENCY** | ENV · knob 2 | 20 Hz to 20 kHz | The pitch. Kick about 40 to 70 Hz, toms 80 to 250 Hz, snare body 150 to 250 Hz. OCT- / OCT+ move it an octave. |
| **ATTACK** | ENV · knob 3 | 0 to 5 s | 0 starts at once. Raise it for a swell. The first quarter of the knob is under 20 ms. |
| **DECAY** | ENV · knob 4 | 10 ms to 10 s | How long it rings: short = click or tick, long = boom. |

### Pitch mod: the pitch moves while the sound plays

| Setting | Where | Range | What it does |
|---|---|---|---|
| **SHAPE** | SEL · knob 1 | DECAY, SINE, RANDOM | The kind of movement (below). |
| **AMOUNT** | SEL · knob 2 | 64 = none; up to 8 octaves each way | Above 64 the pitch goes up, below 64 down. With DECAY the sound starts that far away and glides to the set pitch. |
| **RATE** | SEL · knob 3 | depends on SHAPE | DECAY: how long the glide takes, 10 ms to 10 s (kick drop = short, laser = long). SINE: the speed of the wobble, 0 to 2000 Hz; only the first few steps are a vibrato, higher is FM (bells, zaps), and a higher rate also lets it last longer. RANDOM: how fast the pitch wanders at random, 20 Hz to 20 kHz; slow drifts, fast turns metallic. |

### Noise: the snap and the hiss

The noise is white noise through a filter and an envelope. The oscillator and the noise are separate: the MIX decides how much of each you hear.

| Setting | Where | Range | What it does |
|---|---|---|---|
| **FILTER MODE** | LFO · knob 1 | LOW PASS, BAND PASS, HIGH PASS | Low pass keeps the lows (thud, dark), high pass the highs (hat, sizzle), band pass a band around the frequency. |
| **FILTER FREQUENCY** | LFO · knob 2 | 20 Hz to 20 kHz | Where the filter works. |
| **FILTER Q** | LFO · knob 3 | 0.1 to 10000 | Resonance. Low = gentle, around knob 64 = a strong peak, high = the filter rings as a pitched tone: band pass with a high Q and a short envelope is a tuned ping (tom, cowbell, block). |
| **ENVELOPE MODE** | EDIT · knob 1 | EXP, LIN, CLAP | EXP: a quick rise and a natural fall, like the oscillator. LIN: a straight-line rise and fall. CLAP: a few short bursts, like hands. |
| **ENVELOPE ATTACK** | EDIT · knob 3 | 0 to 5 s | EXP and LIN: the rise. CLAP: how long the noise stays at full level before the bursts start. |
| **ENVELOPE DECAY** | EDIT · knob 4 | 10 ms to 10 s | The fall. In CLAP it also sets the gap between the bursts: short = a fast buzz, long = separate claps. |

### Mix, EQ, distortion

| Setting | Where | Range | What it does |
|---|---|---|---|
| **OSC/NOISE MIX** | FX · knob 1 | 100.00/00.00 to 00.00/100.00 | The screen shows the oscillator share and the noise share in percent. 100.00/00.00 = oscillator only, 49.61/50.39 (the middle of the knob) = both at full level, 00.00/100.00 = noise only. A new track starts at 100.00/00.00: no noise until you move it. |
| **EQ FREQUENCY** | FX · knob 2 | 20 Hz to 20 kHz | The centre of the one EQ band. |
| **DIST** | FX · knob 3 | 0 to 127 | Distortion, very steep: the first quarter is a gentle warmth, past the middle it is heavy, at the top a fuzz. It is lopsided, so it adds loudness and grit. |
| **EQ GAIN** | FX · knob 4 | 64 = flat; 40 dB each way | Boost or cut of the band (wide, one bell). The EQ comes **before** the distortion, so boosting then distorting gives a heavier sound than the reverse. |

### Velocity: accents that change the sound

The sequencer plays a normal step at about a third of full velocity and an accented step at full. The three VELOCITY knobs (GLO · VELOCITY, knobs 1 to 3) say how much a part follows it.

| Setting | Where | What it does |
|---|---|---|
| **OSC** | GLO · knob 1 | 0 = the oscillator ignores velocity. Higher = on normal steps it gets quieter, accents stay full. |
| **NOISE** | GLO · knob 2 | The same for the noise. |
| **PITCH MOD** | GLO · knob 3 | The same for the pitch-mod amount: on normal steps the movement shrinks. |

It is steep: a small value already cuts a normal step a lot, and from about knob 95 a normal step loses that part completely. With all three at 0, an accent sounds exactly like a normal step: the accent is only heard through these knobs. For example, a snare with VELOCITY OSC high has its tone only on accents, and plays noise alone on normal steps.

### Output: level, pan, cuts, sends

| Setting | Where | Range | What it does |
|---|---|---|---|
| **LEVEL** | HOME · knob 1 | silence to about +10 dB (default 101 = about -2.5 dB) | The track's volume. The voice clips at full scale: if it crackles, lower it. |
| **PAN** | HOME · knob 2 | 0 left, 64 centre, 127 right | Position in the stereo field. |
| **LOW CUT** | HOME · knob 3 | 20 to 663 Hz | Takes out the lows (12 dB per octave). At 20 Hz it does nothing audible. |
| **HIGH CUT** | HOME · knob 4 | 20 kHz down to 1 kHz | Takes out the highs (12 dB per octave). Fully right = open. |
| **REVERB SEND** | FX, 2nd press · knob 1 | 0 to 127 | How much of the track goes to the reverb. |
| **DELAY SEND** | FX, 2nd press · knob 2 | 0 to 127 | The same for the delay. |
| **CHORUS SEND** | FX, 2nd press · knob 3 | 0 to 127 | The same for the chorus (a wide, full chorus). |

The sends leave after the cuts and the sidechain, before the pan, and work whatever PERFORM's D/W and ALL FX say.

### Around the voice

Shared by all the tracks:

- **Choke group** (EDIT, ALGORITHM right): a hit of one track in the group stops the others at once (closed hat stops open hat).
- **Sidechain** (FX, 2nd press): one input track turns down the tracks you choose on the SIDECHAIN screen while it sounds; it is a compressor with a side input; the threshold knob (SENDS, knob 4, or knob 1 on the SIDECHAIN screen) runs from 0.0 dB (all the way right = off) down to -59 dB, then -INF.
- **Master low cut** (PERFORM · knob 3, 20 to 663 Hz): a low cut on the whole mix, before the compressor.
- **Compressor** (GLO · COMP): 4:1, soft knee, attack 0.1 to 100 ms, release 10 to 1500 ms, threshold -48 to 0 dB, make-up 0 to 24 dB. A limiter after it keeps the output below full scale.
- **Reverb** (hold FX): decay, tone, low cut, return level; a grainy, early-digital room. **Delay** (hold HOME): tempo-synced time (1/32 to 1/2), feedback, tone, TAPE (clean digital to worn tape), low cut, return, ping-pong.

### Enhanced and classic

22 of the 27 settings are what a Patternarium preset carries (the 21 sound settings, level included, plus pan). Five are **extras of the FM1 TONIC**: LOW CUT, HIGH CUT, REVERB SEND, DELAY SEND and CHORUS SEND, as are the choke group, the sidechain, the master section, p-locks, chance and microtiming. In **classic** (GLO > settings > TONIC ENGINE) the five extras are greyed and silent, and the sidechain too, so what you build uses only the settings a `.mtpreset` file carries; the values come back in enhanced. A loaded Patternarium preset keeps its exact values until you turn that knob.

### Sound Recipes

These are starting points: change one value at a time and listen.

#### Kick

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 20 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +37.04 sm | RATE 39 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 56 Hz | ATTACK 0 | DECAY 72 |
| **LFO** (NOISE FILTER) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **EDIT** (NOISE ENVELOPE) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

AMOUNT is the depth of the drop and RATE its speed. For a click, set MIX 40 on FX (MIXER), then LFO: MODE HIGH PASS, FREQUENCY 2.9 kHz, and EDIT: DECAY 15. For a longer boom, raise ENV DECAY.

#### Snare

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 15 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +12.85 sm | RATE 20 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 196 Hz | ATTACK 0 | DECAY 46 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 2.0 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | leave | ATTACK 0 | DECAY 55 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

More snap: raise MIX. More body: lower MIX. For soft ghost notes, set GLO (VELOCITY) NOISE to 30: normal steps play the noise quieter and accents play it in full.

#### Closed hat

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | not heard (OSC/NOISE MIX 00.00/100.00), leave | | | |
| **ENV** (OSCILLATOR) | not heard (OSC/NOISE MIX 00.00/100.00), leave | | | |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 7.1 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | leave | ATTACK 0 | DECAY 25 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

OSC/NOISE MIX 00.00/100.00 means noise only. Lower the LFO frequency for a darker hat.

#### Open hat

The same as the closed hat, with **EDIT DECAY 68**. Put the two hats in one **choke group** so the closed hat stops the open one: on each of the two tracks hold FUNC and turn EDIT knob 2 to the right.

#### Clap

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | not heard (OSC/NOISE MIX 00.00/100.00), leave | | | |
| **ENV** (OSCILLATOR) | not heard (OSC/NOISE MIX 00.00/100.00), leave | | | |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.1 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | leave | ATTACK 0 | DECAY 60 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

With these values you get 3 to 4 quick bursts in about a tenth of a second. EDIT DECAY lower = a tighter buzz, higher = slower, more separate claps and a longer tail (75 to 85). A little reverb send (FX, 2nd press: SENDS) makes it a room clap.

#### Tom

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +17.39 sm | RATE 30 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 120 Hz | ATTACK 0 | DECAY 65 |
| **LFO** (NOISE FILTER) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **EDIT** (NOISE ENVELOPE) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

Use the same sound on other tracks with a different FREQUENCY (80 Hz for a floor tom, 200 Hz for a high tom).

#### Zap

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +47.62 sm | RATE 291 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.0 kHz | ATTACK 6 | DECAY 50 |
| **LFO** (NOISE FILTER) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **EDIT** (NOISE ENVELOPE) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

The pitch falls 4 octaves in about 0.1 s and the whole zap is over in about 0.15 s (with DECAY 75 it lasts about 0.6 s). Send it to the delay (FX, 2nd press: SENDS) for a classic laser.

#### Rimshot

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 30 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +11.34 sm | RATE 17 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 552 Hz | ATTACK 0 | DECAY 25 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.8 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | leave | ATTACK 0 | DECAY 22 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

A short dry click (about 45 ms). Raise DIST for a harder rim; move the MIX to the left for more tone.

#### Sub bass

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 35 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +6.80 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 41 Hz | ATTACK 20 | DECAY 80 |
| **LFO** (NOISE FILTER) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **EDIT** (NOISE ENVELOPE) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

A low note of about 0.9 s with a small pitch drop at the start and some DIST so it is heard on small speakers. Change FREQUENCY (30 to 60 Hz) for another note, or shorten DECAY for a long kick.

#### Conga

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 82.68/17.32 | EQ FREQ 20 Hz | DIST 10 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +5.29 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 303 Hz | ATTACK 0 | DECAY 54 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.6 kHz | Q 30 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | leave | ATTACK 0 | DECAY 20 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

A round tone with a very short noise slap (about 0.2 s in all). Raise FREQUENCY (for example 400 Hz) on another track for a high conga.

#### Clave

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE RANDOM | AMOUNT +24.94 sm | RATE 901 Hz | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 583 Hz | ATTACK 0 | DECAY 50 |
| **LFO** (NOISE FILTER) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **EDIT** (NOISE ENVELOPE) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | leave |

A dry, high tone of about 0.15 s with a small random pitch wobble (AMOUNT +24.94 sm, RATE 901 Hz). Change FREQUENCY (for example 400 Hz to 1 kHz) for another tuning.

#### Synth keys

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 70 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | leave | | | |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 725 Hz | ATTACK 0 | DECAY 70 |
| **LFO** (NOISE FILTER) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **EDIT** (NOISE ENVELOPE) | not heard (OSC/NOISE MIX 100.00/00.00), leave | | | |
| **GLO** (VELOCITY) | OSC 60 | NOISE 0 | PITCH MOD 65 | leave |

Nearly an electric piano, nearly a synth: a distorted triangle note of about 0.7 s. The track's own pitch is 725 Hz; play it on the ARP page and use OCT- / OCT+ for other octaves. With GLO (VELOCITY) OSC 60 and PITCH MOD 65, normal steps are quieter than accents.

#### Japan suspense

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 53.55/46.45 | EQ FREQ 92 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +30.99 sm | RATE 23 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.4 kHz | ATTACK 44 | DECAY 79 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 901 Hz | Q 68 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | leave | ATTACK 44 | DECAY 112 |
| **GLO** (VELOCITY) | OSC 82 | NOISE 32 | PITCH MOD 0 | leave |

A suspense sound of about 2.7 s: a saw note that glides down from above, mixed with pulsing high-passed noise (EDIT MODE CLAP). With GLO (VELOCITY) OSC 82 accents are much louder than normal steps.

**Tips.** To hear one part alone, turn the MIX all the way left (100.00/00.00, oscillator only) or all the way right (00.00/100.00, noise only). To make accents change the sound and not only the volume, raise the GLO knobs. To try a value on one step only, hold the step and turn the knob (p-lock, chapter 4). A sound you like is kept by SAVE (chapter 5).

## 9. Credits

**FM1 TONIC is made by Luigi Rossi**, the developer and creative mind behind this firmware: the FM1 Tonic drum machine, its sequencer, screens, presets and the web tools (emulator, installer, backup). It is free software under the GNU General Public License, version 3; if you share the firmware you must share its source code.

**Luigi Rossi online:** [linktr.ee/luigirossi](https://linktr.ee/luigirossi)

LICENSING.md lists every file's origin and licence. It stands on the work of:

- **libpo32** by Eric Lewis (MIT): the starting point of the FM1 TONIC drum synthesis code. Nothing is sampled.
- **X0X** by Charles Vestal, the firmware FM1 TONIC grew from, and the web pages (emulator, installer, backup); X0X is a fork of **Felucca** by Leo Kuroshita (@kurogedelic), Hügelton Instruments: the platform (hardware layer, USB, update loader, installer, storage) and the recovery board FM-1-transporter.
- The reverb and delay are ported from **9W9** by athousanddetails, based on **ER-99** by Matthew Cieplak (GPL-3.0). The master compressor follows Giannoulis, Massberg and Reiss; the master filter is Vadim Zavalishin's TPT state-variable filter.
- **Melodee** by keremimo and **Jangada** by zednaked: what they found about the FM-1's second core.
- Fonts: **Barlow Semi Condensed** (The Barlow Project Authors), **Terminus** (Dimitar Toshkov Zhekov), **DotGothic16** (The DotGothic16 Project Authors), all SIL Open Font License.

M-VAVE and FM-1 are trademarks of their owners. FM1 TONIC is not connected with, or endorsed by, M-VAVE, Sonic Charge or Luigi Rossi.
