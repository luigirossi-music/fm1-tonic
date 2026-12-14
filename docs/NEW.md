# What's new
The newest version first. Install it with the [web installer](../install/); the
[manual](../manual/) covers everything in detail.

## FM1 Tonic 1.9.13 · 14 December 2026

- DONE (firmware 1.9.13, wip1156) **Bug fixes.** Parameter locks now work properly.
- DONE (firmware 1.9.13, wip1156) **Bug fixes.** Song Edit now follows the song during play.
- DONE (firmware 1.9.13, wip1156) **Bug fixes.** Parameter locks and automation recording fixed.
- DONE (web) **Better GUI and fixes in the editor.**

## FM1 Tonic 1.9.12 · 13 December 2026

- DONE (web) **Paste from Patternarium.** Paste a preset from Patternarium into the FM1 Tonic editor and send it directly to your FM1 Tonic. It now works.
- DONE (web) **Minor bug fixes.**

## FM1 Tonic 1.9.11 · 13 December 2026

- DONE (web) **New: the FM1 Tonic web editor.** Drop, choose or paste presets (also from Patternarium), see the 30 places of the FM-1, send them over USB with SEND TO FM1.
- DONE (web) **Preset packs in the editor.** PACKS opens a pack on the FM-1 screen; PLAY hears each preset; send one preset or the whole pack.
- DONE (web) **Added Pack: Ibiza Old School**
- DONE (web) **Added Pack: Berlin Spots**
- DONE (web) **Added Pack: Technostalgia**
- DONE (web) **A tidier emulator page:** new header menu, shorter instructions, Read more triangles.

## FM1 Tonic 1.9.10 · 8 December 2026

- DONE (firmware 1.9.10, wip1016 to wip1025; manual 1.9.10.1) **Connect two FM-1 over USB-C.** GLO > USB HOST: a second FM-1 follows your tempo and play / stop, no computer needed. (Know more: manual, chapter 6, Connect two FM-1 over USB-C, English manual for now)
- DONE (firmware 1.9.10, wip970 to wip995) **Sound closer to Microtonic.** the engine is calibrated: voices are about 3 dB quieter, velocity hits louder. (Know more: manual, chapter 8, The engine)
- DONE (firmware 1.9.10, wip1025; manual 1.9.10.1) **CLOCK OUT on by default.** on a new unit and after a factory reset. (Know more: manual, chapter 3, GLO, The ones that are not obvious)
- DONE (firmware 1.9.10, wip1020; manual 1.9.10.1) **A follower stops when the clock stops.** it says CLOCK LOST: STOPPED. (Know more: manual, chapter 6, Lights, MIDI and USB)
- DONE (firmware 1.9.10, wip1006 and wip1011) **Sidechain: smoother swell, true GR bar.** (Know more: manual, chapter 3, FX, SIDECHAIN)
- DONE (firmware 1.9.10, wip1004) **Song edit page: new look.** (Know more: manual, chapter 4, Song mode)
- DONE (web page) **Various fixes in the web page.**

## FM1 Tonic 1.9.9 · 6 December 2026

- DONE (firmware 1.9.9, wip949 / wip950; manual 1.9.9.8, all six languages) **Press the FM-1 buttons and turn its knobs from a MIDI controller.** The remote panel (GLO > REMOTE MIDI CH) now also holds the 14 buttons and the 7 knobs of the FM-1. Pads: notes 80 to 93 (or CC 80 to 93) are FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT- and OCT+; a pad press is the press of the button, so every page change and every button combination works. ACCENT, FILL and FUNC are notes 96, 95 and 94 (and CC 96, 95, 94); the keys of notes 73, 75 and 78 still work. Knobs: CC 70 to 76 (absolute) or CC 60 to 66 (relative) are SELECT, ALGORITHM, PRESET, K1, K2, K3 and K4, and they work on every page and in every question like the real knobs. The FM-1 sends the state of its button lights back as notes, so pads that light from MIDI follow the lit buttons.
- DONE (manual 1.9.9.8, all six languages) **New manual section: Connect an Arturia BeatStep Pro.** The Pro is set in Control mode with Arturia's MIDI Control Center. The section sits next to Connect a Digitakt or Digitone and gives a suggested layout: the knobs K1 to K4, ALGORITHM and SELECT on 6 of the 16 knobs, your most important sound parameters on the other 10, and the 14 buttons on pads. Both new sections are in the table of contents.
- DONE (manual 1.9.9.8, all six languages) **MIDI tables split in two.** *CC per parameter* (the sound) and, in the new section *Remote panel: buttons and knobs*, *Notes and CC per button* and *CC per knob*.
- DONE (firmware 1.9.9, wip952 to wip955; manual 1.9.9.8, all six languages) **A turned knob shows its value in a box, and can grow 35 %.** A knob that used to zoom over the whole screen now shows its name and value in a box, like the sliders (K1 and K2 in the bottom half, K3 and K4 in the top half). GLO > ZOOM KNOB is back: YES makes the turned K3 or K4 knob grow 35 % where it sits, with the same look as the other knobs, only bigger; NO keeps its size. The turned pan knob of the GLOBAL MIXER obeys the same setting (it used to grow even with NO) and grows 90 % with YES. The SONG screen shows no box.
- DONE (firmware 1.9.9, wip956) **PERFORM and PATTERNS titles, and a new pattern page.** With PERFORM LOOK = SQUARES (the default) the PERFORM page now says PERFORM at the top and the pattern page (SEQ, second press) says PATTERNS. The pattern page has a new look: two fixed pads like those of PERFORM, the pattern playing now on the left (NOW) and the next one on the right (NEXT); nothing slides any more. When you cue a pattern its purple pad fades in and then breathes slowly; with no pattern cued the right slot is empty.
- DONE (firmware 1.9.9, wip957) **A and B lights at the two ends of the SOUND MORPH slider.** On the PERFORM page the round A and B lights now sit level with the slider, one at each end, and the slider is a little shorter to give them room. They light as before: A when the slider is not all the way at B, B when it is not all the way at A.
- DONE (firmware 1.9.9, wip958; manual 1.9.9.8, all six languages) **ALTER B? asks again at every move, then waits 15 seconds.** While sound A and sound B are the same, every move of the A / B slider asks ALTER B?. Once it has asked, it does not ask again for 15 seconds, whatever you answered. This replaces the 1.9.8 rule that a NO was kept until the next start-up. If even one setting of one track in B differs from A, the question does not come, and a MIDI CC never asks.
- DONE (manual 1.9.9.8) **User manual: all six languages are up to date.** English, Spanish, Italian, French, Portuguese and German have the same text again: the value box and zoom knob, the remote panel with its buttons and knobs, the BeatStep Pro section and ALTER B?.

## FM1 Tonic 1.9.8 · 5 December 2026

- DONE (firmware 1.9.8, wip943) **Song mode in the FM1 Tonic look.** The song screen has the same look as the rest of the firmware: every bar is a rounded card, the bar under the cursor is a raised blue pad, the headings BAR, PATTERN and REPEAT sit over their columns, and the three knobs are the skin knobs with BAR, PTN and RPT inside. A repeat is written X2 to X16, then LOOP.
- DONE (firmware 1.9.8, wip930) **Old skins removed from the firmware.** GREEN, AMBER, CYAN, RED, MONO and TONIC are deleted from the firmware (they were already gone from the THEME row); a unit that still had one starts on GRIGIOTONIC.
- DONE (firmware 1.9.8, wip932) **Keyboard note off removed for now.** On the ARP page a key starts the sound and the sound plays its own decay again. The note off will be redone in a future update (see Future updates).
- CHANGED (wip934) The ALTER B? question is bigger on the whole screen.
- DONE (firmware 1.9.8, wip933; manual: English only, 1.9.8.4; es / it / fr / pt / de still to translate) **A / B IDENTICAL, ALTER B?** When you move the A / B slider and sound B is still the same as sound A on every track, the FM-1 asks ALTER B? (OCT+ yes, OCT- no), so that B is not a copy of A by mistake. Yes gives sound B of all eight tracks a small variation (like ALTER; sound A and the slider place do not change), so a morph is possible at once. No is kept in mind: the question does not come again until the next start-up, or until A and B have been different and are the same again. One setting of one track different = no question. A MIDI CC never asks. It works on every page where the slider moves.
- DONE (manual 1.9.8.2, all six languages) **Two new manual sections, each with a cheat sheet at the end:** *Copy and paste everything* (the whole pattern, a pattern as the copy and many pastes, one track's steps, one track's sound, one page of a sound, undo) and *Random and alter* (random of one track or all 8, alter of one track or all 8). Both are in the table of contents (chapter 4). The old Random and alter cheat sheet moved from GLO into the new section.
- DONE (firmware 1.9.8, wip928) **Hold SEQ to stop the sounds.** The way to cut every sound that is still ringing moves from PLAY to SEQ: hold SEQ for about 0.6 s and the sounds fade out, the sequencer stops and the message SOUNDS STOPPED shows. The page does not change, and a short press of SEQ still changes the page. PLAY is only start / stop now (the two quick presses are gone). Because of this SEQ has no help card any more (it would have opened after 0.9 s).
- DONE (manual 1.9.8.1, all six languages) The manual, the cheat sheet and the button combinations say SEQ held instead of PLAY twice.
- DONE (firmware 1.9.8, wip926) **A / B slider on ALGORITHM.** On the PERFORM page the ALGORITHM knob now moves the A / B slider (big steps, the sound glides), the job SELECT had there. On every other page hold ACCENT and turn ALGORITHM (it was ACCENT + SELECT). The pattern page (SEQ, second press) is unchanged: SELECT moves the slider there. SELECT on PERFORM goes on to the REVERB and DELAY pages again.
- DONE (firmware 1.9.8, wip926) **The MUTE / SOLO page is gone.** Turning ALGORITHM on PERFORM no longer opens the second page with the eight boxes: the room is used by the A / B slider. Mute and solo work as before with the black keys 1 to 8 on PERFORM (FUNC = MUTE mode, FILL = SOLO mode).
- DONE (manual 1.9.8.0, all six languages) The manual, the cheat sheet and the button combinations say ALGORITHM / ACCENT + ALGORITHM for the A / B slider and no longer describe the MUTE / SOLO page.

## FM1 Tonic 1.9.7 · 5 December 2026

- DONE (firmware 1.9.7, wip896) **A / B bar in the header.** The tiny A / B slider in the top line is now a fat bar that always starts from the middle: the blue fill runs from the middle to the left (more A) or to the right (more B), a marker shows where it ends, and a big A and B sit on the two sides (the side that sounds is the bright letter). While the sequencer plays, the bar pulses with the tempo. It works exactly as before: SELECT on the PERFORM pattern page, ACCENT + SELECT on the other pages.
- DONE (firmware 1.9.7, wip897) **A / B bar: fine and fast.** The A / B bar now follows how fast you turn: turned slowly it moves 1 value a click (fine control), turned quickly it speeds up, so the whole bar is crossed in a few clicks.
- DONE (firmware 1.9.7, wip898) **RANDOM ALL is a diamond.** The RANDOM ALL button on the GLO first page (VEL) is now a diamond (a square turned 45 degrees) instead of a round button, so it cannot be mistaken for the single RANDOM button, which stays round.
- DONE (firmware 1.9.7, wip899) **RNDM becomes ALTR.** While you hold a track key (black keys 1 to 8) on the SEL page, or track key 8 on the GLO first page, the RNDM button says ALTR, because turning knob 4 then ALTERS the sound instead of randomizing it.
- DONE (firmware 1.9.7, wip900) **ALTER of one track is heard.** When you ALTER a single track (SEL page, hold a track key + turn knob 4) and the sequencer is stopped, the altered sound plays, just like the single RANDOM. While the pattern plays you hear it in the pattern. ALTER ALL stays silent, like RANDOM ALL.
- DONE (firmware 1.9.7, wip901) **Copy one track's pattern.** Hold FUNC + ACCENT, hold a track key (black keys 1 to 8) and press a white key (a pattern): that track of that pattern is copied (message T3 P5 COPIED). The COPY-PASTE MODE starts as for a whole pattern: the white keys blink and the screen says PRESS PATTERN TO PASTE. A white key then pastes only that track (steps, accents, fills, late offsets, notes, motion and chance) into that pattern; the other tracks of the pattern stay.
- DONE (1.9.7, web emulator and manual, wip902) **White keys are white.** In the web emulator and in the manual's panel picture the 16 white keys are now really white, and the blue line inside each key is its light: it is the only part that lights or blinks (as on the FM-1). A white rectangle around the keys carries the label WHITE KEYS = TRIGS / PATTERNS (trigs normally, patterns with FUNC), on the black tray.
- CHANGED (firmware 1.9.8, wip930) **Keyboard mode: note off removed for now.** The note on / note off of the ARP keyboard (a key fades the sound out in 25 ms when you let it go) is taken out while we redo it properly: a key starts the sound and the sound plays its own length again. It is on the Future updates list (Keyboard notes: true length).
- DONE (firmware 1.9.7, wip908) **A / B slider: MIDI CC 115 and big steps on PERFORM.** (1) MIDI CC 115 now moves the A / B slider (0 = A, 127 = B): one slider for the whole kit, so it works on any track or channel the CC mode accepts. (2) On the PERFORM page and the pattern page, SELECT now moves the slider in big steps: one click = 4 values (33 places, the ends are exactly 0 and 127) and a quick turn 2 or 3 clicks at once, so the whole slider is crossed in about 32 slow or 11 quick clicks instead of 127. The sound glides between the places (and after a CC), so it stays smooth. ACCENT + SELECT (the header bar) stays fine, 1 value a click. Manual 1.9.7.5: the CC 115 row and the SELECT row are in the English, Spanish, Italian and French manuals; Portuguese and German get the CC 115 row only (they are still the 1.9.6.0 text).
- DONE (firmware 1.9.7, wip919) **Smoother pattern pad movement.** On the PERFORM page and the pattern page, when the next pattern is cued, the blue pad now glides to the left in one smooth, soft-landing movement instead of stepping in a straight line. It moves the same at any frame rate. The purple pad is as before.
- DONE (1.9.7, manual 1.9.7.0) **User manual: English is up to date.** The English manual now describes everything new in 1.9.6 and 1.9.7: the new header and the A / B bar, the pattern pads and PERFORM LOOK, ALTER (one track or all eight) and the ALTR button, the diamond RANDOM ALL, the GLOBAL knob order (tempo first), the two quick PLAY presses, the 1 second CLEAR ALL, AUTOSAVE OFF keeping your sound, copying one track of a pattern, and note on / note off on the ARP page. It also fixes the two random rows that were swapped. The other languages are done too (see below).
- DONE (1.9.7, manual 1.9.7.1) **User manual: Spanish is up to date.** The Spanish manual (Español) now has everything the English one has: the new header and the A / B bar, the A / B sound morph and lock chapter, the Record and sequencer mode and Song mode chapters, PERFORM LOOK, ALTER and RANDOM ALL, the GLOBAL knob order, the two quick PLAY presses, CLEAR ALL PATTERNS, copying one track of a pattern, note on / note off on the ARP page and AUTOSAVE OFF keeping your sound.
- DONE (1.9.7, manual 1.9.7.2) **User manual: Italian is up to date.** The Italian manual (Italiano) now has everything the English one has: the new header and the A / B bar, the A / B sound morph and lock chapter, the Record and sequencer mode and Song mode chapters, PERFORM LOOK, ALTER and RANDOM ALL, the GLOBAL knob order, the two quick PLAY presses, CLEAR ALL PATTERNS, copying one track of a pattern, note on / note off on the ARP page and AUTOSAVE OFF keeping your sound.
- DONE (1.9.7, manual 1.9.7.3) **User manual: French is up to date.** The French manual (Français) now has everything the English one has: the new header and the A / B bar, the A / B sound morph and lock chapter, the Record and sequencer mode and Song mode chapters, PERFORM LOOK, ALTER and RANDOM ALL, the GLOBAL knob order, the two quick PLAY presses, CLEAR ALL PATTERNS, copying one track of a pattern, note on / note off on the ARP page and AUTOSAVE OFF keeping your sound.
- DONE (1.9.7, manual 1.9.7.6) **User manual: Portuguese and German are up to date.** The Portuguese manual (Português) and the German manual (Deutsch) now have everything the English one has: the new header and the A / B bar, the A / B sound morph and lock chapter, the Record and sequencer mode and Song mode chapters, PERFORM LOOK, ALTER and RANDOM ALL, the GLOBAL knob order, the two quick PLAY presses, CLEAR ALL PATTERNS, copying one track of a pattern, note on / note off on the ARP page and AUTOSAVE OFF keeping your sound. All six languages now have the same text.

