# wip1140: the button row under the panel is out of sight (still in the page); the packs section comes up right under the panel.
import os, sys
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
fails=[]
def ck(n,c,i=""):
    print(("ok   " if c else "FAIL ")+n+(" "+str(i) if (i and not c) else ""))
    if not c: fails.append(n)
import http.server, socketserver, threading, shutil
SITE="/tmp/siteoff"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=SITE,**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]; threading.Thread(target=srv.serve_forever,daemon=True).start()
shutil.rmtree(SITE,ignore_errors=True)
for d in ("editor","emu"): os.makedirs(SITE+"/"+d)
shutil.copy(ROOT+"/web/editor/index.html",SITE+"/editor/"); shutil.copy(ROOT+"/web/fm1tools.js",SITE+"/emu/"); shutil.copytree(ROOT+"/packs",SITE+"/packs")
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(800)
    ck("the button row is not visible (1 px, clipped)", pg.evaluate("(()=>{const b=document.querySelector('.bar.offrow').getBoundingClientRect();return b.width<=1&&b.height<=1})()"))
    ck("its buttons are still in the page", pg.evaluate("['pick','pickdir','pastebtn','connect','disconnect','send','clear'].every(i=>document.getElementById(i))"))
    sv=pg.evaluate("document.getElementById('fm1').getBoundingClientRect().bottom"); ct=pg.evaluate("document.getElementById('catalogue').getBoundingClientRect().top")
    ck("packs come up right under the panel (gap < 140 px, status line included)", 0<ct-sv<140, (sv,ct))
    st=pg.evaluate("document.getElementById('statusBox').getBoundingClientRect().top")
    ck("the status line sits under the panel, above the packs", sv<=st<ct, (sv,st,ct))
    pg.focus("#pastebtn"); ck("a keyboard user who tabs in sees the row again", pg.evaluate("document.getElementById('pastebtn').getBoundingClientRect().width>20"))
    pg.evaluate("document.activeElement.blur()")
    pg.screenshot(path="/tmp/offrow1140.png")
    ck("no page errors", not errs, errs); b.close()
print("ALL OK" if not fails else "FAILED: "+", ".join(fails)); sys.exit(1 if fails else 0)
