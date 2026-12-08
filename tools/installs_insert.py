#!/usr/bin/env python3
# installs_insert.py PAGE.html : (1) puts the live "installs" count INSIDE the Install button of the emulator page,
# (4) every install that really starts adds one to the counter (also at GitHub); (2) keeps the install log short (it grew 1000+ lines), (3) the Install question knows when a backup was made.
# (small second line under "Install"). Safe to run twice: it replaces its own block, and takes away older versions of it.
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
PLAIN = '<button id="flash-go" type="button" class="primary" disabled>Install</button>'
BLOCK = (
 '<!--inst--><button id="flash-go" type="button" class="primary" disabled style="font-size:1.4rem;line-height:1.15">Install'
 '<small id="instp" hidden style="display:flex;width:fit-content;align-items:center;gap:.4em;margin:.45em auto 0;padding:.18em .75em;border-radius:999px;background:rgba(255,255,255,.38);box-shadow:inset 0 0 0 1px rgba(0,0,0,.14);font-size:.76rem;font-weight:600;line-height:1.3;white-space:nowrap">'
 '<svg width="11" height="11" viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 2v8M4.5 6.8 8 10.3l3.5-3.5M3 13.5h10"/></svg>'
 '<span><b id="instn" style="font-weight:800"></b> installs</span></small></button>'
 '<script>(function(){var N=null,sent=0;function show(){if(N>0){document.getElementById("instn").textContent=N.toLocaleString("en");document.getElementById("instp").hidden=false}}'
 'try{fetch("https://api.github.com/repos/luigirossi-music/fm1-tonic/releases?per_page=100")'
 '.then(function(r){return r.ok?r.json():null}).then(function(j){if(!j||!j.length)return;var n=0;'
 'j.forEach(function(r){(r.assets||[]).forEach(function(a){n+=a.download_count||0})});N=n+sent;show()})'
 '.catch(function(){})}catch(e){}'
 'window.fm1Counted=function(pkg){if(window.fm1CountedOnce)return;window.fm1CountedOnce=1;try{var f=String(pkg||"").split("/").pop();'
 'if(f)fetch("https://github.com/luigirossi-music/fm1-tonic/releases/latest/download/"+f,{mode:"no-cors",cache:"no-store"}).catch(function(){})}catch(e){}'
 'sent=1;if(N!==null){N+=1;show()}};})();</script><!--/inst-->'
)
def gone(m):
    return PLAIN if 'id="flash-go"' in m.group(0) else ""
s = re.sub(r"\s*<!--inst-->.*?<!--/inst-->", lambda m: (("\n    " + PLAIN) if 'id="flash-go"' in m.group(0) else ""), s, flags=re.S)
if s.count(PLAIN) != 1:
    sys.exit("STOP: the Install button line was not found exactly once")
s = s.replace(PLAIN, BLOCK, 1)
# the small fixes: each is an exact replacement; skipped if already done; a warning (not a stop) if the page has other code
FIXES = [
 ('log keeps 30 lines',
  'const flog = (txt) => { const l = $f("flash-log"); l.hidden = false; l.textContent += txt + "\\n"; };',
  'const flog = (txt) => { const l = $f("flash-log"); l.hidden = false; const a = (l.textContent + txt + "\\n").split("\\n"); l.textContent = a.slice(-31).join("\\n"); };   // last 30 lines only: the page never grows'),
 ('no progress lines in the log',
  '      flog(`${k} ${a ?? ""}`);\n',
  '      if (k !== "verify" && k !== "write") flog(`${k} ${a ?? ""}`);   // verify / write come 1000+ times: the status line shows them in place\n'),
 ('log box scrolls',
  '.flash pre { color: var(--muted); font-size: .8rem; white-space: pre-wrap; margin: .4rem 0 0; }',
  '.flash pre { color: var(--muted); font-size: .8rem; white-space: pre-wrap; margin: .4rem 0 0; max-height: 9rem; overflow: auto; }'),
 ('popup text can hide',
  '<p>The firmware update <b>deletes your presets</b>. If you came here just to update and you already use FM1 Tonic on your FM-1,\n    press <b>Back Up my Projects</b> first, then Install.</p>',
  '<p>The firmware update <b>deletes your presets</b>.<span id="sure-ask"> If you came here just to update and you already use FM1 Tonic on your FM-1,\n    press <b>Back Up my Projects</b> first, then Install.</span></p>'),
 ('popup after a backup',
  '$f("flash-go").addEventListener("click", () => { if (sure.showModal)',
  '$f("flash-go").addEventListener("click", () => { const done = !!window.fm1BackupDone; $f("sure-backup").hidden = done; $f("sure-ask").hidden = done; $f("sure-install").textContent = done ? "Install" : "Install anyway"; $f("sure-install").classList.toggle("primary", done); if (sure.showModal)'),
 ('count one when an install starts',
  '      if (k === "start") fsay("Starting.");',
  '      if (k === "start") { fsay("Starting."); try { if (window.fm1Counted) window.fm1Counted(FLASH_META.pkg); } catch (e) {} }   // one more install in the counter (the release file is asked for once, so GitHub counts it too)'),
 ('backup remembered',
  '    pbkDone = true;\n    $("clr-go").disabled = false;',
  '    pbkDone = true; window.fm1BackupDone = true;   // the Install question knows a backup was made\n    $("clr-go").disabled = false;'),
]
for name, old, new in FIXES:
    if new in s: print("already there:", name)
    elif s.count(old) == 1: s = s.replace(old, new, 1); print("done:", name)
    else: print("WARNING: not changed (the page has other code here):", name)
open(p, "w", encoding="utf-8").write(s)
print("page changes written")
