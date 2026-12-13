# J19a (wip1061): the keyboard drawn as the 30 places: 2 rows of 15 keys with the numbers at the bottom. Run: python3 tests/host/editor_j19a_test.py. Screenshot /tmp/j19a.png
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site19a",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site19a",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site19a/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site19a/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site19a/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(400)
    keys=pg.evaluate("Array.from(document.querySelectorAll('#fm1 g[data-place]')).map(g=>({n:+g.getAttribute('data-place'),t:g.querySelector('text').textContent,x:g.querySelector('text').getBBox().x+g.querySelector('text').getBBox().width/2,y:g.querySelector('text').getBBox().y,title:g.querySelector('title').textContent}))")
    ck("30 keys, places 1 to 30 in order", [k["n"] for k in keys]==list(range(1,31)), [k["n"] for k in keys])
    ck("each key shows its number at the bottom", all(k["t"]==str(k["n"]) for k in keys))
    ck("titles 'Place N'", all(k["title"]=="Place %d"%k["n"] for k in keys))
    r1=[k for k in keys if k["n"]<=15]; r2=[k for k in keys if k["n"]>15]
    ck("two rows of 15: the second row is below the first, same x positions", all(r2[i]["y"]>r1[i]["y"]+90 and abs(r2[i]["x"]-r1[i]["x"])<1 for i in range(15)))
    ck("left to right inside each row", all(r1[i]["x"]<r1[i+1]["x"] for i in range(14)) and all(r2[i]["x"]<r2[i+1]["x"] for i in range(14)))
    inside=pg.evaluate("(function(){var ok=true;document.querySelectorAll('#fm1 g[data-place]').forEach(function(g){var r=g.getBBox();if(r.x<128||r.x+r.width>1158||r.y<476||r.y+r.height>728)ok=false});return ok})()")
    ck("every key is inside the rubber plate (x 128..1158, y 476..728)", inside)
    wide=pg.evaluate("Math.max(...Array.from(document.querySelectorAll('#fm1 g[data-place] text')).map(t=>t.getBBox().width))")
    ck("a two-digit number fits in the key (< 40)", wide<40, wide)
    lb=pg.evaluate("(function(){var t=document.getElementById('fm1-keylabel');var b=t.getBBox();return [t.textContent,b.x,b.y,b.x+b.width,b.y+b.height]})()")
    ck("the label says PRESETS", lb[0]=="PRESETS", lb)
    lowest=pg.evaluate("Math.max(...Array.from(document.querySelectorAll('#fm1 g[data-place] rect')).map(r=>r.getBBox().y+r.getBBox().height))")
    ck("the label is below the keys and inside the plate (keys end above its top, bottom <= 726)", lb[2]>=lowest-1 and lb[4]<=726, [lb, lowest])
    ck("the label is centred under the keys (x 643)", abs((lb[1]+lb[3])/2-643)<3, lb)
    pg.locator('#fm1').screenshot(path="/tmp/j19a.png")
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
