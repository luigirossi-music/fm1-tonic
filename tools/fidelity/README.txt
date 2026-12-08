
Session 5 (wip967): SWEEP CALIBRATION against Microtonic exports (plan: HANDOFF_967.md).
sweep_gen.py - 21 .mtpreset sweeps (one knob over the 8 drums, patterns a..h chained, one hit each) + .params for the host renderer.
tests/host/sweep_render.c - one hit of each drum with the Tonic engine -> 8 windows of 6 s (same layout as the Microtonic chain export).
sweep_compare.py REF.wav OURS.wav 6 [name] [--csv f] - per drum peak / loudness / t40 / centroid / pitch, Microtonic vs FM1 Tonic.
sweep_make.sh, sweep_report.sh - the two commands (need python3-numpy and gcc); work folder calib/ (calib/mt = Microtonic exports, NN_name.wav).
Mix in a .mtpreset: 100 = oscillator only, 0 = noise only.

Session wip992 (batch 11): sweep 48_eq40_features = 8 drums, all EQ +40 dB @ 426 Hz, drum k = baseline + one feature of preset 08 voice 8 (see HANDOFF_992.md).
  sweep_gen.py: ACCENT_DRUMS = accented hit on chosen drums only (manifest 'accent_drums'); sweep_render takes 'v1,v2,..,v8' as 4th argument (0 = normal hit); sweep_make.sh passes it.
