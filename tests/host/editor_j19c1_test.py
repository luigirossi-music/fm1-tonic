# J19c-1 (wip1085): the 30 keys are buttons: click / Enter / Space fire the event 'fm1panel-key' {place}. Nothing else happens yet. Run: python3 tests/host/editor_j19c1_test.py (python playwright + chromium)
import threading, http.server, socketserver, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site19c1",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site19c1",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site19c1/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site19c1/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site19c1/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(500)
    pg.evaluate("window.__keys=[]; document.addEventListener('fm1panel-key', e=>window.__keys.push(e.detail.place))")
    keys=lambda: pg.evaluate("window.__keys")
    ck("30 keys, each a button reachable by Tab (tabindex 0, role button, pointer)", pg.evaluate("Array.from(document.querySelectorAll('[data-place]')).every(g=>g.getAttribute('tabindex')==='0' && g.getAttribute('role')==='button' && g.style.cursor==='pointer')") and pg.evaluate("document.querySelectorAll('[data-place]').length")==30)
    pg.click("[data-place='1']"); pg.click("[data-place='17']"); pg.click("[data-place='30']")
    ck("clicks on 1, 17, 30 fire the event with that place, in order", keys()==[1,17,30], keys())
    pg.evaluate("window.__keys.length=0; document.querySelector('[data-place=\"5\"]').focus()"); pg.keyboard.press("Enter")
    ck("Enter on the focused key 5 fires it", keys()==[5], keys())
    pg.keyboard.press(" ")
    ck("Space on the focused key fires it (pack closed)", keys()==[5,5], keys())
    pg.evaluate("window.__keys.length=0")
    ck("pressKey(0) and pressKey(31) = false, no event", pg.evaluate("[FM1Panel.pressKey(0), FM1Panel.pressKey(31), FM1Panel.pressKey('x')]")==[False,False,False] and keys()==[])
    ck("pressKey(12) = true and fires it", pg.evaluate("FM1Panel.pressKey(12)")==True and keys()==[12])
    # with a pack open the SPACE shortcut belongs to PLAY (as for Connect): a focused key does not fire
    pg.evaluate("window.__keys.length=0"); pg.click("#fm1-packsbtn"); pg.wait_for_timeout(200)
    pg.evaluate("document.querySelector('[data-place=\"3\"]').focus()"); pg.keyboard.press(" ")
    ck("pack open: SPACE on a focused key is PLAY (no key event)", keys()==[], keys())
    ck("no page error", errs==[], errs)
    b.close()
print("FAILS:",fails)
