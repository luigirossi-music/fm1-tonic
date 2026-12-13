# J10 (wip1053): 'already on the FM-1, not sent again' + 'Send it again anyway'. (the older text: a MIXED state on the FM-1 (1,2 demos, 3 and 7 used, 9 and 10 used, 4-6 free): the plan, the lights and the slots written. Based on J6b1 + J6b2 (wip1043 / 1044): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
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
shutil.rmtree("/tmp/pre2",ignore_errors=True); os.makedirs("/tmp/pre2")
_fx=open(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp","rb").read()
def named(nm):
    b=bytearray(_fx); b[16:40]=nm.encode().ljust(24,b"\0"); return bytes(b)
open("/tmp/pre2/kitA.tnp","wb").write(named("KitA")); open("/tmp/pre2/kitB.tnp","wb").write(named("KitB"))
SIZE=len(_fx)
shutil.rmtree("/tmp/pre",ignore_errors=True); os.makedirs("/tmp/pre")
for n in ("09_a","09_b","03_c","plain_d","plain_e","02_f"): shutil.copy(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp","/tmp/pre/"+n+".tnp")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
MOCK="""
(function(){
  window.__used = [1,2,4];           // places used on the mocked FM-1
  window.__places = true;
  window.__names = { 4: { name: 'KitA', size: %SIZE% } };
  PB.presetNames = async function(){ return window.__names; };
  navigator.requestMIDIAccess = async function(){ return {}; };
  PB.find = async function(){ return { link:{ lost:false, close(){} }, name:'FM-1 mock' }; };
  PB.presetFilled = async function(){ var m=new Set(); window.__used.forEach(function(n){ m.add(PB.slotOf(n)); }); return { main:m, ext:new Set(), places: window.__places }; };
})();
"""
errs=[]
MOCKX=MOCK.replace("%SIZE%",str(SIZE))
def lightsOf(pg): return pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g')).map(g=>g.querySelector('circle:nth-of-type(2)').getAttribute('fill'))")
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(300)
    pg.evaluate(MOCKX)
    pg.evaluate("""window.__calls=[];
      PB.restorePlace = async function(link, slot, item, onEvent, newExt){
        window.__calls.push({slot:slot, place:PB.placeNo(slot), name:item.name});
        onEvent('progress',100); window.__used.push(PB.placeNo(slot)); return 0; }; 0""")
    pg.set_input_files("#pick",["/tmp/pre2/kitA.tnp","/tmp/pre2/kitB.tnp"]); pg.wait_for_timeout(600)
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    rows=pg.evaluate("EditorPlan.current.rows.map(r=>({n:r.it.name,place:r.place,kind:r.kind}))"); print(json.dumps(rows))
    A=[r for r in rows if r["n"]=="KitA"][0]; B=[r for r in rows if r["n"]=="KitB"][0]
    ck("KitA is already on the FM-1 (place 4)", A["kind"]=="have" and A["place"]==4, rows)
    ck("KitB is new, first empty place 3", B["kind"]=="new" and B["place"]==3, rows)
    t=pg.inner_text("#list")
    ck("list says 'already on the FM-1, in place 4. Not sent again.'", "already on the FM-1, in place 4. Not sent again." in t, t)
    ck("list has the 'Send it again anyway' button", pg.locator("#list button.again").count()==1)
    lt=lightsOf(pg)
    ck("lights: 4 blue (used), 3 green (KitB), no other green", lt[3]=="#4aa8ff" and lt[2]=="#5bd68a" and lt.count("#5bd68a")==1, lt[:6])
    ck("send is on", not pg.eval_on_selector("#send","e=>e.disabled"))
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200)
    d=pg.inner_text("#cf-body")
    ck("dialog: 'Send this preset to the FM-1?'", "Send this preset to the FM-1?" in d, d)
    ck("dialog: '1 preset is already on the FM-1 and will not be sent again.'", "1 preset is already on the FM-1 and will not be sent again." in d, d)
    ck("dialog lists only KitB", "KitB" in d and "KitA" not in d, d)
    pg.click("#cf-send"); pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    calls=pg.evaluate("window.__calls"); print(json.dumps(calls))
    ck("only KitB was written, to place 3 (slot 34)", len(calls)==1 and calls[0]["place"]==3 and calls[0]["slot"]==34, calls)
    # the FM-1 now holds KitB at place 3: after a re-read with its name, both are 'have'
    pg.evaluate("window.__names={4:{name:'KitA',size:SIZE},3:{name:'KitB',size:SIZE}}".replace("SIZE",str(SIZE))); pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    ck("everything there: 'Everything in the list is already on the FM-1. Nothing to send.'", "Everything in the list is already on the FM-1. Nothing to send." in pg.inner_text("#list"), pg.inner_text("#list"))
    ck("send is OFF when nothing is left to send", pg.eval_on_selector("#send","e=>e.disabled"))
    # send it again anyway (KitA): goes to the next empty place
    pg.locator("#list button.again").first.click(); pg.wait_for_timeout(300)
    rows=pg.evaluate("EditorPlan.current.rows.map(r=>({n:r.it.name,place:r.place,kind:r.kind}))"); print(json.dumps(rows))
    A=[r for r in rows if r["n"]=="KitA"][0]
    ck("after 'again': KitA is a new copy in the first empty place (5)", A["kind"]=="new" and A["place"]==5, rows)
    ck("send is on again", not pg.eval_on_selector("#send","e=>e.disabled"))
    # same name but another size = a different preset: not a copy
    pg.evaluate("window.__names={4:{name:'KitA',size:SIZE+8}}".replace("SIZE",str(SIZE))); pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    rows=pg.evaluate("EditorPlan.current.rows.map(r=>({n:r.it.name,place:r.place,kind:r.kind}))")
    ck("same name, other size: not taken for a copy", all(r["kind"]!="have" for r in rows), rows)
    ck("demo note shown when connected", not pg.eval_on_selector("#demonote","e=>e.hidden") and "Places 1 and 2 hold the demo presets" in pg.inner_text("#demonote"))
    pg.eval_on_selector("#disconnect","e=>e.click()"); pg.wait_for_timeout(300)
    ck("demo note hidden when disconnected", pg.eval_on_selector("#demonote","e=>e.hidden"))
    ck("no page error", not errs, errs)
print("FAILS:",fails)
sys.exit(1 if fails else 0)
