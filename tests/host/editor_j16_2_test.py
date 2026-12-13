# J16-2 (rewritten wip1115): the PACKS button is a real button in the TOP BAR of the page (it was drawn on the FM-1, with an arrow from 'Dig presets packs').
# Run: python3 tests/host/editor_j16_2_test.py. Screenshot /tmp/j16_2.png
import threading, http.server, socketserver, sys, os, shutil
from playwright.sync_api import sync_playwright
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory="/tmp/site16b",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
shutil.rmtree("/tmp/site16b",ignore_errors=True)
for d in ("editor","emu"): os.makedirs("/tmp/site16b/"+d)
shutil.copy(ROOT+"/web/editor/index.html","/tmp/site16b/editor/"); shutil.copy(ROOT+"/web/fm1tools.js","/tmp/site16b/emu/")
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/editor/index.html"); pg.wait_for_timeout(400)
    ck("the top bar: FM1 Tonic | Try in browser | Back up projects | Install / update firmware | PACKS",
       pg.evaluate("Array.from(document.querySelectorAll('#topbar > *:not(.coffee)')).map(e=>e.classList.contains('home')?'FM1 Tonic':e.textContent.trim()).join('|')")=="FM1 Tonic|Try in browser|Back up projects|Install / update firmware|PACKS")
    ck("the first entry is the words FM1 TONIC (no drawing), like the emulator title, a link home", pg.evaluate("(function(){var a=document.querySelector('#topbar > a.home');return a.getAttribute('href')==='../' && a.querySelector('.fm').textContent==='FM1' && a.querySelector('.tn').textContent==='TONIC' && !a.querySelector('svg') && getComputedStyle(a.querySelector('.fm')).color==='rgb(61, 111, 158)' && getComputedStyle(a).fontWeight==='700'})()"))
    ck("PACKS glow breathes (animation packbreath, 0.9 s per way, wip1134)", pg.evaluate("getComputedStyle(document.getElementById('fm1-packsbtn')).animationName")=="packbreath" and pg.evaluate("parseFloat(getComputedStyle(document.getElementById('fm1-packsbtn')).animationDuration)")<=1.0)
    sh=[]
    for i in range(6): sh.append(pg.evaluate("getComputedStyle(document.getElementById('fm1-packsbtn')).boxShadow")); pg.wait_for_timeout(500)
    ck("the glow really changes over time", len(set(sh))>=4, sh)
    ck("PACKS is a real button, inside the bar", pg.evaluate("(function(){var e=document.getElementById('fm1-packsbtn');return e.tagName==='BUTTON'&&!!e.closest('#topbar')})()"))
    ck("it is not drawn on the FM-1 any more (nothing with that id inside the svg)", pg.evaluate("document.querySelectorAll('#fm1 #fm1-packsbtn, #fm1 #fm1-packarrow').length")==0)
    ck("the old 'Dig presets packs' entry and FM1Panel.pointAtPacks are gone", pg.evaluate("!document.getElementById('digpacks') && typeof FM1Panel.pointAtPacks==='undefined'"))
    ck("the pill (height 38, radius 19) is already lit blue while closed, like every entry of the bar", pg.evaluate("(function(){var o=[];document.querySelectorAll('#topbar > *:not(.coffee):not(.home)').forEach(function(e){var c=getComputedStyle(e);o.push(c.height+'|'+c.borderTopLeftRadius+'|'+c.backgroundColor)});return o.every(function(x){return x==='38px|19px|rgb(43, 125, 233)'})})()"))
    ck("closed: aria-pressed false, no pack on the FM-1", pg.get_attribute("#fm1-packsbtn","aria-pressed")=="false" and pg.evaluate("FM1Panel.packInfo().open")==False)
    ck("it sits at the very top of the page, no title or intro text above the FM-1", pg.evaluate("(function(){var t=document.getElementById('topbar').getBoundingClientRect(),f=document.getElementById('stage').getBoundingClientRect();return t.top<70 && f.top-t.bottom<40 && !/being built/.test(document.body.innerText)})()"))
    ck("Buy me a coffee stays yellow, same pill (38 high, radius 19)", pg.evaluate("(function(){var c=getComputedStyle(document.getElementById('coffee'));return c.backgroundColor+'|'+c.height+'|'+c.borderTopLeftRadius})()")=="rgb(255, 221, 0)|38px|19px")
    ck("the whole bar fits on one row at 1280 px", pg.evaluate("(function(){var t=Array.from(document.querySelectorAll('#topbar > *')).map(function(e){var r=e.getBoundingClientRect();return Math.round(r.top+r.height/2)});return Math.max.apply(null,t)-Math.min.apply(null,t)<4})()"))
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(400)
    ck("click: the pack opens on the drawn FM-1 and the button is blue / pressed", pg.evaluate("FM1Panel.packInfo().open") and pg.get_attribute("#fm1-packsbtn","aria-pressed")=="true")
    ck("PACKS: blue pill with a purple contour (closed), glowing more when open", pg.evaluate("getComputedStyle(document.getElementById('fm1-packsbtn')).borderTopColor")=="rgb(236, 208, 255)" and pg.evaluate("getComputedStyle(document.getElementById('fm1-packsbtn')).boxShadow")!="none")
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(150)
    ck("closed again: purple contour #c77dff", pg.evaluate("getComputedStyle(document.getElementById('fm1-packsbtn')).borderTopColor")=="rgb(199, 125, 255)")
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(150)
    ck("the drawn FM-1 is in view", pg.evaluate("(function(){var r=document.getElementById('fm1').getBoundingClientRect();return r.top<900 && r.bottom>0})()"))
    pg.screenshot(path="/tmp/j16_2.png",clip={"x":0,"y":0,"width":1280,"height":330})
    pg.keyboard.press(" "); pg.wait_for_timeout(100)
    ck("Space while a pack is open = PLAY, it does NOT close the pack", pg.evaluate("FM1Panel.packInfo().open"))
    pg.click("#fm1-packsbtn"); pg.wait_for_timeout(200)
    ck("click again: the pack closes, the button is dark again", pg.evaluate("FM1Panel.packInfo().open")==False and pg.get_attribute("#fm1-packsbtn","aria-pressed")=="false")
    pg.focus("#fm1-packsbtn"); pg.keyboard.press("Enter"); pg.wait_for_timeout(200)
    ck("keyboard: Enter on the focused button opens the pack", pg.evaluate("FM1Panel.packInfo().open"))
    pg.set_viewport_size({"width":375,"height":800}); pg.wait_for_timeout(200)
    ck("narrow phone (375 px): the bar wraps, the page does not scroll sideways", pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth"))
    ck("a pack open: a deeper breath (packbreathopen)", pg.evaluate("document.getElementById('fm1-packsbtn').setAttribute('aria-pressed','true'),getComputedStyle(document.getElementById('fm1-packsbtn')).animationName")=="packbreathopen")
    pg.evaluate("document.getElementById('fm1-packsbtn').setAttribute('aria-pressed','false')")
    pr=b.new_context(reduced_motion="reduce").new_page(); pr.goto(f"http://127.0.0.1:{port}/editor/index.html"); pr.wait_for_timeout(300)
    ck("reduced motion: no breathing, the steady glow stays", pr.evaluate("getComputedStyle(document.getElementById('fm1-packsbtn')).animationName")=="none" and "rgb(180, 76, 255)" in pr.evaluate("getComputedStyle(document.getElementById('fm1-packsbtn')).boxShadow"))
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
