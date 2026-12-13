# J19b (wip1062): the slot line of each of the 30 keys lights like the lights of the screen. Run: python3 tests/host/editor_j19b_test.py. Screenshot /tmp/j19b.png
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site19b",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site19b",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site19b/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site19b/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site19b/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
SL="Array.from(document.querySelectorAll('#fm1 g[data-place] rect:nth-of-type(3)')).map(r=>r.getAttribute('fill'))"
SC="Array.from(document.querySelectorAll('#fm1 g[data-place] rect:nth-of-type(3)')).map(r=>r.getAttribute('stroke'))"
NC="Array.from(document.querySelectorAll('#fm1 g[data-place] text')).map(t=>t.getAttribute('fill'))"
TT="Array.from(document.querySelectorAll('#fm1 g[data-place] title')).map(t=>t.textContent)"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(400)
    fl=pg.evaluate(SL); ck("not read yet: all 30 slot lines dark", all(f=="#18181a" for f in fl) and len(fl)==30, fl)
    pg.evaluate("FM1Panel.setPlaces([1,1,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1].map(Boolean),[null,null,'new','new','replace'].concat(new Array(25).fill(null)))")
    fl=pg.evaluate(SL); sc=pg.evaluate(SC); nc=pg.evaluate(NC); tt=pg.evaluate(TT)
    ck("used places 1, 2, 9, 10, 30: blue", all(fl[i]=="#4aa8ff" for i in (0,1,8,9,29)), fl)
    ck("places 3 and 4 (a preset goes there): green", fl[2]=="#5bd68a" and fl[3]=="#5bd68a", fl[:5])
    ck("place 5 (replaced): amber", fl[4]=="#f0a043", fl[4])
    ck("the empty ones stay dark", all(fl[i]=="#18181a" for i in (5,6,7,10,20,28)), fl)
    ck("lit keys have a coloured edge, dark ones the grey edge", sc[0]=="#1f6fc4" and sc[2]=="#2f9e5b" and sc[4]=="#a35a08" and sc[5]=="#484a50", sc[:6])
    ck("numbers: white on a lit key, grey on a dark key", nc[0]=="#ffffff" and nc[2]=="#ffffff" and nc[5]=="#a3a7af", nc[:6])
    ck("the screen lights agree with the keys (same count of lit)", pg.evaluate("Array.from(document.querySelectorAll('#fm1-places > g')).filter(g=>g.querySelector('circle:nth-of-type(2)').getAttribute('fill')!=='#2a2d33').length")==sum(1 for f in fl if f!="#18181a"))
    ck("the titles follow ('Place 3: empty, a preset goes here')", tt[2]=="Place 3: empty, a preset goes here" and tt[4]=="Place 5: used, a preset replaces it" and tt[0]=="Place 1: used" and tt[5]=="Place 6: empty", tt[:6])
    pg.locator('#fm1').screenshot(path="/tmp/j19b.png")
    pg.evaluate("FM1Panel.setPlaces(null)")
    fl=pg.evaluate(SL); ck("disconnected again (null): all dark", all(f=="#18181a" for f in fl), fl)
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