## FM1 Tonic 1.9.6 · 4 December 2026

- DONE (firmware 1.9.6, wip838 to wip889) **A / B sound morph.** Every track now keeps two sounds, A and B, and ONE slider morphs all eight tracks between them: you hear A at the left end, B at the right end and a smooth blend in between. On the PERFORM page and on the PATTERN page (SEQ, second press) the slider moves with the SELECT knob; on every other page hold ACCENT and turn SELECT. To make your B sound, put the slider at the right end and edit: at the place of one of the two sounds you change that sound; anywhere else the older of the two sounds moves to where the slider is, and the other knobs of the track keep what you were hearing, so nothing jumps. LEVEL, PAN and the SENDS are not morphed, and the settings you choose (a wave shape, for example) switch at the half. Both sounds are saved with the project, the autosave, the backups and every SAVE AS preset; older projects and presets load as they were.
- DONE (firmware 1.9.6, wip887 to wip889) **A / B lock for every track.** On the NOISE FILTER page (LFO button) knob 4 is the lock of the selected track: turn right for OPEN, then A, then B (turn left to go back; ENV held + turn = OPEN). A locked track ignores the slider and plays its own A or its own B, and what you edit goes to that sound only; the other tracks keep following the slider. The lock is saved with each pattern, so a pattern change brings the locks of the new pattern at once. The locks are not part of a SAVE AS preset.
- DONE (firmware 1.9.6, wip843, wip893) **The SOUND MORPH slider on the PERFORM page, and a new header.** The PERFORM page has the SOUND MORPH slider under the pattern number, above the knobs. On the other pages the header (the top line) now shows only the A / B slider and the battery; hold FUNC to see the pattern, the bank and the track (with the tempo, the play triangle and the REC dot). The PERFORM and ARP pages keep their header.
- DONE (firmware 1.9.6, wip844 to wip848, wip866, wip871) **Pattern pads.** On the PERFORM page and on the PATTERN page the pattern number is now a raised blue pad (P1), and when you cue another pattern the pad slides to the left and a purple pad with the next pattern blinks on the right. In the GLO settings list, PERFORM LOOK = NUMBER brings the big number back; SQUARES (the pads) is the default, also for older projects.
- DONE (firmware 1.9.6, wip890) **ALTER: one track or all.** ALTER makes a small change to a sound (about 6 % of each range; level, pan, sends and choices are not touched). On the SEL page (PITCH MOD) hold a track key (black keys 1 to 8) and turn knob 4: ALTER of that track only. On the GLO first page (VELOCITY) hold track key 8 and turn knob 4: ALTER of all eight tracks. Knob 4 alone shows a reminder.
- DONE (firmware 1.9.6, wip861, wip867) **GLOBAL page: tempo first.** Knob 1 is the TEMPO and knob 2 is QUANTIZATION (they were swapped), knob 3 is FILL RATE as before. The tempo is a big number on a raised pad in the middle of the page.
- DONE (firmware 1.9.6, wip859) **Two quick PLAY presses stop the sounds.** Press PLAY twice quickly (within half a second) and every sound that is still ringing fades out at once, the sequencer stops, and the message SOUNDS STOPPED shows. A single press starts and stops as before. It saves you from long, loud sounds.
- DONE (firmware 1.9.6, wip860) **CLEAR ALL PATTERNS: hold 1 second.** FUNC + PLAY held for 1 second (it was 3) turns CLEAR PATTERN? into CLEAR ALL PATTERNS?, and after YES the sequencer goes to pattern 1.
- DONE (firmware 1.9.6, wip858) **AUTOSAVE OFF keeps your sound.** With AUTOSAVE OFF the patterns still wait for SAVE, but the sound, the two A / B sounds and the slider are now kept by themselves a moment after you change them, so a power cut no longer loses them.
- DONE (1.9.6, web emulator) **CLEAR PATTERN from the start.** The red CLEAR PATTERN button under REC / PLAY of the emulator is now there as soon as the page opens (it used to appear only after the first PLAY).
- DONE (1.9.6, manual) **User manual: English describes the A / B morph and lock.** The English manual now has a chapter on the A / B sound morph and the A / B lock. The other languages are not in the manual yet.

## FM1 Tonic 1.9.5 · 1 December 2026

- DONE (firmware 1.9.5, wip828) **A simpler GLOBAL page.** The three sliders are gone. The TEMPO is now a big number in the middle of the page, turned with knob 2. Knob 1 is QUANTIZATION (it shows its big value when you turn it) and knob 3 is FILL RATE, as before; knob 4 is free. SWING is no longer on this page: it stays on the SEQ page (knob 4) and in the SWING setting.
- DONE (firmware 1.9.5, wip829) **GLOBAL and MEMORY swap places.** On the GLO button, GLOBAL is now the 4th press (VEL, MIXER, COMP, GLOBAL) and the MEMORY page is behind it: turn ALGORITHM right to see MEMORY, left to come back to GLOBAL. The next GLO press still opens the SETTINGS list.
- DONE (firmware 1.9.5, wip830) **NEROTONIC: clearer RNDM buttons.** On the dark skin the RNDM letters are white on the blue button (GLO first page) and black on the purple button (SEL page), so both read well.
- DONE (firmware 1.9.5, wip830) **RANDOM ALL stays silent.** RANDOM ALL no longer plays one track to hear it (one voice says nothing about eight new sounds); the single RANDOM still plays the new sound when the pattern is stopped.
- DONE (firmware 1.9.5, wip832) **The two RANDOM buttons swap places.** RANDOM ALL is now on the GLO first page: hold FILL and turn knob 4 (FILL is an extra safety layer, turning knob 4 alone or with FUNC only shows a reminder). The random sound for the selected track is now on the SEL page: hold FUNC and turn knob 4. The button colours stay where they were (blue on the GLO page, purple on the SEL page).
- DONE (firmware 1.9.5, wip831) **LOW CUT ring: the mirror of HIGH CUT.** On the HOME page (MIX 2) and in its zoom, the LOW CUT ring is lit all round at 20 Hz (nothing cut) and goes grey, with no colour, at 663 Hz; the HIGH CUT ring is lit at its open end (22 kHz) and empties as you turn it left, so the two now move the same way.
- DONE (1.9.5, manual) **User manual.** the GLOBAL and MEMORY rows, the GLO order, the two RANDOM rows and a small RANDOM cheat sheet, in all languages.

## FM1 Tonic 1.9.4 · 30 November 2026

- DONE (firmware 1.9.4, wip818) **Skin and screen colour are two settings.** In the SETTINGS list, THEME is the skin (GRIGIOTONIC or NEROTONIC) and the new SCREEN COLOUR row under it is the light colour: ROSSO, ARANCIO, GIALLO, VERDE, BLU or VIOLA. Mix them as you like: GRIGIOTONIC can now be red, orange, yellow, green or violet too (BLU is the colour it always had). A unit that had a NEROTONIC colour keeps it.
- DONE (firmware 1.9.4, wip824) **Old skins are gone from the THEME row.** THEME now offers only GRIGIOTONIC and NEROTONIC. A unit that still had one of the old skins (GREEN, AMBER, CYAN, RED, MONO, TONIC) starts on GRIGIOTONIC.
- DONE (1.9.4, web page) **The install page and the update check know other firmware.** If your FM-1 runs firmware we do not recognize, the Install page shows a red warning (back up your FM-1 first, everything on it could be lost) and asks you to tick a box once; then Install works with no more warnings. The original M-VAVE firmware and FM1 Tonic are recognized as before.
- DONE (1.9.4, manual) **User manual.** the THEME and SCREEN COLOUR rows, in all languages.

## FM1 Tonic 1.9.3 · 29 November 2026

- DONE (firmware 1.9.3, wip808) **Zoom: bigger names and values.** when you turn a knob, the grey name and the value in the zoom are bigger, so the value is easy to read. A long value like +15.87 sm no longer drops to a small size.
- DONE (firmware 1.9.3, wip808) **PITCH MOD RATE shows its unit.** RATE shows ms when the shape is DECAY, and Hz (kHz) when the shape is SINE or RANDOM.
- DONE (firmware 1.9.3, wip808) **The first pitch shape is named DECAY** on the PITCH MOD page (the NOISE ENVELOPE page keeps EXPONENTIAL).
- DONE (firmware 1.9.3, wip815) **NEROTONIC VIOLA.** the last NEROTONIC colour is now a bluish purple called VIOLA (it was ROSA, a pink).
- DONE (firmware 1.9.3, wip814) **NEROTONIC: cleaner waveform buttons.** the unlit round mode buttons (OSCILLATOR, NOISE FILTER, NOISE ENVELOPE, PITCH MOD) no longer sit in a grey smudge: only a faint thin shadow is left.
- DONE (1.9.3, manual) **Clave recipe** changed (random pitch wobble, 583 Hz) and every recipe's RATE written as the screen shows it (ms).

## FM1 Tonic 1.9.2 · 29 November 2026

- DONE (firmware 1.9.2, wip789-793) **NEROTONIC.** a dark skin with a black ground, white words, and the light colour you choose. In the SETTINGS list, turn THEME to NEROTONIC (since 1.9.4 the colour is the SCREEN COLOUR row under it: ROSSO, ARANCIO, GIALLO, VERDE, BLU or VIOLA).
- DONE (firmware 1.9.2, wip787) **LOUD is louder.** OUTPUT = LOUD now gives about 6 dB more level, caught by the master limiter (with LIMIT on). NORMAL is unchanged.
- DONE (firmware 1.9.2, wip786) **Starts on the OSCILLATOR page.** when you switch on the FM-1, and in the emulator on the web page, it opens on the OSCILLATOR page.
- DONE (firmware 1.9.2, wip785) **Mode names: EXPONENTIAL is bigger.** on the NOISE ENVELOPE page the name EXPONENTIAL now has the same size (in 1.9.3 the PITCH MOD page calls it DECAY) as SINE, RANDOM and the other names.
- DONE **User manual.** updated to the new functions, in all languages. [the manual does not name NEROTONIC yet: next step]

## FM1 Tonic 1.9.1 · 28 November 2026

- DONE (firmware 1.9.1) **CHORUS.** a new effect on the SENDS page: knob 3 is the chorus send of the selected track, shown with blue diamonds that come out from behind the middle one as you turn it up. Every track has its own send, saved with the project, the autosave, the backups and the presets. A wide, full chorus.
- DONE (firmware 1.9.1) **SIDECHAIN has its own page.** in the GRIGIOTONIC theme: knob 1 is the THRESHOLD, knob 2 the INPUT track. The blue animation is the live level of the input track with a tick that holds its peak, and the purple bar on the right shows only the gain reduction.
- NOT IN 1.9.1 (wip781): NEROTONIC is hidden from GLO settings > THEME (the code stays in the firmware, it comes in 1.9.2); no public line.
- DONE (manual) **User manual** updated to the new functions, in all languages.
- DONE (firmware 1.9.1) **MIDI: CC 114 = CHORUS SEND.** the third send next to CC 112 (reverb send) and CC 113 (delay send): 0-127, per track (the channel block or the selected track, as every CC). In the CLASSIC engine it is ignored like the other sends. The manual's CC table says 27 parameters now.
- DONE (firmware 1.9.1) **SENDS knob 4 = SIDECHAIN THRESHOLD.** turning it takes you to the SIDECHAIN page, where you choose the input. ALGORITHM opens the same page. No knob of the SENDS page zooms.
- DONE (firmware 1.9.1) **Blinking triangles.** every triangle hint blinks at the same speed as the one on the PERFORM page. The SIDECHAIN page has a way-back triangle pointing left.
- DONE (firmware 1.9.1) **GLOBAL page moved.** GLOBAL (RATE, SWING, FILL RATE, TEMPO) is now the second page of GLO > MEMORY: press GLO until MEMORY, then turn ALGORITHM right (left goes back). HOME has two pages, MIX 2 and PERFORM.
- DONE (firmware 1.9.1) **MEMORY page: new look.** GLO > MEMORY (in the GRIGIOTONIC theme) shows a pill that fills with blue as the project memory fills. The percentage sits on the fill, a purple line marks 90 %, and from 90 % the pill turns purple and says NEARLY FULL (FULL at 100 %).
- DONE (firmware 1.9.1) **Mode names.** on the OSCILLATOR, NOISE FILTER, NOISE ENVELOPE and PITCH MOD pages, turning knob 1 shows the name of the waveform, the filter, the envelope or the pitch shape (DECAY, SINE, RANDOM for the pitch shape) in the box at the bottom, as the Hz box does for knob 2.
- DONE (web page 1.9.1) **Update check on the web page.** when your FM-1 is plugged in and the page may use MIDI, it tells you if a newer FM1 Tonic is out and offers the backup and the update (Chrome or Edge).
- DONE (web page 1.9.1) **Changed items are greyed** in the What's new pop-up, with a note and a read-more link.
- DONE (firmware 1.9.1) **Song REPEAT up to x16.** in song mode a line can repeat from x1 to x16 times (it was x1 to x8), then LOOP.

## FM1 Tonic 1.8h · 26 November 2026

- DONE (wip722, firmware 1.8h) **TRIG % only while the step is held.** The big TRIG % / TRIG CONDITION screen is gone the moment you let go of the step (it used to stay about a second).
- DONE (wip708, firmware 1.8f) **Simple SAVE: one screen.** SAVE shows SAVE HERE? with the place number and the project's name. SELECT picks another place (1-30), ALGORITHM makes another name (or opens the letter editor with NAME PROJECTS on MANUAL), OCT+ saves, OCT- cancels, HOME leaves. The old CHOOSE SLOT step is gone. QUICK SAVE (FUNC + SAVE) and RENAME (FUNC + HOME) are as before.
- DONE (wip699, firmware 1.8f) **SELECT and ALGORITHM swapped on the SEQ and ARP pages.** SELECT = the track, ALGORITHM = the step page (AUTOSCROLL off).
- DONE (wip704, firmware 1.8f) **ARP page: K2 = AUTOSCROLL** (the same setting as on SEQ), **K4 = OCTAVE**.
- DONE (wip700, firmware 1.8f) **Swing is global by default.** New GLO setting SWING: GLOBAL / PER PATTERN.
- DONE (wip703, wip706, wip707, firmware 1.8f) **Same top bar on every page:** three chips [P1] [PATTERN BANK n] [TRACK n] (red in bank 2), no page name; the big TRACK chip is also on the SEQ page; the battery is bigger.
- ADDED (wip709-714, manual 1.8f2 to 1.8f6, six languages) **Saving section + Saving cheat sheet and Song mode cheat sheet** at the end of chapters 5 and 4 (also in the web / PDF cheat sheet); the manual now describes the SEQ / ARP knobs, swing, the pattern bank and the top bar.

## FM1 Tonic 1.8e · 25 November 2026

