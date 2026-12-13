# J9c (wip1052): a MIXED state on the FM-1 (1,2 demos, 3 and 7 used, 9 and 10 used, 4-6 free): the plan, the lights and the slots written. Based on J6b1 + J6b2 (wip1043 / 1044): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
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
  window.__used = [1,2,3,7,9,10];           // places used on the mocked FM-1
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
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(300)
    pg.evaluate(MOCK)
    pg.evaluate("""window.__calls=[];
      PB.restorePlace = async function(link, slot, item, onEvent, newExt){
        window.__calls.push({slot:slot, place:PB.placeNo(slot), name:item.name});
        onEvent('progress',100); window.__used.push(PB.placeNo(slot)); return 0; }; 0""")
    pg.set_input_files("#pick",[f"/tmp/pre/{n}" for n in ["plain_d.tnp","plain_e.tnp","09_a.tnp"]]); pg.wait_for_timeout(600)
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(400)
    lights=pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g')).map(g=>g.querySelector('circle:nth-of-type(2)').getAttribute('fill'))")
    rows=pg.evaluate("EditorPlan.current.rows.map(r=>({num:r.it.number,place:r.place,kind:r.kind}))")
    print(json.dumps(rows))
    ck("the three presets take the three first empty places 4, 5, 6 (3 and 7 are used, nothing goes there)", sorted(r["place"] for r in rows)==[4,5,6], rows)
    ck("the numbered one that asks place 9 (used) is moved to an empty place, not 9", [r["place"] for r in rows if r["num"]==9][0] in (4,5,6), rows)
    ck("nobody replaces anything", all(r["kind"]=="new" for r in rows), rows)
    ck("places 1 and 2 are in use (demo): blue", lights[0]=="#4aa8ff" and lights[1]=="#4aa8ff")
    ck("place 3 blue (used), place 7 blue (used)", lights[2]=="#4aa8ff" and lights[6]=="#4aa8ff")
    ck("places 4, 5, 6 are green (a preset goes there)", all(lights[i]=="#5bd68a" for i in (3,4,5)), lights[:10])
    ck("place 8 is dark (empty, nothing goes there)", lights[7] not in ("#4aa8ff","#5bd68a"), lights[7])
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200); pg.click("#cf-send")
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    calls=pg.evaluate("window.__calls"); print(json.dumps(calls))
    ck("written to places 4,5,6 = slots 35,36,37", [c["place"] for c in calls]==[4,5,6] and [c["slot"] for c in calls]==[35,36,37], calls)
    ck("places 1,2,3,7,9,10 untouched", not ({1,2,3,7,9,10} & {c["place"] for c in calls}))
    ck("no page error", not errs, errs)
print("FAILS:",fails)
sys.exit(1 if fails else 0)
