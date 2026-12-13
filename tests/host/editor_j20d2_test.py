# J20d-2 (wip1070): the blue SEND PACK TO FM1 with a pack open: the pack's files join the list, then connect + dialog + sending (mocked FM-1). Based on J6b1 + J6b2 (wip1043 / 1044): the SENDING of web/editor/index.html with a MOCKED FM-1 (PB.restorePlace recorded). Run: python3 tests/host/editor_j6b_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, functools, sys
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site20d2",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
import os, shutil, subprocess
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site20d2",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site20d2/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site20d2/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site20d2/emu/"); shutil.copytree(ROOT+"/packs","/tmp/site20d2/packs")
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
    # a demo pack: nothing to send, says so
    pg.evaluate("FM1Panel.packInfo().demo")
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(200)
    ck("real pack open", pg.evaluate("FM1Panel.packInfo().open && !FM1Panel.packInfo().demo"))
    ck("list is empty before", pg.evaluate("EditorItems.get().length")==0)
    pg.locator("#fm1-sendbtn").click(); pg.wait_for_timeout(1500)
    ck("the 10 files of the pack joined the list", pg.evaluate("EditorItems.get().length")==10, pg.evaluate("EditorItems.get().map(function(i){return i.file})"))
    ck("then connected + confirm dialog opened", pg.evaluate("EditorState.connected")==True and pg.evaluate("document.getElementById('confirm').open")==True)
    ck("dialog says Send these 10 presets", "Send these 10 presets" in pg.evaluate("document.getElementById('cf-title').textContent"), pg.evaluate("document.getElementById('cf-title').textContent"))
    pg.screenshot(path="/tmp/j20d2.png",clip={"x":150,"y":100,"width":980,"height":760})
    ck("nothing written before the dialog's Send", pg.evaluate("window.__calls.length")==0)
    pg.click("#cf-send"); pg.wait_for_function("!EditorState.sending", timeout=20000); pg.wait_for_timeout(300)
    calls=pg.evaluate("window.__calls")
    ck("10 presets written to the first free places 4..13", [c["place"] for c in calls]==list(range(4,14)), [c["place"] for c in calls])
    ck("in the pack's order (NN_ dropped, so the numbers do not pick the places)", [c["file"] for c in calls]==["Bora-Bora.tnp","Cocos.tnp","Justo_enfrente.tnp","Manoa.tnp","PizzaPiadina.tnp","Punto_G.tnp","Senramada.tnp","Shardana_PDB.tnp","Zanzi_Bar.tnp","themood.tnp"], [c["file"] for c in calls])
    # a second press: files already in the list are not added twice
    pg.evaluate("document.getElementById('confirm').open && document.getElementById('confirm').close()")
    pg.locator("#fm1-sendbtn").click(); pg.wait_for_timeout(1200)
    ck("second press: still 10 in the list (no doubles)", pg.evaluate("EditorItems.get().length")==10)
    pg.evaluate("document.getElementById('confirm').open && document.getElementById('confirm').close()")
    # a pack whose file is missing: error line, no dialog, nothing added
    pg.evaluate("EditorItems.clear()")
    pg.evaluate("FM1Panel.setPacks([{title:'GONE',color:'#223344',presets:[{name:'Ghost',file:'x/ghost.tnp'}]}])")
    pg.locator("#fm1-sendbtn").click(); pg.wait_for_timeout(800)
    ck("missing file: the status says so, no dialog, list empty", "Ghost" in st() and pg.evaluate("document.getElementById('confirm').open")==False and pg.evaluate("EditorItems.get().length")==0, st())
    ck("busy flag released after an error", pg.evaluate("FM1Panel.packBusy()")==False)
    # a demo pack says so
    pg.reload(); pg.wait_for_timeout(300)
    pg.evaluate("FM1Panel.setPack({title:'D',color:'#000',presets:['a','b']})")
    pg.locator("#fm1-sendbtn").click(); pg.wait_for_timeout(400)
    ck("pack without files: says it, no dialog", "no preset files" in st() and pg.evaluate("document.getElementById('confirm').open")==False, st())
    # pack closed: the old behaviour (the old test j14b2 covers it fully); here only: nothing is fetched
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(200)
    ck("no page error", not errs, errs)
print("FAILS:",fails)
sys.exit(1 if fails else 0)
