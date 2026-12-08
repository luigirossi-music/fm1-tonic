#!/bin/bash
# sweep_make.sh (wip967): make the Microtonic sweep presets AND the FM1 Tonic renders of them. ONE command, run it from anywhere:
#     bash tools/fidelity/sweep_make.sh            (inside the unpacked fm1-x0x-main folder)
# Writes  calib/presets/NN_name.mtpreset  (load these in Microtonic)  and  calib/ours/NN_name.wav  (what FM1 Tonic plays).
set -e
cd "$(dirname "$0")/../.."
python3 -c "import numpy" 2>/dev/null || { echo "numpy is missing: run   sudo apt install python3-numpy   then this again"; exit 1; }
command -v gcc >/dev/null || { echo "gcc is missing: run   sudo apt install build-essential   then this again"; exit 1; }
mkdir -p calib/ours calib/mt
python3 tools/fidelity/sweep_gen.py calib/presets
gcc -O2 -I firmware/src -o calib/sweep_render tests/host/sweep_render.c firmware/src/dsp/tonic.c firmware/src/dsp/po32/po32_synth.c -lm
WIN=$(python3 -c "import json;print(json.load(open('calib/presets/manifest.json'))['window'])")
for p in calib/presets/*.params; do b=$(basename "$p" .params); V=$(python3 -c "import json;m=json.load(open('calib/presets/manifest.json'))['presets']['$b'];a=m.get('accent_drums') or [];print(127 if m.get('accent') else (','.join('127' if i in a else '0' for i in range(8)) if a else ''))"); ./calib/sweep_render "$p" "calib/ours/$b.wav" "$WIN" $V >/dev/null; done
echo "Done. Presets for Microtonic: $(pwd)/calib/presets   (export each one into $(pwd)/calib/mt, same name, .wav)"
