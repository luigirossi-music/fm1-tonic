# J14b2 (wip1058): the big SEND TO YOUR FM1 button: connect first when needed, then the confirm dialog, then the sending (mocked FM-1). Based on J6b1 + J6b2 (wip1043 / 1044): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site14b2",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
import os, shutil, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site14b2",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site14b2/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site14b2/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site14b2/emu/")
shutil.rmtree("/tmp/pre",ignore_errors=True); os.makedirs("/tmp/pre")
for n in ("09_a","09_b","03_c","plain_d","plain_e","02_f"): shutil.copy(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp","/tmp/pre/"+n+".tnp")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
MOCK="""
(function(){
  window.__used = [1,2,3];           // places used on the mocked FM-1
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
    pg.set_input_files("#pick",["/tmp/pre/plain_d.tnp","/tmp/pre/plain_e.tnp"]); pg.wait_for_timeout(600)
    ck("not connected yet", pg.evaluate("EditorState.connected")==False)
    pg.locator("#fm1-sendbtn").click(); pg.wait_for_timeout(1200)
    ck("the big button connected the FM-1 first", pg.evaluate("EditorState.connected")==True)
    ck("then the confirm dialog opened", pg.evaluate("document.getElementById('confirm').open")==True)
    ck("the dialog says Send these 2 presets", "Send these 2 presets" in pg.evaluate("document.getElementById('cf-title').textContent"))
    ck("nothing written before the dialog's Send", pg.evaluate("window.__calls.length")==0)
    pg.click("#cf-send")
    pg.wait_for_function("!EditorState.sending", timeout=15000); pg.wait_for_timeout(300)
    calls=pg.evaluate("window.__calls"); print(json.dumps(calls))
    ck("written to the first empty places 4 and 5 (slots 35 and 36)", [c["place"] for c in calls]==[4,5] and [c["slot"] for c in calls]==[35,36], calls)
    # a second press when connected goes straight to the dialog; here nothing is new -> the same presets are 'already on the FM-1' only if names are read: the mock has none, so a second send is a plan again
    pg.evaluate("document.getElementById('confirm').open && document.getElementById('confirm').close()")
    pg.locator("#fm1-sendbtn").click(); pg.wait_for_timeout(500)
    ck("connected: the big button opens the dialog at once (no second connect)", pg.evaluate("document.getElementById('confirm').open")==True)
    pg.evaluate("document.getElementById('confirm').close()")
    ck("no page error", not errs, errs)
    # a failed connection: the status says why, no dialog
    pg.evaluate("window.__fail=true; PB.find = async function(){ throw new Error('No FM1 Tonic found.'); }; EditorFM1.reread && 0")
    pg.eval_on_selector("#disconnect","e=>e.click()"); pg.wait_for_timeout(300)
    pg.locator("#fm1-sendbtn").click(); pg.wait_for_timeout(800)
    ck("connect fails: no dialog, the status tells why", pg.evaluate("document.getElementById('confirm').open")==False and "No FM1 Tonic found" in pg.evaluate("document.getElementById('status').textContent"), pg.evaluate("document.getElementById('status').textContent"))
    ck("no page error (2)", not errs, errs)
print("FAILS:",fails)
sys.exit(1 if fails else 0)
