#!/bin/bash
# manual_only.sh: new user manual + the PUBLISHED 1.9.5 firmware (no 1.9.6). Makes ~/fm1-tonic-manual-on-1.9.5.zip
#     bash ~/manual_only.sh              (the 6 MANUAL*.md are in ~/Downloads)
#     bash ~/manual_only.sh /some/folder (or in another folder)
set -u
IN="${1:-$HOME/Downloads}"
OUT="$HOME/fm1-tonic-manual-on-1.9.5.zip"
die() { echo "STOP: $*" >&2; exit 1; }
for f in MANUAL MANUAL_es MANUAL_fr MANUAL_it MANUAL_de MANUAL_pt; do
    [ -f "$IN/$f.md" ] || die "no $IN/$f.md (put the 6 manual files there)"
done
# the highest wip zip whose VERSION is 1.9.5 = the last 1.9.5 build
BEST=""
while read -r z; do
    v=$(unzip -p "$z" fm1-x0x-main/VERSION 2>/dev/null | tr -d ' \r\n')
    case "$v" in 1.9.5*) BEST="$z"; break;; esac
done < <(find "$HOME" -maxdepth 5 -type f -name 'fm1-*wip[0-9]*.zip' -not -path "$HOME/.*" -printf '%p\n' 2>/dev/null |
         sed -E 's/^(.*wip([0-9]+).*)$/\2 \1/' | sort -k1,1nr | cut -d' ' -f2-)
[ -n "$BEST" ] || die "no zip with firmware 1.9.5 found in your home folder"
echo "1.9.5 firmware from: $BEST"
T=$(mktemp -d)
unzip -q "$BEST" -d "$T" || die "unzip failed"
D="$T/fm1-x0x-main/docs"
[ -d "$D" ] || die "no docs folder in that zip"
cp "$IN/MANUAL.md" "$D/MANUAL.md"
for l in es fr it de pt; do cp "$IN/MANUAL_$l.md" "$D/MANUAL.$l.md"; done
echo 1.9.5.6 > "$D/MANUAL_VERSION"
rm -f "$OUT"
( cd "$T" && zip -q -r "$OUT" fm1-x0x-main ) || die "zip failed"
rm -rf "$T"
echo "Made: $OUT   (firmware $(basename "$BEST" .zip) + manual 1.9.5.6)"
echo "Next:  bash ~/tonic_site.sh $OUT"
