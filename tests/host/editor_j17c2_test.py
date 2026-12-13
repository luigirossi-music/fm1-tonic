# J17c2 (wip1082): while a real pack preset plays, GLO / REC switch the sound to the new preset; PREV / NEXT and closing the pack stop it; a kit taking over turns the blink off by itself. FAKE player (no sound).
# Run: python3 tests/host/editor_j17c2_test.py   (needs python playwright + chromium)
import threading, http.server, socketserver, os, shutil
from playwright.sync_api import sync_playwright
def NP(b, **k):      # wip1105: the Kits section is hidden on the page now; these tests need it
    pg = b.new_page(**k); pg.add_init_script("window.SHOW_KITS=true"); return pg
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site17c2",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site17c2",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site17c2/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site17c2/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site17c2/emu/")
open("/tmp/site17c2/emu/kit_web.wasm","wb").write(b"\0asm\1\0\0\0")
shutil.copytree(ROOT+"/kits","/tmp/site17c2/kits"); shutil.copytree(ROOT+"/packs","/tmp/site17c2/packs")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
FAKE="""
window.__msgs=[];
window.AudioContext = function(){ this.state='running'; this.destination={}; this.audioWorklet={addModule: async function(){}}; this.resume=async function(){}; };
window.AudioWorkletNode = function(){ var n=this; window.__node=n; this.port={ postMessage:function(m){ if(m.type==='init') setTimeout(function(){ n.port.onmessage({data:{type:'ready'}}); },5); window.__msgs.push(m.type+(m.tnp?':'+m.tnp.byteLength:'')); } }; this.connect=function(){}; };
"""
errs=[]
def msgs(pg): return [m for m in pg.evaluate("window.__msgs") if m!="init"]
def reset(pg): pg.evaluate("window.__msgs=window.__msgs.filter(m=>m==='init')")
info=lambda pg: pg.evaluate("FM1Panel.packInfo()")
now=lambda pg: pg.evaluate("FM1Panel.nowPlaying()")
glow=lambda pg: pg.evaluate("document.querySelector('[data-playglow]').getAttribute('class')")
st=lambda pg: pg.evaluate("document.getElementById('status').textContent")
def W(pg,n=350): pg.wait_for_timeout(n)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=NP(b, viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.add_init_script(FAKE)
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(700)
    files=pg.evaluate("FM1Panel.packList()[0].files")
    pg.click("#fm1-packsbtn"); W(pg,300)
    reset(pg); pg.evaluate("FM1Panel.press('REC')"); W(pg)
    ck("nothing plays: moving the highlight starts no sound", msgs(pg)==[] and now(pg)==None and info(pg)["sel"]==1, (msgs(pg),info(pg)))
    pg.evaluate("FM1Panel.press('GLO')"); W(pg,100)
    pg.evaluate("FM1Panel.press('PLAYBIG')"); W(pg,400)
    ck("preset 1 plays", now(pg)==files[0] and info(pg)["playing"]==True, now(pg))
    reset(pg); pg.evaluate("FM1Panel.press('REC')"); W(pg,400)
    ck("REC while playing: switches to preset 2 (stop, play), blink stays", msgs(pg)==["stop","play:1960"] and now(pg)==files[1] and info(pg)["playing"]==True and glow(pg)=="", (msgs(pg),now(pg)))
    reset(pg); pg.evaluate("FM1Panel.press('GLO')"); W(pg,400)
    ck("GLO while playing: back to preset 1", msgs(pg)==["stop","play:1960"] and now(pg)==files[0], (msgs(pg),now(pg)))
    reset(pg); pg.evaluate("FM1Panel.press('GLO')"); W(pg,500)
    ck("GLO at the top of pack 1 while playing (wip1108): goes on with the LAST preset of the previous pack", msgs(pg)==["stop","play:4416"] and info(pg)["pack"]==2 and info(pg)["sel"]==3 and info(pg)["playing"]==True, (msgs(pg),info(pg)))
    reset(pg); pg.evaluate("FM1Panel.press('REC')"); W(pg,500)
    ck("REC on the last preset of pack 2: back to preset 1 of pack 1, still playing", msgs(pg)==["stop","play:1960"] and now(pg)==files[0] and info(pg)["pack"]==0 and info(pg)["playing"]==True, (msgs(pg),now(pg),info(pg)))
    # fast moves: the sound ends on the highlighted preset
    pg.evaluate("FM1Panel.press('REC'); FM1Panel.press('REC'); FM1Panel.press('REC')"); W(pg,900)
    ck("three quick REC: the sound is the highlighted preset (4)", info(pg)["sel"]==3 and now(pg)==files[3] and info(pg)["playing"]==True, (info(pg)["sel"],now(pg)))
    # a missing file during a switch: no endless retry
    pg.evaluate("window.__n=0; window.__orig=fetch; window.fetch=function(u,o){ if(String(u).indexOf('packs/index.json')<0 && String(u).indexOf('packs/')>=0){ window.__n++; return Promise.resolve(new Response('no',{status:404})); } return window.__orig(u,o); }; 0")
    pg.evaluate("FM1Panel.press('REC')"); W(pg,700)
    n=pg.evaluate("window.__n")
    ck("switch to a preset that cannot load: at most 2 tries (no endless loop), the status says it", 1<=n<=2 and "Could not load" in st(pg), (n,st(pg)))
    pg.evaluate("window.fetch=window.__orig; 0")
    # PREV / NEXT with 2 packs
    pg.evaluate("""(function(){var L=FM1Panel.packList(); var P=function(id,t,c){return {id:id,title:t,color:c,presets:L[0].files.map(function(f,i){return {name:'P'+i,file:f};})};}; FM1Panel.setPacks([P('a','A','#224466'),P('b','B','#662244')]); 0})()""")
    W(pg,200)
    ck("two packs open, the list from the top", info(pg)["open"] and info(pg)["pack"]==0, info(pg))
    pg.evaluate("FM1Panel.press('PLAYBIG')"); W(pg,400)
    ck("pack A plays", now(pg)==files[0] and info(pg)["playing"]==True, now(pg))
    reset(pg); pg.evaluate("FM1Panel.press('NEXT')"); W(pg,300)
    ck("NEXT pack while playing: stop sent, sound stopped, blink off, highlight 1 of pack B", msgs(pg)==["stop"] and now(pg)==None and info(pg)["playing"]==False and info(pg)["pack"]==1 and info(pg)["sel"]==0 and glow(pg)=="stop", (msgs(pg),info(pg)))
    pg.evaluate("FM1Panel.press('PLAYBIG')"); W(pg,400); reset(pg)
    pg.evaluate("FM1Panel.press('PREV')"); W(pg,300)
    ck("PREV pack while playing: stopped too", msgs(pg)==["stop"] and now(pg)==None and info(pg)["playing"]==False, (msgs(pg),info(pg)))
    # closing the pack
    pg.evaluate("FM1Panel.press('PLAYBIG')"); W(pg,400); reset(pg)
    pg.click("#fm1-packsbtn"); W(pg,300)
    ck("closing the pack while playing: stop sent, nothing plays", msgs(pg)==["stop"] and now(pg)==None and pg.evaluate("KitPlayer.state().playing")==False, (msgs(pg),))
    pg.click("#fm1-packsbtn"); W(pg,300)
    ck("opened again: not blinking (nothing plays)", info(pg)["open"] and info(pg)["playing"]==False and glow(pg)=="stop", info(pg))
    # a kit takes over: the blink follows by itself
    pg.evaluate("FM1Panel.press('PLAYBIG')"); W(pg,400); reset(pg)
    pg.click("#kits button.kitplay >> nth=0"); W(pg,500)
    ck("a kit started over the pack sound: the blink goes off BY ITSELF (no syncPlay call)", now(pg)==None and info(pg)["playing"]==False and glow(pg)=="stop" and pg.evaluate("KitPlayer.state().playing"), (info(pg),))
    # a playing kit is left alone by closing the pack
    reset(pg); pg.click("#fm1-packsbtn"); W(pg,300)
    ck("a kit plays, the pack is closed: the kit keeps playing, no stop sent", pg.evaluate("KitPlayer.state().playing")==True and msgs(pg)==[], msgs(pg))
    pg.evaluate("KitPlayer.stop(); 0")
    # the kit's own Stop does not break the page
    ck("no page error", errs==[], errs)
    b.close()
print("FAILS:",fails)