- DONE (wip695-698, after 1.8e): **HOME 2nd press = PERFORM, FX 2nd press = SENDS** (swapped); **every button with more than one page (FX, HOME, GLO, SEQ, EDIT) comes back to the page you left**, with its MUTE / SOLO, DUCK or CHOKE screen if it was open. Manual (6 languages), panel drawing and web emulator labels updated.
- DECLARED (wip694, firmware + manual number 1.8e1 + web page): **version 1.8e**. What's new in 1.8e on the web page: the ARP page's new look, the pattern bank (beta), the new top bar, the blinking REC dot; Future updates: pattern bank saved with the project, p-lock marks, a light spot on the ARP balls.
- DONE (wip677-684, firmware 1.8e) **ARP page new look**: a piano keyboard on the left, notes as round balls with soft tails in the sequencer colours, the big TRACK chip, the octave you see moves with OCT- / OCT+ (K2 too), notes of another octave pale with +1 / -1.
- DONE (wip685-687, firmware 1.8e) **Pattern bank (beta)**: FUNC + SELECT = patterns 1-16 / 17-32 on SEQ, ARP, SONG and HOME; the top bar shows PATTERN BANK 1 / 2 (red in bank 2). A saved project still keeps only patterns 1-16.
- DONE (wip687-692, firmware 1.8e) **New top bar on SEQ and ARP**: three chips (pattern, PATTERN BANK n, TRACK n); the REC dot in the top bar blinks like the REC button on every page; the OCT help card says what OCT does on the Tonic.

## FM1 Tonic 1.8d · 24 November 2026

- ADDED (wip675, manual 1.8d2 in six languages + web page, firmware 1.8d) **30 places, song and notes saved, backup per place**: the PRESETS knob turns through 30 places (1 and 2 are demos, 3-30 are yours); a project keeps its song, recorded knob moves and ARP notes (MEMORY FULL: NOT SAVED when it does not fit); the web page's Back up my presets makes one file per place (`NN_name.tnp`, song part inside), Restore my presets writes them back, Clear all places empties 1-30, Export as .mtpreset works for places 1-30; old backups numbered 31-40 are skipped with a message.
- ADDED (wip656, web page + manual number, no firmware change) **What's new in 1.8d** on the web page (button renamed from 1.8c, 1.8d block on top of 1.8c / 1.8b / 1.8a): projects keep patterns 1-16, clear all patterns (FUNC + PLAY 3 s), mixer solo + audition, song patterns key lights. Manual number 1.8d1 (the manual TEXT is not yet updated for these four items). New web-only script whatsnew_site.sh.
- FIXED (wip652, firmware 1.8d): **a saved project (SAVE AS, QUICK SAVE, RENAME) keeps patterns 1-16** (it kept only 1-8). Old 8-pattern projects and the factory presets load as before (patterns 9-16 empty). Not saved in a slot yet: the per-step ARP notes, the song, motion.

## FM1 Tonic 1.8c · 23 November 2026

