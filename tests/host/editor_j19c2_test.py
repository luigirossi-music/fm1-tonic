# J19c-2 (wip1086): a key press chooses the place of the single loaded preset (green empty / amber used, no move-or-replace question, same key = back). Run: python3 tests/host/editor_j19c2_test.py
# J6a (wip1042): the upload plan, the preview lights and the confirm dialog of web/editor/index.html, with a MOCKED FM-1. Run: python3 tests/host/editor_j6a_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site19c2",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
import os, shutil, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site19c2",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site19c2/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site19c2/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site19c2/emu/")
shutil.rmtree("/tmp/pre19c2",ignore_errors=True); os.makedirs("/tmp/pre19c2")
for n in ("09_a","plain_d","plain_e"): shutil.copy(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp","/tmp/pre19c2/"+n+".tnp")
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
KEY=lambda n: "Array.from(document.querySelectorAll('#fm1 g[data-place=\"%d\"] rect')).map(r=>r.getAttribute('fill'))[2]"%n
ST="document.getElementById('status').textContent"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(300)
    pg.evaluate(MOCK)
    pg.evaluate("FM1Panel.pressKey(5)"); ck("not connected + nothing loaded: the status line says connect", "Connect your FM-1" in pg.evaluate(ST), pg.evaluate(ST))
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    pg.evaluate("FM1Panel.pressKey(5)"); ck("connected, nothing loaded: the status line says drop a preset", "Nothing to place" in pg.evaluate(ST), pg.evaluate(ST))
    pg.set_input_files("#pick",["/tmp/pre19c2/plain_d.tnp"]); pg.wait_for_timeout(800)
    ck("one preset loaded, no number", pg.evaluate("EditorItems.get().length")==1 and not pg.evaluate("EditorItems.get()[0].number"))
    pg.evaluate("FM1Panel.pressKey(12)"); pg.wait_for_timeout(100)
    it=pg.evaluate("(function(){var i=EditorItems.get()[0];return [i.number,i.chosen]})()")
    ck("key 12 (empty) chosen: number 12, chosen", it==[12,True], it)
    ck("key 12 is green", pg.evaluate(KEY(12))=="#5bd68a", pg.evaluate(KEY(12)))
    ck("the list says it goes to place 12", "place 12" in pg.inner_text("#list"), pg.inner_text("#list"))
    ck("the status line says empty place", "Place 12 is empty" in pg.evaluate(ST), pg.evaluate(ST))
    pg.evaluate("FM1Panel.pressKey(30)"); pg.wait_for_timeout(100)
    ck("key 30 (used): number 30, key 30 amber, key 12 back to dark", pg.evaluate("EditorItems.get()[0].number")==30 and pg.evaluate(KEY(30))=="#f0a043" and pg.evaluate(KEY(12))=="#18181a", [pg.evaluate(KEY(30)),pg.evaluate(KEY(12))])
    ck("the status line says REPLACE", "REPLACE" in pg.evaluate(ST), pg.evaluate(ST))
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(300)
    dt=pg.inner_text("#cf-body")
    ck("dialog row: Place 30 replaces what is there now", "Place 30" in dt and "replaces what is there now" in dt, dt)
    ck("dialog: NO 'move or replace' question for a chosen place", "asks for a place that is already in use" not in dt and pg.locator("#cf-body input[type=radio]").count()==0, dt)
    pg.evaluate("document.getElementById('confirm').close()")
    pg.evaluate("FM1Panel.pressKey(30)"); pg.wait_for_timeout(100)
    it=pg.evaluate("(function(){var i=EditorItems.get()[0];return [i.number||0,!!i.chosen]})()")
    ck("same key again takes the choice back (no file number: 0, not chosen)", it==[0,False], it)
    ck("key 30 is blue (used) again, no amber", pg.evaluate(KEY(30))=="#4aa8ff" or pg.evaluate(KEY(30))=="#5bd68a", pg.evaluate(KEY(30)))
    ck("status says the first empty place is used", "first empty place" in pg.evaluate(ST), pg.evaluate(ST))
    # a file that asks for a number keeps it when the choice is taken back
    pg.evaluate("EditorItems.clear()"); pg.set_input_files("#pick",["/tmp/pre19c2/09_a.tnp"]); pg.wait_for_timeout(800)
    ck("09_a asks for place 9", pg.evaluate("EditorItems.get()[0].number")==9)
    pg.evaluate("FM1Panel.pressKey(20)"); pg.evaluate("FM1Panel.pressKey(20)"); pg.wait_for_timeout(100)
    ck("choice taken back: the file's own number 9 returns", pg.evaluate("EditorItems.get()[0].number")==9 and not pg.evaluate("EditorItems.get()[0].chosen"))
    pg.set_input_files("#pick",["/tmp/pre19c2/plain_e.tnp"]); pg.wait_for_timeout(800)      # a second preset: J19c-3 (editor_j19c3) tests the several-presets case
    pg.evaluate("EditorItems.get().splice(1)"); pg.evaluate("EditorRefresh()")
    # the key on a firmware without places 1-8
    pg.evaluate("EditorItems.clear()"); pg.set_input_files("#pick",["/tmp/pre19c2/plain_d.tnp"]); pg.wait_for_timeout(800)
    pg.evaluate("window.__places=false"); pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    pg.evaluate("FM1Panel.pressKey(3)"); pg.wait_for_timeout(100)
    ck("old firmware: key 3 refused, not chosen", not pg.evaluate("EditorItems.get()[0].chosen") and "no place 3" in pg.evaluate(ST), pg.evaluate(ST))
    pg.evaluate("window.__places=true"); pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    pg.evaluate("FM1Panel.pressKey(17)"); pg.wait_for_timeout(100)
    pg.locator("#fm1").screenshot(path="/tmp/j19c2.png")
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
