# J7b (wip1046): the KIT BANK section of web/editor/index.html (../kits/index.json). Run: python3 tests/host/editor_j7_test.py (needs python playwright + chromium)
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
for _f in ("808ish.tnp","808ish.json"): os.remove("/tmp/site/kits/classic/"+_f)   # the test bank is 909ish + 2 copies; the real 808ish is not part of it
os.makedirs("/tmp/site/kits/test"); shutil.copy(ROOT+"/kits/classic/909ish.tnp","/tmp/site/kits/test/second.tnp")
open("/tmp/site/kits/test/second.json","w").write('{"name":"Second","collection":"Test","author":"x","bpm":125}')
open("/tmp/site/kits/classic/909ish2.json","w").write('{"name":"909ish","collection":"Classic","author":"y","bpm":125}'); shutil.copy(ROOT+"/kits/classic/909ish.tnp","/tmp/site/kits/classic/909ish2.tnp")
assert subprocess.run(["python3",ROOT+"/tools/kits_index.py","/tmp/site/kits"]).returncode==0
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
    b=p.chromium.launch(); pg=NP(b, viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.on("console",lambda m: errs.append("console:"+m.text) if m.type=="error" else None)
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(500)
    pg.evaluate(MOCK)
    ck("kits section visible", not pg.eval_on_selector("#kits","e=>e.hidden"))
    ck("two collections as headings", pg.eval_on_selector_all("#kits h3","e=>e.map(x=>x.firstChild.textContent)")==["Classic","Test"], pg.inner_text("#kits"))
    ck("three kit buttons", pg.eval_on_selector_all("#kits button.kit","e=>e.length")==3)
    ck("Add all only where more than one kit", pg.eval_on_selector_all("#kits h3 button","e=>e.map(x=>x.textContent)")==["Add all 2 kits"])
    pg.click("#kits button.kit >> nth=2"); pg.wait_for_timeout(800)
    ck("pressing a kit adds it to the list", pg.evaluate("EditorItems.get().length")==1, pg.inner_text("#status"))
    ck("it is the kit's file", pg.evaluate("EditorItems.get()[0].file")=="second.tnp")
    ck("status says ready + connect", "1 preset ready." in pg.inner_text("#status") and "Connect your FM-1" in pg.inner_text("#status"), pg.inner_text("#status"))
    pg.click("#kits button.kit >> nth=2"); pg.wait_for_timeout(500)
    ck("same kit again: not added twice", pg.evaluate("EditorItems.get().length")==1 and "in the list already" in pg.inner_text("#status"), pg.inner_text("#status"))
    pg.click("#kits h3 button"); pg.wait_for_timeout(1000)
    ck("Add all: both Classic kits in (3 in the list)", pg.evaluate("EditorItems.get().length")==3, pg.evaluate("EditorItems.get().map(i=>i.file)"))
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    ck("connected: plan shows 3 places", pg.evaluate("EditorPlan.current.rows.length")==3)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(300)
    ck("kits go through the same confirm dialog", "Send these 3 presets to the FM-1?" in pg.inner_text("#confirm"))
    pg.screenshot(path="/tmp/j7_dialog.png"); pg.keyboard.press("Escape")
    # the page without a kit bank: section hidden
    pg2=NP(b, ); pg2.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg2.route("**/kits/index.json", lambda r: r.fulfill(status=404, body="")); pg2.reload(); pg2.wait_for_timeout(500)
    ck("no index: section hidden", pg2.eval_on_selector("#kits","e=>e.hidden"))
    b.close()
real=[e for e in errs if "api.github.com" not in e and "Failed to load resource" not in e and "net::ERR" not in e]
ck("no page error", not real, real)
print("FAILS:",fails); sys.exit(1 if fails else 0)