- DECLARED (wip626, firmware + manual + web): **version 1.8c**. The welcome screen says VER. 1.8C, the package is fm1-tonic-1.8c.fwsc with identity FM-1_77010803, the manual is **1.8c11** in all six languages and the web page's What's new in 1.8c and Future updates are rewritten (every new function says how to use it).
- CHANGED (wip626, manual 1.8c6 to 1.8c11, en es it fr pt de): global accent +1 to +10 (default +3), the sidechain as a compressor (threshold 0.0 dB to -59 dB then -INF, knob 3; input on knob 4), battery indicator and LOW BATTERY screen, key blink speeds, no hit flash on PERFORM / pattern page / mixer, mute and solo mode stays, SONG screen (ALGORITHM, lit / dark / blinking white keys), PERFORM in song mode (purple PATTERN box, white keys do nothing).
- DONE (wip620, firmware 1.8c) **SIDECHAIN is a compressor**: SENDS knob 3 = THRESHOLD in dB (0.0 right = off, down to -59 dB, then -INF), knob 4 = INPUT track; fixed 4:1, soft knee 6 dB, attack 1 ms, release 30 ms; the dot follows the real duck. **[GREYED OUT: changed drastically in version 1.9.1, see 1.9.1: the threshold moved to SENDS knob 4 and the input to the SIDECHAIN page.]**
- DONE (wip615, firmware 1.8c) **Key blinks by the clock**: the playing pattern's key blinks slowly (about 110), a muted track's key faster (150), a soloed track's key fastest (200), evenly whatever the frame rate.
- DONE (wip605, firmware 1.8c) **Battery indicator** (top right, 3 stages; blue = USB) and the full-screen **LOW BATTERY** message (HOME closes it).
- DONE (wip607, firmware 1.8c) **GLO mixer = the PERFORM keys**: FUNC tap = MUTE mode, FILL tap = SOLO mode, black keys mute / solo, white keys pick the next pattern. wip606: the MUTE / SOLO mode stays when you leave the page (still true on PERFORM and the pattern page; its own What's new item carries a 'Changed in version 1.8d' note for the mixer). **[GREYED OUT: changed drastically in version 1.8d, see 1.8d: the mixer has no mute any more, black keys solo only, FUNC + black key = audition.]**
- wip625 (1.8c): PERFORM page in song mode: the white keys do not change the pattern (the song is written), the purple PATTERN box shows the next bar of the song; the Grigiotonic PERFORM page uses the same purple box as the normal screen.
- wip624 (1.8c): SONG screen: turn ALGORITHM to move the bar row (like knob 1); white keys: patterns with notes lit, empty ones dark, the pattern of the bar under the cursor blinks.
- ADDED (wip609, web page) **What's new in 1.8c** (battery indicator, mixer mute and solo, mute / solo stay on, song LOOP and lines) on top of 1.8b; Battery indicator and Mixer solo mode taken out of Future updates.
- DONE (wip612, firmware 1.8c) **GLOBAL ACCENT** (GLO list > AUDIO): the strength of the TOTAL accent row (the AC track), wip616: shown as +1 to +10 (+n = n x 10 %), default +3 (30 %), +10 = full accent as before; a track's own accent stays full. (Public pop-up text 'Future updates' NOT changed yet: list first.)
- DONE (wip611, firmware 1.8c) **No hit blink on PERFORM, the pattern page and the GLO mixer**: the 8 black keys show MUTE / SOLO there, so they stay steady (the blink looked reversed against the full-on mute lights). Every other page keeps the hit blink.
- DONE (wip610, firmware 1.8c) **RANDOM ALL VOICES**: on the SEL page (PITCH MOD) the 4th place is a purple RNDM button: hold FUNC and turn knob 4 = a new random sound for all 8 tracks, with the same safety as the single random (level and pan stay, distortion never reaches the maximum). Knob 4 alone only shows a reminder. Only on SEL, no undo. (Public pop-up text 'Future updates' NOT changed yet: list first.)
- DONE (wip608, firmware 1.8c) **SONG screen: LOOP and lines**: knob 3 REPEAT goes x1 to x8 and then LOOP (the bar plays until you stop); OCT+ adds a line after the cursor (a copy of the line before it), OCT- deletes the line (on the SONG screen OCT no longer changes the octave). Manual 1.8c3, six languages.

## FM1 Tonic 1.8b · 22 November 2026

- ADDED (wip604, manual, English only for now): **new manual section 'Song mode'** inside chapter 4: enter and leave (FUNC + SEQ, OCT+), the PATTERNS screen, the SONG screen (knobs bar / pattern / repeat, white keys write a pattern into the bar, FILL deletes a bar, FILL + SEQ), playing the song (PLAY from the cursor, repeats, SONG ON / OFF) and deleting the song.
- ADDED (wip603, manual, English only for now): **'Live recording' in 'Record and sequencer mode'**: REC then PLAY, quantized and unquantized (where the trig goes, the timing, the REC light), accents, the ARP page records the note too, automation (how a knob is recorded, the 3 knobs per track limit, MAX 3 PER TRACK / MOTION FULL), p-lock or automation, and a table of every combination. Fixed: the ARP row no longer says 'nothing is recorded' (it records the hit and its note with REC + PLAY).
- ADDED (wip602, manual, English only for now): **new manual section 'Record and sequencer mode'** inside chapter 4, with the step sequencer explained in one table (tracks, steps, accent, fill, chance, length, pages, swing, step length, patterns). Live recording and 'Song mode' follow; the contents list has both entries.
- CHANGED (wip599, firmware, Grigiotonic skin): **SENDS page: no faders, two blue symbols.** The reverb send is a blue CUBE facing you (empty at 0, it fills like a liquid from the base: a horizontal blue level rises inside the cube as the send goes up) and the delay send is a blue CIRCLE (nothing inside at 0, then rings appear one by one from the small one in the middle outwards up to the full delay). REVERB and DELAY are written under the symbols.
- CHANGED (wip598, firmware + manual, all skins): **SENDS page: the sidechain knobs swap places and the section is closed and named.** K3 is now the SIDECHAIN THRESHOLD and K4 the SIDECHAIN INPUT (the track number); in the Grigiotonic skin a blue outline closes both knobs, with SIDECHAIN written over K3 and INPUT over K4 as big as the column allows. The red / purple dot sits at the top right of the section. The manual's SENDS row lists them in the new order (six languages). **[GREYED OUT: changed drastically in version 1.9.1, see 1.9.1: the threshold moved to SENDS knob 4 and the input to the SIDECHAIN page.]**
- FIXED (wip596, firmware, Grigiotonic skin): **The two-sided trace is only for the PAN.** The big zoom knob drew its arc from the middle (both sides, red when centred) also for MOD AMT and for HIGH CUT; now only the pan does. Every other knob fills from the start of the groove.
- CHANGED (wip595, firmware + web, Grigiotonic skin): **The footer hint is all black.** On every page of the Grigiotonic skin the hint line at the bottom (BLACK: TRACK, WHITE: STEP, TURN ALGORITHM, the tips of the 2nd pages, the GLO mixer line, the SONG line, the question screens) is now black with no blue words; before, the tips were blue and only the TURN ALGORITHM word was black. The other skins keep their blue. The version is 1.8b (welcome screen VER. 1.8B, package fm1-tonic-1.8b.fwsc, identity FM-1_77010802, manual 1.8b). The web page's What's new button now keeps the older lists: 1.8b first, 1.8a under it, and every later version will be added on top of the list.

## FM1 Tonic 1.8a · 22 November 2026

- CHANGED (wip591, firmware, Grigiotonic skin): **Compressor, REVERB and DELAY knobs: the old skin's font, big black numbers.** The small value text was too faint on the skin's grey, so the name and the value under each knob are now in the old skin's font and in black (the value as big as in the old skin); the knob you turn grows 25 % and its value gets a bigger size. If it still reads badly on the FM-1, the next step is a knob style and font made for this skin.
- CHANGED (wip590, firmware + web, Grigiotonic skin): **REVERB and DELAY pages (long press FX, long press HOME) have the compressor's knobs.** Small grey knobs with the name and the value under each (the turned knob grows 25 %, name and value go blue), no big zoom, also on REVERB 2 and DELAY 2. The web page's Future updates list has a new line: the ZOOM KNOB setting with a third choice, 25 %.
- CHANGED (wip589, firmware, Grigiotonic skin): **Compressor knobs: only a small zoom.** The knob you turn grows 25 % (as the knobs of the GLO mixer); no big zoom over the page. Name and value under it turn blue.
- CHANGED (wip588, firmware, Grigiotonic skin): **No zoom on the compressor knobs.** Turning ATTACK, RELEAS, THRESH or MAKEUP only turns the knob; its value is already under it (the turned knob's name and value go blue). The other pages keep their zoom.
- CHANGED (wip587, firmware, Grigiotonic skin): **The master compressor knobs are back to the old skin's way.** On GLO > COMPRESSOR the four knobs (ATTACK, RELEAS, THRESH, MAKEUP) are small grey Grigiotonic knobs with the name under each and the value with its unit under the name (30 MS, 120 MS, 0.0 DB, 0.0 DB), always visible; the value is no longer written inside the knob. The dial, the needle and the page look are unchanged; the turned knob still zooms as before. Host test: scenario tonic_gt_comp, shots looked at.
- CHANGED (wip586, manual 1.8a, all six languages): **The manual now describes what 1.8a does.** SENDS: the SIDECHAIN THRESHOLD knob works like the compressor's threshold (all the way right = nothing ducks, turn left for more ducking) and the red dot follows the input at every hit whatever the threshold. SEQ and ARP: SELECT turns the step pages, the page (1-16, 17-32 ...) shows big on the third knob (ARP: PAGE knob), and the page never stays on steps the loop does not have. The RANDOM level / distortion link was already in. Text only: the firmware is the 1.8a of wip585. The manual page is web/emu/downloads/FM1-Tonic-manual.html (and docs/manual.html).
- CHANGED (wip585, firmware + web): **Version 1.8a is declared.** The welcome screen says VER. 1.8A, the package is fm1-tonic-1.8a.fwsc with identity FM-1_77010801 (a letter after the minor number stands in the patch digits: a = 01, b = 02), the manual is 1.8a in all six languages, and the web page has a **What's new in 1.8a** button next to Future updates. The Future updates list no longer shows what is done (Grigiotonic, safer random sounds, the random-too-loud fix).
- FIXED (wip584, firmware, VER. 1.8a): **The black key's hit flash is the same on every page.** The key of a track blinks at each of its hits; it looked right only on the REVERB and DELAY pages and uneven on the others. Now every hit is counted by the engine and the flash lasts a fixed 90 ms on all pages. Host test: SEQ and EDIT, one flash per hit.
- CHANGED (wip583, firmware, VER. 1.8a): **Step pages on the third knob, and never an empty page.** With AUTOSCROLL off, turning SELECT on the SEQ page now shows the page (1-16, 17-32 ...) big on the third knob for a moment, then the knob is FREE LEN again; the ARP page has the same PAGE spot on its third knob (always) and SELECT turns its pages too. The page can no longer stay on steps that do not exist: if the loop gets shorter than the page you were on (a 32-step loop set back to 16 while on 17-32), the page falls back to the last one the length has. Same in every skin.
- FIXED (wip582, firmware): **Sidechain dot pulses at any intensity.** The red dot on SENDS and on the GLO mixer was scaled by the sidechain intensity, so with a small intensity it hardly moved and looked fixed. It now follows the input track's sound fully (dark red at rest, bright red on every hit) whatever the intensity.
- CHANGED (wip581, firmware): **Level and distortion tied in RANDOM.** The louder a track's level is above its default (101), the lower the random distortion ceiling goes, 1 for 1 (level +20 = ceiling -20), so a loud level and a heavy distortion never come together. RANDOM still never draws the level. Host test: 120 randoms at three levels.
- CHANGED (wip523, firmware): **Safer random sounds.** RANDOM (GLO > VEL, FUNC + knob 4) never picks the maximum distortion any more: the random distortion stops at 3/4 of the range (host test: 60 randoms, highest 95 of 127). You can still turn it all the way by hand. Manual 1.70 (English).
## FM1 Tonic 1.7 · 18 November 2026

- CHANGED (wip507): manual 1.68, all six languages: Features and chapter 5 now say that presets work both ways (load `.mtpreset` from Patternarium and Microtonic, export yours back for the Microtonic VST; tested, the sound is very close, not identical). The web page (emulator) says it too and has an update pop-up for 1.7; the downloads moved down.
- CHANGED (wip489): **FM1 Tonic 1.7: the first build of the 1.7 line.** The instrument itself is the same as 1.6; what changed is the version number (the welcome screen, the package and the release say 1.7), the manual (1.57, it names firmware 1.7 in all six languages) and the project's card file for The FM-1 Firmware Hub, which now asks to be listed as a groovebox.

## FM1 Tonic wip307 · 13 November 2026

- CHANGED (wip474): **FM1 TONIC 1.6: zero samples.** The ER-99 cymbal samples (hi-hat, ride, crash) are gone from the firmware and the repository: they only fed the BREAK sampler's built-in loops, which no longer exist (the break part is not reachable from the panel and plays only loops of user sample slots, none by default). Deleted: assets/909, drum909.c/.h, the break-bank and sample generators and their tests; the drum lookup tables now come from tools/gen_drum_tables.py (same values, checked identical). The identity becomes FM-1_77010600. The manual (1.56) says every sound is synthesized with zero samples involved; fmhub.json has no 'sounds' line any more. Host tests give the same results as before. NOT built for the FM-1 yet (his PC does it).
- CHANGED (wip470): **manual 1.55:** the manual's first paragraph is new in all six languages (inspired by Microtonic VST by Sonic Charge, 8-voice drum synthesizer, every sound synthesized from scratch, sequencer, mixer, reverb, delay, master compressor, 40 project slots). The emulator page's first line is now: Inspired by Microtonic VST by Sonic Charge, FM1 TONIC is an 8-voice drum synthesizer.
- CHANGED (wip469): the emulator page's first paragraph now reads like the manual's first sentence, but shorter (8-track drum synthesizer inspired by Microtonic; the long 'not the same engine' explanation is left out there; the manual and the README keep it, with the Sonic Charge trademark note). Web text only: the firmware is the same 1.5.
- CHANGED (wip468): **FM1 TONIC 1.5: its own identity.** The package now reports **FM-1_77010500** (1.0-1.4 were FM-1_9XXYYZZ, the same numbering as X0X, so the hub could not tell the two apart). The web backup page and tools/x0x_backup.py accept both the new and the old identity, so a Tonic 1.0-1.4 still connects. The card picture on The Firmware Hub is the logo only (docs/card.png, 640 x 640), and its text says the synth is Microtonic-style. Nothing else in the firmware changed (the project format is the same). NOT TESTED yet: installing 1.5 over 1.4 on a real FM-1 (the update loader does not look at the identity, as far as the code shows).
- CHANGED (wip467): **manual 1.53:** the "Button combinations" tables (all keys, grouped by the button you hold first) are now translated in Spanish, Italian and French (they were English there). The screen messages stay in English, as the FM-1 shows them.
- NEW (wip466): **manual 1.52, chapter 7:** what the update screen shows when an update is refused (FAILED, the error number and reason, ERROR -5 HEAD DIFFERS and its details), a warning about custom bootloaders (put M-VAVE's stock bootloader back before returning to the official firmware), and a note on the newer FM-1 units with the B36014 flash chip. In English, Spanish, Italian and French. The wording FM1 TONIC is now in capitals in the manual.
- CHANGED (wip462): **FM1 Tonic 1.4: out of beta.** The instrument, the files and the installer all work, so the pages no longer say the firmware may be unstable (the sentence that the author accepts no responsibility stays). The web page's installer on the emulator page works again (it said "The installer is on the published page"). The firmware itself does not change.
- CHANGED (wip443): **FM1 Tonic 1.3: a refused return to the official firmware says what differs.** If the head check refuses an update (ERROR -5 HEAD DIFFERS), the screen now also shows the first differing byte, how many bytes differ and both head checksums, for 40 seconds. Nothing else changes.
- CHANGED (wip442): **FM1 Tonic 1.2: a failed update says why.** If an update to another firmware is refused, the update screen now shows FAILED, the error number with a short reason (for example ERROR -5 HEAD DIFFERS) and the step it stopped at, for 8 seconds. Nothing else changes.
- CHANGED (wip439): **FM1 Tonic 1.1: newer FM-1 units.** Some newer FM-1s have another flash chip (ID B36014 instead of 856014). 1.1 accepts both, so saving, presets, backup and restore work on them too (1.0 treated that chip as "no flash").
- CHANGED (wip437): **new factory settings:** clock out off, notes out off, Tonic MIDI channel 10, remote MIDI channel off, CC mode off, CC CH BASE 1-8, output LOUD, USB audio follows knob, 4/4 LED on, theme TONIC, zoom knob yes, AUTOSAVE off (press SAVE to keep your work; the settings are still kept by themselves), name projects GENERATE, Tonic Engine ENHANCED, 2nd core ON. A new unit or a factory reset gets them; a unit with a saved project keeps its own settings.
- CHANGED (wip434): **the project's address is now GitHub luigirossi-music/fm1-tonic:** the web page, installer, backup page, rescue script and manual links point there; the README is rewritten for 1.0; the screen reader's words link points to the new page. The credits to X0X and Felucca stay.
- NEW (wip433): **FM1 Tonic 1.0.** The welcome screen now says **VER. 1.0** (it said 0.9). The release is no longer called "beta": the package, the file name and the About line say 1.0.
- CHANGED (wip433): **trig chance (TRIG %) is big.** Hold a step and turn SELECT: the chance now fills the whole screen (TRIG %, the value, the step number), not the small text in the top bar that nobody saw. A 1:2 condition says TRIG CONDITION.
- CHANGED (wip431): **rename / letter editor (NAME PROJECTS = MANUAL):** the messages **PRESS SAVE** and **TURN KNOB 4** are bigger, and the right button says **OCT+ OK** (it said ACCEPT).
- NEW (wip430): **FUNC + PLAY (clear the pattern) now also works on the ARP page:** hold black key 11 (the FUNC key, a piano key on ARP) and press PLAY: the screen asks CLEAR PATTERN? (OCT+ = yes, OCT- = no). PLAY does not start or stop the music while that key is held.
- NEW (wip429): **ACCENT or FILL held: the trigs that carry that accent / fill BLINK** on the white keys (the other trigs stay lit), on the sequencer and the sound pages. Lights only: nothing else changes.
- CHANGED (wip428): **manual 1.34:** the copy-paste on the fly text now matches the firmware (big screen message PRESS PATTERN TO PASTE / PRESS SEQ TO EXIT, every pattern key blinks, an empty pattern dimmer, SEQ blinks, SEQ leaves the mode and opens the sequencer page); the contents list in the middle of the page is gone on screen (it is in the left column; print / PDF keep it); the **search is now under the contents** in the left column (on a phone it stays in the top bar). Firmware unchanged.
- CHANGED (wip427): **manual 1.33:** the brown-yellow colour is now the FM1 Tonic **blue** (links, buttons, search hits, contents).
- CHANGED (wip426): **web page:** a cleaner look, and the cheat sheet moved into a **Read more** in the Credits (it is still a PDF too). **libpo32** is credited by name again in the manual and on the page.
- CHANGED (wip425): **manual 1.31:** Patternarium is named again where the manual explains what a preset carries; PO-32 stays out.
- CHANGED (wip424): **manual 1.30:** the contents is now **always visible at the left** on a wide screen (the chapter you are reading is highlighted; on a phone it is still the drawer), the words **Microtonic and PO-32 are gone** from the manual (only the intro says it is inspired by Microtonic, and that FM1 Tonic has its own engine, not the same), and **engine** is no longer translated.
- CHANGED (wip423): **copy-paste mode: the instructions take the whole screen,** big, in blue: PRESS PATTERN TO PASTE and PRESS SEQ TO EXIT.
- CHANGED (wip422): **copy-paste mode (FUNC + ACCENT):** every pattern key blinks, an EMPTY pattern blinks less bright, and the **SEQ button blinks** too; the blue text says **PRESS PATTERN TO PASTE** and **PRESS SEQ TO EXIT**; pressing **SEQ** leaves the mode and opens the **sequencer page** (never the pattern page).
- NEW (wip420): **manual: a "Button combinations" section** (chapter 3): every combination of FUNC, FILL, ACCENT, GLO, HOME, ENV, SAVE and a held step, with what it does and on which pages it works. (The tables are in English in Spanish, Italian and French for now.)
- CHANGED (wip419): **manual:** undo / redo is GLO + ACCENT / GLO + FILL (all languages), and the pattern paste (FUNC + FILL) is described with its question PASTE PATTERN?.
- CHANGED (wip418): **ARP page: the current track blinks slowly.** All the keys are piano keys there, so the black key (1-8) of the selected track now blinks slowly to show which voice they play; ALGORITHM moves it.
- CHANGED (wip417): **undo and redo moved:** hold GLO and press ACCENT = UNDO, hold GLO and press FILL = REDO (on any page). HOME + REC and HOME + PLAY are no longer undo / redo: they are plain REC and PLAY again. The help cards of GLO, HOME, PLAY and REC say so.
- CHANGED (wip416): **pasting a pattern now asks first:** hold FUNC, press FILL and let go: the screen asks **PASTE PATTERN?** (OCT+ = yes, OCT- = no). It is only for the pattern: pasting a track or a page, pasting with a white key held, and the copy-paste mode work as before. Nothing is pasted if there is no copy yet.
- CHANGED (wip415): **copy-paste mode, many pastes:** after FUNC + ACCENT and a tap on FUNC (the mode stays on), pressing **FUNC + ACCENT again leaves the mode** (the screen says COPY MODE OFF, nothing is copied). The blue text now says WHITE KEYS PASTE - FUNC+ACCENT: EXIT. Before the tap, FUNC + ACCENT still copies again; a button still leaves the mode.
- NEW (wip414): **manual in French is complete: chapters 8 and 9 translated** (Le moteur with the 12 Recettes de sons, Crédits with the Luigi Rossi link). Only Portuguese and German chapters 2-9 still show in English.
- CHANGED (wip413): the **browser emulator no longer shows the welcome screen** (logo and version) after "Switch on": it goes straight to the screen. The FM-1 itself still shows it at power-on.
- NEW (wip412): **manual in French: chapters 6 and 7 translated** (Lumières, MIDI et USB with the CC table and the Digitakt / keyboard guides; Installer, sauvegarder, récupérer). Chapters 8 and 9 still show in English inside French.
- NEW (wip411): **manual in French: chapters 2 to 5 translated** (Chemin du signal, Les pages bouton par bouton, Jouer, Presets et sauvegarde). Chapters 6 to 9 still show in English inside French.
- NEW (wip410): **manual in Italian is complete: chapters 8 (Il motore, with all 12 sound recipes) and 9 (Crediti, with Luigi Rossi's Linktree)**. The 'in preparation' note is gone.
- NEW (wip409): **Luigi Rossi's Linktree (https://linktr.ee/luigirossi) is in the Credits of the web page and in chapter 9 of the manual** (all languages: English and Spanish have it translated, the others show the English chapter 9 for now).
- NEW (wip408): **manual, chapter 8: two more sound recipes (Crash, Clave)**, and the long intro paragraph of Sound Recipes cut to one sentence (English and Spanish).
- NEW (wip406): **manual, chapter 8: three more sound recipes** (Rimshot, Sub bass, Conga), page by page like the others (English and Spanish).
- CHANGED (wip404): **manual, chapter 8 recipes and curve table: the FX page MIX knob is written as the screen shows it** (OSC/NOISE MIX 100.00/00.00 = oscillator only, 49.61/50.39 = middle, 00.00/100.00 = noise only), not 0 to 127 (English and Spanish).
- CHANGED (wip389): **the emulator page's cheat sheet and the manual's shortcut tables now have two clear parts: what works on every page, and what works only on some pages** (FUNC red, FILL orange), then buttons press by press, presets and saving, lights. Old wrong lines fixed (PERFORM knobs, ARP voice = ALGORITHM, tempo on HOME's 3rd press, GLO settings = 5th press). Cheat sheet PDF and manual PDF rebuilt. Web page and docs only.
- CHANGED (wip388): **manual, chapter 8: the sound recipes are now page by page** (FX, SEL, ENV, LFO, EDIT, GLO, every knob with the value the screen shows) for kick, snare, closed hat, open hat, clap, tom and zap; each was rendered through the engine to check its length and shape. Manual only.
- CHANGED (wip387): **the manual has a new last chapter, 8. The engine**: the voice in one diagram, a knob-to-value curve table (frequency, decay, attack, Q), then every one of the 26 track settings in a table (where it lives, range, what it does: oscillator, pitch mod, noise filter and envelope, mix / EQ / distortion, velocity, level / pan / cuts / sends), the shared parts (choke, sidechain, master low cut, compressor, reverb, delay), enhanced vs classic, and starting points for kick, snare, hats, clap, tom, zap. Chapter 2 is now "Signal path" (the drawing and a short summary) and Credits is chapter 9. Corrected: with all three VELOCITY knobs at 0 an accent sounds the same as a normal step (the old text said it was louder). Manual only, no firmware change.
- NEW (wip386): **MIDI control changes (CC)**: GLO > CC MODE (OFF by default: SELECTED = CC on the Tonic's channel moves the selected track, CHANNELS = a block of 8 MIDI channels, one per track, BOTH) and GLO > CC CH BASE (first channel of the block). The CC number is the parameter (LEVEL 7, PAN 10, OSC 20-23, PITCH MOD 24-26, NOISE 27-31 and 102, MIX / DIST / EQ 103-106, VELOCITY 107-109, LOW / HIGH CUT 110-111, REVERB / DELAY SEND 112-113); the value goes through the same setter as a knob. The manual has the table and the Digitakt steps.
- NEW (wip385): **MIDI remote panel**: GLO > REMOTE MIDI CH (OFF by default) turns the notes F3 to G5 (53 to 79) of a second MIDI channel into the FM-1's own keys (note on = key down, note off = key up), so a MIDI keyboard, a Digitakt or a Digitone can press FUNC / ACCENT / FILL, the tracks and the steps; chords work in any note order. The manual has the note table and "Connect a Digitakt or Digitone" / "Connect a MIDI keyboard". Control changes on the Tonic's channel already reach the UI loop (wip384), no parameter is mapped yet.
- CHANGED (wip382): **manual rewritten shorter** (about 60 % fewer words): one panel drawing, a new ENGINE diagram (signal path), then one table per button (K1-K4 and what ALGORITHM, FUNC in red and FILL in orange do on each page). Install, back-up, rescue and the parameter list are now a short chapter; the old full text is in docs/reference/MANUAL_full_wip381.md.
- NEW (wip381): **manual: chapter 1A, BUTTONS AND PAGES, started with the FX button** (MIX 1, PERFORM, the MUTE / SOLO page, REVERB, REVERB 2, DELAY, DELAY 2): every knob, key and FUNC / FILL combination of each page, with a page card for each (the panel with the real screen of the page; black = by itself, red = with FUNC, orange = with FILL).
- CHANGED (wip380): **SONG screen: no zoom knob.** Turning K1 (bar), K2 (pattern) or K3 (repeat) no longer covers the screen with the big dial: the bar list stays visible and the turned cell is only highlighted.
- CHANGED (wip377): **copy-paste mode (FUNC + ACCENT):** one paste into a white key now makes that pattern the current one and ENDS the mode. To paste in many places, tap FUNC alone before choosing the destination: the mode stays on (blue text WHITE KEYS PASTE, SEQ: EXIT). FUNC held + white key is still the pattern change.
- NEW (wip379): **manual: the FM1 panel drawing with our own labels** (chapter 1: TRACK 1-8, ACCENT, FILL, FUNC, STEP 1-16, every button and knob) and **chapter 4.1 / 4.2: the sound engine page by page** (oscillator, pitch mod, noise, mix, velocity, level, pan, random) and what the ENHANCED engine adds to the 21 Microtonic settings.
- CHANGED (wip378): **HIT FLASH on every page except ARP:** it now also works on PERFORM, the pattern page (SEQ, 2nd press), DUCK, CHOKE, copy-paste mode, while FUNC is held and over questions.
- NEW (wip376): **HIT FLASH** (like the Digitakt): while the sequencer plays, a track's black key blinks for each of its hits. A key that is lit goes dark for the hit; a dim or dark key lights up.
- CHANGED (wip375): **PERFORM and the pattern page: white key lights:** an empty pattern = no light, a pattern with notes = low light, the CURRENT pattern = slow blink, the next (cued) one = blinks faster until it starts.
- CHANGED (wip374): **EDIT page footer** (first page): only the words CHOKE ALGORITHM, at the far right next to the blue triangle.
- CHANGED (wip373): **SENDS page footer** (HOME 2nd press): only the words SIDECHAIN ALGORITHM, at the far right next to the blue triangle.
- CHANGED (wip372): **leaving song mode** (FUNC + SEQ, OCT+; also after DELETE SONG) now really switches the song off (SONG OFF on the pattern page too) and lands on the **SEQ page** (first press), not on the old patterns page.
- NEW (wip371): **GLO mixer: blue hint at the bottom:** SELECT: CYCLE LVL/PAN, PAN CENTER = RED.
- CHANGED (wip370): **PERFORM footer:** the word ALGORITHM now sits right next to the blue triangle (it said ALGO: MUTE), so it is easy to see there is another page.
- CHANGED (wip369): **PERFORM and the pattern page (SEQ, 2nd press): the present pattern's white key is steady on, and the cued (next) pattern's key blinks** until it starts (the present one used to blink slowly).
- CHANGED (wip368): **PERFORM K3 is now a master LOW CUT** (20 Hz .. 663 Hz, the same smooth cut as each track's LOW CUT, on the whole mix only; the tracks' own low cuts are not touched). The old PERFORM filter is no longer on a knob (it is kept in the code and stays open). **Every help text at the bottom of a page is now blue.**
- NEW (wip367): **DELETE AUTOMATION.** Hold FUNC, tap EDIT and let it go: DELETE AUTOMATION? OCT+ deletes the selected track's p-locks and recorded knob motion in the playing pattern (OCT- keeps them). Page copy / paste / reset (FUNC + EDIT held, then ACCENT / FILL / PLAY) works as before.
- CHANGED (wip358): **empty places 09-40 start from different sounds.** An empty place used to load the sounds of preset 01; now it loads the sounds of the factory preset (place - 9) mod 8 + 1: 09 sounds like 01, 10 like 02, 11 like 03 ... 16 like 08, then 17 like 01 again, ... 40 like 08. Only the sounds (and tempo, swing, rate): no pattern, no song, nothing else.
- CHANGED (wip357, wip359): **the blue triangle fades slowly in and out** (every page that has a second page behind ALGORITHM: SENDS, EDIT, PERFORM, REVERB, DELAY and their second pages), so it is noticed without a flash. The footer stays as it was.
- CHANGED (wip365): copy-paste mode: the blue text is **PRESS WHITE KEY PASTE - SEQ: EXIT**, and a key **stops blinking once the copy is pasted there**.
- CHANGED (wip364): copy-paste mode: the playing pattern's key stops blinking (the others wait), the blue text says **PRESS WHITE KEY PASTE**; the SONG screen blue text says **FILL KEY DELETE** (it said POLY by mistake).
- NEW (wip362): **COPY-PASTE ON THE FLY.** FUNC + ACCENT copies the pattern and the white keys blink; a white key then pastes the copy there (no trig, no pattern triggered), even while playing, on any page. FUNC + ACCENT + a white key makes THAT pattern the copy (its key stays lit). Any button leaves the mode.
- CHANGED (wip362): the blue text at the bottom of the SONG screen now reads **WHITE KEYS 1-16 ADD ROW** and **POLY KEY DELETE**.
- CHANGED (wip361): **FILL on the SONG screen deletes the bar at once**: no DELETE BAR? question and no message any more.
- CHANGED (wip360): **deleting the last bar with FILL (OCT+ yes) deletes the whole song**: song mode is left and SONG is OFF, as with FUNC + ARP.
- FIXED (wip359): **DELETE SONG (FUNC + ARP) now also turns SONG OFF on the pattern page** (SEQ, second page, K1). It stayed on SONG ON before.
- CHANGED (wip357): on the SONG screen **FILL now asks DELETE BAR?** (OCT+ yes, OCT- no) before deleting, and the BAR tag at the right of the knob row is gone.
- CHANGED (wip356): **the SONG screen is one page.** K1 = the bar, K2 = its pattern, K3 = its repeat (it was on a second page that SELECT turned to; that page and the "BAR (1/2)" tag are gone). In blue at the bottom: KEYS 1-16: ADD, FILL: DELETE. FILL (pressed and let go, nothing else used) deletes the bar on the cursor; with the cursor on END it deletes the last bar. NEW: **FILL + SEQ** brings the SONG screen back from any page while you are in song mode (outside song mode it says NOT IN SONG MODE; on the ARP page FILL is a piano key, so it does not work there).
- NEW (wip353-354): **SIDECHAIN** (HOME, 2nd press = SENDS). K3 = SIDECHAIN INPUT (the track that ducks the others, 1-8, default 1, a big number), K4 = SIDECHAIN THRESHOLD (0-100 %, 0 = nothing ducks; it was called INTENSITY). ALGORITHM right on SENDS opens the DUCK screen: black keys 1-8 choose the ducked tracks (blue = ducked, grey = not, purple = the input). The duck follows the sound of the input track (a long note = a long duck), and the ducked tracks' reverb and delay sends are ducked too. A red dot marks a ducked track (it pulses with every duck; on SENDS it sits between the two sidechain knobs), a purple dot the input. Kept by the autosave and by SAVE. With the CLASSIC engine the sidechain is off (greyed). The depth is a first guess: it is tuned on the FM-1.
- CHANGED (wip344): **RANDOM never touches the volume or the pan** (before, it drew a new LEVEL between 80 and 110; now LEVEL stays exactly as it was; the pan was never touched).
- CHANGED (wip343): **SAVE: all 40 places can be overwritten.** On the slot screen (SAVE, OCT- NO, then OCT+ CHOOSE SLOT) the number now goes 1-40 and round (ALGORITHM right after 40 comes 1, left after 1 comes 40); places 1-8 are included (the new project is kept over the factory preset's number, the factory preset itself stays in the firmware). It starts at the NEXT EMPTY place after the one that is loaded (round); when every place is full it starts at the place after the loaded one.
- NEW (wip341): **blue triangle, bottom right,** on every page that has a second page behind ALGORITHM (PERFORM > MUTE / SOLO, REVERB > REVERB 2, DELAY > DELAY 2, EDIT > CHOKE): on the first page it is bottom right, pointing right (turn ALGORITHM right); on the second page it moves to the bottom LEFT, pointing left (turn ALGORITHM left to go back).
- FIXED (wip341): **the MUTE / SOLO page no longer disappears** a moment after ALGORITHM opens it. ALGORITHM now goes by direction (right = the 2nd page, left = back) instead of switching on every tick; the same for REVERB 2 and DELAY 2. Footer texts on PERFORM are a little shorter (ALGO: MUTE, ALGO: BACK).
- CHANGED (wip340): **the FUNC messages.** K2 turned alone on EDIT shows HOLD FUNC + TURN KNOB2: CHOKE and, smaller under it, TURN ALGORITHM TO SEE CHOKE GROUP. K4 turned alone on the GLO first page shows HOLD FUNC + TURN KNOB4: RANDOM.
- CHANGED (wip339): **HOME button.** It now cycles MIX PAGE 2, SENDS, GLOBAL PARAMETERS and then starts again. The PATTERNS and SONG screens that came after are gone from the HOME button (song mode is still FUNC + SEQ; FUNC + a white key still picks a pattern).
- FIXED (wip318): **LOW CUT and HIGH CUT (HOME first press) have no OFF any more.** The filters are always in the path (low cut from 20 Hz, high cut up to 20 kHz, nothing audible there), so turning the knob away from its end, or back to it, no longer makes a click.
- CHANGED (wip321): **the settings are always remembered.** A change in the GLO settings list (clock out, notes out, MIDI channel, output, USB audio, key light, theme, zoom, classic, cores, autosave itself) is now saved by itself even when AUTOSAVE is off: stopped, about 1.5 s after you stop touching, it says SETTINGS SAVED. Only the settings are written then; patterns and sounds still wait for SAVE.
- NEW (wip324): **NAME PROJECTS: GENERATE / MANUAL** (GLO settings list, in the PROJECT group under AUTOSAVE). GENERATE (default) is the name generator as before. MANUAL: when SAVE or FUNC + HOME asks for the name, you type it: the first letter A blinks, turn K4 to change it (capitals, digits, space, - . + # / % : ?), OCT+ accepts it and the next letter appears, OCT- deletes the last letter. From the first letter PRESS SAVE blinks: press SAVE to finish. 8 letters at most.
- NEW (wip326, FUNC added in wip327): **RANDOM SOUND** (GLO first press, the VEL page, K4: the blue RND icon). Hold FUNC and turn K4 (K4 alone only shows HOLD FUNC + TURN K4: RANDOM) and the selected track gets a completely new random sound; the icon blinks while it works. It changes only the 21 Microtonic parameters (so the sound can be saved as a Microtonic preset); the extras (pan, reverb and delay sends, low and high cut, effects, compressor) stay as they are. The volume (LEVEL) is never changed (wip344).
- CHANGED (wip330): the RANDOM button (GLO first press, K4) is a blue disc with RNDM written inside.
- CHANGED (wip337): the CHOKE button on EDIT (K2) now needs FUNC held: FUNC + K2 right = IN, left = OUT. K2 alone shows the big message HOLD FUNC + TURN K2: CHOKE (like RANDOM on the VEL page, FUNC + K4). RANDOM does not change the choke group.
- CHANGED (wip335): the CHOKE group is kept by the autosave too (it comes back after power-off, not only from a saved preset).
- CHANGED (wip334): GLO mixer: the lit box is behind the sliders (level pages) or behind the pan knobs (pan pages), no longer behind the track numbers; SELECT is round: 1 2 3 4 then 1 again (right), 4 3 2 1 then 4 (left).
- CHANGED (wip333): the CHOKE GROUP button has his new icon (two bars and a slanted stroke through a disc), black on blue (IN) / grey (NOT IN); RNDM on the RANDOM button is black. K2 on EDIT now sets the selected track IN (right) / OUT (left) at once; ALGORITHM right shows who is in the group (the CHOKE screen), ALGORITHM left goes back.
- CHANGED (wip329): MUTE, SOLO and CHOKE screens: one big number per pad; the CHOKE GROUP button on EDIT is a round icon, IN / NOT IN.
- NEW (wip328): **CHOKE GROUP** (EDIT, K2, top right). EDIT is now: K1 envelope mode (the blue icon, top left), K2 the CHOKE button, K3 attack, K4 decay. Turn K2 right: a screen like the MUTE / SOLO page opens; press the black keys of the tracks that belong to the group (blue = in, grey = not in). When one track of the group plays, it stops the others (3 ms fade). K2 left goes back. The group is saved with the preset.
- CHANGED (wip325): **RENAME screen.** FUNC + HOME now shows RENAME as a big title; the name under it is smaller. The normal SAVE name screen is unchanged.
- NEW (wip323): **Export my presets as .mtpreset** (the page, a new section above Restore my presets). Choose a slot (09-40) and press Export one, or press Export all to get one zip with a .mtpreset file for each saved slot (09_name.mtpreset ...). Open them in Microtonic or Patternarium. A .mtpreset has no place for what the Tonic added (ARP notes, late hits, per-track cuts and sends, compressor, reverb, delay, mutes), so those are left out; drum names become Drum n; the 8 patterns the FM-1 holds are written. The sounds, tempo and swing come across. Slots 1-8 (the factory presets) cannot be read from the FM-1.
- CHANGED (wip320): **imported preset names.** A name from a Microtonic .mtpreset is now cut to 8 letters, the same longest size as the made-up names of SAVE, so it shows as big as they do (a trailing ' (121)' tag goes first). Presets already imported keep their long names; import them again to get the short name.
- CHANGED (wip319): **SAVE HERE?** is easier to read: SAVE HERE? is big, the place number and the name are half size under it. Turning ALGORITHM on that screen picks another place (1-40) to save into: it shows the number, the project's name and who would be replaced (amber) or EMPTY PLACE; OCT+ YES saves there at once (the project's name), OCT- NO goes on to CHOOSE SLOT, where OCT- now says NO, EXIT.
- CHANGED (wip317): **the normal SAVE.** It first asks SAVE HERE? with the loaded place (number and name): OCT+ YES saves at once with the same name, OCT- NO goes to CHOOSE SLOT (OCT- EXIT SAVE, OCT+ CHOOSE SLOT), then the slot screen (ALGORITHM turns, OCT+ confirms, OCT- back) and the name screen (ALGORITHM new name, OCT+ saves, OCT- back). SAVE now works while playing: no more STOP FIRST. HOME leaves at every screen.
- NEW (wip317): **FUNC + HOME = RENAME PROJECT.** It opens the name screen alone (ALGORITHM makes another name, OCT+ saves, OCT- or HOME cancels). The project is saved into the place that is loaded now under the new name, places 01-08 included, and the place number stays. While playing it works too. Nothing loaded since power-on: it says NO SLOT YET: USE SAVE.
- FIXED (wip315): making a pattern longer (16 -> 32 -> 64) copies the ARP notes with the trigs, not only the trigs.
- NEW (wip314): FUNC + ARP asks DELETE SONG? (OCT- no, OCT+ yes). Yes deletes the song and leaves song mode.
- CHANGED (wip308): quick save (FUNC + SAVE) in an EMPTY place saves at once and names it UNTITLED 01, 02, 03 ... (the lowest free number); empty places are listed as EMPTY again (09 EMPTY, 10 EMPTY ...). The OVERWRITE SLOT? screen: the question mark is now in the same big font as the title, and the slot name is big and purple (small screen too). Needs the font to be generated again (see HANDOFF_308).

## FM1 Tonic wip306 · 13 November 2026

- CHANGED: the quick save question (FUNC + SAVE on a used place) now reads OVERWRITE SLOT? with OCT- EXIT (exit quick save) and OCT+ YES. It works while playing, as before.

## FM1 Tonic wip292 · 12 November 2026

- FUNC + REC switches between QUANTIZED REC (default) and UNQUANTIZED REC, and the screen says which. Quantized recording now puts a hit on the nearest step (it used to be the step playing, even just before the next one). UNQUANTIZED REC now keeps the exact timing: the hit stays on the step playing and is played late inside that step, as you pressed it (wip311; for now the timing is lost at power-off, saving it is the next piece).

## FM1 Tonic wip291 · 12 November 2026

- The FM-1 now introduces itself to the computer as "FM1 Tonic" (maker "FM1") instead of "X0X FM-1": that is the name of its USB MIDI and USB audio ports in your DAW and sound settings. Unplug and plug the USB cable again after the update; a computer may keep showing the old name until then.

## FM1 Tonic wip290 · 12 November 2026

- VEL (how hard velocity moves oscillator, noise and pitch mod) moved from EDIT's 2nd press to GLO's 1st press. GLO now goes VEL, mixer, COMP, MEMORY, settings, back to VEL. EDIT is only NOISE ENVELOPE.

## FM1 Tonic wip289 · 12 November 2026

- HOME, 1st press (MIX PAGE 2): K3 = low cut (20 Hz to 663 Hz), K4 = high cut (20 kHz down to 1 kHz, finest steps at the top), real 12 dB / octave filters like Ableton EQ Eight's Low Cut / High Cut 12 dB (before: gentle 18 dB shelves), per track, saved with the project and by SAVE.

## FM1 Tonic wip288 · 12 November 2026

- HOME, 2nd press: the track's Reverb Send (K1) and Delay Send (K2). MIX PAGE 2 keeps level and pan; GLOBAL is now the 3rd press.

## FM1 Tonic wip287 · 12 November 2026

- ARP page: K1 = FIXED LEN, K2 = the octave. ALGO now picks the voice (ARP and SEQ pages); SELECT keeps the SEQ page's job (step pages).
- SEQ page: ALGO goes through the 8 voices and then AC: with AC the white keys put trigs on the global accent.

## FM1 Tonic wip286 · 12 November 2026
- CHANGED: **quick save (FUNC + SAVE) works while the sequencer is playing**: no more STOP FIRST. An empty place goes to the name screens, a used place only asks OVERWRITE SLOT? (OCT- or HOME = no, nothing saved). The memory write can make the sound hiccup for a moment. The normal SAVE still wants the sequencer stopped.

## FM1 Tonic wip285 · 12 November 2026
- CHANGED: **the pattern page (SEQ, 2nd press) has the PERFORM mute / solo system**: black keys 1-8 mute / unmute, tap FUNC = every mute off, tap FILL = SOLO mode (many solos) or every solo off, the mode key and the muted / soloed keys light and blink as on PERFORM, the white keys pick the next pattern and the current pattern blinks. On this page FUNC and FILL are no longer modifiers: copy, paste, clear, song mode and quick save are done from the other pages.

## FM1 Tonic wip284 · 12 November 2026
- CHANGED: the **GLO mixer's volume animation** (the hit lighting the slider up to its level) is white again, not purple.
- NEW: **FUNC clears every mute** on both PERFORM pages, the same way FILL clears every solo: mute as many tracks as you like with the black keys 1-8, then tap FUNC and they all play again.

## FM1 Tonic wip271 · 11 November 2026
- NEW: **MUTE / SOLO page.** On PERFORM press FX again: the MUTE / SOLO page (FX once more goes to MIX). It opens in MUTE mode (FUNC lit): black keys 1-8 mute / unmute the tracks. Tap FILL for SOLO mode (FILL lit): a black key solos that track (another key moves the solo, the same key again ends it). Keep FILL pressed while you tap keys to solo several tracks together. Tap FUNC to go back to MUTE mode.

## FM1 Tonic wip270 · 11 November 2026
- NEW: **Second pages for REVERB and DELAY.** On the REVERB / DELAY pages (hold FX / hold HOME) turn ALGORITHM to go to REVERB 2 (low cut, return) or DELAY 2 (low cut, return, ping-pong), and again to come back.

## FM1 Tonic wip269 · 11 November 2026
- CHANGED: **REVERB and DELAY pages** (hold FX / hold HOME) no longer show the send bars for TNC / 808 / BRK at the top: the page's name is shown there, big.

## FM1 Tonic wip268 · 11 November 2026
- CHANGED: **MEMORY page** is centred on the screen and uses the Tonic purple (not red) from 90%.

## FM1 Tonic wip267 · 11 November 2026
- NEW: **MEMORY page.** GLO, third press (MIXER, COMP, MEMORY, then the settings): an upright battery of blue liquid shows how full the project memory is, with the percentage; purple from 90%, FULL at 100%. The settings list is now the fourth press.

## FM1 Tonic wip266 · 11 November 2026
- CHANGED: **FUNC + SAVE screens** now show [HOME] EXIT under the buttons (HOME already left without saving). The OCT- / OCT+ buttons are unchanged.

## FM1 Tonic wip265 · 11 November 2026
- CHANGED: **FUNC + SAVE.** In an empty place it opens the SAVE AS name screens (no slot screen: the slot is the loaded one); in a place that holds something it asks OVERWRITE SLOT? (OCT- NO, OCT+ YES) and YES saves at once with the same name.

## FM1 Tonic wip264 · 11 November 2026
- NEW: **SOLO.** Hold FILL and press a track's black key 1-8: only that track plays and its key blinks. FILL + another key moves the solo; pressing the soloed track's key ends it. Your mutes are untouched, the solo is not saved and a preset load ends it.

## FM1 Tonic wip263 · 11 November 2026
- NEW: **FUNC + SAVE = quick save.** It saves your project at once into the preset place that is loaded now (same number, same name), with no question. Playing: it says STOP FIRST and saves nothing. Nothing loaded since power-on: it says NO SLOT YET: USE SAVE. An empty place gets a made-up name. Places 01-08 are saved over themselves. Like SAVE AS, it keeps the compressor, reverb and delay in the preset.

## FM1 Tonic wip262 · 11 November 2026
- No code change (a plan only): the GRIGIOTONIC theme (a grey background like the welcome logo, for all pages) is written down in HANDOFF_262 for later jobs.

## FM1 Tonic wip261 · 11 November 2026
- Welcome screen: BY LUIGI ROSSI a little bigger again and a little higher.

## FM1 Tonic wip260 · 11 November 2026
- Welcome screen: the whole FM1 TONIC logo (box, name, knobs, steps) is 20 % smaller, the same look as before (wip259's font change is undone). BY LUIGI ROSSI is a little bigger, in the same font.

## FM1 Tonic wip259 · 11 November 2026
- Welcome screen: the FM1 TONIC name is a little smaller and BY LUIGI ROSSI a little bigger.

## FM1 Tonic wip258 · 11 November 2026
- No code change (a plan only): the MEMORY page on GLO (a battery full of blue liquid) is written down in HANDOFF_258 for a later job.

## FM1 Tonic wip257 · 11 November 2026
- FM-1 build: the pool headroom check (8 KB free) failed after wip256 (4064 B free). The undo history memory is 5 KB smaller (15 KB instead of 20 KB): fewer or shorter undo steps are kept when you edit a lot. No other change.

## FM1 Tonic wip256 · 11 November 2026
- RAM fix for the FM-1 build (wip255 did not link: .bss 6864 bytes too big). The ARP notes are no longer in the undo copy (undo does not undo notes), and two buffers (the preset viewer and the packer table) moved from .bss to the pool. No other change.

## FM1 Tonic wip255 · 10 November 2026

- DONE (wip255) OPTION B, step B1 of 4 (storage only): the flash now has room for 8 more preset slots, which will replace presets 1-8 once you save over them. If one of them holds a preset, the PRESETS knob loads it instead of the factory preset of that number; empty, the factory preset plays as before. You can not save into them yet (step B2: SAVE AS will choose 1-40), and the USB backup does not cover them yet (step B3). Presets you saved in slots 9-40 are untouched. A preset written over a factory one stays: there is no way back to the factory preset (your choice).

## FM1 Tonic wip254 · 10 November 2026

- DONE (wip254) ARP, step 3 of 3: the sequencer now plays every step at its recorded note: the voice's own sound, its pitch moved by the stored semitones (FILL retriggers too). A step with no note plays at the voice's own pitch, as before. The ARP page is complete: ARP, play the keys, REC + PLAY records them, PLAY plays them back. MIDI out is not changed (drum notes stay as they were).

## FM1 Tonic wip253 · 10 November 2026

- DONE (wip253) ARP, step 2b of 3: on the ARP page, with REC on and the pattern playing, every key you press is recorded: a trig on the playing step of the selected voice (SELECT) and the note (semitones from the voice's own pitch, moved by the keyboard octave). The screen says NOTE +7 (or -5 ...) for a moment; there is no LED for it. Stopped, or REC off, a key only sounds. Only patterns 1-16 keep notes. The sequencer does not play the notes yet (step 3): a recorded step still plays at the voice's own pitch for now.

## FM1 Tonic wip252 · 10 November 2026

- DONE (wip252) ARP, step 2a of 3: the project now has room for a note (semitones, -64..+63, 0 = the voice's own pitch) per Tonic track per step, in patterns 1-16. Nothing records or plays them yet (2b: REC + PLAY on the ARP keys; 3: the sequencer plays each hit at its note). The notes go with the trigs: a trig tapped off, CLEAR TRACK, CLEAR PATTERN clear them; copy / paste of a pattern copies them; undo takes any of it back (it says NOTES). They are saved with the project, and a project saved by an older firmware still loads (with no notes).

## FM1 Tonic wip251 · 10 November 2026

- DONE (wip251) ARP PAGE, step 1 of 3: the ARP button now opens a page that looks like SEQ (the steps, the playhead, PLAY / REC / HOME and all the other buttons as on SEQ) but every key, white and black, is a piano key for the selected voice. SELECT chooses the voice (round, 1-8); OCT- / OCT+ move the keyboard by octaves (-3 to +3, shown on the bottom screen: only OCTAVE, no other parameters). The 27 keys run in semitones from F; the C key (the 8th key from the left, and the C an octave higher) plays the voice's own pitch, the others are higher or lower by the number of semitones. The voice's stored pitch never changes: the key only moves the pitch for that one hit. Nothing is recorded or stored yet (steps 2 and 3: a note per step, recorded with REC + PLAY, played back by the sequencer). SEQ goes back to the SEQ page; FUNC, ACCENT and FILL are notes on this page too.

## FM1 Tonic wip246 · 10 November 2026

- DONE (wip246) CHEAT SHEET, MANUAL, CREDITS: the cheat sheet on the page was checked against the manual and the code and rewritten: it now covers chance (SELECT on a held step), p-lock removal and the 3-knob limit, redo, tempo, the SEQ step pages, presets and SAVE, what comes back at power-on, the tracks' sends, ALL FX and the 4/4 LED. Both the cheat sheet and the user manual can be downloaded as PDF (links in the page header and in the Cheat sheet and Credits sections; the files are made by tools/make_pdfs.py). The manual now lists the two sends (24 values per track). New Credits: FM1 Tonic is made by Luigi Rossi, with the projects, authors and licences it is built on (manual chapter 16 and a Credits section on the page).

## FM1 Tonic wip245 · 10 November 2026

- DONE (wip245) WEBAPP LOOK: the install block is now "Install FM1 Tonic Latest Version". **Install** and **Back Up my Presets** sit side by side under a warning that the update deletes presets. Pressing Install asks "Are you sure?" first, with Back Up my Presets, Install anyway and Cancel. The Screen reader section and the Your breaks section (slots to upload loops) are gone from the page. The install, receive, back up and restore blocks are cards. NOT tried with a real FM-1.

## FM1 Tonic wip244 · 10 November 2026

- Restore my presets: every preset in the list now has its own slot menu (first empty, or 1-40), so you choose where each .mtpreset goes. Slots 1-8 (the factory presets) are shown but cannot be chosen yet.

## FM1 Tonic wip243 · 10 November 2026

- Restore my presets (the page) now also takes Microtonic .mtpreset files: choose one or many, or a whole folder, or a zip that holds them. The page converts them itself, the same way as the tool that made the factory presets, and lists what goes where. A file named 09_name.mtpreset (a number 9-40 first) goes into that slot; the others take the first empty slots of the FM-1. A Microtonic preset keeps its 8 sounds, tempo, swing and its first 8 patterns (the page says when patterns are left out).

## FM1 Tonic wip242 · 9 November 2026

- Every track has its own reverb send and delay send: HOME (first press, MIX PAGE 2) now has K1 level, K2 pan, K3 reverb send, K4 delay send. They work whatever the PERFORM dry / wet is and also with ALL FX off (ALL FX off mutes only the PERFORM reverb, delay and filter). They are saved with the preset and the project.

## FM1 Tonic wip241 · 9 November 2026

- SEQ page, AUTOSCROLL off: SELECT turns only through the step pages the pattern length has (16 steps: no page change; 32: two pages; 48: three; 64: four).

## FM1 Tonic wip240 · 9 November 2026

- SEQ page: with AUTOSCROLL off, the SELECT knob now cycles the white keys through steps 1-16, 17-32, 33-48 and 49-64 (and round). With AUTOSCROLL on, SELECT does nothing there, as before.

## FM1 Tonic wip239 · 9 November 2026

- The welcome screen (the logo) stays half a second longer (about 1.7 s), and the version screen after it now reads "VER. 0.9" instead of "V0.9".

## FM1 Tonic wip238 · 9 November 2026

- The limit of locked knobs per track in a pattern is now 3 (it was 5 in wip237): a 4th knob shows "MAX 3 PER TRACK". Knobs that already have a lock keep working on every step.

## FM1 Tonic wip237 · 9 November 2026

- A track now keeps at most 5 locked knobs (p-lock lanes, also knobs recorded live) in a pattern, so the machine is never asked to follow too many parameter changes. A 6th knob shows "MAX 5 PER TRACK"; knobs that already have a lock keep working on every step. Projects saved with more than 5 are left as they are.

## FM1 Tonic wip236 · 9 November 2026

- Live recording (REC + PLAY) now works on every page but PERFORM: before, the black keys only played the sound on the ENV, LFO, EDIT, SEL, FX (MIX), GLO mixer and MIX PAGE 2 pages and did nothing on REVERB, DELAY, PATTERNS and SONG; now they also write a trig at the playing step there. The pattern page (SEQ, 2nd press) keeps its black keys as mute buttons, like PERFORM.

## FM1 Tonic wip235 · 9 November 2026

- At every power-on the PERFORM page now starts clean: reverb dry / wet 0 %, delay dry / wet 0 %, filter OFF, ALL FX on. Before, values saved with SAVE came back after a restart (for example reverb 57 %, delay 6 %). Loading a preset still brings back the effects you saved in it; the compressor still comes back as saved.

## FM1 Tonic wip234 · 9 November 2026

- GLO > 4/4 LED (under LIGHTS in KEYS AND SCREEN) is now OFF by default: no beat lights on white keys 1, 5, 9 and 13 until you switch it ON. Settings saved before this version that never held the setting also start OFF; if you already saved it ON it stays ON.

## FM1 Tonic wip233 · 9 November 2026

- The beat lights on white keys 1, 5, 9 and 13 are now at the lowest level that still shows: just slightly on, so they never get mixed up with the trigs you enter.
- New setting in GLO, under LIGHTS in KEYS AND SCREEN: 4/4 LED ON / OFF (default ON). OFF turns the beat lights off on every page. It is saved with the project.

## FM1 Tonic wip232 · 9 November 2026

- The beat lights on white keys 1, 5, 9 and 13 are now fainter than before: they have their own, lower brightness level (half of the old dim level), so they cannot be mistaken for steps or patterns.

## FM1 Tonic wip231 · 9 November 2026

- White keys 1, 5, 9 and 13 now glow dimly on every page except PERFORM, to mark the four beats of the bar. A lit key (a step that is on, the playhead) stays brighter.

## FM1 Tonic wip230 · 9 November 2026

- A muted track's black key blinks slowly again (it had become fast).

## FM1 Tonic wip229 · 9 November 2026

- The GLO mixer (the 8 sliders) now shows the name of the project (preset) you are on in the top-left chip, instead of the selected track's name: it is the master mix, not a track. Before any preset is loaded after power-on it says MASTER.

## FM1 Tonic wip228 · 9 November 2026

- SAVE now keeps the compressor, the reverb and the delay inside the preset: load it again, or switch on, and they are as you saved them. A preset without them (the factory ones) starts with the compressor at threshold 0.0 dB, make-up 0.0 dB and the reverb and delay off.
- The autosave still does not keep the compressor, the reverb and the delay: only SAVE does.

## FM1 Tonic wip227 · 9 November 2026

- The compressor, the reverb and the delay are kept only when you press SAVE; the autosave no longer keeps them. The first start of this version resets an older saved compressor setting to 0.0 dB.

## FM1 Tonic wip224 · 9 November 2026

- The mixer (GLO) has longer sliders over the whole screen and no knob row below; the settings list no longer shows the compressor knobs.

## FM1 Tonic wip223 · 9 November 2026

- FX now cycles only MIX and PERFORM. Hold FX for half a second to see the REVERB parameters, hold HOME for the DELAY parameters. FX and HOME no longer show a help card when held.

## FM1 Tonic wip221 · 9 November 2026

- The PATTERNS screen shows the hint FUNC + KEY: LAST OFF once you have added a pattern.

## FM1 Tonic wip220 · 9 November 2026

- The step grid is taller (bigger steps) and its track numbers are bigger.

## FM1 Tonic wip219 · 9 November 2026

- The step grid colours: trig white, accent dark blue, fill yellow, accent and fill together green (the whole step).

## FM1 Tonic wip218 · 9 November 2026

- On the PATTERNS screen (building a song), FUNC + any white key takes the last pattern off the song again; keep pressing to take more off.

## FM1 Tonic wip215 · 9 November 2026

- The welcome screen now says BY LUIGI ROSSI (capitals, bigger) under the logo, and the version shows big on its own for half a second after it.

## FM1 Tonic wip214 · 9 November 2026

- The step grid shows the flags more clearly: accent = top half deep blue, fill = bottom half pale cyan, both = the whole step dark purple.

## FM1 Tonic wip213 · 9 November 2026

- The screen where you add patterns to the song is now titled PATTERNS.

## FM1 Tonic wip212 · 9 November 2026

- Song mode is now FUNC + SEQ: press it to enter (OCT+ confirms) and again to leave. FUNC + HOME and FUNC + OCT+ no longer do anything.
- The CHAIN screen is now called PATTERNS, and it opens when you enter song mode with an empty song.
- On the pattern page (SEQ, second press) K1 now says SONG ON / SONG OFF. In song mode, SONG OFF pauses the bars and the current bar loops; SONG ON lets them go on.

## FM1 Tonic wip206 · 9 November 2026

- New FUNC keys: FUNC + ACCENT copies (the pattern, a track's sound, or a page), FUNC + FILL pastes (hold FILL and press a white key to paste into that slot), FUNC + PLAY clears. FUNC + SEQ and FUNC + REC no longer do copy or clear, and FUNC + ACCENT / FILL no longer clear accents and fills.

## FM1 Tonic wip205 · 9 November 2026

- The SAVE AS screens (name, name editing, slot) and the CHAIN screen now take the whole screen, with bigger text, like the other messages.

## FM1 Tonic wip204 · 9 November 2026

- Probability (hold a step + SELECT) now also works on the mixer and on the effects pages after PERFORM (REVERB, DELAY and the others). White keys hold a step there; with no step held SELECT works as before. PERFORM, HOME, SONG, GLOBAL, COMP and the lists are unchanged.

## FM1 Tonic wip203 · 9 November 2026

- P-locks: while you hold a step and turn a knob, the icons (waveform, filter mode, envelope mode, pitch-mod shape) and the value text now show that step's locked value, not the knob's own. Let go and they show the knob again.

## FM1 Tonic wip202 · 9 November 2026

- While you record with the sequencer playing, the REC button now blinks together with PLAY. Armed with the sequencer stopped, REC stays lit.

## FM1 Tonic wip200 · 8 November 2026

- The FX button remembers where you left it: if you were on the PERFORM (or REVERB, DELAY…) page, went to another page, and press FX again, you come back to that effects page, not to the MIX page. Pressing FX again on the last effects page still goes round to MIX.

## FM1 Tonic wip199 · 8 November 2026

- Warnings and questions now take the whole screen: when something does not happen (for example MOTION FULL, NOTHING COPIED YET, PRESET EMPTY) and when the unit asks you something (CHANGE PRESET?, clear, delete…), you see only the message, with a purple frame, and no buttons legend or knobs. Short confirmations still show at the top, as before. The warning stays a little longer (1.8 s).

## FM1 Tonic wip198 · 8 November 2026

- Preset screen: when you turn the PRESETS knob, the preset's number and name are now big and purple (the question "CHANGE PRESET?" is small above them). Very long names shrink to fit.

## FM1 Tonic wip197 · 8 November 2026

- Fixes probability: holding a step and turning SELECT sets the step's chance on the ENV, LFO, EDIT, SEL and FX pages again (it only worked on SEQ).

## FM1 Tonic wip195 · 8 November 2026

- Fixes p-locks: holding a step and turning a knob on the ENV, LFO, EDIT, SEL or FX pages gives that step its own value again (it had stopped working). To remove a lock, hold the step, hold SAVE and turn the knob.

## FM1 Tonic wip190 · 8 November 2026

- Fixes the firmware build: its register-access check also scanned the Bluetooth radio headers (not used by the firmware yet) and refused to build. No change in what the FM-1 does.

## FM1 Tonic wip189 · 8 November 2026

- Fixes the firmware build: the app's main memory overflowed by 2.4 KB after the preset backup code was added, so two performance-test buffers moved to the spare memory area. No change in what the FM-1 does.

## FM1 Tonic wip188 · 8 November 2026

- The name X0X is gone from everything you read: the README, the manual, this list, the web pages (install, back up, break loops) and the two places the FM-1 shows its name (the editor and the name it gives a computer). One credit line ("built on X0X and Felucca") stays, as the licence asks. File and code names are next.

## FM1 Tonic wip187 · 8 November 2026

- Fixes a firmware build error in wip186 (a name used twice in the preset backup code). No change in what the FM-1 does.

## FM1 Tonic wip186 · 8 November 2026

- The browser page has "Restore my presets": choose the zip from Back up my presets (or one .tnp file), check the list of slots, confirm, and the page writes them into your FM-1 (Chrome or Edge, USB, FM-1 stopped, wip185 firmware). "Clear all slots" empties slots 9-40 to start with a white canvas, but only after a backup zip was downloaded on that page. Not yet tried with a real FM-1.

## FM1 Tonic wip185 · 8 November 2026

- Behind the scenes, for the coming "Restore presets" button: the FM-1 can now receive one preset over USB into a slot of your choice (9-40) and clear one slot. It checks the preset first and says PRESET SAVED FROM USB; it refuses while the sequencer plays. Nothing changes in how you play. Not yet run on a real FM-1.

## FM1 Tonic wip184 · 8 November 2026

- The browser page has a "Back up my presets" button (Chrome or Edge, FM-1 connected by USB, needs the wip183 firmware on the FM-1): it downloads one zip with every preset you saved in slots 9-40, one .tnp file per slot (09_name.tnp, 10_name.tnp, ...). Nothing on the FM-1 changes. Restoring from the zip comes next. Not yet tried with a real FM-1.

## FM1 Tonic wip183 · 8 November 2026

- Behind the scenes, for the coming "Back up my presets" button: the FM-1 can now tell the computer over USB which of your slots 9-40 hold a preset, and send one slot's preset. Nothing changes on the FM-1's screen or in how you play. Not yet run on a real FM-1.

## FM1 Tonic wip182 · 7 November 2026

- SAVE AS into your own slots 9-40 is switched on in the firmware. To make room, the 3 user break-loop slots are gone from the FM-1 (the built-in breaks stay). If you uploaded your own loops before, they are no longer played, and the first preset you save overwrites their memory. Not yet run on a real FM-1.

## FM1 Tonic wip181 · 7 November 2026

- The browser page can receive the project from your FM-1 over USB ("Receive the project from your FM-1", Chrome or Edge): the 8 voices' sounds, patterns, song and knob motion. Switch on to play it in the browser, and download its 8 voices as WAV files. It replaces the project kept in the browser; break loops are not included.

## FM1 Tonic wip180 · 7 November 2026

- The browser page has a "Download the 8 voices" button: one zip with one hit of each of the 8 voices of the sound playing now, as 16-bit stereo WAV files (44.1 kHz). Each hit is dry (the voice's own EQ, drive, level and pan; no FX or master) and does not disturb what is playing.

## FM1 Tonic wip179 · 7 November 2026

- The cheat sheet on the browser page lists each button (EDIT, ENV, LFO, SEL, FX, GLO, HOME, SEQ) on its own line.

## FM1 Tonic wip178 · 7 November 2026

- The browser page has a new section, "Put FM1 Tonic on your FM-1": connect the FM-1 by USB, press Install, and the firmware is written from the page (Chrome or Edge). It works on the published page, not in a local copy.

## FM1 Tonic wip175 · 7 November 2026

- The big knob on the screen now looks like the logo knob: a light round cap with a blue pointer. The ring of lights around it works as before.

## FM1 Tonic wip174 · 7 November 2026

- The browser emulator's knobs look like the logo knobs: light round knobs with a blue pointer, no dark ring.

## FM1 Tonic wip173 · 7 November 2026

- The browser emulator's FM-1 body is now the grey of the FM1 TONIC logo, with a dark border and dark knob labels.
- The emulator's cheat sheet is brought up to date: FX cycles MIX, PERFORM, REVERB, DELAY; the compressor is on GLO (mixer, compressor, settings); the black keys always sound.

## FM1 Tonic wip172 · 7 November 2026

- The browser emulator's panel buttons (FX, SEL, ENV ... OCT-, OCT+) now look like the logo: little grey boxes with a dark label; a pressed button lights blue.

## FM1 Tonic wip171 · 7 November 2026

- The browser emulator page now has a dark background, like the ground of the FM1 TONIC logo, with light text; the boxes stay light.

## FM1 Tonic wip170 · 7 November 2026

- The browser emulator's break slot boxes and the cheat-sheet cards are rounded like the FM1 TONIC logo box, with a dark border.

## FM1 Tonic wip169 · 7 November 2026

- The browser emulator's small buttons (Mute, Factory reset, Read the whole screen, Say it again, Choose files, Clear) now look like the logo box too.

## FM1 Tonic wip168 · 7 November 2026

- The browser emulator's "Switch on" button now looks like the FM1 TONIC logo: a rounded grey box with a dark border.

## FM1 Tonic wip167 · 7 November 2026

- The browser emulator page: the section headings (Screen reader, Your breaks, Keyboard, Cheat sheet ...) now have a short blue bar, the blue of the FM1 TONIC logo.

## FM1 Tonic wip166 · 7 November 2026

- The browser emulator now shows the welcome screen (the FM1 TONIC logo and the version) for about a second after you press "Switch on", as the FM-1 does at power-on.

## FM1 Tonic wip165 · 7 November 2026

- The browser emulator title now looks like the logo: a small grey box with FM1 in blue and TONIC in dark grey.

## FM1 Tonic wip161 · 7 November 2026

- New welcome screen: at power-on the FM-1 shows the FM1 TONIC logo (a small grey drum machine) and the version for about a second.

## FM1 Tonic wip152 · 6 November 2026

- Fix: SAVE AS now keeps patterns 1-8 (and which of them are chained), not only pattern 1. Presets you saved before this update still hold just their first pattern.

## FM1 Tonic wip128 · 5 November 2026

- The manual is rewritten for the Tonic (no more 909, 808, 303 or break chapters).

## FM1 Tonic wip127 · 5 November 2026

- The Tonic is now called TONIC on every screen (it used to say 909): the part, its MIDI channel row, the mixer page, the pump source.

## FM1 Tonic wip126 · 5 November 2026

- GLO settings: the KEY SOUND row is gone (the black keys always sound, also while playing).

## FM1 Tonic wip124 · 5 November 2026

- GLO button, first press: the 8-track mixer. Eight vertical sliders, one per track; SELECT switches between tracks 1-4 and 5-8, K1-K4 are the levels of the four tracks shown (the black keys pick a track too), and a hit lights the slider up. Press GLO again for the settings list, once more to come back to the mixer.

## FM1 Tonic wip123 · 5 November 2026

- SEQ button: FIXED LEN now has 8 / 16 / 32 / 64 steps (16 stays the default). Going from 8 to 16 copies steps 1-8 into 9-16, like the other doublings.

## FM1 Tonic wip122 · 5 November 2026

- Free-play chain: a loaded preset plays all the way through. A pattern marked as chained runs into the next one; where a chain ends the next chain follows, and after pattern 8 it goes back to 1. PLAY starts at the first pattern of the chain you are in. K1 of the pattern page (SEQ, 2nd press) turns CHAIN off, and then a pattern loops on itself.

## FM1 Tonic wip121 · 5 November 2026

- New COMP page on the FX button (after DELAY): the master compressor in the style of Ableton's Glue Compressor, with a needle meter
  of the gain reduction and four knobs: ATTACK, RELEASE, THRESH, MAKEUP (ratio fixed at 4:1). By default nothing is compressed
  (threshold 0 dB, makeup 0 dB, kick pump 0). The attack (30 ms) and release (120 ms) are set for drum-bus use at 120 to 130 BPM.

## 1.1.0 · 15 October 2026

- Tonic works with a screen reader. Plug the FM-1 into a computer and open the
  [FM-1 Screen Reader](https://charlesvestal.github.io/fm1-reader/) in Chrome or Edge. It reads out
  what the screen shows: each page and its knobs, a knob's value as you turn it, list rows with their
  place, help cards, questions, steps you put on or off, play and stop, and every message, in words
  ("bass drum tune 37"). It can speak with its own voice or pass the words to your own screen reader
  (VoiceOver, NVDA, JAWS). The FM-1 stays silent until the page connects, so a DAW never sees it.

## 1.0.9 · 15 October 2026

- A new [backup page](../backup/) saves your project to a file and puts it back, so you can keep several
  projects or try another firmware and come back. The FM-1 asks before a restore replaces anything.
  Break loops aren't included; load them again from their WAVs.
- The break has a filter. Press EDIT on the break and turn SELECT to SOUND. Turn FILTER left for a
  low-pass and right for a high-pass; the middle is off. A high-pass leaves a loop's hats under your own
  kick and snare.
- Tonic runs the processor at 1.38 / 1.60V, the voltages M-VAVE's own firmware uses. Some FM-1s crashed
  with both cores at the lower voltages custom firmware inherited. GLO > PERFORMANCE shows them.
- After a crash, GLO > PERFORMANCE keeps its numbers in red until you switch off, so you can photograph
  them.
- A save cut off by switching off loads the save before it, instead of an empty project.

## 1.0.8 · 14 October 2026

- Hold ENV and turn a knob to put it back to its default.
- In safe mode, hold OCT- and OCT+ for 5 seconds to reach the update mode.
- GLO > 2ND CORE says AT THE NEXT POWER-ON when you change it.

## 1.0.7 · 14 October 2026

- GLO > 2ND CORE turns the second core on or off from the next start. It's on by default. If Tonic
  crashes with both cores running, it turns the second core off by itself and carries on with one. After
  a crash while starting, it starts on one core, once.
- Tonic raises one of the processor's supplies from 1.40V to 1.50V when it starts. At 1.40V, some FM-1s
  misread their memory when both cores are busy, and crash.
- Thanks to the testers who measured their FM-1s, and to Jangada and Melodee for theirs.

## 1.0.6 · 11 October 2026

- The 303s have free play. Press SEQ, turn SELECT to the KEYS page and set FREE PLAY to ON. The keys
  play the 303 on every 303 screen without writing anything, so you can try lines and shape the sound
  first; REC still records.
- The song plays from the SONG screen. Press PLAY there and the song plays from the selected bar, and
  keeps playing wherever you go. PLAY anywhere else plays the patterns. The MODE setting is gone.
- Set GLO > USB AUDIO to FULL to keep USB audio at full level whatever the MASTER knob says, so you can
  record over the cable with the speaker turned down. FOLLOWS KNOB is the default and works as before.
- GLO is in sections: MIDI, AUDIO, KEYS AND SCREEN, PROJECT, SYSTEM.

## 1.0.5 · 10 October 2026

- Tonic checks the second processor core more sharply. On an FM-1 whose second core misreads, it now also
  catches the one misread 1.0.4 could miss, and carries on with one core. Nothing changes on an FM-1
  whose cores both work.

## 1.0.4 · 10 October 2026

- On FM-1s whose second processor core doesn't work reliably, Tonic notices and carries on with one core,
  instead of clicking or stopping in the middle of an update. GLO > PERFORMANCE says 2 CORES, or
  1 CORE: BAD READS on such a unit. Thanks to Jangada's maintainer for the measurements and the fixes.
- A crash on the second core no longer freezes the FM-1.

## 1.0.3 · 10 October 2026

- GLO > BATTERY shows the battery's charge: FULL, 2/3, 1/3 or EMPTY, or USB POWER while a computer powers
  the FM-1.

## 1.0.2 · 10 October 2026

- Probability cycles count from the first pass again when the 909 changes pattern, as the other parts
  already did. Switch patterns and a 1:4 step plays on the new pattern's first bar.

## 1.0.1 · 10 October 2026

- A step's probability can be a cycle. Hold a step and turn SELECT down past 5% for 1:2, 2:2, 1:3 … 8:8.
  A step at 1:4 plays on the first of every four passes of its pattern, 2:4 on the second.

![The 909 grid with OH selected; the top line says STEP 15: 1:4. The OH P-LOCK STEP 15 knobs: DECAY 97, TUNE 64.](img/new/1.0.1-cycle.png "STEP 15: 1:4, the open hat on the first of every four passes")

## 1.0 · 10 October 2026

### Highlights
- Tonic uses both of the FM-1's processor cores, so there are no dropouts, even on the most complex patterns. The busiest test pattern went from about 115% to 68% load. Thanks @keremimo (Melodee)
- Navigation is simpler. HOME is for the pattern and song, SEQ for the selected part's steps, EDIT for its sound. Press a button again, or turn SELECT, for the next page.
- Screens are clearer. Each knob row says whose knobs they are, a hint line shows what the keys do, holding any button explains it, and labels are clearer throughout.
- Each part has up to 64 steps, and there are 32 patterns.
- A step can have p-locks and a probability. On a sound page (ENV, LFO, EDIT, SEL, FX), hold a step and turn a knob for a p-lock. Hold a step and turn SELECT for its probability.
- The drums have a mixer with per-track mutes, sends and hit meters.
- A new [break tool](../breaks/) loads and manages your own loops from the browser (BR1, BR2…).

![HOME: a line of steps for each part, 909, 808, 303A, 303B and BRK, and a row of pattern slots. PERFORM: TEMPO 125 bpm, SWING 50%, FILTER OFF, PUMP 4.0 dB.](img/new/1.0-home.png "HOME: a line per part in every pattern with notes")
![303A on SEQ: the notes on the piano roll, one long note where two are tied. The P1 SEQUENCE knobs: LENGTH 16 st, RATE 1/16, DIRECTION FWD, TRANSP 0 st.](img/new/1.0-303-steps.png "The 303's steps on SEQ, two ties as one long note")
![The 909 with BD's step 5 held: BD P-LOCK STEP 5 (1/2), TUNE 54 marked as locked, ATTACK 13, DECAY 80, P.DPTH 0.](img/new/1.0-plock.png "A p-lock: the kick's own TUNE on step 5")
![The 909 grid with OH selected; the top line says STEP 3: 50%. The OH P-LOCK STEP 3 knobs: DECAY 97, TUNE 64.](img/new/1.0-probability.png "Probability: STEP 3 at 50%")
![MIX: 909: a meter and a fader for each track, BD to RD, OH selected. The 909 MIX: OH knobs: LEVEL 60, PAN C, REV 0, DLY 0.](img/new/1.0-drum-mixer.png "The 909 mixer, its meters lit by a hit")
![The MIX screen: the output's waveform pumping, COMP -12dB, PUMP 4.0dB, AUDIO LOAD 3%. The MASTER knobs: DRIVE 41, COMP 75%, PUMP 4.0 dB, FILTER OFF.](img/new/1.0-master.png "MASTER: the output level, the pump at work")
![The SONG screen: bar 1 plays P1 on every part, with x4 beside it; bar 2 P2, bar 3 P5, bar 4 END. The REPEAT knob reads x4.](img/new/1.0-song-repeat.png "The song, bar 1 played four times")

### Sequencing
- 303 note entry is new. REC turns the keys into a keyboard, and ties show as one long note. Hold a step and press OCT to move it an octave.
- Hold SAVE and press a white key to copy and paste a whole pattern.
- Song bars can repeat, ×1 to ×8.
- A break step can have its own slice. Hold the step and press black keys 1–8.
- The break's COMPLEXITY now eases ROLL and FILL in gently.

### Sound and mix
- Both kicks have reverb and delay sends.
- The 909 snare has DECAY.
- The master has one-knob COMP and FILTER, and the MASTER page shows the output level.
- The factory reverb is calmer.
- OUTPUT LOUD is for quiet headphones.
- The 808's hats always choke like the 909's. The CHOKE setting is gone.

### MIDI
- Each part has a MIDI channel, in and out, or OFF.
- The tempo readout is steady when following an external clock.

### Feel and fixes
- Knobs no longer miss or double clicks, and small turns are exact.
- Key lights have two brightness levels. A chosen key is bright, an available one dim.
- Saving waits until you stop, so the audio never cuts out.
- B CHANCE works without PHRASE.
- CLEAR PATTERN no longer leaves a bar showing on HOME.
- The keys no longer trigger steps or slices on the MASTER and FX screens.

Projects saved with 0.10 load as they were.

## Earlier versions

<details><summary>0.10.3-beta · 8 October 2026</summary>

- PLAY is green. It uses its green light, and turns red only while recording (REC on). Its glow is green too.

</details>

<details><summary>0.10.2-beta · 8 October 2026</summary>

- The buttons can be read in the dark. The buttons that aren't lit now glow dimly, so their labels can be read on the black FM-1. The KEY LIGHTS setting is now LIGHTS. ON shows the key lights and the glow, KEYS shows the key lights only, and OFF neither. ON is the default, and a saved "on" becomes ON.
- The performance page also reports how deep the interrupts' stack has gone.

</details>

<details><summary>0.10.1-beta · 6 October 2026</summary>

- Turning volume, pan or the sends quickly no longer zippers. Part volume, pan and sends, the master volume and every drum voice's pan now glide over about 10 ms instead of jumping.

</details>

<details><summary>0.10-beta · 6 October 2026</summary>

- This fixes the brightness freeze. Setting BRIGHTNESS low could freeze the FM-1, and it then stayed stuck at the boot screen (dim, no input) even after reinstalling. The setting is gone, a saved value is ignored, and the screen is always at full brightness. If your FM-1 is stuck, install 0.10-beta from the web installer.
- Tonic is stereo. Every part has a PAN on its SENDS page or on MIX > PANS, and so does every 909 voice and 808 track (the last setting on its page). With everything centred it sounds exactly as before.
- The reverb is stereo, and the delay can ping-pong. The ping-pong delay is PING on the FX TAPE page; delay times over one second stay centred.
- TRS MIDI IN takes notes, clock and transport from the TRS jack, the same as over USB.

</details>

<details><summary>0.9-beta · 5 October 2026</summary>

- Over USB, the FM-1 shows up on a computer as a 44.1 kHz audio input ("X0X FM-1"), with no driver. It is resampled to the computer's USB clock, so live monitoring (an AU host, a DAW) doesn't drift or drop out.
- USB MIDI clock and transport are fixed. Clock, Start, Stop and Continue sent over USB were ignored; Tonic now follows a DAW's clock and transport.
- Busy patterns drop out less. Audio renders in 11.6 ms blocks, so a heavy step no longer overruns. This adds 5.8 ms of latency.
- 808 voices stop once their tail is 60 dB under the hit, saving CPU without changing what you hear.
- On the 303, holding a step no longer toggles it; only a tap does. Holding or editing a step follows KEY SOUND like the drum keys, so it's silent while the pattern plays.
- On TB-3PO, the GENERATE and SCALE knobs no longer rewrite the line. They set up the next OCT+ (new line) or OCT- (mutate). The screen marks changed settings with a star.

</details>

<details><summary>0.8-beta · 5 October 2026</summary>

- Fast knob turns count. A quick flick no longer gets lost, because the encoder decoder keeps up with skipped states.
- Tonic has an overload guard. When the FM-1 nears its CPU limit, the 303s drop oversampling and the 808's tails end sooner instead of dropping out. GUARD shows next to the audio load, and the performance page counts how often it engaged.
- The screen tears less. The display runs at 60 MHz, the main area sends only what changed, and both halves change together. Some tearing remains, because the FM-1 has no tearing-sync line.

</details>

<details><summary>0.7-beta · 5 October 2026</summary>

- Knobs accelerate by speed. Turn slowly for single steps, quickly to sweep; a fast half turn covers the whole range.
- GLO > BRIGHTNESS sets the screen's brightness, 1 to 8.
- tools/upload_breaks.py no longer crashes when given more loops than fit, and retries a write the USB link lost.

</details>

<details><summary>0.6-beta · 5 October 2026</summary>

- Knobs and LEDs keep up under load. The key/knob/LED matrix scan now keeps its rhythm while the audio renders. Fast knob turns no longer lose their steps, and the LEDs no longer flicker with the audio load. (Found on the first hardware run.)

</details>

<details><summary>0.5-beta · 5 October 2026</summary>

- Hold HOME and press REC to undo, or PLAY to redo, up to 32 steps. Undo covers sounds, patterns, the song and knob motion, CLEAR PATTERN and FACTORY RESET included. The screen says what was undone.
- GLO > AUTOSAVE is on by default. While stopped, changes save themselves after 4 s of quiet. Saves now write only what changed.
- Hold any button for a second and a help card shows what it does on the current screen, with its combinations.
- After two failed starts, Tonic starts in safe mode with no sound and USB on, so the web installer can always reach it. It used to drop into the chip's update mode, which no installer can see. PLAY tries again.
- After a crash, the next start says so and shows where.
- The web installer can put M-VAVE's stock firmware (FM-1 V15) back.
- The browser version can load your own breaks.

</details>

<details><summary>0.4-beta · 4 October 2026</summary>

- Black drum keys select silently while the pattern plays. They still sound when stopped and with REC on. This is the new GLO > KEY SOUND, STOPPED by default; ALWAYS keeps the old behaviour.
- The 303 lines start empty, like the drums. A fresh FM-1 (or FACTORY RESET) no longer plays two generated lines. OCT+ on TB-3PO writes one. Saved projects are unchanged.
- A delay division longer than the 2 s line (1/2. below 90 BPM, 1/2 below 60) now halves and stays on the beat instead of being cut off the grid.
- GLO > ABOUT shows the real version (every release said 0.1).
- Tonic runs in the browser, at https://charlesvestal.github.io/fm1-x0x/emu/
- The manual's Troubleshooting section is new. It explains how to recover an FM-1 that won't start, from a Mac.

</details>

<details><summary>0.3-beta · 4 October 2026</summary>

- X0X no longer crashes on hardware with the "X0X CRASH" screen soon after start. A divide-by-zero trap fired in the master limiter. The trap is off and the divide is clamped.
- It includes the PERFORMANCE screen and PERF TEST in the GLO menu from 0.2-beta.

</details>

<details><summary>0.2-beta · 4 October 2026</summary>

It still has not run on a real FM-1. This build measures itself, so the first install tells us what the FM-1 can do. Installing is at your own risk; M-VAVE's updater (M-UPGRADE) puts the official firmware back.

Please run the performance test. Open GLO > PERFORMANCE, then SEL > RUN PERF TEST. It plays three built-in patterns for about 15 seconds, puts your project back as it was, and shows a table. A photo of that screen is the most useful thing you can send.

- Install: https://charlesvestal.github.io/fm1-x0x/install/
- Manual: https://charlesvestal.github.io/fm1-x0x/manual/

Changes since 0.1-beta:
- The PERFORMANCE page shows the clock, audio load and peak, dropouts, and each part's share of the CPU. It has RUN PERF TEST.
- A new big-beat factory mix has the break up front, the 909 kick under it, RAT 303s into tape delay, and a pumping master.
- The kick no longer clicks. The 909 kick's attack is back to 9W9's, the pump eases in, and there's a look-ahead limiter.
- The engines are cheaper. Silent parts are skipped, the master is lighter, tanh is faster, and the RAT clipper has no square roots or divides.
- The manual is rewritten in plain sentences, with a Getting started tour.

</details>

<details><summary>0.1-beta · 4 October 2026</summary>

First public build. It has not yet run on a real FM-1, so the first people to install it are the first test. Installing is at your own risk; M-VAVE's updater (M-UPGRADE) puts the official firmware back.

- Install: https://charlesvestal.github.io/fm1-x0x/install/ (Chrome or Edge, the FM-1 on USB), or `python3 tools/fm1_install.py x0x-0.1-beta.fwsc` with the file below.
- Manual: https://charlesvestal.github.io/fm1-x0x/manual/

What's in it:
- A 909 (from 9W9 / ER-99) and an 808 (from 8W8), eleven tracks each
- Two 303s (from schwung-303 / Open303), each with a TB-3PO line generator
- A breakbeat generator (from BB Gen); load your own breaks with `tools/upload_breaks.py`
- 16 patterns, each part on its own pattern; a song mode; recorded knob moves
- Reverb and tape delay sends on every part; a master compressor with kick-keyed pump, a filter and a limiter
- A big-beat factory mix

</details>


wip247 (webapp + docs only): emulator page: Mouse and touch / Keyboard / Saving and Credits moved right under the FM-1 and its bar (Mute, Factory reset); Credits rewritten with only what is used (Luigi Rossi, libpo32, Microtonic, X0X + Felucca, 9W9 for the reverb / delay code only, compressor / filter designs, Melodee / Jangada, fonts); 9W9 drums, TB-3PO, BB Gen, Open303, Bluetooth parts, Groove OS, Roland names removed from the page and MANUAL ch. 16. MANUAL: 64-step patterns (not 16), the 'not tested on a real FM-1 / 909 808 303' status note removed. README: 64 steps, 24 settings. PDFs rebuilt (make_pdfs.py).

wip248 (firmware, screen only): SAVE AS: the 'ALGORITHM: NEW NAME' hint is bigger (FONT_B, FONT_S when it does not fit) and white on the 240 x 240 screen (ui.c fs_editor) and in the band version (FONT_S, white); the SLOT screen's 'TURN ALGORITHM ...' line unchanged. Host build + shot checked; JieLi build NOT run; NOT tried on the FM-1.

wip249 (firmware, screen only): P-LOCK SLIDERS: with a step held, the sliders (MIX, EQ FREQ, and the other slider cells) and the slider's zoom box now show the step's own locked value, so you SEE the slider move while you turn the knob (they drew the knob's own value, so the lock worked blind). ui.c draw_slider_cell and draw_slider_box use pref_shown() (held step's lock, else recorded motion, else the knob). The knob dials already did this. NEW tests/scenarios/tonic_lockslider.x0x passes (shots: slider moves while the step is held, back on release). Host build only; JieLi build NOT run (no new static); NOT tried on the FM-1.

wip250 (firmware): CHAIN FLAGS FOLLOW THE NOTES. Cause of the 'runs away': app_load_preset set seq.chain_on = 1 for EVERY load, also an empty user place (a blank project), and the free-play chain then walks pattern 1 -> 2 -> ... -> 8 while the user edits. NOW: project.c project_chain_tidy() (called by project_preset_unpack, so every load path) drops the CHAINED flag of a pattern 1-8 with no hit; app_load_preset sets seq.chain_on = (flags left > 0): an empty place, a preset with no chain, or one whose flags sit on empty patterns = SONG OFF; a preset with chained patterns that have notes = SONG ON (followed). ui.c chain_after_clear() after FUNC + PLAY (pattern, one track, and the old CLEAR PATTERN action): empty patterns lose their flag, and when the last flag goes (and song mode is off) seq.chain_on = 0. NOT changed: the free-play still goes 1-8 in order when SONG ON (flags only matter for where PLAY starts inside a chain: unchanged); a power-on starts SONG OFF as before. NEW tests/scenarios/tonic_chainflags.x0x (needs the host built with X0X_PRESET_BANK=tests/fixtures/bank_chain; NEW fixture bank) passes; songmode chain_screen copypaste savefx presetknob songpause patterns plock help seqpage pass with the default bank. Docs: MANUAL ch. 3 / 7, cheat sheet card Chains and song, PDFs rebuilt. JieLi build NOT run; NOT tried on the FM-1.

- DONE (wip399) manual: new Features section (en es it pt), 'project slots' stays English, Sound Recipes translated in the contents, web download = the multilingual manual.
