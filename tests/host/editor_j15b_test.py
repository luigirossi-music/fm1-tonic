# J15b (wip1063): the connection LED follows Connect / Disconnect / a lost cable (mocked FM-1). Based on J6b1 + J6b2 (wip1043 / 1044): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site15b",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
import os, shutil, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site15b",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site15b/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site15b/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site15b/emu/")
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
  window.__acc = {}; navigator.requestMIDIAccess = async function(){ return window.__acc; };
  PB.find = async function(){ return { link:{ lost:false, close(){} }, name:'FM-1 mock' }; };
  PB.presetFilled = async function(){ var m=new Set(); window.__used.forEach(function(n){ m.add(PB.slotOf(n)); }); return { main:m, ext:new Set(), places: window.__places }; };
})();
"""
errs=[]
LED="[document.querySelector('#fm1-led text').textContent, document.getElementById('fm1-led').getAttribute('data-connected')]"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(300)
    pg.evaluate(MOCK)
    ck("start: red 'FM1 DISCONNECTED'", pg.evaluate(LED)==["FM1 DISCONNECTED","0"], pg.evaluate(LED))
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(700)
    ck("after Connect: green 'FM1 CONNECTED'", pg.evaluate(LED)==["FM1 CONNECTED","1"], pg.evaluate(LED))
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(700)
    ck("'Read the places again' keeps it green", pg.evaluate(LED)==["FM1 CONNECTED","1"], pg.evaluate(LED))
    pg.eval_on_selector("#disconnect","e=>e.click()"); pg.wait_for_timeout(300)
    ck("after Disconnect: red", pg.evaluate(LED)==["FM1 DISCONNECTED","0"], pg.evaluate(LED))
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(700)
    ck("connect again: green", pg.evaluate(LED)==["FM1 CONNECTED","1"], pg.evaluate(LED))
    pg.evaluate("EditorFM1.link.lost = true; window.__acc.onstatechange && window.__acc.onstatechange()"); pg.wait_for_timeout(300)
    ck("cable lost: red", pg.evaluate(LED)==["FM1 DISCONNECTED","0"], pg.evaluate(LED))
    ck("the status says the FM-1 was disconnected", "disconnected" in pg.evaluate("document.getElementById('status').textContent").lower())
    pg.evaluate("(function(){ PB.find = async function(){ throw new Error('No FM1 Tonic found.'); }; })()")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    ck("a failed connect: stays red", pg.evaluate(LED)==["FM1 DISCONNECTED","0"], pg.evaluate(LED))
    ck("no page error", not errs, errs)
print("FAILS:",fails)
sys.exit(1 if fails else 0)
