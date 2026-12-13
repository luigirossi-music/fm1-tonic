# J19d-1 (wip1084): the 30 small lights are no longer shown on the screen; the keyboard shows the places. Run: python3 tests/host/editor_j19d1_test.py (python playwright + chromium)
import threading, http.server, socketserver, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site19d1",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site19d1",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site19d1/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site19d1/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site19d1/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(500)
    ck("the 30 lights group is hidden (visibility)", pg.evaluate("getComputedStyle(document.getElementById('fm1-places')).visibility")=="hidden")
    ck("the group is still there with 30 lights (the data mirror)", pg.evaluate("document.querySelectorAll('#fm1-places > g').length")==30)
    pg.evaluate("FM1Panel.setPlaces([1,1,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1].map(Boolean),[null,null,'new','new','replace'].concat(new Array(25).fill(null)))")
    ck("no light of the screen is visible after setPlaces", pg.evaluate("Array.from(document.querySelectorAll('#fm1-places circle')).every(c=>getComputedStyle(c).visibility==='hidden')"))
    ck("the keyboard still shows the places (blue used, green new, amber replaced)", pg.evaluate("""(function(){var fl=Array.from(document.querySelectorAll('rect')).map(r=>r.getAttribute('fill')); return fl.indexOf('#4aa8ff')>=0 && fl.indexOf('#5bd68a')>=0 && fl.indexOf('#f0a043')>=0;})()"""))
    ck("the status line does not talk about lights on the screen", "coloured lights" not in pg.evaluate("document.body.innerText"))
    ck("PASTE FROM PATTERNARIUM text still there", pg.evaluate("!!document.getElementById('fm1-pastehint')"))
    ck("no page error", errs==[], errs)
    pg.set_viewport_size({"width":1280,"height":900})
    pg.locator("#fm1").screenshot(path="/tmp/j19d1.png")
    b.close()
print("FAILS:",fails)
