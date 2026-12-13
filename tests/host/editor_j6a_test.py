# J6a (wip1042): the upload plan, the preview lights and the confirm dialog of web/editor/index.html, with a MOCKED FM-1. Run: python3 tests/host/editor_j6a_test.py (needs python playwright + chromium)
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
    ck("send disabled at start", pg.eval_on_selector("#send","e=>e.disabled"))
    # load presets (not connected yet)
    pg.set_input_files("#pick",[f"/tmp/pre/{n}" for n in ["09_a.tnp","09_b.tnp","03_c.tnp","plain_d.tnp","plain_e.tnp","02_f.tnp"]]); pg.wait_for_timeout(800)
    ck("6 items loaded", pg.evaluate("EditorItems.get().length")==6, pg.evaluate("EditorItems.get().length"))
    ck("not connected: send still disabled", pg.eval_on_selector("#send","e=>e.disabled"))
    ck("not connected: legend hidden", pg.eval_on_selector("#legend","e=>e.hidden"))
    ck("not connected: row text old style", "place 9" in pg.inner_text("#list") and "first empty place" in pg.inner_text("#list"))
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    ck("connected", pg.evaluate("EditorState.connected"))
    ck("send enabled", not pg.eval_on_selector("#send","e=>e.disabled"))
    ck("legend visible", not pg.eval_on_selector("#legend","e=>e.hidden"))
    # default mode move: 09_a asks place 9 (in use) -> moved; 09_b too; 03_c -> 3 new; 02_f -> 2 in use -> moved; plain d,e -> first empty
    rows=pg.evaluate("EditorPlan.current.rows.map(r=>({n:r.it.name,num:r.it.number,place:r.place,kind:r.kind,inUse:r.inUse}))")
    print(json.dumps(rows))
    byname={r["n"]:r for r in rows}
    places=sorted(r["place"] for r in rows)
    ck("move mode: no replace", all(r["kind"]=="new" for r in rows))
    ck("move mode: 6 distinct places", len(set(places))==6, places)
    ck("move mode: place 3 for the 03 file", any(r["num"]==3 and r["place"]==3 for r in rows))
    ck("move mode: none of 1,2,9,30 used", not set(places)&{1,2,9,30}, places)
    ck("move mode: first empty places taken in order (3 claimed, then 4,5,6,7,8)", places==[3,4,5,6,7,8], places)
    lights=pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g')).map(g=>g.querySelector('circle:nth-of-type(2)').getAttribute('fill'))")
    ck("lights: 4 blue (used)", lights.count("#4aa8ff")==4, lights.count("#4aa8ff"))
    ck("lights: 6 green (new)", lights.count("#5bd68a")==6, lights.count("#5bd68a"))
    ck("lights: place 3 green", lights[2]=="#5bd68a")
    ck("aria label mentions preview", "6 will get a preset" in pg.get_attribute("#fm1-places","aria-label"), pg.get_attribute("#fm1-places","aria-label"))
    ck("row text 'goes to place 3'", "goes to place 3" in pg.inner_text("#list"))
    ck("note 'in use on the FM-1' shown", "is in use on the FM-1" in pg.inner_text("#list"))
    # dialog
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200)
    ck("dialog open", pg.evaluate("document.getElementById('confirm').open"))
    t=pg.inner_text("#confirm")
    ck("dialog title", "Send these 6 presets to the FM-1?" in t, t[:80])
    ck("dialog says nothing is written", "Nothing is written to your FM-1 until you press Send." in t)
    ck("dialog choice shown (3 ask)", "3 presets ask for a place that is already in use" in t, t[:300])
    ck("send button in dialog on (every preset has a place; J6b1)", not pg.eval_on_selector("#cf-send","e=>e.disabled"))
    pg.screenshot(path="/tmp/j6a_move.png")
    # choose replace
    pg.check("input[value=replace]"); pg.wait_for_timeout(200)
    rows=pg.evaluate("EditorPlan.current.rows.map(r=>({n:r.it.name,num:r.it.number,place:r.place,kind:r.kind}))")
    reps=[r for r in rows if r["kind"]=="replace"]
    ck("replace mode: 09_a replaces 9, 02_f replaces 2, 09_b falls to empty", len(reps)==2 and sorted(r["place"] for r in reps)==[2,9], reps)
    lights=pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g')).map(g=>g.querySelector('circle:nth-of-type(2)').getAttribute('fill'))")
    ck("replace: 2 amber lights (2 and 9)", lights.count("#f0a043")==2 and lights[1]=="#f0a043" and lights[8]=="#f0a043", lights.count("#f0a043"))
    ck("dialog text 'replaces what is there now'", "replaces what is there now" in pg.inner_text("#confirm"))
    pg.screenshot(path="/tmp/j6a_replace.png")
    pg.click("#confirm .foot button.plain"); pg.wait_for_timeout(100)
    ck("cancel closes", not pg.evaluate("document.getElementById('confirm').open"))
    # no empty place: fill 1..28 used on the mock, then re-read
    pg.evaluate("window.__used = Array.from({length:28},(_,i)=>i+1); window.EditorPlan.mode='move';")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)   # read again
    rows=pg.evaluate("EditorPlan.current.rows.map(r=>({n:r.it.name,place:r.place,kind:r.kind}))")
    nn=[r for r in rows if r["kind"]=="none"]
    ck("full FM-1 (28 used): only 29 and 30 are empty -> 4 presets have no place", len(nn)==4, rows)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200)
    t=pg.inner_text("#confirm")
    ck("warning with backup link", "no empty place for 4 presets" in t.replace("There is ","") or "There is no empty place for 4 presets" in t, t[-400:])
    ck("backup link href (straight to the backup button of the emulator page)", pg.get_attribute("#confirm a","href")=="../emu/#pbk-go")
    pg.screenshot(path="/tmp/j6a_full.png")
    pg.keyboard.press("Escape"); pg.wait_for_timeout(100)
    ck("escape closes", not pg.evaluate("document.getElementById('confirm').open"))
    # older firmware: no places 1-8
    pg.evaluate("window.__used=[9]; window.__places=false;")
    pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    rows=pg.evaluate("EditorPlan.current.rows.map(r=>({n:r.it.name,num:r.it.number,place:r.place,kind:r.kind,note:r.note}))")
    ck("older firmware: all places >= 9", all(r["place"]>=9 for r in rows if r["place"]), rows)
    ck("older firmware: note for 03 and 02 files", sum(1 for r in rows if "no place" in r["note"])==2, rows)
    # clear -> plan gone, lights back to plain
    pg.eval_on_selector("#clear","e=>e.click()"); pg.wait_for_timeout(200)
    ck("clear: send disabled", pg.eval_on_selector("#send","e=>e.disabled"))
    ck("clear: legend hidden", pg.eval_on_selector("#legend","e=>e.hidden"))
    lights=pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g')).map(g=>g.querySelector('circle:nth-of-type(2)').getAttribute('fill'))")
    ck("clear: only blue / dark lights", set(lights)<= {"#4aa8ff","#2a2d33"}, set(lights))
    # reload presets then disconnect -> lights dark, send disabled
    pg.set_input_files("#pick",["/tmp/pre/03_c.tnp"]); pg.wait_for_timeout(500)
    ck("one preset with FM-1 connected: preview", pg.evaluate("EditorPlan.current.rows.length")==1)
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(200)
    ck("single wording", "Send this preset to the FM-1?" in pg.inner_text("#confirm"))
    pg.keyboard.press("Escape")
    pg.eval_on_selector("#disconnect","e=>e.click()"); pg.wait_for_timeout(200)
    ck("disconnect: send disabled", pg.eval_on_selector("#send","e=>e.disabled"))
    lights=pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g')).map(g=>g.querySelector('circle:nth-of-type(2)').getAttribute('fill'))")
    ck("disconnect: all dark", set(lights)=={"#2a2d33"}, set(lights))
    ck("disconnect: row text back", "place 3" in pg.inner_text("#list") and "goes to" not in pg.inner_text("#list"))
    b.close()
real=[e for e in errs if "api.github.com" not in e and "Failed to load resource" not in e and "net::ERR" not in e]
ck("no page error", not real, real)
print("FAILS:",fails); sys.exit(1 if fails else 0)
