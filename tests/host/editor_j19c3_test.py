# J19c-3 (wip1088): SEVERAL presets: the key presses give the places in the ORDER OF THE PRESSES; a chosen key takes its choice back; chosen places are claimed before file numbers.
# Run: python3 tests/host/editor_j19c3_test.py (python playwright + chromium, mocked FM-1). Screenshot /tmp/j19c3.png
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site19c3",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site19c3",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site19c3/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site19c3/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site19c3/emu/")
shutil.rmtree("/tmp/pre19c3",ignore_errors=True); os.makedirs("/tmp/pre19c3")
for n in ("a_one","b_two","c_three","09_nine"): shutil.copy(ROOT+"/tests/fixtures/Rostoma_Hieroglycepha_121.tnp","/tmp/pre19c3/"+n+".tnp")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
MOCK="""
(function(){
  window.__used = [1,2,9,30]; window.__places = true;
  navigator.requestMIDIAccess = async function(){ return {}; };
  PB.find = async function(){ return { link:{ lost:false, close(){} }, name:'FM-1 mock' }; };
  PB.presetFilled = async function(){ var m=new Set(); window.__used.forEach(function(n){ m.add(PB.slotOf(n)); }); return { main:m, ext:new Set(), places: window.__places }; };
})();
"""
KEY=lambda n: "Array.from(document.querySelectorAll('#fm1 g[data-place=\"%d\"] rect')).map(r=>r.getAttribute('fill'))[2]"%n
ST="document.getElementById('status').textContent"
NUMS="EditorItems.get().map(i=>[i.name.slice(0,3),i.number||0,!!i.chosen])"
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(300)
    pg.evaluate(MOCK); pg.eval_on_selector("#connect","e=>e.click()"); pg.wait_for_timeout(500)
    pg.set_input_files("#pick",[f"/tmp/pre19c3/{n}.tnp" for n in ("a_one","b_two","c_three")]); pg.wait_for_timeout(900)
    names=pg.evaluate("EditorItems.get().map(i=>i.file)")
    ck("3 presets loaded", len(names)==3, names)
    pg.evaluate("FM1Panel.pressKey(14)"); pg.wait_for_timeout(100)
    st=pg.evaluate("EditorItems.get().map(i=>[i.file,i.number||0,!!i.chosen])")
    ck("1st press (14) = the 1st preset of the list", st[0][1]==14 and st[0][2] and not st[1][2] and not st[2][2], st)
    ck("status names the next preset and how many are left", "Next key" in pg.evaluate(ST) and "2 left" in pg.evaluate(ST), pg.evaluate(ST))
    pg.evaluate("FM1Panel.pressKey(30)"); pg.wait_for_timeout(100)
    st=pg.evaluate("EditorItems.get().map(i=>[i.file,i.number||0,!!i.chosen])")
    ck("2nd press (30, used) = the 2nd preset", st[1][1]==30 and st[1][2] and not st[2][2], st)
    ck("key 14 green, key 30 amber", pg.evaluate(KEY(14))=="#5bd68a" and pg.evaluate(KEY(30))=="#f0a043", [pg.evaluate(KEY(14)),pg.evaluate(KEY(30))])
    pg.evaluate("FM1Panel.pressKey(2)"); pg.wait_for_timeout(100)
    st=pg.evaluate("EditorItems.get().map(i=>[i.file,i.number||0,!!i.chosen])")
    ck("3rd press (2, used) = the 3rd preset", st[2][1]==2 and st[2][2], st)
    ck("all chosen: status says send or take back", "SEND TO FM1" in pg.evaluate(ST), pg.evaluate(ST))
    pg.evaluate("FM1Panel.pressKey(7)"); pg.wait_for_timeout(100)
    ck("a 4th press on an unchosen key changes nothing, the status says every preset has its place", pg.evaluate("EditorItems.get().filter(i=>i.chosen).length")==3 and "Every preset" in pg.evaluate(ST), pg.evaluate(ST))
    ck("key 7 stays dark", pg.evaluate(KEY(7))=="#18181a", pg.evaluate(KEY(7)))
    pg.eval_on_selector("#send","e=>e.click()"); pg.wait_for_timeout(300)
    dt=pg.inner_text("#cf-body")
    ck("dialog: Place 2, 14, 30 listed; 2 and 30 replace what is there now", all(("Place %d"%k) in dt for k in (2,14,30)) and dt.count("replaces what is there now")==2, dt)
    ck("dialog: no 'move or replace' question (the used places were chosen on purpose)", "asks for a place that is already in use" not in dt and pg.locator("#cf-body input[type=radio]").count()==0, dt)
    pg.evaluate("document.getElementById('confirm').close()")
    pg.evaluate("FM1Panel.pressKey(14)"); pg.wait_for_timeout(100)
    st=pg.evaluate("EditorItems.get().map(i=>[i.file,i.number||0,!!i.chosen])")
    ck("key 14 again takes back the choice of the 1st preset only", not st[0][2] and st[1][2] and st[2][2], st)
    pg.evaluate("FM1Panel.pressKey(21)"); pg.wait_for_timeout(100)
    st=pg.evaluate("EditorItems.get().map(i=>[i.file,i.number||0,!!i.chosen])")
    ck("the next press (21) goes to the first preset without a choice (the 1st again)", st[0][1]==21 and st[0][2], st)
    # a chosen place is claimed before a file number: 09_nine asks for place 9 (used); choose place 9 for a preset before it
    pg.evaluate("EditorItems.clear()")
    pg.set_input_files("#pick",["/tmp/pre19c3/a_one.tnp","/tmp/pre19c3/09_nine.tnp"]); pg.wait_for_timeout(900)
    order=pg.evaluate("EditorItems.get().map(i=>i.file)")
    pg.evaluate("FM1Panel.pressKey(9)"); pg.wait_for_timeout(100)
    pl=pg.evaluate("EditorPlan.current.rows.map(r=>[r.it.file,r.place,r.kind])")
    chosen_file=[r for r in pl if r[1]==9]
    ck("the chosen place 9 belongs to the preset that was chosen for it, once", len(chosen_file)==1 and chosen_file[0][0]==order[0], pl)
    ck("the other preset (file asks for 9) goes to an empty place, not to 9", all(r[1]!=9 for r in pl if r[0]!=order[0]) and all(r[1] for r in pl), pl)
    pg.locator("#fm1").screenshot(path="/tmp/j19c3.png")
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
