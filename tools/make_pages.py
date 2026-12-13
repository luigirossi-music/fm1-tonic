#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-3.0-only
"""Make the Tonic site for GitHub Pages (https://luigirossi-music.github.io/fm1-tonic/):

  index.html                  only a redirect to emu/ (the emulator page is the front door; wip1102)
  emu/                        Tonic in the browser (web/emu: build/emu, from web/emu/build.sh), with the screen reader
                              (words.js, words/ below, and fm1-reader's voice in emu/reader/)
  editor/index.html           the editor page (web/editor/index.html, wip1035: a shell for now; loads ../emu/fm1tools.js). NOT on the hub card yet.
  firmware/x0x-VERSION.fwsc   the package the emulator page installs; also the download
  version.json, fm1check.js   the newest version and the version check pop-up (web/fm1check.js), included by both pages above
  emu/kofi.js                 the Buy me a coffee pop-up (web/kofi.js, wip1120): copied to build/emu by web/emu/build.sh, loaded by both pages

  tools/make_pages.py build/x0x-0.1-beta.fwsc 0.1-beta OUT_DIR

The package must be a release build (./build.sh --release X.Y): its identity, FM-1_77XXYYZZ (FM-1_9XXYYZZ up to 1.4, FM-1_9XY up to 0.9), is
what the installer checks the download against and what the FM-1 reports after the install."""
import html
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SRC / "web"))
from make_site import product_of, strip_module  # noqa: E402  (Felucca's: the package format)

REPO = "https://github.com/luigirossi-music/fm1-tonic"

LANDING = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>FM1 Tonic for the FM-1</title>
<meta http-equiv="refresh" content="0; url=emu/">
<link rel="canonical" href="emu/">
<script>location.replace("emu/" + location.search + location.hash);</script>
</head>
<body>
<p><a href="emu/">FM1 Tonic</a></p>
</body>
</html>
"""

def main(pkg, version, out):
    pkg, out = Path(pkg), Path(out)
    raw = pkg.read_bytes()
    product = product_of(raw)
    if not re.fullmatch(r"FM-1_(9(\d\d|\d{6})|77\d{6})", product) or product == "FM-1_900":
        raise SystemExit(f"{pkg}: identity {product!r}: make a release build (./build.sh --release X.Y)")
    if b"FELUCCA-LOADER-1" not in raw:
        raise SystemExit(f"{pkg}: no update loader in it")
    name = f"fm1-tonic-{re.sub(r'[^A-Za-z0-9.-]', '-', version)}.fwsc"
    if out.exists():
        shutil.rmtree(out)
    for d in ("firmware", "editor"):
        (out / d).mkdir(parents=True)
    shutil.copy(pkg, out / "firmware" / name)
    # the installer code (fm1pkg + fm1ota: Updater, productOf) goes into the emulator page below; there is no separate install page any more (wip1111)
    ota_lib = strip_module((SRC / "web" / "fm1pkg.js").read_text(encoding="utf-8")) + "\n" + \
        strip_module((SRC / "web" / "fm1ota.js").read_text(encoding="utf-8"))
    # the editor page (wip1035): self-contained except fm1tools.js, which the emulator copy in emu/ provides
    shutil.copy(SRC / "web" / "editor" / "index.html", out / "editor" / "index.html")
    # the kit bank (wip1046): the kits are checked (tools/kits_index.py rewrites kits/index.json) and copied beside editor/; the editor reads ../kits/index.json
    subprocess.run([sys.executable, str(SRC / "tools" / "kits_index.py"), str(SRC / "kits")], check=True)
    shutil.copytree(SRC / "kits", out / "kits", dirs_exist_ok=True)
    # the packs (wip1070): checked (tools/packs_index.py rewrites packs/index.json) and copied beside editor/; the editor reads ../packs/index.json
    subprocess.run([sys.executable, str(SRC / "tools" / "packs_index.py"), str(SRC / "packs")], check=True)
    shutil.copytree(SRC / "packs", out / "packs", dirs_exist_ok=True)
    # the landing page
    (out / "index.html").write_text(LANDING, encoding="utf-8")
    emu = SRC / "build" / "emu"
    if not (emu / "x0x.wasm").exists():
        raise SystemExit("no build/emu/x0x.wasm: run web/emu/build.sh (needs Emscripten)")
    shutil.copytree(emu, out / "emu")
    if not (emu / "kit_web.wasm").exists():   # wip1049: the editor's kit player (web/emu/build.sh makes it; its failure only warns there)
        print("WARNING: no build/emu/kit_web.wasm: the editor's kit Play buttons will not work on this site")
    # the emulator page is the webapp: it carries the installer (Put FM1 Tonic on your FM-1)
    ep = out / "emu" / "index.html"
    page = ep.read_text(encoding="utf-8")
    emeta = json.dumps({"version": version, "product": product, "pkg": "../firmware/" + name})
    if page.count("/*LIB*/") != 1 or page.count("/*META*/null/*END*/") != 1:
        raise SystemExit("web/emu/index.html must contain /*LIB*/ and /*META*/null/*END*/ once")
    ep.write_text(page.replace("/*LIB*/", ota_lib).replace("/*META*/null/*END*/", emeta), encoding="utf-8")
    # old address /install/ (bookmarks, old scripts that check build/pages/install, wip1114): a small page that sends on to the emulator page
    (out / "install").mkdir()
    (out / "install" / "index.html").write_text(
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>FM1 Tonic</title>\n'
        '<meta http-equiv="refresh" content="0; url=../emu/">\n</head>\n<body>\n<main>\n'
        '<p>The installer is now on the <a href="../emu/">emulator page</a>.</p>\n</main>\n</body>\n</html>\n', encoding="utf-8")
    # the screen reader's words files (fm1-reader): every one ever made, for the devices that point at them
    shutil.copytree(SRC / "web" / "words", out / "words")
    (out / "reader").mkdir()                     # (the screen reader's first test address: moved)
    (out / "reader" / "index.html").write_text(
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>Screen reader · FM1 Tonic</title>\n'
        '<meta http-equiv="refresh" content="0; url=https://charlesvestal.github.io/fm1-reader/">\n</head>\n<body>\n<main>\n'
        '<h1>The screen reader has moved</h1>\n<p>It is now at <a href="https://charlesvestal.github.io/fm1-reader/">'
        'charlesvestal.github.io/fm1-reader</a>.</p>\n</main>\n</body>\n</html>\n', encoding="utf-8")
    # the version check (web/fm1check.js): version.json = the newest version; the script goes into every page (relative path)
    (out / "version.json").write_text(json.dumps({"version": version, "product": product}), encoding="utf-8")
    shutil.copy(SRC / "web" / "fm1check.js", out / "fm1check.js")
    for rel in ("editor/index.html", "emu/index.html"):
        pf = out / rel
        t = pf.read_text(encoding="utf-8")
        tag = '<script src="' + "../" * rel.count("/") + 'fm1check.js"></script>\n'
        if t.count("</body>") < 1:
            raise SystemExit(f"{rel}: no </body> to put the version check before")
        i = t.rindex("</body>")
        pf.write_text(t[:i] + tag + t[i:], encoding="utf-8")
    (out / ".nojekyll").write_text("")
    print(f"site: {out}: index.html (redirect), emu/ ({product}), editor/, firmware/{name} ({len(raw)} B)")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:4])
