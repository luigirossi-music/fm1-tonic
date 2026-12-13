# J12 (wip1055): the PATTERN LIGHTS next to Play on each kit of web/editor/index.html. A FAKE audio player (no sound): the page's own code runs, the test sends the worklet's 'pos' messages.
# Run: python3 tests/host/editor_j12_test.py   (needs python playwright + chromium)
import json, threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
def NP(b, **k):      # wip1105: the Kits section is hidden on the page now; these tests need it
    pg = b.new_page(**k); pg.add_init_script("window.SHOW_KITS=true"); return pg
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site12",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site12",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site12/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site12/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site12/emu/")
open("/tmp/site12/emu/kit_web.wasm","wb").write(b"\0asm\1\0\0\0")
shutil.copytree(ROOT+"/kits","/tmp/site12/kits")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
FAKE="""
window.AudioContext = function(){ this.state='running'; this.destination={}; this.audioWorklet={addModule: async function(){}}; this.resume=async function(){}; };
window.AudioWorkletNode = function(){ var n=this; window.__node=n; this.port={ postMessage:function(m){ if(m.type==='init') setTimeout(function(){ n.port.onmessage({data:{type:'ready'}}); },5); window.__sent=(window.__sent||[]).concat([m.type]); } }; this.connect=function(){}; };
"""
errs=[]
def lights(pg): return pg.evaluate("Array.from(document.querySelectorAll('#kits .kitrow')).map(r=>Array.from(r.querySelectorAll('.kitlights i')).map(i=>i.classList.contains('on')))")
with sync_playwright() as p:
    b=p.chromium.launch(); pg=NP(b, viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.add_init_script(FAKE)
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(600)
    L=lights(pg); print(L)
    ck("each kit has 4 pattern lights, all dark at the start", len(L)==2 and all(len(r)==4 and not any(r) for r in L), L)
    ck("the lights have titles 'Pattern a' ..", pg.eval_on_selector("#kits .kitlights i","e=>e.title")=="Pattern a")
    pg.click("#kits button.kitplay >> nth=0"); pg.wait_for_timeout(500)
    ck("playing: the button says Stop", pg.eval_on_selector("#kits button.kitplay >> nth=0","e=>e.textContent")=="Stop")
    pg.evaluate("window.__node.port.onmessage({data:{type:'pos',pat:1,step:3,peak:0.2}})")
    L=lights(pg); ck("pattern 1 (b) lit on the playing kit only", L[0]==[False,True,False,False] and not any(L[1]), L)
    pg.evaluate("window.__node.port.onmessage({data:{type:'pos',pat:3,step:0,peak:0.2}})")
    L=lights(pg); ck("then pattern 3 (d): only one light at a time", L[0]==[False,False,False,True], L)
    pg.evaluate("window.__node.port.onmessage({data:{type:'pos',pat:0,step:0,peak:0.2}})")
    L=lights(pg); ck("loops back to a", L[0]==[True,False,False,False], L)
    pg.click("#kits button.kitplay >> nth=1"); pg.wait_for_timeout(400)
    L=lights(pg); ck("another kit started: the first kit's lights are out", not any(L[0]), L)
    pg.evaluate("window.__node.port.onmessage({data:{type:'pos',pat:2,step:0,peak:0.2}})")
    L=lights(pg); ck("the new kit's pattern c lit, the other dark", L[1]==[False,False,True,False] and not any(L[0]), L)
    pg.click("#kits button.kitplay >> nth=1"); pg.wait_for_timeout(300)
    L=lights(pg); ck("Stop: every light out", not any(L[0]) and not any(L[1]), L)
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
