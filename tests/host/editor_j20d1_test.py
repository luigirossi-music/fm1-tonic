# J20d-1 (wip1070): REAL PACKS in the screen: ../packs/index.json -> the PACKS button shows them (title, colour, preset names); no / broken index = the demo packs stay;
# tools/packs_index.py checks the folders. Run: python3 tests/host/editor_j20d1_test.py (needs python playwright + chromium)
import json, threading, http.server, socketserver, os, shutil, subprocess, sys, tempfile
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
SITE="/tmp/site20d1"
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=SITE,**k)
    def log_message(self,*a): pass
def site(packs_index):
    shutil.rmtree(SITE,ignore_errors=True)
    for d in ("editor","emu"): os.makedirs(SITE+"/"+d)
    shutil.copy(ROOT+"/web/editor/index.html",SITE+"/editor/"); shutil.copy(ROOT+"/web/fm1tools.js",SITE+"/emu/")
    if packs_index is not None:
        os.makedirs(SITE+"/packs"); open(SITE+"/packs/index.json","w").write(packs_index)
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
# ---- the tool
real=open(ROOT+"/packs/index.json").read()
ck("packs/index.json is up to date with the folders", subprocess.run([sys.executable,ROOT+"/tools/packs_index.py",ROOT+"/packs"],capture_output=True).returncode==0 and open(ROOT+"/packs/index.json").read()==real)
tmp=tempfile.mkdtemp(); tnp=open(ROOT+"/presets/01_Marchiav.tnp","rb").read()
def mk(folder,meta,files):
    d=tmp+"/"+folder; os.makedirs(d)
    if meta is not None: open(d+"/pack.json","w").write(meta)
    for n,b in files.items(): open(d+"/"+n,"wb").write(b)
mk("ok",'{"title":"Two","color":"#fff","order":["b.tnp"]}',{"a.tnp":tnp,"b.tnp":tnp})
mk("nojson",None,{"a.tnp":tnp}); mk("nocolor",'{"title":"X","color":"red"}',{"a.tnp":tnp}); mk("empty",'{"title":"X","color":"#000"}',{})
mk("badtnp",'{"title":"X","color":"#000"}',{"a.tnp":b"nope"}); mk("badorder",'{"title":"X","color":"#000","order":["z.tnp"]}',{"a.tnp":tnp})
sys.path.insert(0,ROOT+"/tools"); import packs_index
idx,errs=packs_index.build(tmp)
ck("tool: the good pack is listed, 'order' first", [p["id"] for p in idx["packs"]]==["ok"] and [x["name"] for x in idx["packs"][0]["presets"]]==["b","a"], idx)
ck("tool: 5 broken packs = 5 errors (no json, bad colour, empty, bad tnp, bad order)", len(errs)==5, errs)
# ---- the page
errsP=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    def page(index):
        site(index); pg=b.new_page(viewport={"width":1280,"height":900}); pg.on("pageerror",lambda e: errsP.append(str(e)))
        pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(500); return pg
    two=json.dumps({"packs":[{"id":"a","title":"FIRST REAL","color":"#aa3300","presets":[{"name":"One","file":"a/1.tnp"},{"name":"Two","file":"a/2.tnp"}]},
                              {"id":"b","title":"SECOND REAL","color":"#ffee88","presets":[{"name":"Uno","file":"b/1.tnp"}]},
                              {"id":"x","title":"BAD","color":"nope","presets":[{"name":"Z","file":"x/z.tnp"}]}]})
    pg=page(two)
    L=pg.evaluate("FM1Panel.packList()")
    ck("real list loaded: 2 good packs, the bad colour one left out", [x["id"] for x in L]==["a","b"], L)
    ck("files kept for the send buttons", L[0]["files"]==["a/1.tnp","a/2.tnp"])
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(150)
    i=pg.evaluate("FM1Panel.packInfo()"); txt=pg.evaluate("Array.from(document.querySelectorAll('#fm1-pack text')).map(function(t){return t.textContent})")
    ck("PACKS opens the real pack (not demo)", i["open"] and not i["demo"])
    ck("screen: title, 'PACK 1 OF 2   2 PRESETS', names", "FIRST REAL" in txt and any("PACK 1 OF 2" in t and "2 PRESETS" in t for t in txt) and "One" in txt and "Two" in txt, txt)
    ck("background = the pack colour, text white on dark", pg.evaluate("document.querySelector('#fm1-pack rect').getAttribute('fill')")=="#aa3300" and i["fg"]=="#ffffff")
    pg.evaluate("FM1Panel.press('SEQ')"); pg.wait_for_timeout(100)
    i=pg.evaluate("FM1Panel.packInfo()")
    ck("next pack: colour bright = black text, wraps with PREVIOUS", i["pack"]==1 and i["fg"]=="#000000")
    pg.evaluate("FM1Panel.press('SEQ')"); ck("next again wraps to the first", pg.evaluate("FM1Panel.packInfo().pack")==0)
    pg.evaluate("FM1Panel.setPacks([{title:'LIVE',color:'#123456',presets:[{name:'Live one',file:'l/1.tnp'}]}])"); pg.wait_for_timeout(100)
    ck("setPacks while open repaints", "LIVE" in pg.evaluate("Array.from(document.querySelectorAll('#fm1-pack text')).map(function(t){return t.textContent})"))
    ck("setPacks([]) / nonsense changes nothing", pg.evaluate("[FM1Panel.setPacks([]),FM1Panel.setPacks(null),FM1Panel.setPacks([{title:'',color:'#000',presets:[]}])]")==[False,False,False] and pg.evaluate("FM1Panel.packList().length")==1)
    pg.close()
    for label,idxs in (("no packs folder (404)",None),("broken json","{nope"),("empty list",'{"packs":[]}')):
        pg=page(idxs); pg.click("#fm1-packsbtn"); pg.wait_for_timeout(100)
        ck(label+": the demo packs stay", pg.evaluate("FM1Panel.packInfo().demo") and pg.evaluate("FM1Panel.packList().length")==4); pg.close()
    pg=page(real)
    ck("the shipped packs/index.json loads: IBIZA OLD SCHOOL (10) BERLIN SPOTS (4), TECHNOSTALGIA (4); the classics are hidden (wip1104)", pg.evaluate("FM1Panel.packList().map(function(x){return x.title+':'+x.n})")==["IBIZA OLD SCHOOL:10","BERLIN SPOTS:4","TECHNOSTALGIA:4"])
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(150); pg.screenshot(path="/tmp/j20d1_real.png",clip={"x":380,"y":170,"width":260,"height":240})
    b.close()
ck("no page error", not errsP, errsP)
print("\n"+("ALL OK" if not fails else "FAILED: "+", ".join(fails)))
sys.exit(1 if fails else 0)
