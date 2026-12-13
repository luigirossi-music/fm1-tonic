# J17c1 (wip1081): the big green PLAY button / SPACE plays and stops the highlighted preset of a real pack; the green blink = the real state. FAKE player (no sound).
# Run: python3 tests/host/editor_j17c1_test.py   (needs python playwright + chromium)
import threading, http.server, socketserver, os, shutil
from playwright.sync_api import sync_playwright
def NP(b, **k):      # wip1105: the Kits section is hidden on the page now; these tests need it
    pg = b.new_page(**k); pg.add_init_script("window.SHOW_KITS=true"); return pg
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site17c1",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site17c1",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site17c1/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site17c1/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site17c1/emu/")
open("/tmp/site17c1/emu/kit_web.wasm","wb").write(b"\0asm\1\0\0\0")
shutil.copytree(ROOT+"/kits","/tmp/site17c1/kits"); shutil.copytree(ROOT+"/packs","/tmp/site17c1/packs")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
def fake(bad=False):
    return """
window.__msgs=[];
window.AudioContext = function(){ this.state='running'; this.destination={}; this.audioWorklet={addModule: async function(){ %s }}; this.resume=async function(){}; };
window.AudioWorkletNode = function(){ var n=this; window.__node=n; this.port={ postMessage:function(m){ if(m.type==='init') setTimeout(function(){ n.port.onmessage({data:{type:'ready'}}); },5); window.__msgs.push(m.type+(m.tnp?':'+m.tnp.byteLength:'')); } }; this.connect=function(){}; };
""" % ("throw new Error('no worklet');" if bad else "")
errs=[]
def msgs(pg): return [m for m in pg.evaluate("window.__msgs") if m!="init"]
def reset(pg): pg.evaluate("window.__msgs=window.__msgs.filter(m=>m==='init')")
info=lambda pg: pg.evaluate("FM1Panel.packInfo()")
glow=lambda pg: pg.evaluate("document.querySelector('[data-playglow]').getAttribute('class')")
st=lambda pg: pg.evaluate("document.getElementById('status').textContent")
def press(pg): pg.evaluate("FM1Panel.press('PLAYBIG')"); pg.wait_for_timeout(250)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=NP(b, viewport={"width":1280,"height":900})
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.add_init_script(fake())
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(700)
    files=pg.evaluate("FM1Panel.packList()[0].files")
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(300)
    ck("real pack open: NOT blinking (nothing plays), nothing sent", info(pg)["open"] and info(pg)["playing"]==False and glow(pg)=="stop" and msgs(pg)==[], (info(pg),glow(pg)))
    pg.click("[data-btn=PLAYBIG]"); pg.wait_for_timeout(400)
    ck("a click on the green PLAY: the preset plays (play:1960), the glow blinks", msgs(pg)==["play:1960"] and info(pg)["playing"]==True and glow(pg)=="" and pg.evaluate("FM1Panel.nowPlaying()")==files[0], (msgs(pg),info(pg),glow(pg)))
    reset(pg); pg.click("[data-btn=PLAYBIG]"); pg.wait_for_timeout(300)
    ck("a second click = Stop: 'stop' sent, the blink stops", msgs(pg)==["stop"] and info(pg)["playing"]==False and glow(pg)=="stop" and pg.evaluate("FM1Panel.nowPlaying()")==None, (msgs(pg),info(pg)))
    reset(pg); pg.keyboard.press(" "); pg.wait_for_timeout(400)
    ck("SPACE = play", msgs(pg)==["play:1960"] and info(pg)["playing"]==True, msgs(pg))
    reset(pg); pg.keyboard.press(" "); pg.wait_for_timeout(300)
    ck("SPACE again = stop", msgs(pg)==["stop"] and info(pg)["playing"]==False, msgs(pg))
    reset(pg); pg.focus("[data-btn=PLAYBIG]"); pg.keyboard.press("Enter"); pg.wait_for_timeout(400)
    ck("Enter on the focused PLAY button = play", msgs(pg)==["play:1960"] and info(pg)["playing"]==True, msgs(pg))
    # stopped, the highlight moved (silently), PLAY plays the highlighted one. (While playing, a move switches by itself: J17c2.)
    reset(pg); pg.evaluate("FM1Panel.stopPlaying(); FM1Panel.syncPlay(); FM1Panel.press('REC')"); pg.wait_for_timeout(200); reset(pg); press(pg)
    ck("highlight moved to preset 2 while stopped, PLAY pressed: plays preset 2, blink on", msgs(pg)==["play:1960"] and pg.evaluate("FM1Panel.nowPlaying()")==files[1] and info(pg)["playing"]==True, (msgs(pg),pg.evaluate("FM1Panel.nowPlaying()")))
    reset(pg); press(pg)
    ck("PLAY again on the preset that plays = stop", msgs(pg)==["stop"] and info(pg)["playing"]==False, msgs(pg))
    # a kit sound ends the pack sound: syncPlay follows the real state
    reset(pg); press(pg); pg.click("#kits button.kitplay >> nth=0"); pg.wait_for_timeout(500); pg.evaluate("FM1Panel.syncPlay()")
    ck("a kit took over: nowPlaying null; after syncPlay the blink is off", pg.evaluate("FM1Panel.nowPlaying()")==None and info(pg)["playing"]==False and glow(pg)=="stop", (info(pg),))
    pg.evaluate("KitPlayer.stop(); 0")
    # missing file
    pg.evaluate("""window.__orig=fetch; window.fetch=function(u,o){ if(String(u).indexOf('packs/index.json')<0 && String(u).indexOf('packs/')>=0) return Promise.resolve(new Response('no',{status:404})); return window.__orig(u,o); }; FM1Panel.press('REC'); 0""")
    reset(pg); press(pg)
    ck("missing file: no blink, nothing sent, the status says it", msgs(pg)==[] and info(pg)["playing"]==False and "Could not load" in st(pg), (info(pg),st(pg)))
    pg.evaluate("window.fetch=window.__orig; 0")
    # demo pack = the old toggle of the blink
    pg.evaluate("FM1Panel.setPack({title:'DEMO',color:'#224',presets:['a','b']}); 0"); reset(pg)
    a=info(pg)["playing"]; press(pg); b2=info(pg)["playing"]; press(pg)
    ck("demo pack: PLAY still toggles the demo blink, nothing is sent", a==True and b2==False and info(pg)["playing"]==True and msgs(pg)==[], (a,b2,msgs(pg)))
    ck("no page error", errs==[], errs)
    # the player cannot start
    errs2=[]; pg2=NP(b, viewport={"width":1280,"height":900}); pg2.on("pageerror",lambda e: errs2.append(str(e))); pg2.add_init_script(fake(True))
    pg2.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg2.wait_for_timeout(700)
    pg2.click("#fm1-packsbtn"); pg2.wait_for_timeout(300); pg2.click("[data-btn=PLAYBIG]"); pg2.wait_for_timeout(500)
    ck("player cannot start: no blink, the status says it, no page error", info(pg2)["playing"]==False and "Could not start the player" in st(pg2) and errs2==[], (info(pg2),st(pg2),errs2))
    b.close()
print("FAILS:",fails)
