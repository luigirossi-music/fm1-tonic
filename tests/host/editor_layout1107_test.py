# wip1107: player layout: UP / DOWN = previous / next PACK, LEFT / RIGHT = previous / next PRESET (keys of the keyboard, clicks, old names), PLAY left.
import threading, http.server, socketserver, os, shutil, sys
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
SITE="/tmp/site1107"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=SITE,**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
shutil.rmtree(SITE,ignore_errors=True)
for d in ("editor","emu"): os.makedirs(SITE+"/"+d)
shutil.copy(ROOT+"/web/editor/index.html",SITE+"/editor/"); shutil.copy(ROOT+"/web/fm1tools.js",SITE+"/emu/")
shutil.copytree(ROOT+"/packs",SITE+"/packs")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(700)
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(300)
    info=lambda: pg.evaluate("FM1Panel.packInfo()")
    ck("6 keys: DOWNLOAD UP DOWN LEFT RIGHT PLAYBIG", pg.evaluate("[...document.querySelectorAll('#fm1-packkeys [data-btn]')].map(g=>g.dataset.btn).sort().join()")=="DOWN,DOWNLOAD,LEFT,PLAYBIG,RIGHT,UP")
    pg.keyboard.press("ArrowDown"); pg.wait_for_timeout(100)
    ck("arrow down key = next pack", info()["pack"]==1 and info()["sel"]==0, info())
    pg.keyboard.press("ArrowUp"); pg.wait_for_timeout(100)
    ck("arrow up key = previous pack", info()["pack"]==0, info())
    pg.keyboard.press("ArrowRight"); pg.keyboard.press("ArrowRight"); pg.keyboard.press("ArrowLeft")
    ck("right, right, left = preset 2 (sel 1), same pack", info()["sel"]==1 and info()["pack"]==0, info())
    pg.click("[data-btn=RIGHT]"); ck("click RIGHT = next preset", info()["sel"]==2, info())
    pg.click("[data-btn=DOWN]"); pg.wait_for_timeout(100); ck("click DOWN = next pack, highlight 1", info()["pack"]==1 and info()["sel"]==0, info())
    pg.evaluate("FM1Panel.press('PREV')"); ck("old name PREV still = previous pack", info()["pack"]==0, info())
    pg.evaluate("FM1Panel.press('REC')"); ck("old name REC still = next preset", info()["sel"]==1, info())
    ck("GLO and REC hidden while a pack is open", pg.evaluate("['GLO','REC'].every(k=>document.querySelector('#fm1 > [data-btn='+k+']').getAttribute('display')==='none')"))
    ck("the DOWNLOAD key sits in the REC place (x, y, 64 x 56)", pg.evaluate("(function(){var r=document.querySelector('[data-btn=DOWNLOAD] rect:nth-of-type(2)');return r.getAttribute('width')+'x'+r.getAttribute('height')})()")=="64x56")
    pg.evaluate("window.__sent=0; document.addEventListener('fm1panel-sendpreset',function(){window.__sent++})")
    pg.click("[data-btn=DOWNLOAD]"); pg.wait_for_timeout(200)
    ck("click on DOWNLOAD = the same as the purple SEND PRESET (event fm1panel-sendpreset)", pg.evaluate("window.__sent")>=1, pg.evaluate("window.__sent"))
    ck("PACKS button: a lit blue pill in the top bar, pressed (glowing more) when the pack is open", pg.evaluate("getComputedStyle(document.getElementById('fm1-packsbtn')).height")=="38px" and pg.evaluate("document.getElementById('fm1-packsbtn').getAttribute('aria-pressed')")=="true")
    # wip1108: at the edge of a pack LEFT / RIGHT go to the previous / next pack
    pg.evaluate("FM1Panel.openPack('ibiza-old-school')"); n=pg.evaluate("FM1Panel.packList()[0].n")
    pg.keyboard.press("ArrowLeft"); pg.wait_for_timeout(100); I=info()
    ck("LEFT on the first preset of pack 1 = LAST preset of the previous pack (cycle; 3 packs: the last one)", I["pack"]==2 and I["sel"]==pg.evaluate("FM1Panel.packList()[2].n")-1, I)
    pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(100); I=info()
    ck("RIGHT on the last preset of the last pack = FIRST preset of the next pack", I["pack"]==0 and I["sel"]==0, I)
    for _ in range(n-1): pg.keyboard.press("ArrowRight")
    ck("RIGHT x (n-1) = the last preset, still pack 1", info()["pack"]==0 and info()["sel"]==n-1, info())
    pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(100)
    ck("one more RIGHT = pack 2, preset 1", info()["pack"]==1 and info()["sel"]==0, info())
    ck("no page errors", not errs, errs)
    b.close()
print("ALL OK" if not fails else "FAILED: "+", ".join(fails)); sys.exit(1 if fails else 0)
