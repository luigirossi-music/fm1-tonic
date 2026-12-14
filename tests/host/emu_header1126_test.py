# wip1126: emulator page header (Install & Backup, Tools menu), Read more triangles in Credits + Install, cheat sheet link opens the nested details.
import threading, http.server, socketserver, shutil, os
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
S="/tmp/emu1126"; shutil.rmtree(S,ignore_errors=True); os.makedirs(S+"/emu")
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
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900}); errs=[]
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/emu/index.html"); pg.wait_for_timeout(1200)
    names=pg.evaluate("[...document.querySelectorAll('.hbtns > *:not(.tsep)')].map(e=>e.textContent.trim())")
    ck("menu order (wip1168): Install & Backup, Editor, Tools, then What's new...", names[0]=="Install & Backup" and names[1]=="Editor" and names[2].startswith("Tools") and names[3].startswith("What") and names[4]=="Future updates" and names[5].startswith("User manual") and names[6]=="Cheat sheet")
    ck("Tools menu closed at start", not pg.locator("#toolsmenu").is_visible())
    pg.locator("#toolsbtn").click(); pg.wait_for_timeout(200)
    ck("Tools opens 3 entries (Editor is in the header now)", pg.locator("#toolsmenu a").count()==3 and pg.locator("#toolsmenu").is_visible())
    pg.keyboard.press("Escape"); pg.wait_for_timeout(150)
    ck("Esc closes, focus back on Tools", not pg.locator("#toolsmenu").is_visible() and pg.evaluate("document.activeElement.id")=="toolsbtn")
    for txt,anchor in (("Receive projects","recv-h"),("Restore projects","prs-h"),("Upload / export .mtpresets","xmt-h")):
        pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300); pg.locator("#toolsbtn").click(); pg.locator("#toolsmenu a",has_text=txt).click(); pg.wait_for_timeout(900)
        ck("Tools > "+txt+" goes to its section", pg.evaluate("location.hash")=="#"+anchor and not pg.locator("#toolsmenu").is_visible())
    pg.evaluate("window.scrollTo(0,0)"); pg.wait_for_timeout(300)
    pg.locator("#toolsbtn").click(); pg.mouse.click(5,600); pg.wait_for_timeout(200)
    ck("click elsewhere closes it", not pg.locator("#toolsmenu").is_visible())
    d=pg.locator("details.more")
    ck("3 Read more triangles, all closed", d.count()==3 and pg.evaluate("[...document.querySelectorAll('details.more')].every(x=>!x.open)"))
    ck("credits: With thanks is hidden until opened", not pg.get_by_text("With thanks.").is_visible())
    pg.locator("details.more").nth(0).locator(":scope > summary").click(); pg.wait_for_timeout(200)
    ck("credits Read more shows With thanks", pg.get_by_text("With thanks.").is_visible())
    pg.locator("details.more").nth(0).locator(":scope > summary").click()
    ck("install: backup and warning text hidden until opened", not pg.get_by_text("This is custom firmware").is_visible() and not pg.locator("details.more p.fine", has_text="downloads one zip").first.is_visible())
    pg.locator("details.more").nth(2).locator(":scope > summary").click(); pg.wait_for_timeout(200)
    ck("install Read more shows the custom firmware text", pg.get_by_text("This is custom firmware").is_visible())
    pg.evaluate("document.querySelectorAll('details.more').forEach(x=>x.open=false)")
    pg.locator(".hbtns a", has_text="Cheat sheet").click(); pg.wait_for_timeout(600)
    ck("Cheat sheet link opens credits + the cheat sheet", pg.evaluate("document.getElementById('cheat').open && document.getElementById('cheat').closest('details.more').open"))
    ck("no page error", not errs)
    b.close()
print("FAILS:",fails); import sys; sys.exit(1 if fails else 0)
