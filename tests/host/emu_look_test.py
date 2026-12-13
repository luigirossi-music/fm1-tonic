# R-1 (wip1094) + R-2 (wip1095): the emulator's body, knobs, buttons and keys have the real unit's shape and look (grey + blue, dark rubber; paint only). The raw page draws its panel without the wasm.
# Run: python3 tests/host/emu_look_test.py (python playwright + chromium). Screenshot /tmp/emu_look.png
import threading, http.server, socketserver, sys, os
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
class Q(http.server.SimpleHTTPRequestHandler):
    def __init__(self,*a,**k): super().__init__(*a,directory=ROOT+"/web/emu",**k)
    def log_message(self,*a): pass
srv=socketserver.TCPServer(("127.0.0.1",0),Q); port=srv.server_address[1]
threading.Thread(target=srv.serve_forever,daemon=True).start()
fails=[]
def ck(name,cond,info=""):
    print(("ok   " if cond else "FAIL ")+name+(" "+str(info) if (info and not cond) else ""))
    if not cond: fails.append(name)
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto(f"http://127.0.0.1:{port}/index.html"); pg.wait_for_timeout(1500)
    ck("the panel is drawn without the wasm", pg.evaluate("document.getElementById('panel').children.length")>60)
    ck("49 controls over the picture (hit areas unchanged)", pg.evaluate("document.querySelectorAll('#controls .hit').length")==49)
    ck("the panel has the real unit's shape: viewBox 1000 x 566, the box has the same ratio", pg.evaluate("document.getElementById('panel').getAttribute('viewBox')")=="0 0 1000 566" and abs(pg.evaluate("(function(){var r=document.getElementById('device').getBoundingClientRect();return r.width/r.height})()")-1000/566)<0.01)
    ck("body is grey (light rim + grey gradient)", pg.evaluate("(function(){var r=Array.from(document.querySelectorAll('#panel > rect')).map(e=>e.getAttribute('fill'));return r.indexOf('#dcdddc')>=0 && r.indexOf('url(#bodyg)')>=0})()") and pg.evaluate("Array.from(document.querySelectorAll('#bodyg stop')).every(s=>/^#[bcd][0-9a-f]{5}$/.test(s.getAttribute('stop-color')))"))
    ck("the art group (blue stripes, dots, line) is there and takes no click", pg.evaluate("(function(){var a=document.querySelector('#panel > g[clip-path]');return !!a && a.getAttribute('pointer-events')==='none' && a.children.length>=20})()"))
    cnt=lambda sel,att,val: pg.evaluate("Array.from(document.querySelectorAll(%r)).filter(e=>e.getAttribute(%r)===%r).length"%(sel,att,val))
    ck("8 knobs: black knob + recess + blue arc each", cnt('#panel g.knob circle','fill','url(#halog)')==8 and cnt('#panel g.knob circle','fill','url(#knobg)')==8 and cnt('#panel g.knob path','stroke','#4fb3ea')==8)
    ck("the 8 pointers are light blue (#7cc8f4)", pg.evaluate("Array.from(document.querySelectorAll('#panel g.knob line')).every(l=>l.getAttribute('stroke')==='#7cc8f4')"))
    ck("12 + 2 dark buttons, each with a thin group-colour edge and a .glow", pg.evaluate("(function(){var f=Array.from(document.querySelectorAll('#panel .btnface'));return f.length===14 && f.every(function(e){return /btng/.test(e.getAttribute('fill')) && e.parentNode.querySelector('.glow')})})()"))
    ck("27 rubber keys (16 white with a slot, 11 black with a coloured slot)", pg.evaluate("document.querySelectorAll('#panel .keyface.white').length")==16 and pg.evaluate("document.querySelectorAll('#panel .keyface.black').length")==11 and pg.evaluate("document.querySelectorAll('#panel .slit').length")==16 and pg.evaluate("Array.from(document.querySelectorAll('#panel .keyface')).every(e=>e.getAttribute('fill')==='url(#rubg)')"))
    ck("everything is inside the body (no control past the rim)", pg.evaluate("(function(){var d=document.getElementById('device').getBoundingClientRect();return Array.from(document.querySelectorAll('#controls .hit')).every(function(h){var r=h.getBoundingClientRect();return r.left>=d.left+4&&r.right<=d.right-4&&r.top>=d.top+4&&r.bottom<=d.bottom-4})})()"))
    ck("the screen canvas sits inside its black frame", pg.evaluate("(function(){var d=document.getElementById('device').getBoundingClientRect(),c=document.getElementById('screen').getBoundingClientRect(),k=d.width/1000;return c.left>=d.left+265*k-1&&c.right<=d.left+495*k+1&&c.top>=d.top+45*k-1&&c.bottom<=d.top+270*k+1&&Math.abs(c.width-c.height)<2})()"))
    ck("no control overlaps another (the hit areas are apart)", pg.evaluate("""(function(){var h=Array.from(document.querySelectorAll('#controls .hit')).map(function(e){return e.getBoundingClientRect()});
      for(var i=0;i<h.length;i++)for(var j=i+1;j<h.length;j++){var a=h[i],b=h[j];var ox=Math.min(a.right,b.right)-Math.max(a.left,b.left),oy=Math.min(a.bottom,b.bottom)-Math.max(a.top,b.top);if(ox>3&&oy>3)return false}return true})()"""))
    ck("no label text runs out of its tray / over the screen frame", pg.evaluate("""(function(){var d=document.getElementById('device').getBoundingClientRect(),k=d.width/1000;
      return Array.from(document.querySelectorAll('#panel g.knob text, #panel g.ctl text')).every(function(t){var b=t.getBoundingClientRect();if(!b.width)return true;
        var inScr=b.right>d.left+250*k&&b.left<d.left+500*k&&b.bottom>d.top+29*k&&b.top<d.top+279*k;return !inScr})})()"""))
    ck("the labels are all still there", pg.evaluate("(function(){var t=document.getElementById('panel').textContent;return ['MASTER','SELECT','PRESETS','ALGORITHM','KNOB 1','KNOB 4','NO / DOWN','YES / UP','SOUND OF THE TRACK','WHITE KEYS = TRIGS / PATTERNS'].every(function(w){return t.indexOf(w)>=0})})()"))
    ck("no art circle sits on a label (their boxes do not touch)", pg.evaluate("""(function(){
      var art=document.querySelector('#panel > g[clip-path]'), cs=Array.from(art.querySelectorAll('circle')).filter(function(c){return +c.getAttribute('r')<30});
      var ts=Array.from(document.querySelectorAll('#panel text'));
      return cs.every(function(c){var a=c.getBoundingClientRect(); return ts.every(function(t){var b=t.getBoundingClientRect(); return b.width===0 || b.right<a.left||b.left>a.right||b.bottom<a.top||b.top>a.bottom})})})()"""))
    pg.locator("#device").screenshot(path="/tmp/emu_look.png")
    ck("no page error", not errs, errs)
print("FAILS:",fails); sys.exit(1 if fails else 0)
