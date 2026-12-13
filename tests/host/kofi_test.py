# wip1120: the Buy me a coffee pop-up (web/kofi.js) on the emulator + editor pages. Ko-fi itself is mocked (no network).
# Run: python3 tests/host/kofi_test.py (python playwright + chromium)
import threading, http.server, socketserver, sys, os
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
import shutil
S="/tmp/kofisite"; shutil.rmtree(S,ignore_errors=True); os.makedirs(S+"/emu"); os.makedirs(S+"/editor")   # the built site layout (build.sh copies kofi.js into emu/)
for f in ("index.html","fm1tools.js","kofi.js"):
    shutil.copy(ROOT+("/web/emu/index.html" if f=="index.html" else "/web/"+f), S+"/emu/"+f)
shutil.copy(ROOT+"/web/editor/index.html", S+"/editor/index.html")
class R(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=S,**k)
    def log_message(s,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),R); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
fails=[]
def ck(n,c):
    print(("ok   " if c else "FAIL ")+n)
    if not c: fails.append(n)
with sync_playwright() as p:
    b=p.chromium.launch()
    for name in ("emu","editor"):
        for vp in ({"width":1280,"height":900},{"width":390,"height":700}):
            pg=b.new_page(viewport=vp); errs=[]; asked=[]
            pg.on("pageerror",lambda e: errs.append(str(e)))
            def route(r):
                u=r.request.url
                if "ko-fi.com" in u: asked.append(u); r.fulfill(status=200,content_type="text/html",body="<body style='background:#fff'>KOFI MOCK</body>")
                else: r.continue_()
            pg.route("**/*",route)
            pg.goto(f"http://127.0.0.1:{port}/{name}/index.html"); pg.wait_for_timeout(1000)
            tag=f"{name} {vp['width']}: "
            ck(tag+"no Ko-fi request before the click", not asked and pg.locator("#kofi-pop").count()==0)
            pg.locator("#coffee").click(); pg.wait_for_timeout(600)
            ck(tag+"click opens the pop-up (no new tab)", pg.locator("#kofi-pop").is_visible() and len(pg.context.pages)==1)
            ck(tag+"the iframe loads ko-fi.com/luigirossi embed", any("ko-fi.com/luigirossi/?hidefeed=true&widget=true&embed=true" in u for u in asked))
            r=pg.evaluate("(()=>{var c=document.querySelector('#kofi-pop .kofi-card').getBoundingClientRect();return c.left>=0&&c.right<=innerWidth&&c.top>=0&&c.bottom<=innerHeight})()")
            ck(tag+"the card fits inside the screen", r)
            ck(tag+"no hint sentence in the pop-up", pg.locator("#kofi-pop .kofi-hint").count()==0)
            ck(tag+"fallback link goes to ko-fi.com/luigirossi", pg.locator("#kofi-pop .kofi-note a").get_attribute("href")=="https://ko-fi.com/luigirossi")
            if vp["width"]==1280 and name=="editor": pg.screenshot(path="/tmp/kofi_editor.png")
            pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
            ck(tag+"Esc closes it, focus back on the coffee link", not pg.locator("#kofi-pop").is_visible() and pg.evaluate("document.activeElement.id")=="coffee")
            pg.locator("#coffee").click(); pg.wait_for_timeout(200); pg.locator("#kofi-pop").click(position={"x":3,"y":3}); pg.wait_for_timeout(200)
            ck(tag+"click on the dark backdrop closes it", not pg.locator("#kofi-pop").is_visible())
            pg.locator("#coffee").click(); pg.wait_for_timeout(200); pg.locator(".kofi-x").click(); pg.wait_for_timeout(200)
            ck(tag+"the X closes it; page scroll restored", not pg.locator("#kofi-pop").is_visible() and pg.evaluate("document.documentElement.style.overflow")=="")
            n=pg.locator("#kofi-pop iframe").count()
            pg.locator("#coffee").click(); pg.wait_for_timeout(200)
            ck(tag+"opens again with the same single iframe", pg.locator("#kofi-pop iframe").count()==n==1)
            pg.keyboard.press("Escape")
            with pg.context.expect_page() as np:
                pg.locator("#coffee").click(modifiers=["Control"])
            pg.wait_for_timeout(300)
            ck(tag+"ctrl-click is left to the browser: a new tab, no pop-up", len(pg.context.pages)==2 and not pg.locator("#kofi-pop").is_visible())
            ck(tag+"no page error", not errs)
            pg.close()
    b.close()
print("FAILS:",fails); sys.exit(1 if fails else 0)
