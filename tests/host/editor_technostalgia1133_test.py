# wip1133: the TECHNOSTALGIA pack (4 presets with the song / ARP part 'TEX2' after the preset): in the index, the screen colour = the blue of the cassette,
# wip1141: PLAY hands the player the WHOLE file (preset 3835 + the second spot TEX2 = the ARP notes); an old 4096-byte player gets the preset part alone (retry).
import threading, http.server, socketserver, os, shutil, sys, json
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
SITE="/tmp/sitetech"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=SITE,**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
shutil.rmtree(SITE,ignore_errors=True)
for d in ("editor","emu"): os.makedirs(SITE+"/"+d)
shutil.copy(ROOT+"/web/editor/index.html",SITE+"/editor/"); shutil.copy(ROOT+"/web/fm1tools.js",SITE+"/emu/")
shutil.copytree(ROOT+"/kits",SITE+"/kits"); shutil.copytree(ROOT+"/packs",SITE+"/packs")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
idx=json.load(open(ROOT+"/packs/index.json")); T=[p for p in idx["packs"] if p["id"]=="technostalgia"]
ck("pack in the index", len(T)==1)
T=T[0]
ck("4 presets, 16 patterns", [x["name"] for x in T["presets"]]==["Retozola","Coyunaz","Scandinight","Zombass"] and all(x["patterns"]==16 for x in T["presets"]))
r,g,b_=[int(T["color"][i:i+2],16) for i in (1,3,5)]
ck("colour is a blue (cassette)", b_>r+60 and b_>g+40, T["color"])
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(800)
    pg.evaluate("window.KitPlayer={playBuffer:async(id,buf)=>{window.__pb={id:id,len:buf.byteLength,head:String.fromCharCode(...new Uint8Array(buf.slice(0,4)))};return true},stop(){},state(){return{playing:false}}}")
    pg.click("#catgrid .card[data-pack=technostalgia]"); pg.wait_for_timeout(400)
    i=pg.evaluate("FM1Panel.packInfo()")
    ck("card opens the pack", i["open"] and pg.evaluate("FM1Panel.packList()")[i["pack"]]["id"]=="technostalgia")
    ck("screen colour = pack colour", i.get("pack") is not None and pg.evaluate("FM1Panel.packList()")[i["pack"]]["color"]==T["color"])
    ok=pg.evaluate("FM1Panel.playHighlighted()"); pb=pg.evaluate("window.__pb")
    full=os.path.getsize(ROOT+"/packs/technostalgia/01_Retozola.tnp")
    ck("play: player gets the whole file (preset + TEX2, TNP1)", ok and pb and pb["len"]==full and full>3835 and pb["head"]=="TNP1", pb)
    pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(200); pg.evaluate("FM1Panel.playHighlighted()")
    pb=pg.evaluate("window.__pb"); ck("second preset plays too", pb["len"]==os.path.getsize(ROOT+"/packs/technostalgia/02_Coyunaz.tnp") and "Coyunaz" in pb["id"], pb)
    # an old player (4096-byte buffer) refuses the long file: the page retries with the preset part alone
    pg.evaluate("(()=>{window.__calls=[];window.KitPlayer.playBuffer=async(id,buf)=>{window.__calls.push(buf.byteLength);return buf.byteLength<=4096};return 1})()")
    pg.keyboard.press("ArrowRight"); pg.wait_for_timeout(200); ok2=pg.evaluate("FM1Panel.playHighlighted()")
    calls=pg.evaluate("window.__calls"); ck("old player: retry with the preset part (3835)", ok2 and len(calls)==2 and calls[1]==3835 and calls[0]>3835, calls)
    res=pg.evaluate("""async()=>{const PB=window.FM1Tools||window.FM1PB; return Object.keys(window).filter(k=>/fm1|PB/i.test(k)).join(',')}""")
    pg.screenshot(path="/tmp/technostalgia_1133.png")
    b.close()
ck("no page errors", not errs, errs)
print("ALL OK" if not fails else "FAILED: "+", ".join(fails)); sys.exit(1 if fails else 0)
