# J17b2 (wip1080): the PAGE plays the highlighted preset of the open pack through the door of the kit player (FM1Panel.playHighlighted / stopPlaying / nowPlaying). FAKE player (no sound). No button yet.
# Run: python3 tests/host/editor_j17b2_test.py   (needs python playwright + chromium)
import threading, http.server, socketserver, os, shutil
from playwright.sync_api import sync_playwright
def NP(b, **k):      # wip1105: the Kits section is hidden on the page now; these tests need it
    pg = b.new_page(**k); pg.add_init_script("window.SHOW_KITS=true"); return pg
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site17b2",**k)
    def log_message(self,*a): self.server.__dict__.setdefault("hits",[]).append(self.path)
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site17b2",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site17b2/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site17b2/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site17b2/emu/")
open("/tmp/site17b2/emu/kit_web.wasm","wb").write(b"\0asm\1\0\0\0")
shutil.copytree(ROOT+"/kits","/tmp/site17b2/kits"); shutil.copytree(ROOT+"/packs","/tmp/site17b2/packs")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
FAKE="""
window.__msgs=[];
window.AudioContext = function(){ this.state='running'; this.destination={}; this.audioWorklet={addModule: async function(){}}; this.resume=async function(){}; };
window.AudioWorkletNode = function(){ var n=this; window.__node=n; this.port={ postMessage:function(m){ if(m.type==='init') setTimeout(function(){ n.port.onmessage({data:{type:'ready'}}); },5); window.__msgs.push({type:m.type, len: m.tnp ? m.tnp.byteLength : 0, head: m.tnp ? String.fromCharCode.apply(null,new Uint8Array(m.tnp,0,4)) : ''}); } }; this.connect=function(){}; };
"""
errs=[]
def msgs(pg): return pg.evaluate("window.__msgs.filter(m=>m.type!=='init').map(m=>m.type+(m.len?':'+m.len+':'+m.head:''))")
def reset(pg): pg.evaluate("window.__msgs=window.__msgs.filter(m=>m.type==='init')")
st=lambda pg: pg.evaluate("document.getElementById('status').textContent")
with sync_playwright() as p:
    b=p.chromium.launch(); pg=NP(b, viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.add_init_script(FAKE)
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(700)
    ck("the shipped packs are loaded (real, not demo)", pg.evaluate("!FM1Panel.packInfo().demo && FM1Panel.packList().length>=1"))
    ck("pack closed: playHighlighted = false, nothing sent", pg.evaluate("FM1Panel.playHighlighted()")==False and msgs(pg)==[])
    ck("nowPlaying null, stopPlaying false", pg.evaluate("FM1Panel.nowPlaying()")==None and pg.evaluate("FM1Panel.stopPlaying()")==False)
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(300)
    i0=pg.evaluate("FM1Panel.packInfo()"); files=pg.evaluate("FM1Panel.packList()[FM1Panel.packInfo().pack].files")
    ck("a real pack is open with files", i0["open"] and files and len(files)>=2, (i0,files))
    ok=pg.evaluate("FM1Panel.playHighlighted()")
    m=msgs(pg)
    ck("preset 1: true, the worklet got 'play' with a TNP1 file of 1960 bytes", ok==True and m==["play:1960:TNP1"], m)
    ck("the door's state: playing 'pack:<file of preset 1>'", pg.evaluate("KitPlayer.state().kit")=="pack:"+files[0] and pg.evaluate("FM1Panel.nowPlaying()")==files[0], pg.evaluate("KitPlayer.state()"))
    pg.evaluate("FM1Panel.press('REC')"); pg.wait_for_timeout(500)      # (since J17c2 a move while playing already switches by itself: let it finish, then ask again by hand)
    reset(pg)
    ok=pg.evaluate("FM1Panel.playHighlighted()"); m=msgs(pg)
    ck("preset 2 (after REC): stop first, then play 1960", ok==True and m==["stop","play:1960:TNP1"], m)
    ck("nowPlaying = the file of preset 2", pg.evaluate("FM1Panel.nowPlaying()")==files[1], pg.evaluate("FM1Panel.nowPlaying()"))
    n0=len(srv.__dict__.get("hits",[])); reset(pg)
    pg.evaluate("FM1Panel.playHighlighted()"); pg.wait_for_timeout(100)
    ck("the same preset again: no new download (cache), stop + play again", len(srv.__dict__.get("hits",[]))==n0 and msgs(pg)==["stop","play:1960:TNP1"], (msgs(pg),len(srv.__dict__.get("hits",[])),n0))
    reset(pg); ck("stopPlaying: true, 'stop' sent, nowPlaying null", pg.evaluate("FM1Panel.stopPlaying()")==True and msgs(pg)==["stop"] and pg.evaluate("FM1Panel.nowPlaying()")==None)
    reset(pg); ck("stopPlaying again: false, nothing sent", pg.evaluate("FM1Panel.stopPlaying()")==False and msgs(pg)==[])
    # a kit plays: stopPlaying leaves it alone; playHighlighted stops it
    pg.click("#kits button.kitplay >> nth=0"); pg.wait_for_timeout(500); reset(pg)
    ck("a kit plays: stopPlaying leaves it alone (false, nothing sent)", pg.evaluate("FM1Panel.stopPlaying()")==False and msgs(pg)==[] and pg.evaluate("KitPlayer.state().playing"))
    ok=pg.evaluate("FM1Panel.playHighlighted()")
    ck("playHighlighted over a kit: stop, play; the kit button says Play", ok and msgs(pg)==["stop","play:1960:TNP1"] and pg.eval_on_selector("#kits button.kitplay >> nth=0","e=>e.textContent")=="Play", msgs(pg))
    # busy: two presses at once = one play
    pg.evaluate("FM1Panel.stopPlaying(); 0"); reset(pg)
    r=pg.evaluate("(async()=>{var a=FM1Panel.playHighlighted(), c=FM1Panel.playHighlighted(); return [await a, await c]})()")
    ck("two calls at once: one plays, the other is refused", sorted(r)==[False,True] and msgs(pg)==["play:1960:TNP1"], (r,msgs(pg)))
    # missing file
    pg.evaluate("FM1Panel.stopPlaying(); 0"); reset(pg)
    pg.evaluate("""(function(){var L=FM1Panel.packList(); var k=FM1Panel.packInfo().sel; window.__orig=fetch; window.fetch=function(u,o){ if(String(u).indexOf('packs/index.json')<0 && String(u).indexOf('packs/')>=0) return Promise.resolve(new Response('no',{status:404})); return window.__orig(u,o); }; })(); FM1Panel.press('REC'); 0""")
    pg.wait_for_timeout(100)
    r=pg.evaluate("FM1Panel.playHighlighted()")
    ck("missing file: false, the status says it, nothing sent", r==False and "Could not load" in st(pg) and msgs(pg)==[], (r,st(pg),msgs(pg)))
    ck("the busy flag is released after the error", pg.evaluate("window.fetch=window.__orig; FM1Panel.playHighlighted()")==True)
    pg.evaluate("FM1Panel.stopPlaying(); 0")
    # demo pack
    pg.evaluate("FM1Panel.setPack({title:'DEMO',color:'#224',presets:['a','b']}); 0"); reset(pg)
    r=pg.evaluate("FM1Panel.playHighlighted()")
    ck("demo pack: false, the status says so, nothing sent", r==False and "demo pack" in st(pg) and msgs(pg)==[], (r,st(pg)))
    ck("no page error", errs==[], errs)
    b.close()
print("FAILS:",fails)
