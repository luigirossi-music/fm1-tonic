# J18b (wip1065): the page connects by itself when the FM-1 is plugged in AFTER it is open, and says a calm line when auto-connect finds none (mocked permission + FM-1). Based on J6b1 + J6b2 (wip1043 / 1044): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site18b",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
import os, shutil, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site18b",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site18b/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site18b/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site18b/emu/")
shutil.rmtree("/tmp/pre",ignore_errors=True); os.makedirs("/tmp/pre")
for n in ("09_a","09_b","03_c","plain_d","plain_e","02_f"): shutil.copy(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp","/tmp/pre/"+n+".tnp")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
MOCK="""
(function(){
  window.__found = false; window.__links = [];
  window.__acc = {}; navigator.requestMIDIAccess = async function(){ return window.__acc; };
  PB.find = async function(){ if(!window.__found) throw new Error('FM1 Tonic not found'); var l={ lost:false, close(){} }; window.__links.push(l); return { link:l, name:'FM-1 mock' }; };
  PB.presetFilled = async function(){ var m=new Set(); [1,2,3].forEach(function(n){ m.add(PB.slotOf(n)); }); return { main:m, ext:new Set(), places:true }; };
  PB.presetNames = async function(){ return {}; };
})();
"""
errs=[]
LED="[document.querySelector('#fm1-led text').textContent, document.getElementById('fm1-led').getAttribute('data-connected')]"
PLUG="window.__acc.onstatechange({port:{state:'connected'}})"
STAT="[document.getElementById('status').textContent, document.getElementById('statusBox').className]"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.add_init_script("navigator.permissions.query = function(){ return new Promise(function(res){ setTimeout(function(){ res({state:'granted'}); }, 700); }); };")
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(100)
    pg.evaluate(MOCK); pg.wait_for_timeout(1500)
    s=pg.evaluate(STAT)
    ck("granted but no FM-1: calm line, not the red error", "No FM-1 found yet" in s[0] and "err" not in s[1], s)
    ck("granted but no FM-1: LED red", pg.evaluate(LED)==["FM1 DISCONNECTED","0"])
    pg.evaluate("window.__found=true"); pg.evaluate(PLUG); pg.wait_for_timeout(1500)
    ck("cable plugged after the page: connected by itself, LED green", pg.evaluate(LED)==["FM1 CONNECTED","1"] and pg.evaluate("EditorState.connected")==True, pg.evaluate(LED))
    ck("status says connected", "FM-1 connected" in pg.evaluate(STAT)[0], pg.evaluate(STAT))
    pg.eval_on_selector("#disconnect","e=>e.click()"); pg.wait_for_timeout(200)
    ck("Disconnect pressed: red", pg.evaluate(LED)==["FM1 DISCONNECTED","0"])
    pg.evaluate(PLUG); pg.wait_for_timeout(1500)
    ck("after his own Disconnect a plug event does NOT reconnect", pg.evaluate(LED)==["FM1 DISCONNECTED","0"], pg.evaluate(LED))
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(600)
    ck("Connect pressed: connected again", pg.evaluate(LED)==["FM1 CONNECTED","1"])
    pg.evaluate("window.__links[window.__links.length-1].lost=true"); pg.evaluate("window.__acc.onstatechange({port:{state:'disconnected'}})"); pg.wait_for_timeout(300)
    ck("cable pulled: red", pg.evaluate(LED)==["FM1 DISCONNECTED","0"])
    n=pg.evaluate("window.__links.length"); pg.evaluate(PLUG); pg.wait_for_timeout(1500)
    ck("cable plugged back: reconnects by itself (new link)", pg.evaluate(LED)==["FM1 CONNECTED","1"] and pg.evaluate("window.__links.length")==n+1, pg.evaluate(LED))
    pg.evaluate(PLUG); pg.evaluate(PLUG); pg.wait_for_timeout(1500)
    ck("a plug event while connected changes nothing", pg.evaluate(LED)==["FM1 CONNECTED","1"] and pg.evaluate("window.__links.length")==n+1)
    b.close()
ck("no page error", not errs, errs)
print("FAILS:",fails)
sys.exit(1 if fails else 0)
