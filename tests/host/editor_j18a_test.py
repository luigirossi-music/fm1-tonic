# J18a (wip1064): AUTO-CONNECT at load when the MIDI permission is already granted (mocked permission + FM-1). Based on J6b1 + J6b2 (wip1043 / 1044): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site18a",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
import os, shutil, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site18a",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site18a/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site18a/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site18a/emu/")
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
def run(state):
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
        pg.on("pageerror",lambda e: errs.append(str(e)))
        # the permission answer arrives 700 ms after load, so the mocks below are in place first
        pg.add_init_script("navigator.permissions.query = function(){ return new Promise(function(res){ setTimeout(function(){ res({state:'%s'}); }, 700); }); };" % state)
        pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(100)
        pg.evaluate(MOCK); pg.wait_for_timeout(1800)
        r=(pg.evaluate(LED), pg.evaluate("EditorState.connected"), pg.evaluate("document.getElementById('disconnect').hidden"))
        b.close(); return r
g=run("granted"); ck("granted: connected by itself, LED green, Disconnect shown", g[0]==["FM1 CONNECTED","1"] and g[1]==True and g[2]==False, g)
for st in ("prompt","denied"):
    r=run(st); ck(st+": nothing happens, red LED, not connected", r[0]==["FM1 DISCONNECTED","0"] and r[1]==False, r)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page()
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.add_init_script("navigator.permissions.query = function(){ return Promise.reject(new Error('no midi permission name')); };")
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(800)
    ck("a browser that cannot query the permission: no error, still red", pg.evaluate(LED)==["FM1 DISCONNECTED","0"])
ck("no page error", not errs, errs)
print("FAILS:",fails)
sys.exit(1 if fails else 0)
