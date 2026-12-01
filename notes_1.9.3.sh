#!/bin/bash
# notes_1.9.3.sh: put the What's new + Future updates text on the EXISTING GitHub release v1.9.3 (the page the hub's
# "What's new" link opens). It changes only the text: no new release, no new tag, the firmware file is not touched.
#     bash ~/fm1-x0x-main/notes_1.9.3.sh
set -u
OWNER="luigirossi-music"; REPO="fm1-tonic"
D="$(cd "$(dirname "$0")" && pwd)"
N="$(mktemp)"
python3 "$D/tools/release_notes.py" 1.9.3 --skip-future "Old skins will be removed" -o "$N" || { echo "STOP: could not make the notes"; exit 1; }
gh release edit v1.9.3 -R "$OWNER/$REPO" --notes-file "$N" || { echo "STOP: gh failed (not logged in? run: gh auth login)"; exit 1; }
rm -f "$N"
echo "DONE: https://github.com/$OWNER/$REPO/releases/tag/v1.9.3 now has the notes (reload the page)."
