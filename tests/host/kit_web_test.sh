#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# J8b1 (wip1048): test of the kit player web/editor/kit_web.c on the host (plain gcc, no browser, no emcc). Needs gcc and python3-numpy.
#   sh tests/host/kit_web_test.sh [kit.tnp]      (default kits/classic/909ish.tnp)
# 1. builds tests/host: the player + the engine's 10 files (the same list and flags as web/emu/build.sh), runs kit_web_test.c
# 2. renders the first bar with tools/fidelity/pattern_render (the Tonic voices alone, no FX / master) and compares it with the player's first bar
set -e
cd "$(dirname "$0")/../.."
KIT="${1:-kits/classic/909ish.tnp}"
mkdir -p build/gen build/kit
[ -f build/gen/x0x_drum_tables.h ] || python3 tools/gen_drum_tables.py build/gen/x0x_drum_tables.h >/dev/null
U="firmware/src/dsp/tonic.c firmware/src/dsp/po32/po32_synth.c firmware/src/dsp/drum_tables.c firmware/src/dsp/breaks.c
   firmware/src/dsp/fxbus.c firmware/src/dsp/master.c firmware/src/seq/sequencer.c
   firmware/src/seq/pattern.c firmware/src/seq/motion.c firmware/src/app/engine.c"
F="-O2 -ffp-contract=off -std=gnu99 -Wall -Wno-unused-function -Wno-unused-parameter -Wno-unused-variable -DX0X_HOST -DX0X_WEB -Ifirmware/src -Ifirmware/src/dsp -Ibuild/gen"
# shellcheck disable=SC2086
gcc $F -o build/kit/kit_web_test tests/host/kit_web_test.c web/editor/kit_web.c $U -lm
# shellcheck disable=SC2086
gcc -O2 -ffp-contract=off -std=gnu99 -Ifirmware/src -Ifirmware/src/dsp -Ibuild/gen -o build/kit/pattern_render tools/fidelity/pattern_render.c firmware/src/dsp/tonic.c firmware/src/dsp/po32/po32_synth.c firmware/src/dsp/drum_tables.c -lm
./build/kit/kit_web_test "$KIT" build/kit
./build/kit/pattern_render "$KIT" build/kit/ref.wav 0.5 >/dev/null
python3 tests/host/kit_web_compare.py build/kit/bar1.f32 build/kit/ref.wav "$KIT"
