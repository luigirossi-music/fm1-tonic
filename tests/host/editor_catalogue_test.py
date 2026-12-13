# wip1105: the pack CATALOGUE down the editor (cards: cover, title, number of presets, colour; click = the pack opens on the FM-1 screen); the classic kits are not shown.
import threading, http.server, socketserver, os, shutil, sys
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
SITE="/tmp/sitecat"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=SITE,**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
shutil.rmtree(SITE,ignore_errors=True)
for d in ("editor","emu"): os.makedirs(SITE+"/"+d)
shutil.copy(ROOT+"/web/editor/index.html",SITE+"/editor/"); shutil.copy(ROOT+"/web/fm1tools.js",SITE+"/emu/")
shutil.copytree(ROOT+"/kits",SITE+"/kits"); shutil.copytree(ROOT+"/packs",SITE+"/packs")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(800)
    ck("catalogue visible", pg.evaluate("!document.getElementById('catalogue').hidden"))
    ck("3 cards (hidden classics not listed)", pg.evaluate("document.querySelectorAll('#catgrid .card').length")==3)
    ck("order ibiza, berlin, technostalgia", pg.evaluate("[...document.querySelectorAll('#catgrid .card')].map(c=>c.dataset.pack)")==["ibiza-old-school","berlin-spots","technostalgia"])
    ck("card texts", pg.evaluate("[...document.querySelectorAll('#catgrid .card')].map(c=>c.querySelector('.ct').textContent+'|'+c.querySelector('.cn').textContent)")==["IBIZA OLD SCHOOL|10 presets","BERLIN SPOTS|4 presets","TECHNOSTALGIA|4 presets"])
    ck("cover src", pg.evaluate("[...document.querySelectorAll('#catgrid .cv')].map(i=>i.getAttribute('src'))")==["../packs/ibiza-old-school/cover.jpg","../packs/berlin-spots/cover.jpg","../packs/technostalgia/cover.jpg"])
    ck("covers load", pg.evaluate("[...document.querySelectorAll('#catgrid .cv')].every(i=>i.complete&&i.naturalWidth>0)"))
    ck("kits section hidden", pg.evaluate("document.getElementById('kits').hidden"))
    ck("pack closed at start", pg.evaluate("FM1Panel.packInfo().open")==False)
    pg.click("#catgrid .card[data-pack=berlin-spots]"); pg.wait_for_timeout(300)
    i=pg.evaluate("FM1Panel.packInfo()"); l=pg.evaluate("FM1Panel.packList()")
    ck("click opens the pack", i["open"] and l[i["pack"]]["id"]=="berlin-spots", i)
    pg.click("#catgrid .card[data-pack=ibiza-old-school]"); pg.wait_for_timeout(300)
    i=pg.evaluate("FM1Panel.packInfo()"); l=pg.evaluate("FM1Panel.packList()")
    ck("other card switches pack, highlight on 1", i["open"] and l[i["pack"]]["id"]=="ibiza-old-school" and i["sel"]==0, i)
    ck("openPack unknown id = false", pg.evaluate("FM1Panel.openPack('nope')")==False)
    ck("no page errors", not errs, errs)
    # no index (kits/packs missing): catalogue stays hidden
    shutil.rmtree(SITE+"/packs")
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(600)
    ck("no packs = catalogue hidden", pg.evaluate("document.getElementById('catalogue').hidden"))
    b.close()
print("ALL OK" if not fails else "FAILED: "+", ".join(fails)); sys.exit(1 if fails else 0)
