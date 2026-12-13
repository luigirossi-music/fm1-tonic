# J6b1 (wip1043) + J6b2 (wip1044, the check after sending): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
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
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
MOCK="""
(function(){
  window.__used = [1,2,9,30];           // places used on the mocked FM-1
  window.__places = true;
  navigator.requestMIDIAccess = async function(){ return {}; };
  PB.find = async function(){ return { link:{ lost:false, close(){} }, name:'FM-1 mock' }; };
  PB.presetFilled = async function(){ var m=new Set(); window.__used.forEach(function(n){ m.add(PB.slotOf(n)); }); return { main:m, ext:new Set(), places: window.__places }; };
})();
"""
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.on("console",lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(300)
    pg.evaluate(MOCK)
    pg.evaluate("""window.__calls=[]; window.__fail=0; window.__rc=0; window.__lost=false;
      PB.restorePlace = async function(link, slot, item, onEvent, newExt){
        window.__calls.push({slot:slot, place:PB.placeNo(slot), name:item.name, newExt:newExt});
        onEvent('progress',50); await new Promise(r=>setTimeout(r,250)); onEvent('progress',100);
        if (window.__fail && window.__calls.length===window.__fail) return window.__rc;
        window.__used.push(PB.placeNo(slot)); return 0; }; 0""")
    pg.set_input_files("#pick",[f"/tmp/pre/{n}" for n in ["09_a.tnp","03_c.tnp","plain_d.tnp"]]); pg.wait_for_timeout(600)
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200)
    ck("dialog Send is on", not pg.eval_on_selector("#cf-send","e=>e.disabled"))
    pg.click("#cf-send"); pg.wait_for_timeout(100)
    ck("dialog closed", not pg.evaluate("document.getElementById('confirm').open"))
    ck("buttons locked while sending", pg.eval_on_selector("#clear","e=>e.disabled") and pg.eval_on_selector("#connect","e=>e.disabled"))
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    calls=pg.evaluate("window.__calls")
    print(json.dumps(calls))
    ck("3 calls in place order", [c["place"] for c in calls]==[3,4,5] , calls)
    ck("slot numbers right (place 3 = slot 34, 4 = 35, 5 = 36)", [c["slot"] for c in calls]==[34,35,36])
    ck("newExt passed (places on this firmware)", all(c["newExt"] is True for c in calls))
    ck("status 'Sent 3 presets'", "Sent 3 presets into places 3, 4, 5." in pg.inner_text("#status"), pg.inner_text("#status"))
    ck("bar hidden again", pg.eval_on_selector("#bar","e=>e.hidden"))
    ck("buttons free again", not pg.eval_on_selector("#connect","e=>e.disabled") and not pg.eval_on_selector("#pick","e=>e.disabled"))
    ck("places read again: now 7 used (1,2,9,30 + 3 sent)", pg.evaluate("EditorFM1.filled.main.size")==7, pg.evaluate("EditorFM1.filled.main.size"))
    ck("plan now asks for 3,4,5 again as in use -> moved to empty (no overwrite)", pg.evaluate("EditorPlan.current.rows.every(r=>r.kind==='new')"))
    # failure at the 2nd place: PLAYING (10)
    pg.evaluate("window.__calls=[]; window.__used=[1,2,9,30]; window.__fail=2; window.__rc=10;")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200); pg.click("#cf-send")
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    t=pg.inner_text("#status")
    ck("stops at the first failure (2 calls only)", pg.evaluate("window.__calls.length")==2)
    ck("message: playing, press STOP, 1 written before", "was not written" in t and "press STOP on the FM-1 first" in t and "1 place was written before" in t, t)
    ck("status is an error box", "err" in pg.get_attribute("#statusBox","class"))
    ck("the written place is lit blue after the re-read", pg.evaluate("EditorFM1.filled.main.has(PB.slotOf(3))"))
    # unknown error code + a thrown message
    pg.evaluate("window.__calls=[]; window.__used=[1,2,9,30]; window.__fail=1; window.__rc=77;")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200); pg.click("#cf-send")
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    ck("unknown code shown as 'error 77'", "error 77" in pg.inner_text("#status"), pg.inner_text("#status"))
    pg.evaluate("""window.__calls=[]; window.__used=[1,2,9,30]; window.__fail=0;
      PB.restorePlace = async function(){ throw new Error('The FM-1 was disconnected. The slot may be empty now: send the preset again.'); }; 0""")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200); pg.click("#cf-send")
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    ck("thrown message shown", "The slot may be empty now" in pg.inner_text("#status"), pg.inner_text("#status"))
    # J6b2: the FM-1 says 0 (stored) but the place does not show up -> 'did not show up right'
    pg.evaluate("""window.__calls=[]; window.__used=[1,2,9,30];
      PB.restorePlace = async function(link, slot, item, onEvent){ window.__calls.push(PB.placeNo(slot)); if (PB.placeNo(slot)!==4) window.__used.push(PB.placeNo(slot)); return 0; }; 0""")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200); pg.click("#cf-send")
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    t=pg.inner_text("#status")
    ck("check: place 4 missing is named", "Sent, but place 4 did not show up right" in t, t)
    ck("check: error box", "err" in pg.get_attribute("#statusBox","class"))
    # second spot expected but missing: item.ext set, FM-1 has no ext for it
    pg.evaluate("""window.__calls=[]; window.__used=[1,2,9,30];
      EditorItems.get().forEach(function(it,i){ if(i===0) it.ext=new Uint8Array(30); });
      PB.restorePlace = async function(link, slot){ window.__used.push(PB.placeNo(slot)); return 0; }; 0""")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200); pg.click("#cf-send")
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    ck("check: song and notes part missing is caught", "did not show up right" in pg.inner_text("#status"), pg.inner_text("#status"))
    # reread fails after a good send -> 'could not be read again'
    pg.evaluate("""window.__used=[1,2,9,30]; EditorItems.get().forEach(function(it){ delete it.ext; });
      var orig=PB.presetFilled; window.__orig=orig; var n=0;
      PB.restorePlace = async function(link, slot){ window.__used.push(PB.placeNo(slot)); return 0; };
      PB.presetFilled = async function(l){ if(window.__break) throw new Error('x'); return orig(l); }; 0""")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200)
    pg.evaluate("window.__break=true"); pg.click("#cf-send")
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    ck("check: read-again failure says so", "could not be read again" in pg.inner_text("#status"), pg.inner_text("#status"))
    pg.evaluate("window.__break=false")
    # no empty place: Send stays off
    pg.evaluate("window.__used=Array.from({length:29},(_,i)=>i+1)")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200)
    ck("no place for some: dialog Send is off", pg.eval_on_selector("#cf-send","e=>e.disabled"))
    pg.keyboard.press("Escape")
    b.close()
real=[e for e in errs if "api.github.com" not in e and "Failed to load resource" not in e and "net::ERR" not in e]
ck("no page error", not real, real)
print("FAILS:",fails); sys.exit(1 if fails else 0)
