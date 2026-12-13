# wip1132: a PASTED preset opens the pack player (pack 'YOUR PRESETS'), the blue button says SEND TO FM1, PLAY is lit and plays it (player mocked).
import threading, http.server, socketserver, os, shutil
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
S="/tmp/paste1132"; shutil.rmtree(S,ignore_errors=True); os.makedirs(S+"/emu"); os.makedirs(S+"/editor")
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
    # mock the player door: records what is played
    pg.evaluate("""()=>{window.__pl=[];var st={playing:false,kit:null};window.KitPlayer=window.KitPlayer||{};
      KitPlayer.state=()=>({playing:st.playing,kit:st.kit});
      KitPlayer.playBuffer=async(id,ab)=>{window.__pl.push([id,ab.byteLength]);st.playing=true;st.kit=id;document.dispatchEvent(new CustomEvent('kitplayer-state'));return true};
      KitPlayer.stop=()=>{st.playing=false;st.kit=null;document.dispatchEvent(new CustomEvent('kitplayer-state'));return true};}""")
    pg.evaluate("t=>{Object.defineProperty(navigator,'clipboard',{value:{readText:()=>Promise.resolve(t)},configurable:true})}",PRE)
    pg.eval_on_selector("#pastebtn","e=>e.click()"); pg.wait_for_timeout(900)
    info=pg.evaluate("FM1Panel.packInfo()")
    ck("paste opens the pack player", info["open"]==True)
    ck("the pack on screen is YOUR PRESETS (1 preset)", pg.evaluate("FM1Panel.packList().slice(-1)[0].title")=="YOUR PRESETS" and pg.evaluate("FM1Panel.packList().slice(-1)[0].n")==1)
    ck("blue button says SEND TO FM1", pg.evaluate("document.querySelector('#fm1-sendbtn text').textContent")=="SEND TO FM1")
    ck("no single-preset (purple) button for it", pg.evaluate("getComputedStyle(document.getElementById('fm1-presetbtn')).visibility")=="hidden")
    ck("PLAY is lit (green ring) before it plays", pg.evaluate("document.querySelector('.playinvite').getAttribute('display')")=="inline")
    pg.evaluate("FM1Panel.press('PLAYBIG')"); pg.wait_for_timeout(500)
    pl=pg.evaluate("window.__pl")
    ck("PLAY plays the pasted preset through the player (1960+ bytes)", len(pl)==1 and pl[0][0].startswith("pack:paste/") and pl[0][1]>=1000)
    ck("while it plays the ring is off, the green blinks", pg.evaluate("document.querySelector('.playinvite').getAttribute('display')")=="none" and pg.evaluate("FM1Panel.packInfo().playing")==True)
    pg.evaluate("FM1Panel.press('PLAYBIG')"); pg.wait_for_timeout(300)
    ck("PLAY again stops it", pg.evaluate("FM1Panel.packInfo().playing")==False)
    pg.keyboard.press("Space"); pg.wait_for_timeout(400)
    ck("Space plays it too", len(pg.evaluate("window.__pl"))==2)
    ck("the status / list still hold the 1 pasted preset", pg.evaluate("window.EditorItems.get().length")==1)
    pg.eval_on_selector("#clear","e=>e.click()"); pg.wait_for_timeout(400)
    ck("Clear removes the pasted pack and closes the player", pg.evaluate("FM1Panel.packInfo().open")==False and not any(x["id"]=="__yours" for x in pg.evaluate("FM1Panel.packList()")))
    ck("no sound left playing", pg.evaluate("KitPlayer.state().playing")==False)
    ck("no page errors", not errs)
    b.close()
print("ALL OK" if not fails else "FAILED: "+str(fails))
raise SystemExit(1 if fails else 0)
