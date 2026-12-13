# J14b1 (wip1058), moved by J20b (wip1068): the big 'SEND TO FM1' button in the place of OCT- / OCT+. Run: python3 tests/host/editor_j14b1_test.py. Screenshots /tmp/j14b1_idle.png and /tmp/j14b1_loaded.png.
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site14b",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site14b",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site14b/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site14b/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site14b/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
SHOWN="Array.from(document.querySelectorAll('#fm1 > g, #fm1 > circle')).filter(g=>g.id!=='fm1-sendbtn'&&g.id!=='fm1-frame').filter(g=>g.getAttribute('display')==='none').map(g=>(g.querySelector&&g.querySelector('title')||{}).textContent||'dot').filter(Boolean)"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(400)
    ck("idle: the big button is hidden", pg.evaluate("document.getElementById('fm1-sendbtn').getAttribute('display')")=="none")
    ck("idle: no key is hidden", pg.evaluate(SHOWN)==[], pg.evaluate(SHOWN))
    pg.locator('#fm1').screenshot(path="/tmp/j14b1_idle.png")
    pg.set_input_files("#pick", ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp"); pg.wait_for_timeout(1500)
    ck("presets loaded: the big button shows", pg.evaluate("document.getElementById('fm1-sendbtn').getAttribute('display')")=="inline")
    hid=pg.evaluate(SHOWN)
    ck("only the Presets and Algorithm knobs are hidden (the blue button is in their place), nothing else", sorted(hid)==sorted(["Presets","Algorithm"]), hid)
    ck("the 12 keys FX SEL ENV LFO EDIT GLO / HOME SAVE ARP SEQ PLAY REC all stay", all(k not in hid for k in ("FX","SEL","ENV","LFO","EDIT","GLO","HOME","SAVE","ARP","SEQ","PLAY","REC")))
    bb=pg.evaluate("(function(){var r=document.getElementById('fm1-sendbtn-face').getBBox();var t=document.querySelector('#fm1-sendbtn text').getBBox();return [r.x,r.y,r.x+r.width,r.y+r.height,t.x,t.x+t.width]})()")
    ck("the button covers x 152..328, y 297..351", bb[:4]==[152,297,328,351], bb)
    ck("the text fits inside the button", bb[4]>=160 and bb[5]<=320, bb)
    txt=pg.evaluate("document.querySelector('#fm1-sendbtn text').textContent")
    ck("text is SEND TO FM1 (loaded presets, no pack)", txt=="SEND TO FM1", txt)
    pg.evaluate("window.__sent=0; document.addEventListener('fm1panel-send',function(){window.__sent++})")
    pg.locator('#fm1-sendbtn').click(); pg.wait_for_timeout(100)
    ck("a press fires fm1panel-send once (nothing is sent yet)", pg.evaluate("window.__sent")==1)
    pg.locator('#fm1').screenshot(path="/tmp/j14b1_loaded.png")
    pg.eval_on_selector("#clear","e=>e.click()"); pg.wait_for_timeout(400)
    ck("Clear: the big button is gone, the keys are back", pg.evaluate("document.getElementById('fm1-sendbtn').getAttribute('display')")=="none" and pg.evaluate(SHOWN)==[])
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
