# J17b1 (wip1079): the DOOR of the kit player for pack presets: window.KitPlayer.playBuffer(id, arrayBuffer) / .stop(). A FAKE audio player (no sound): the page's own code runs, the test reads the messages sent to the worklet.
# Run: python3 tests/host/editor_j17b1_test.py   (needs python playwright + chromium)
import threading, http.server, socketserver, os, shutil
from playwright.sync_api import sync_playwright
def NP(b, **k):      # wip1105: the Kits section is hidden on the page now; these tests need it
    pg = b.new_page(**k); pg.add_init_script("window.SHOW_KITS=true"); return pg
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site17b1",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site17b1",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site17b1/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site17b1/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site17b1/emu/")
open("/tmp/site17b1/emu/kit_web.wasm","wb").write(b"\0asm\1\0\0\0")
shutil.copytree(ROOT+"/kits","/tmp/site17b1/kits")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
def fake(bad=False):
    return """
window.__msgs=[];
window.AudioContext = function(){ this.state='running'; this.destination={}; this.audioWorklet={addModule: async function(){ %s }}; this.resume=async function(){}; };
window.AudioWorkletNode = function(){ var n=this; window.__node=n; this.port={ postMessage:function(m){ if(m.type==='init') setTimeout(function(){ n.port.onmessage({data:{type:'ready'}}); },5); window.__msgs.push({type:m.type, len: m.tnp ? m.tnp.byteLength : 0}); } }; this.connect=function(){}; };
""" % ("throw new Error('no worklet');" if bad else "")
errs=[]
def msgs(pg): return pg.evaluate("window.__msgs.filter(m=>m.type!=='init').map(m=>m.type+(m.len?':'+m.len:''))")
def reset(pg): pg.evaluate("window.__msgs=window.__msgs.filter(m=>m.type==='init')")
def kitbtns(pg): return pg.eval_on_selector_all("#kits button.kitplay","e=>e.map(x=>x.textContent)")
def lights(pg): return pg.evaluate("Array.from(document.querySelectorAll('#kits .kitlights i')).some(i=>i.classList.contains('on'))")
BUF="new ArrayBuffer(1960)"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=NP(b, viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.add_init_script(fake())
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(600)
    ck("the door exists: playBuffer and stop", pg.evaluate("typeof KitPlayer.playBuffer==='function' && typeof KitPlayer.stop==='function' && typeof KitPlayer.state==='function'"))
    ck("nothing playing at the start, stop() = false and sends nothing", pg.evaluate("KitPlayer.stop()")==False and msgs(pg)==[])
    ck("no id / empty buffer = false, nothing sent", pg.evaluate("(async()=>[await KitPlayer.playBuffer('', new ArrayBuffer(10)), await KitPlayer.playBuffer('pack:x.tnp', new ArrayBuffer(0)), await KitPlayer.playBuffer('pack:x.tnp', null)])()")==[False,False,False] and msgs(pg)==[])
    ok=pg.evaluate(f"KitPlayer.playBuffer('pack:Marchiav.tnp', {BUF})")
    ck("playBuffer = true, the worklet got 'play' with the 1960 bytes", ok==True and msgs(pg)==["play:1960"], msgs(pg))
    s=pg.evaluate("KitPlayer.state()"); ck("state: playing, kit = the id", s["playing"]==True and s["kit"]=="pack:Marchiav.tnp", s)
    ck("no kit button says Stop, no pattern light lit", kitbtns(pg)==["Play"]*len(kitbtns(pg)) and len(kitbtns(pg))>0 and not lights(pg), kitbtns(pg))
    reset(pg)
    ck("a second pack preset: stop first, then play", pg.evaluate(f"KitPlayer.playBuffer('pack:Other.tnp', {BUF})") and msgs(pg)==["stop","play:1960"], msgs(pg))
    ck("the buffer is copied (the caller's one is not handed away)", pg.evaluate("(async()=>{var a=new ArrayBuffer(1960); await KitPlayer.playBuffer('pack:Copy.tnp', a); return a.byteLength})()")==1960)
    reset(pg)
    ck("stop() = true, 'stop' sent, state not playing", pg.evaluate("KitPlayer.stop()")==True and msgs(pg)==["stop"] and pg.evaluate("KitPlayer.state().playing")==False and pg.evaluate("KitPlayer.state().kit")==None)
    reset(pg); ck("a second stop() = false, nothing sent", pg.evaluate("KitPlayer.stop()")==False and msgs(pg)==[])
    # kit playing -> pack preset
    pg.click("#kits button.kitplay >> nth=0"); pg.wait_for_timeout(500)
    ck("a kit plays: its button says Stop", kitbtns(pg)[0]=="Stop" and pg.evaluate("KitPlayer.state().playing"), kitbtns(pg))
    pg.evaluate("window.__node.port.onmessage({data:{type:'pos',pat:1,step:3,peak:0.2}})"); ck("its pattern light is lit", lights(pg))
    reset(pg)
    pg.evaluate(f"KitPlayer.playBuffer('pack:Marchiav.tnp', {BUF})")
    ck("pack preset over a kit: stop sent before play", msgs(pg)==["stop","play:1960"], msgs(pg))
    ck("the kit's button is back to Play and its lights are out", kitbtns(pg)==["Play"]*len(kitbtns(pg)) and not lights(pg), kitbtns(pg))
    pg.evaluate("window.__node.port.onmessage({data:{type:'pos',pat:2,step:0,peak:0.2}})"); ck("player positions of a pack preset light no kit row", not lights(pg))
    # pack preset playing -> kit
    reset(pg); pg.click("#kits button.kitplay >> nth=1"); pg.wait_for_timeout(500)
    s=pg.evaluate("KitPlayer.state()")
    ck("a kit started over a pack preset: it plays (Stop on its button), the player got 'play'", s["playing"] and s["kit"] and not s["kit"].startswith("pack:") and kitbtns(pg)[1]=="Stop" and "play:" in "".join(msgs(pg)), (s,msgs(pg)))
    ck("stop() with a kit playing stops it too (the door is the one stop)", pg.evaluate("KitPlayer.stop()")==True and kitbtns(pg)==["Play"]*len(kitbtns(pg)))
    ck("no page error (first page)", errs==[], errs)
    # the player cannot start
    errs2=[]; pg2=NP(b, ); pg2.on("pageerror",lambda e: errs2.append(str(e))); pg2.add_init_script(fake(True))
    pg2.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg2.wait_for_timeout(600)
    r=pg2.evaluate(f"KitPlayer.playBuffer('pack:x.tnp', {BUF})")
    ck("player cannot start: false, not playing, no page error", r==False and pg2.evaluate("KitPlayer.state().playing")==False and errs2==[], (r,errs2))
    # a browser without audio
    pg3=NP(b, ); pg3.add_init_script("delete window.AudioContext; delete window.webkitAudioContext;")
    pg3.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg3.wait_for_timeout(500)
    ck("no audio in the browser: false", pg3.evaluate(f"KitPlayer.playBuffer('pack:x.tnp', {BUF})")==False)
    b.close()
print("FAILS:",fails)
