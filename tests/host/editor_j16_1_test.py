# J16-1 (wip1090): the top bar of the editor: FM1 Tonic (home) + Try in browser, Back up projects, Install / update firmware. Run: python3 tests/host/editor_j16_1_test.py. Screenshot /tmp/j16_1.png
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site16",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site16",ignore_errors=True)
for d in ("editor","emu","install"): os.makedirs("/tmp/site16/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site16/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site16/emu/")
for d,t in (("emu","EMU PAGE"),("install","INSTALL PAGE")): open(f"/tmp/site16/{d}/index.html","w").write(f"<title>{t}</title><p>{t}</p>")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(400)
    links=pg.evaluate("Array.from(document.querySelectorAll('#topbar a:not(.coffee)')).map(a=>[a.classList.contains('home')?'FM1 Tonic':a.textContent.trim(),a.getAttribute('href')])")
    ck("the bar has 4 links in order: FM1 Tonic, Try in browser, Back up projects, Install / update firmware", [l[0] for l in links]==["FM1 Tonic","Try in browser","Back up projects","Install / update firmware"], links)
    ck("the hrefs are ../ ../emu/ ../emu/ (backup) ../emu/ (install): the emulator page does all three", [l[1] for l in links]==["../","../emu/","../emu/#pbk-go","../emu/#flash-h"], links)
    ck("the bar sits at the very top of the page and the old title + intro text are gone (the FM-1 comes right under the bar)", pg.evaluate("(function(){var t=document.getElementById('topbar').getBoundingClientRect(),f=document.getElementById('stage').getBoundingClientRect();return t.top<70 && f.top-t.bottom<40 && !/being built/.test(document.body.innerText)})()"))
    ck("it is a nav with a name", pg.evaluate("document.getElementById('topbar').tagName")=="NAV" and bool(pg.evaluate("document.getElementById('topbar').getAttribute('aria-label')")))
    pg.keyboard.press("Tab"); f=pg.evaluate("document.activeElement.classList.contains('home')?'FM1 Tonic':document.activeElement.textContent.trim()")
    ck("the first Tab lands on the bar (FM1 Tonic)", f=="FM1 Tonic", f)
    pg.locator("#fm1").scroll_into_view_if_needed(); pg.evaluate("window.scrollTo(0,0)")
    pg.screenshot(path="/tmp/j16_1.png", clip={"x":0,"y":0,"width":1280,"height":200})
    for txt,mark in (("Try in browser","EMU PAGE"),("Back up projects","Back"),("Install / update firmware","INSTALL PAGE")):
        pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(200)
        pg.click(f"#topbar a:has-text('{txt}')"); pg.wait_for_timeout(300)
        ck(f"'{txt}' opens its page ({pg.url.split('/')[-2]})", pg.url.split('#')[0].rstrip('/').split('/')[-1]=="emu" and pg.url.split('#')[1:]==({"Try in browser":[],"Back up projects":["pbk-go"],"Install / update firmware":["flash-h"]}[txt]), pg.url)
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(200)
    pg.set_viewport_size({"width":375,"height":800}); pg.wait_for_timeout(200)
    ck("narrow phone (375 px): the bar wraps, the page does not scroll sideways", pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"), pg.evaluate("[document.documentElement.scrollWidth,document.documentElement.clientWidth]"))
    pg.evaluate("document.documentElement.setAttribute('data-theme','dark')")
    col=pg.evaluate("getComputedStyle(document.querySelector('#topbar a[data-tool=emu]')).color")
    ck("dark theme: the links are readable (not black on black)", col!="rgb(0, 0, 0)", col)
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
