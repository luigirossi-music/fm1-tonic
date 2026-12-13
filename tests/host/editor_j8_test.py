# J8b2 (wip1049): PLAY / STOP on the kits of web/editor/index.html, with the REAL kit player (WebAssembly in an AudioWorklet), headless Chromium.
# Run: sh tests/host/kit_web_test.sh && sh tests/host/kit_web_wasm_test.sh   (makes build/kit/kit_web-O2.wasm with clang), then python3 tests/host/editor_j8_test.py [kit_web.wasm]
# (or the emcc one: build/emu/kit_web.wasm after web/emu/build.sh). Needs python playwright + chromium.
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
def NP(b, **k):      # wip1105: the Kits section is hidden on the page now; these tests need it
    pg = b.new_page(**k); pg.add_init_script("window.SHOW_KITS=true"); return pg
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
import os, shutil, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site/emu/")
shutil.rmtree("/tmp/pre",ignore_errors=True); os.makedirs("/tmp/pre")
for n in ("09_a","09_b","03_c","plain_d","plain_e","02_f"): shutil.copy(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp","/tmp/pre/"+n+".tnp")
shutil.copytree(ROOT+"/kits","/tmp/site/kits")
os.makedirs("/tmp/site/kits/test"); shutil.copy(ROOT+"/kits/classic/909ish.tnp","/tmp/site/kits/test/second.tnp")
open("/tmp/site/kits/test/second.json","w").write('{"name":"Second","collection":"Test","author":"x","bpm":125}')
open("/tmp/site/kits/classic/909ish2.json","w").write('{"name":"909ish","collection":"Classic","author":"y","bpm":125}'); shutil.copy(ROOT+"/kits/classic/909ish.tnp","/tmp/site/kits/classic/909ish2.tnp")
assert subprocess.run(["python3",ROOT+"/tools/kits_index.py","/tmp/site/kits"]).returncode==0
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)

WASM=sys.argv[1] if len(sys.argv)>1 else ROOT+"/build/kit/kit_web-O2.wasm"
shutil.copy(WASM,"/tmp/site/emu/kit_web.wasm")
errs=[]; reqs=[]
with sync_playwright() as p:
    b=p.chromium.launch(args=["--autoplay-policy=no-user-gesture-required"]); pg=NP(b, viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.on("console",lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    pg.on("request",lambda r: reqs.append(r.url))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(600)
    ck("three kit buttons and three Play buttons", pg.eval_on_selector_all("#kits button.kit","e=>e.length")==3 and pg.eval_on_selector_all("#kits button.kitplay","e=>e.map(x=>x.textContent)")==["Play"]*3)
    ck("the player is NOT fetched before the first Play (lazy)", not any("kit_web.wasm" in u for u in reqs))
    ck("pressing a kit still adds it (the add button is unchanged)", (pg.click("#kits button.kit >> nth=0") or True) and (pg.wait_for_timeout(600) or True) and pg.evaluate("EditorItems.get().length")==1)
    pg.click("#kits button.kitplay >> nth=0")
    seen=set(); t=0
    while t<6500:
        pg.wait_for_timeout(250); t+=250
        s=pg.evaluate("KitPlayer.state()")
        if s["playing"] and s["pattern"]>=0: seen.add(s["pattern"])
    s=pg.evaluate("KitPlayer.state()")
    ck("the player was fetched once, at the first Play", sum("kit_web.wasm" in u for u in reqs)==1)
    ck("playing the first kit", s["playing"] and s["kit"]=="classic/909ish.tnp", s)
    ck("the worklet renders and the sound is there (peak > 0.1)", s["blocks"]>20 and s["peak"]>0.1, s)
    ck("the patterns run on (a, then b ...): seen "+str(sorted(seen)), 0 in seen and 1 in seen, seen)
    ck("the button says Stop and is lit, the others say Play", pg.eval_on_selector_all("#kits button.kitplay","e=>e.map(x=>x.textContent)")==["Stop","Play","Play"] and pg.eval_on_selector("#kits button.kitplay","e=>e.classList.contains('on')"))
    ck("the status is not left on 'Loading the player...'", "Loading the player" not in pg.inner_text("#status"), pg.inner_text("#status"))
    pg.screenshot(path="/tmp/j8_playing.png")
    pg.click("#kits button.kitplay >> nth=2"); pg.wait_for_timeout(1500)
    s=pg.evaluate("KitPlayer.state()")
    ck("another kit: the first one stops, the new one plays (one at a time)", s["playing"] and s["kit"]=="test/second.tnp" and pg.eval_on_selector_all("#kits button.kitplay","e=>e.map(x=>x.textContent)")==["Play","Play","Stop"], s)
    ck("the wasm was not fetched again", sum("kit_web.wasm" in u for u in reqs)==1)
    pg.click("#kits button.kitplay >> nth=2"); pg.wait_for_timeout(300)
    ck("Stop: the button says Play again", pg.eval_on_selector_all("#kits button.kitplay","e=>e.map(x=>x.textContent)")==["Play"]*3 and not pg.evaluate("KitPlayer.state().playing"))
    pg.wait_for_timeout(2500); b1=pg.evaluate("KitPlayer.state().blocks"); pg.wait_for_timeout(1000); b2=pg.evaluate("KitPlayer.state().blocks")
    ck("after the tail the worklet is idle (no more blocks rendered)", b1==b2, (b1,b2))
    pg.click("#kits button.kitplay >> nth=1"); pg.wait_for_timeout(1500)
    ck("Play again works (after a Stop)", pg.evaluate("KitPlayer.state().playing") and pg.evaluate("KitPlayer.state().peak")>0.1)
    pg.click("#kits button.kitplay >> nth=1"); pg.wait_for_timeout(200)
    # the player cannot be fetched: the message, the button stays Play
    pg3=NP(b, ); pg3.route("**/emu/kit_web.wasm", lambda r: r.fulfill(status=404, body=""))
    pg3.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg3.wait_for_timeout(600)
    pg3.click("#kits button.kitplay >> nth=0"); pg3.wait_for_timeout(1500)
    ck("no player file: 'Could not start the player.' and the button stays Play", "Could not start the player." in pg3.inner_text("#status") and pg3.eval_on_selector("#kits button.kitplay","e=>e.textContent")=="Play", pg3.inner_text("#status"))
    b.close()
real=[e for e in errs if "api.github.com" not in e and "Failed to load resource" not in e and "net::ERR" not in e]
ck("no page error", not real, real)
print("FAILS:",fails); sys.exit(1 if fails else 0)
