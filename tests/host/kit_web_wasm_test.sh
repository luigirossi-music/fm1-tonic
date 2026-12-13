#!/bin/sh
# SPDX-License-Identifier: GPL-3.0-only
# J8b1 (wip1048): OPTIONAL check of the kit player as WebAssembly, WITHOUT Emscripten: clang + wasm-ld + wasi-libc (Ubuntu: apt install clang lld wasi-libc)
# and node. Builds web/editor/kit_web.c to build/kit/kit_web.wasm (same sources and flags as web/emu/build.sh, -O2 and -Oz) and runs
# tests/host/kit_web_wasm_test.mjs: the wasm's first bar must equal the native run's. The real site build (J8b2) uses emcc (tools/make_pages.py).
#   sh tests/host/kit_web_test.sh && sh tests/host/kit_web_wasm_test.sh [kit.tnp]
set -e
cd "$(dirname "$0")/../.."
KIT="${1:-kits/classic/909ish.tnp}"
U="firmware/src/dsp/tonic.c firmware/src/dsp/po32/po32_synth.c firmware/src/dsp/drum_tables.c firmware/src/dsp/breaks.c
   firmware/src/dsp/fxbus.c firmware/src/dsp/master.c firmware/src/seq/sequencer.c
   firmware/src/seq/pattern.c firmware/src/seq/motion.c firmware/src/app/engine.c"
EXP=""; for e in kit_buf kit_left kit_right kit_playing kit_pattern kit_step kit_loaded kit_load kit_play kit_stop kit_render; do EXP="$EXP -Wl,--export=$e"; done
for O in -O2 -Oz; do
  # shellcheck disable=SC2086
  clang --target=wasm32-wasi -isystem /usr/include/wasm32-wasi $O -ffp-contract=off -std=gnu99 -Wno-unused-function -Wno-unused-parameter -Wno-unused-variable \
    -DX0X_HOST -DX0X_WEB -D__EMSCRIPTEN__ -Ifirmware/src -Ifirmware/src/dsp -Ibuild/gen -nostdlib -nostartfiles -Wl,--no-entry $EXP -Wl,--gc-sections \
    -Wl,-z,stack-size=1048576 -Wl,-s -o "build/kit/kit_web$O.wasm" web/editor/kit_web.c $U /usr/lib/wasm32-wasi/libc.a
  echo "kit_web$O.wasm: $(wc -c < "build/kit/kit_web$O.wasm") bytes raw, $(gzip -9 -c "build/kit/kit_web$O.wasm" | wc -c) gzip"
done
node tests/host/kit_web_wasm_test.mjs build/kit/kit_web-O2.wasm "$KIT" build/kit/bar1.f32
