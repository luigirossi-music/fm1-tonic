# wip1166: NO question before the send any more. SEND TO FM1 -> confirm dialog -> sending as always; AFTER a send that went through the plain
# Buy me a coffee pop-up (kofi.js, untouched) opens in front of the person. A send that failed opens nothing. Ko-fi is MOCKED (no network).
import threading, http.server, socketserver, os, shutil, sys
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
SITE="/tmp/site1166"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=SITE,**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
shutil.rmtree(SITE,ignore_errors=True)
for d in ("editor","emu"): os.makedirs(SITE+"/"+d)
shutil.copy(ROOT+"/web/editor/index.html",SITE+"/editor/"); shutil.copy(ROOT+"/web/fm1tools.js",SITE+"/emu/"); shutil.copy(ROOT+"/web/kofi.js",SITE+"/emu/")
shutil.rmtree("/tmp/pre1166",ignore_errors=True); os.makedirs("/tmp/pre1166")
for n in ("plain_d","plain_e"): shutil.copy(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp","/tmp/pre1166/"+n+".tnp")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
KOFI='''<html><body style="margin:0;font-family:system-ui,Arial;background:#f9f9f9;color:#1c1c1e;padding:22px">
<div style="font-size:13px;color:#777">STAND-IN for the Ko-fi box (the real one is Ko-fi's own)</div>
<h2 style="margin:6px 0 14px">Support Luigi Rossi</h2>
<div style="display:flex;gap:8px;margin-bottom:14px"><div style="flex:1;border:1px solid #ccc;border-radius:8px;padding:12px;background:#fff">&#9749; x 1</div><div style="flex:1;border:1px solid #ccc;border-radius:8px;padding:12px;background:#fff">&#9749; x 3</div><div style="flex:1;border:1px solid #ccc;border-radius:8px;padding:12px;background:#fff">&#9749; x 5</div></div>
<div style="border:1px solid #ccc;border-radius:8px;padding:12px;background:#fff;margin-bottom:14px">&euro; 5</div>
<div style="background:#29abe0;color:#fff;font-weight:700;text-align:center;padding:14px;border-radius:8px">Donate</div></body></html>'''
MOCK="""(function(){ window.__used=[1,2,3]; navigator.requestMIDIAccess=async function(){return {};};
  PB.find=async function(){return {link:{lost:false,close(){}},name:'FM-1 mock'};};
  PB.presetFilled=async function(){var m=new Set();window.__used.forEach(function(n){m.add(PB.slotOf(n));});return {main:m,ext:new Set(),places:true};};
  window.__calls=0; PB.restorePlace=async function(l,s,it,ev){window.__calls++;ev('progress',100);window.__used.push(PB.placeNo(s));return 0;}; })();"""
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    frames=[]
    pg.context.route("https://ko-fi.com/**",lambda r: (frames.append(r.request.url), r.fulfill(status=200,content_type="text/html",body=KOFI)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(400)
    pg.evaluate(MOCK)
    pg.set_input_files("#pick",["/tmp/pre1166/plain_d.tnp","/tmp/pre1166/plain_e.tnp"]); pg.wait_for_timeout(600)
    pop=lambda: pg.evaluate("(function(){var a=document.getElementById('kofi-pop');return !!a&&!a.hidden})()")
    dlgopen=lambda: pg.evaluate("document.getElementById('confirm').open")
    def send(): pg.evaluate("document.dispatchEvent(new CustomEvent('fm1panel-send'))"); pg.wait_for_timeout(500)
    ck("no KofiAsk any more", pg.evaluate("typeof window.KofiAsk")=="undefined" and pg.evaluate("typeof window.KofiOpen")=="function")
    send()
    ck("SEND TO FM1: the confirm dialog comes first, no coffee pop-up", dlgopen() and not pop() and not frames)
    pg.click("#confirm button:not(.plain)"); pg.wait_for_timeout(1500)
    ck("the mock FM-1 got the presets", pg.evaluate("window.__calls")>=1, pg.evaluate("window.__calls"))
    ck("wip1173: first the big SENT TO FM1 is on the screen of the panel, the pop-up is not open yet", pg.evaluate("!!document.getElementById('fm1-screenmsg')") and not pop())
    pg.wait_for_timeout(2600)
    ck("wip1173: then the message is gone (screen back as it was)", pg.evaluate("!document.getElementById('fm1-screenmsg')"))
    ck("after the send the Buy me a coffee pop-up is open in front", pop())
    ck("it is the plain pop-up with the Ko-fi frame", pg.evaluate("(document.querySelector('#kofi-pop iframe')||{}).src||''").startswith("https://ko-fi.com/luigirossi"), frames)
    pg.screenshot(path="/tmp/coffee_after_1166.png")
    pg.click("#kofi-pop .kofi-x"); pg.wait_for_timeout(200)
    ck("X closes it, nothing else changes", not pop())
    ck("status says the send went well", "Sent" in pg.inner_text("#status"))
    # wip1174 (job 5): a second send inside the 5 minutes: SENT TO FM1 shows, NO pop-up; after the 5 minutes it opens again
    def again(): pg.set_input_files("#pick",["/tmp/pre1166/plain_d.tnp","/tmp/pre1166/plain_e.tnp"]); pg.wait_for_timeout(500); send(); pg.click("#confirm button:not(.plain)"); pg.wait_for_timeout(1500)
    again()
    ck("wip1174: second send inside 5 min: the big message shows", pg.evaluate("!!document.getElementById('fm1-screenmsg')"))
    pg.wait_for_timeout(2600)
    ck("wip1174: second send inside 5 min: message gone, NO pop-up", pg.evaluate("!document.getElementById('fm1-screenmsg')") and not pop())
    pg.evaluate("EditorState.coffeeAt -= 300001")
    again(); pg.wait_for_timeout(2600)
    ck("wip1174: after the 5 minutes the pop-up opens again", pop())
    pg.click("#kofi-pop .kofi-x"); pg.wait_for_timeout(200)
    pg.evaluate("window.__fail=1; PB.restorePlace=async function(){return 5;}")
    pg.set_input_files("#pick",["/tmp/pre1166/plain_d.tnp"]); pg.wait_for_timeout(300)
    pg.evaluate("window.__used=[]"); pg.reload(); pg.wait_for_timeout(400); pg.evaluate(MOCK)
    pg.evaluate("PB.restorePlace=async function(){return 5;}")
    pg.set_input_files("#pick",["/tmp/pre1166/plain_d.tnp"]); pg.wait_for_timeout(600)
    send(); pg.click("#confirm button:not(.plain)"); pg.wait_for_timeout(1200)
    ck("a send that FAILED opens no pop-up", not pop(), pg.inner_text("#status"))
    ck("no page errors", not errs, errs)
    b.close()
print("ALL OK" if not fails else "FAILS: "+str(fails)); sys.exit(1 if fails else 0)
