# wip1127: emulator header = the editor's blue pill; What's new = purple breathing glow (1.8 s), same as PACKS on the editor.
import threading, http.server, socketserver, shutil, os
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
S="/tmp/emu1127"; shutil.rmtree(S,ignore_errors=True); os.makedirs(S+"/emu")
for f,d in (("emu/index.html","emu/index.html"),("kofi.js","emu/kofi.js"),("fm1tools.js","emu/fm1tools.js")): shutil.copy(ROOT+"/web/"+f,S+"/"+d)
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=S,**k)
    def log_message(s,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),H); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
fails=[]
def ck(n,c):
    print(("ok   " if c else "FAIL ")+n)
    if not c: fails.append(n)
def cs(pg,sel,prop): return pg.evaluate("(a)=>getComputedStyle(document.querySelector(a[0]))[a[1]]",[sel,prop])
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900}); errs=[]
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/emu/index.html"); pg.wait_for_timeout(1200)
    for sel,name in ((".hbtns a.tl","Install & Backup"),("#toolsbtn","Tools"),("#upbtn","Future updates"),(".hbtns a.man","User manual")):
        ck(name+": blue pill like the editor (38 px, radius 19, #2b7de9, ring #8cc8ff)", cs(pg,sel,"height")=="38px" and cs(pg,sel,"borderTopLeftRadius")=="19px" and cs(pg,sel,"backgroundColor")=="rgb(43, 125, 233)" and cs(pg,sel,"borderTopColor")=="rgb(140, 200, 255)" and cs(pg,sel,"color")=="rgb(255, 255, 255)")
    ck("What's new: purple breathing glow (packbreath, 1.8 s, purple ring)", cs(pg,"#nbtn","animationName")=="packbreath" and abs(float(cs(pg,"#nbtn","animationDuration").rstrip("s"))-1.8)<0.01 and cs(pg,"#nbtn","borderTopColor")=="rgb(199, 125, 255)")
    ck("Future updates: no glow", cs(pg,"#upbtn","animationName")=="none")
    ck("Buy me a coffee: still yellow, same 38 px pill", cs(pg,"#coffee","height")=="38px" and cs(pg,"#coffee","backgroundColor")=="rgb(255, 221, 0)")
    ck("header buttons: no sideways scroll, glow not clipped (overflow visible)", cs(pg,".hbtns","overflowX")=="visible" and pg.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    ck("coffee on the SAME line as the pills", pg.evaluate("(()=>{const c=document.getElementById('coffee').getBoundingClientRect(),n=document.getElementById('nbtn').getBoundingClientRect();return Math.abs(c.top-n.top)<3})()"))
    pg.screenshot(path="/tmp/emu_header_1127.png",clip={"x":0,"y":0,"width":1280,"height":220})
    pr=b.new_page(viewport={"width":1280,"height":900}); pr.emulate_media(reduced_motion="reduce")
    pr.goto(f"http://127.0.0.1:{port}/emu/index.html"); pr.wait_for_timeout(800)
    ck("reduced motion: no breathing, steady purple glow stays", cs(pr,"#nbtn","animationName")=="none" and "180, 76, 255" in cs(pr,"#nbtn","boxShadow"))
    ph=b.new_page(viewport={"width":420,"height":800}); ph.goto(f"http://127.0.0.1:{port}/emu/index.html"); ph.wait_for_timeout(800)
    ck("phone 420: pills wrap, no sideways scroll", ph.evaluate("document.documentElement.scrollWidth<=innerWidth"))
    ph.screenshot(path="/tmp/emu_header_1127_phone.png",clip={"x":0,"y":0,"width":420,"height":420})
    ck("no page errors", not errs)
    b.close()
print("ALL OK" if not fails else "FAILED: "+str(len(fails)))
raise SystemExit(1 if fails else 0)
