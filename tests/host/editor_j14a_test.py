# J14a (wip1057): the breathing "Paste from Patternarium" text on the waveforms of web/editor/index.html. Run: python3 tests/host/editor_j14a_test.py (python playwright + chromium). Also writes /tmp/j13_lights.png to LOOK at.
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site14",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site14",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site14/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site14/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site14/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(500)
    txt=" ".join(pg.evaluate("document.querySelector('#fm1-pastehint text').textContent").split())
    ck("the text is 'DRAG AND DROP YOUR PRESETS HERE OR PASTE FROM PATTERNARIUM' (capitals)", txt=="DRAG AND DROP YOUR PRESETS HERE OR PASTE FROM PATTERNARIUM", txt)
    ops=[]
    for i in range(9):
        ops.append(float(pg.evaluate("document.getElementById('fm1-pastehint').getAttribute('opacity')"))); pg.wait_for_timeout(500)
    ck("it breathes slowly (opacity goes up and down over 4 s, range > 0.5)", max(ops)-min(ops)>0.5, ops)
    ck("it never leaves 0..1", all(0<=o<=1 for o in ops), ops)
    bb=pg.evaluate("(function(){var t=document.querySelector('#fm1-pastehint text').getBBox();return [t.x,t.x+t.width,t.y,t.y+t.height]})()")
    ck("the text sits at the bottom of the screen, below the waveforms (y > 276), inside the screen (x 402..606, y < 392)", bb[0]>=404 and bb[1]<=604 and bb[2]>276 and bb[3]<392, bb)
    wy=pg.evaluate("Array.from(document.querySelectorAll('#fm1 circle')).filter(c=>c.getAttribute('r')=='22').map(c=>+c.getAttribute('cy'))")
    ck("the 3 waveform circles moved up (cy 252, below the top bar which ends at 231)", wy==[252,252,252], wy)
    ck("no click is taken by it", pg.evaluate("document.getElementById('fm1-pastehint').getAttribute('pointer-events')")=="none")
    pg.wait_for_timeout(1500)
    pg.locator('#fm1').screenshot(path="/tmp/j14a_idle.png")
    pg.evaluate("FM1Panel.setState('loaded')"); pg.wait_for_timeout(1500)
    o=float(pg.evaluate("document.getElementById('fm1-pastehint').getAttribute('opacity')"))
    ck("loaded: the text is gone", o==0, o)
    pg.evaluate("FM1Panel.setState('idle')"); pg.wait_for_timeout(2200)
    o=float(pg.evaluate("document.getElementById('fm1-pastehint').getAttribute('opacity')"))
    ck("idle again: the text is back", o>0.05, o)
    pg.evaluate("FM1Panel.setDrag(true)")
    o=float(pg.evaluate("document.getElementById('fm1-pastehint').getAttribute('opacity')"))
    ck("a file dragged over: the text is off", o==0, o)
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
