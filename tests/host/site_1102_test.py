# wip1102: the coffee button (editor + emulator), the landing page = a redirect to emu/, the hub card picture.
# Run: python3 tests/host/site_1102_test.py (python playwright + chromium)
import threading, http.server, socketserver, sys, os
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
sys.path.insert(0,ROOT+"/tools"); sys.path.insert(0,ROOT+"/web")
import make_pages
os.makedirs("/tmp/site1102/emu",exist_ok=True); os.makedirs("/tmp/site1102/editor",exist_ok=True)
open("/tmp/site1102/index.html","w").write(make_pages.LANDING)
open("/tmp/site1102/emu/index.html","w").write("<title>EMU HERE</title>")
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory="/tmp/site1102",**k)
    def log_message(s,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
class R(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=ROOT+"/web",**k)
    def log_message(s,*a): pass
srv2=socketserver.TCPServer(("127.0.0.1",0),R); port2=srv2.server_address[1]
threading.Thread(target=srv2.serve_forever,daemon=True).start()
fails=[]
def ck(n,c):
    print(("ok   " if c else "FAIL ")+n)
    if not c: fails.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900}); errs=[]
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/?x=1#y"); pg.wait_for_timeout(600)
    ck("the main page redirects to emu/ (query + hash kept)", "/emu/" in pg.url and "x=1" in pg.url and pg.url.endswith("#y"))
    for name in ("emu","editor"):
        pg.goto(f"http://127.0.0.1:{port2}/{name}/index.html"); pg.wait_for_timeout(1200)
        a=pg.locator("#coffee")
        ck(name+": one coffee button, visible", a.count()==1 and a.is_visible())
        ck(name+": opens in a new tab, noopener", a.get_attribute("target")=="_blank" and "noopener" in a.get_attribute("rel"))
        ck(name+": it is a Ko-fi link", a.get_attribute("href").startswith("https://ko-fi.com/"))
        pg.locator("body").screenshot(path=f"/tmp/coffee_{name}.png") if False else None
    pg.set_viewport_size({"width":390,"height":800}); pg.goto(f"http://127.0.0.1:{port2}/editor/index.html"); pg.wait_for_timeout(800)
    ck("editor on a phone: the button is inside the screen width", pg.evaluate("var r=document.getElementById('coffee').getBoundingClientRect();r.left>=0&&r.right<=innerWidth"))
    ck("no page error", not errs)
from PIL import Image
ck("docs/card.png is the screen only, 960 x 960", Image.open(ROOT+"/docs/card.png").size==(960,960))
print("FAILS:",fails); sys.exit(1 if fails else 0)
