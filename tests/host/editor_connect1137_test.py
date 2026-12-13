# wip1137: disconnected = a flashing CONNECT FM1 pill where 'FM1 DISCONNECTED' was; click = Connect your FM-1; connected = FM1 CONNECTED (pill gone).
import os, sys
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
fails=[]
def ck(n,c,i=""):
    print(("ok   " if c else "FAIL ")+n+(" "+str(i) if (i and not c) else ""))
    if not c: fails.append(n)
V="(function(id){var e=document.getElementById(id);return e.getAttribute('display')!=='none'})"
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto("file://"+ROOT+"/web/editor/index.html"); pg.wait_for_timeout(500)
    pg.evaluate("window.__c=0; document.getElementById('connect').addEventListener('click',function(e){window.__c++; e.stopImmediatePropagation()},true)")
    ck("start: the pill CONNECT FM1 is shown, the red text is not", pg.evaluate(V+"('fm1-connectbtn')") and pg.evaluate("[...document.querySelectorAll('#fm1-led text')].filter(t=>t.getAttribute('display')!=='none'&&!t.closest('#fm1-connectbtn')&&!t.closest('#fm1-connectedpill')).length")==0)
    ck("it flashes (animation fm1connflash)", pg.evaluate("getComputedStyle(document.getElementById('fm1-connectbtn')).animationName")=="fm1connflash")
    pg.screenshot(path="/tmp/connect1137_off.png",clip={"x":380,"y":330,"width":520,"height":160})
    pg.click("#fm1-connectbtn"); ck("a click = the Connect your FM-1 button", pg.evaluate("window.__c")==1)
    pg.focus("#fm1-connectbtn"); pg.keyboard.press("Enter"); ck("Enter does the same", pg.evaluate("window.__c")==2)
    pg.evaluate("FM1Panel.setConnected(true)"); pg.wait_for_timeout(100)
    ck("connected: the pill is gone, green FM1 CONNECTED shown", (not pg.evaluate(V+"('fm1-connectbtn')")) and pg.evaluate("[...document.querySelectorAll('#fm1-led text')].filter(t=>t.getAttribute('display')!=='none'&&!t.closest('#fm1-connectbtn')&&!t.closest('#fm1-connectedpill')).length")==0 and pg.evaluate("document.getElementById('fm1-connectedpill').getAttribute('display')")!="none" and pg.evaluate("document.querySelector('#fm1-connectedpill text').textContent")=="FM1 CONNECTED" and pg.evaluate("(()=>{const r=document.querySelector('#fm1-connectedpill rect');return r.getAttribute('fill')==='#1f9d45'&&!r.style.filter})()") and pg.evaluate("getComputedStyle(document.getElementById('fm1-connectedpill')).animationName")=="none" and pg.evaluate("document.querySelectorAll('#fm1-led circle:not([display=none])').length")==0)
    pg.screenshot(path="/tmp/connect1137_on.png",clip={"x":380,"y":330,"width":520,"height":160})
    X=pg.evaluate("(()=>{const c=document.getElementById('fm1').getScreenCTM();return c.a*504+c.e})()")
    L=pg.evaluate("(()=>{let l=1e9,r=-1e9;[...document.getElementById('fm1-led').children].filter(c=>c.getAttribute('display')!=='none'&&c.id==='fm1-connectedpill').forEach(c=>{const b=c.getBoundingClientRect();l=Math.min(l,b.left);r=Math.max(r,b.right)});return (l+r)/2})()")
    ck("wip1139: FM1 CONNECTED is centred on the screen (within 4 px)", abs(L-X)<4, (L,X))
    pg.evaluate("FM1Panel.setConnected(false)"); pg.wait_for_timeout(100)
    PX=pg.evaluate("(()=>{const b=document.querySelector('#fm1-connectbtn rect').getBoundingClientRect();return (b.left+b.right)/2})()")
    ck("wip1139: the CONNECT FM1 pill is centred on the screen (within 4 px)", abs(PX-X)<4, (PX,X))
    ck("unplugged: the pill is back", pg.evaluate(V+"('fm1-connectbtn')"))
    ck("no page errors", not errs, errs)
    b.close()
print("ALL OK" if not fails else "FAILED: "+", ".join(fails)); sys.exit(1 if fails else 0)
