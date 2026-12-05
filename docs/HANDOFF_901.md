# FM1 Tonic: handoff 901 (5 Dec 2026) - FIRMWARE 1.9.7, JOB 6 DONE: COPY ONE TRACK'S PATTERN (not tried on the FM-1, not published). NUMBERING RULE: next is 902. Upload this file + fm1-tonic-wip901.zip (everything in 900 and before still holds).
HIS REQUEST (5 Dec): copy the pattern of a specific track: accent + track 1-8 + pattern; it blinks like the pattern copy and says PRESS PATTERN TO PASTE.
DONE 901 (ui.c):
 - Gesture: FUNC + ACCENT held + a track key (black 1-8) held + a white key = that track of that pattern is the copy (msg "T3 P5 COPIED"). Either order works (track key first, or FUNC + ACCENT first). The track key is silent and does not mute in that state. FUNC is needed (ACCENT alone + keys already edits steps / accents).
 - ui.cptk (0 = whole pattern, n = track n) beside ui.clip; tn_copy and the FUNC + ACCENT + white key pattern pick reset it to 0. tn_trk_pat_copy() starts the COPY-PASTE MODE (cpm 3, blink, footer PRESS PATTERN TO PASTE).
 - tn_paste(): cptk > 0 -> copy_track_pat(dst, src, v): hit / vacc / vfill, late offsets, note, motion + chance lanes of that track only; the other tracks and the groove stay. Msg "T3 P5 PASTED TO P7". FUNC + FILL paste of a track copy: no PASTE PATTERN? question.
 - Test: tests/scenarios/track_pattern_copy.x0x (both key orders); tonic_copypaste, patterns, alter_audition, tonic_autodel still pass.
 - docs/NEW.md 1.9.7: sixth item. Not in the manual yet.
STILL OPEN: manual in 6 languages (bar, speed, diamond, ALTR, ALTER audition, track copy), checks (JieLi RAM: bash ~/tonic_site.sh), publish 1.9.7: bash ~/tonic.sh ~/Desktop/fm1-tonic-wip901.zip ; bash ~/tonic_site.sh ; bash ~/fm1-x0x-main/github_publish.sh "1.9.7"
