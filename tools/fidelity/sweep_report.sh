#!/bin/bash
# sweep_report.sh (wip967): compare every Microtonic export in calib/mt with the FM1 Tonic render in calib/ours.
#     bash tools/fidelity/sweep_report.sh          (inside the unpacked fm1-x0x-main folder)
# Prints the tables and writes calib/report.txt + calib/csv/NN_name.csv. A knob with no file in calib/mt is skipped.
set -e
cd "$(dirname "$0")/../.."
WIN=$(python3 -c "import json;print(json.load(open('calib/presets/manifest.json'))['window'])")
mkdir -p calib/csv; : > calib/report.txt; n=0
for p in calib/presets/*.params; do
  b=$(basename "$p" .params)
  mt=$(ls calib/mt/ 2>/dev/null | grep -i -E "^$b.*\.wav$" | head -n 1 || true)
  [ -z "$mt" ] && continue
  python3 tools/fidelity/sweep_compare.py "calib/mt/$mt" "calib/ours/$b.wav" "$WIN" "$b" --csv "calib/csv/$b.csv" | tee -a calib/report.txt
  echo | tee -a calib/report.txt; n=$((n+1))
done
echo "$n knob(s) compared. Report: $(pwd)/calib/report.txt"
