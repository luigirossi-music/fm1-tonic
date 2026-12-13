# J13 (wip1056; since J19d-1 the lights are hidden, the group is only the data mirror): the place NUMBERS inside the 30 lights of web/editor/index.html. Run: python3 tests/host/editor_j13_test.py (python playwright + chromium). Also writes /tmp/j13_lights.png to LOOK at.
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site13",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site13",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site13/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site13/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site13/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(500)
    nums=pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g > text')).map(t=>t.textContent)")
    ck("30 numbers, 1 to 30 in order", nums==[str(i) for i in range(1,31)], nums)
    pg.evaluate("FM1Panel.setPlaces([1,1,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1].map(Boolean),[null,null,'new','new','replace'].concat(new Array(25).fill(null)))")
    fills=pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g > text')).map(t=>t.getAttribute('fill'))")
    ck("numbers on a lit light are dark, on a dark light grey", fills[0]=="#06162b" and fills[2]=="#06162b" and fills[4]=="#06162b" and fills[5]=="#8a94a1", fills[:6])
    ck("a two-digit number is as wide as a light (fits in 12 units)", pg.evaluate("Math.max(...Array.from(document.querySelectorAll('#fm1-places > g > text')).map(t=>t.getBBox().width))")<=12)
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
