# J15a (wip1060): the connection LED over the screen (drawn, two states; not wired yet). Run: python3 tests/host/editor_j15a_test.py. Screenshots /tmp/j15a_red.png /tmp/j15a_green.png
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site15a",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site15a",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site15a/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site15a/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site15a/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
Q_TXT="document.querySelector('#fm1-led text').textContent"
Q_COL="document.querySelectorAll('#fm1-led circle')[1].getAttribute('fill')"
BB="(function(){var g=document.getElementById('fm1-led').getBBox();return [g.x,g.y,g.x+g.width,g.y+g.height]})()"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(400)
    ck("start: red LED and 'FM1 DISCONNECTED'", pg.evaluate(Q_TXT)=="FM1 DISCONNECTED" and pg.evaluate(Q_COL)=="#ff3b30")
    bb=pg.evaluate(BB)
    ck("above the screen frame (y < 154), inside the body (y > 124), centred on x 504", bb[3]<=154 and bb[1]>=124 and abs((bb[0]+bb[2])/2-504)<6, bb)
    ck("the LED is big (radius >= 6.5)", float(pg.evaluate("document.querySelectorAll('#fm1-led circle')[1].getAttribute('r')"))>=6.5)
    ck("no dark background shape: the only rects in the LED group are the two pills (blue, green) (wip1137)", pg.evaluate("document.querySelectorAll('#fm1-led rect').length")==2 and pg.evaluate("document.querySelectorAll('#fm1-connectbtn rect').length")==1)
    pg.locator('#fm1').screenshot(path="/tmp/j15a_red.png")
    pg.evaluate("FM1Panel.setConnected(true)")
    ck("connected: green LED and 'FM1 CONNECTED'", pg.evaluate(Q_TXT)=="FM1 CONNECTED" and pg.evaluate(Q_COL)=="#27c04f")
    bb=pg.evaluate(BB)
    ck("still centred and above the frame", bb[3]<=154 and abs((bb[0]+bb[2])/2-504)<6, bb)
    ck("aria label says connected", pg.evaluate("document.getElementById('fm1-led').getAttribute('aria-label')")=="FM1 connected")
    pg.locator('#fm1').screenshot(path="/tmp/j15a_green.png")
    pg.evaluate("FM1Panel.setConnected(false)")
    ck("back to red", pg.evaluate(Q_TXT)=="FM1 DISCONNECTED" and pg.evaluate(Q_COL)=="#ff3b30")
    ck("it takes no click", pg.evaluate("document.getElementById('fm1-led').getAttribute('pointer-events')")=="none")
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
