# wip1124: Paste button + own 'Paste' menu on right-click anywhere on the FM-1 panel (the browser menu has none). Clipboard mocked.
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
S="/tmp/paste1124"; shutil.rmtree(S,ignore_errors=True); os.makedirs(S+"/emu"); os.makedirs(S+"/editor")
for f in ("fm1tools.js","kofi.js"): shutil.copy(ROOT+"/web/"+f, S+"/emu/"+f)
shutil.copy(ROOT+"/web/editor/index.html", S+"/editor/index.html")
class R(http.server.SimpleHTTPRequestHandler):
    def __init__(s,*a,**k): super().__init__(*a,directory=S,**k)
    def log_message(s,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),R); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
PRE=open(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha__121_.mtpreset",encoding="utf-8",errors="replace").read()
fails=[]
def ck(n,c):
    print(("ok   " if c else "FAIL ")+n)
    if not c: fails.append(n)
with sync_playwright() as p:
    b=p.chromium.launch(); ctx=b.new_context(viewport={"width":1280,"height":900}); pg=ctx.new_page(); errs=[]
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(1200)
    def setclip(txt): pg.evaluate("t=>{Object.defineProperty(navigator,'clipboard',{value:{readText:()=>Promise.resolve(t)},configurable:true})}",txt)
    def nitems(): return pg.evaluate("window.EditorItems.get().length")
    ck("a Paste button is in the bar", pg.locator("#pastebtn").count()==1)
    setclip(PRE); pg.eval_on_selector("#pastebtn","e=>e.click()"); pg.wait_for_timeout(700)
    ck("Paste button: a Patternarium text loads one preset", nitems()==1)
    pg.eval_on_selector("#clear","e=>e.click()"); pg.wait_for_timeout(300)
    ck("(cleared)", nitems()==0)
    box=pg.locator("#stage").bounding_box()
    pg.mouse.click(box["x"]+300,box["y"]+300,button="right"); pg.wait_for_timeout(300)
    ck("right-click on the panel shows our Paste menu", pg.locator("#pastemenu").is_visible())
    ck("the menu stays inside the screen", pg.evaluate("(()=>{var r=document.getElementById('pastemenu').getBoundingClientRect();return r.left>=0&&r.top>=0&&r.right<=innerWidth&&r.bottom<=innerHeight})()"))
    pg.locator("#pastemenu button").click(); pg.wait_for_timeout(700)
    ck("menu Paste loads the preset, menu closes", nitems()==1 and not pg.locator("#pastemenu").is_visible())
    pg.eval_on_selector("#clear","e=>e.click()"); pg.wait_for_timeout(300)
    pg.mouse.click(box["x"]+box["width"]-5,box["y"]+box["height"]-5,button="right"); pg.wait_for_timeout(300)
    ck("right-click near the corner: menu inside the screen", pg.evaluate("(()=>{var r=document.getElementById('pastemenu').getBoundingClientRect();return r.right<=innerWidth&&r.bottom<=innerHeight})()"))
    pg.keyboard.press("Escape"); pg.wait_for_timeout(200)
    ck("Esc closes the menu", not pg.locator("#pastemenu").is_visible())
    pg.mouse.click(box["x"]+300,box["y"]+300,button="right"); pg.wait_for_timeout(200); pg.mouse.click(5,5); pg.wait_for_timeout(200)
    ck("click elsewhere closes the menu", not pg.locator("#pastemenu").is_visible())
    setclip("hello"); pg.eval_on_selector("#pastebtn","e=>e.click()"); pg.wait_for_timeout(400)
    ck("other text: says it is not a preset, nothing loaded", "not a Microtonic" in pg.locator("#status").inner_text() and nitems()==0)
    pg.evaluate("Object.defineProperty(navigator,'clipboard',{value:{readText:()=>Promise.reject(new Error('no'))},configurable:true})")
    pg.eval_on_selector("#pastebtn","e=>e.click()"); pg.wait_for_timeout(400)
    ck("clipboard refused: says so, tells Ctrl+V", "Ctrl+V" in pg.locator("#status").inner_text())
    pg.evaluate("window.dispatchEvent(new Event('x'))")
    pg.evaluate("""(t)=>{var d=new DataTransfer();d.setData('text/plain',t);document.dispatchEvent(new ClipboardEvent('paste',{clipboardData:d,bubbles:true}))}""",PRE); pg.wait_for_timeout(700)
    ck("Ctrl+V (paste event) still works anywhere", nitems()==1)
    pg.screenshot(path="/tmp/paste1124.png")
    ck("no page error", not errs)
    b.close()
print("FAILS:",fails); sys.exit(1 if fails else 0)
