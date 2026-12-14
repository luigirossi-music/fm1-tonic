# J20d-3b (wip1074): the purple SEND PRESET TO FM1 with a pack open: the highlighted preset ALONE goes to the list, then connect + dialog + sending (mocked FM-1). Model: j20d2. Was: the blue SEND PACK TO FM1 with a pack open: the pack's files join the list, then connect + dialog + sending (mocked FM-1). Based on J6b1 + J6b2 (wip1043 / 1044): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site20d3b",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
import os, shutil, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site20d3b",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site20d3b/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site20d3b/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site20d3b/emu/"); shutil.copytree(ROOT+"/packs","/tmp/site20d3b/packs")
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
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(500)
    pg.evaluate(MOCK)
    pg.evaluate("""window.__calls=[];
      PB.restorePlace = async function(link, slot, item, onEvent, newExt){
        window.__calls.push({slot:slot, place:PB.placeNo(slot), name:item.name, file:item.file});
        onEvent('progress',100); window.__used.push(PB.placeNo(slot)); return 0; }; 0""")
    st=lambda: pg.evaluate("document.getElementById('status').textContent")
    dlg=lambda: pg.evaluate("document.getElementById('confirm').open")
    close=lambda: pg.evaluate("document.getElementById('confirm').open && document.getElementById('confirm').close()")
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(200)
    ck("real pack open", pg.evaluate("FM1Panel.packInfo().open && !FM1Panel.packInfo().demo"))
    pg.press("body","ArrowRight"); pg.wait_for_timeout(100)      # RIGHT = next preset (wip1107; was ArrowDown): preset 2 highlighted
    ck("highlight on preset 2", pg.evaluate("FM1Panel.packInfo().sel")==1)
    pg.locator("#fm1-presetbtn").click(); pg.wait_for_timeout(1500)
    names=pg.evaluate("EditorItems.get().map(function(i){return i.file})")
    ck("only the highlighted preset is in the list", names==["Omm_e_Night.tnp"], names)
    # wip1178: no place chosen = the purple button first asks to CHOOSE (screen message + status), no dialog yet; a key chooses, the next press opens the dialog
    ck("wip1178: connected, no dialog yet: it asks to choose a slot", pg.evaluate("EditorState.connected")==True and dlg()==False and "Choose your slot" in st() and pg.evaluate("!!document.getElementById('fm1-screenmsg')"), st())
    pg.evaluate("document.dispatchEvent(new CustomEvent('fm1panel-key',{detail:{place:5}}))"); pg.wait_for_timeout(300)
    pg.locator("#fm1-presetbtn").click(); pg.wait_for_timeout(1500)
    ck("connected + confirm dialog opened (after a key chose the place)", dlg()==True)
    t=pg.evaluate("document.getElementById('cf-title').textContent")
    ck("dialog is about 1 preset", "this preset" in t, t)
    ck("nothing written before the dialog's Send", pg.evaluate("window.__calls.length")==0)
    pg.screenshot(path="/tmp/j20d3b.png",clip={"x":150,"y":100,"width":980,"height":760})
    # Cancel writes nothing
    pg.evaluate("document.getElementById('cf-cancel') && document.getElementById('cf-cancel').click()"); pg.wait_for_timeout(200)
    close()
    ck("Cancel: nothing written", pg.evaluate("window.__calls.length")==0)
    pg.locator("#fm1-presetbtn").click(); pg.wait_for_timeout(1000)
    ck("second press: still 1 in the list, dialog again", pg.evaluate("EditorItems.get().length")==1 and dlg()==True)
    pg.click("#cf-send"); pg.wait_for_function("!EditorState.sending", timeout=20000); pg.wait_for_timeout(300)
    calls=pg.evaluate("window.__calls")
    ck("wip1178: written to the CHOSEN place (key 5), only one", [c["place"] for c in calls]==[5], [c["place"] for c in calls])
    ck("the right preset", [c["file"] for c in calls]==["Omm_e_Night.tnp"], calls)
    close()
    # a list that already holds other presets (blue button): the single send sends ONLY the highlighted one
    pg.locator("#fm1-sendbtn").click(); pg.wait_for_timeout(1500); close()
    ck("blue button put the whole pack in the list", pg.evaluate("EditorItems.get().length")>=7, pg.evaluate("EditorItems.get().length"))
    ck("wip1181: the pack send (blue) forgets a chosen key and never asks for a slot", pg.evaluate("EditorItems.get().every(function(i){return !i.chosen})")==True and "Choose your slot" not in st() and "Pick a slot" not in st(), st())
    pg.evaluate("window.__calls.length=0")
    pg.locator("#fm1-presetbtn").click(); pg.wait_for_timeout(1500)
    ck("list is now only the highlighted preset", pg.evaluate("EditorItems.get().map(function(i){return i.file})")==["Omm_e_Night.tnp"])
    close()
    # J20d-3c: two presses at once (busy): only one load, one dialog, one item, busy released
    pg.evaluate("EditorItems.clear()"); close()
    pg.evaluate("FM1Panel.setPacks(null)") if False else None
    pg.reload(); pg.wait_for_timeout(500); pg.evaluate(MOCK); pg.click("#fm1-packsbtn"); pg.wait_for_timeout(200)
    pg.evaluate("document.dispatchEvent(new CustomEvent('fm1panel-sendpreset')); document.dispatchEvent(new CustomEvent('fm1panel-sendpreset'))"); pg.wait_for_timeout(1500)
    ck("two presses at once: 1 item, no dialog (it asks to choose), busy released", pg.evaluate("EditorItems.get().length")==1 and dlg()==False and pg.evaluate("FM1Panel.packBusy()")==False, pg.evaluate("EditorItems.get().length"))
    pg.evaluate("document.dispatchEvent(new CustomEvent('fm1panel-key',{detail:{place:5}}))"); pg.wait_for_timeout(300)
    pg.evaluate("document.dispatchEvent(new CustomEvent('fm1panel-sendpreset'))"); pg.wait_for_timeout(1500)
    ck("two presses at once: after a key, one press = 1 dialog", dlg()==True)
    pg.screenshot(path="/tmp/j20d3c.png",clip={"x":150,"y":100,"width":980,"height":760})
    close()
    # a missing file: error line, no dialog, busy released
    pg.evaluate("EditorItems.clear()")
    pg.evaluate("FM1Panel.setPacks([{title:'GONE',color:'#223344',presets:[{name:'Ghost',file:'x/ghost.tnp'}]}])")
    pg.locator("#fm1-presetbtn").click(); pg.wait_for_timeout(800)
    ck("missing file: says so, no dialog, list empty", "Ghost" in st() and dlg()==False and pg.evaluate("EditorItems.get().length")==0, st())
    ck("busy flag released", pg.evaluate("FM1Panel.packBusy()")==False)
    # demo pack
    pg.reload(); pg.wait_for_timeout(300)
    pg.evaluate("FM1Panel.setPack({title:'D',color:'#000',presets:['a','b']})")
    pg.locator("#fm1-presetbtn").click(); pg.wait_for_timeout(400)
    ck("demo pack: says it, no dialog", "no preset files" in st() and dlg()==False, st())
    ck("no page error", not errs, errs)
print("FAILS:",fails)
sys.exit(1 if fails else 0)
