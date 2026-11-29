#!/bin/bash
# publish.sh: ONE command to publish everything: the newest FM1 Tonic zip is unpacked, the firmware + the emulator + the website
# (install page, manual in 6 languages, What's new, Future updates, cheat sheet) are built, and then github_publish.sh sends the source,
# the website and the firmware release, and checks the version the hub will read.
#     bash ~/publish.sh                  (message = "FM1 Tonic <version>")
#     bash ~/publish.sh "what changed"
# First time only:  cp ~/Downloads/publish.sh ~/publish.sh      (like tonic.sh)
# No Ctrl+C needed: it does not start a local site. Needs the same things as tonic_site.sh and github_publish.sh (emsdk, git, gh).
set -u

TDIR="$HOME/fm1-x0x-main"
STAMP="$HOME/.tonic_last_zip"           # the same file as tonic.sh

die() { echo "ERROR: $*" >&2; exit 1; }

[ -f "$HOME/emsdk/emsdk_env.sh" ] || die "emscripten not found in ~/emsdk (START_LINUX.txt, block C)"

# 1. which zip: the one you named, else the highest wip number anywhere in your home folder
MSG="${1:-}"; ZIP=""
if [ -z "$ZIP" ]; then   # search the whole home folder (Desktop, Downloads, anywhere) and the current folder; highest wip number wins, then newest
    ZIP=$(find "$HOME" "$PWD" -maxdepth 5 \( -name '.*' -o -path "$TDIR" -o -path "$HOME/emsdk" \) -prune -o \
          -type f -name 'fm1-*wip[0-9]*.zip' -printf '%T@ %p\n' 2>/dev/null |
          sed -E 's/^([0-9.]+) (.*wip([0-9]+).*)$/\3 \1 \2/' | sort -k1,1n -k2,2n | tail -n 1 | cut -d' ' -f3-)
fi
[ -n "$ZIP" ] && echo "Zip: $ZIP"

# 2. stop the site of the last run


# 3. unpack only if it is a new or changed zip
SIG=""
if [ -n "$ZIP" ] && [ -f "$ZIP" ]; then
    SIG="$ZIP $(stat -c %Y "$ZIP") $(stat -c %s "$ZIP")"
    if [ ! -d "$TDIR" ] || [ "$(cat "$STAMP" 2>/dev/null)" != "$SIG" ]; then
        echo "Unpacking $(basename "$ZIP") ..."
        rm -rf "$TDIR"
        unzip -q "$ZIP" -d "$HOME" || die "unzip failed"
        echo "$SIG" > "$STAMP"
    else
        echo "Using $(basename "$ZIP") (already unpacked)"
    fi
elif [ -d "$TDIR" ]; then
    echo "No zip found: using the firmware already in ~/fm1-x0x-main"
    SIG="folder $(stat -c %Y "$TDIR/VERSION" 2>/dev/null)"
else
    die "no fm1-*wip<number>.zip found in your home folder and no ~/fm1-x0x-main"
fi
cd "$TDIR" || die "cannot enter $TDIR"
[ -f tools/make_pages.py ] && [ -f web/emu/build.sh ] || die "the zip does not look right (no tools/make_pages.py)"

# 4. build (skipped when this zip was already built for the site)
REL="$(tr -d ' \r\n' < VERSION)"      # wip433: version 1.0 = no "-beta" any more
PKG="build/fm1-tonic-$REL.fwsc"
MARK="build/.site_built"
if [ -f "$PKG" ] && [ -d build/pages/install ] && [ "$(cat "$MARK" 2>/dev/null)" = "$SIG" ]; then
    echo "Site already built for this zip (delete build/.site_built to force a rebuild)"
else
    export EMSDK_QUIET=1
    set +u
    # shellcheck disable=SC1091
    source "$HOME/emsdk/emsdk_env.sh" >/dev/null 2>&1 || die "could not load emsdk"
    set -u
    LOG=$(mktemp)
    run() {  # run "what" command...   shows the end of the log on a failure
        local what="$1"; shift
        echo "$what ..."
        if ! "$@" >"$LOG" 2>&1; then
            echo "FAILED: $what. Last lines:"
            tail -n 25 "$LOG"
            echo "Full log: $LOG   (send me the lines above)"
            exit 1
        fi
    }
    run "Building the emulator" sh web/emu/build.sh
    run "Building the firmware $REL" sh ./build.sh --release "$REL"
    [ -f "$PKG" ] || die "the build did not make $PKG"
    run "Making the website" python3 tools/make_pages.py "$PKG" "$REL" build/pages
    echo "$SIG" > "$MARK"
fi
[ -d build/pages/install ] || die "no build/pages/install"


[ -d build/pages/install ] || die "no build/pages/install"
echo
echo "== Built $REL. Now publishing."
bash "$TDIR/github_publish.sh" "${MSG:-FM1 Tonic $REL}"
