# wip1134 job A: faster PACKS breath, faster display breath, no snake round the screen, PREV / NEXT car-stereo labels, emulator Tools menu (Editor first, no Back up).
import os, sys, re
from playwright.sync_api import sync_playwright
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
fails=[]
def ck(n,c,i=""):
    print(("ok   " if c else "FAIL ")+n+(" "+str(i) if (i and not c) else ""))
    if not c: fails.append(n)
ed=open(ROOT+"/web/editor/index.html").read(); emu=open(ROOT+"/web/emu/index.html").read()
ck("PACKS breath .9s per way", "animation: packbreath .9s ease-in-out infinite alternate" in ed)
ck("display breath 1.6 s", ed.count("2 * Math.PI / 1.6")==2 and "2 * Math.PI / 4)" not in ed)
m=re.search(r'<div id="toolsmenu"[^>]*>(.*?)</div>',emu,re.S); items=re.findall(r'<a[^>]*href="([^"]*)"[^>]*>([^<]*)</a>',m.group(1))
hb=re.search(r'<div class="hbtns">(.*?)<button type="button" class="upbtn tl" id="toolsbtn"',emu,re.S); hl=re.findall(r'<a[^>]*href="([^"]*)"[^>]*>([^<]*)</a>',hb.group(1))
ck("header: Install & Backup first, Editor SECOND -> ../editor/, then Tools (wip1168)", hl[:2]==[("#flash-h","Install & Backup"),("../editor/","Editor")] or hl[:2]==[("#flash-h","Install &amp; Backup"),("../editor/","Editor")], hl)
ck("Tools menu: Editor is no longer in it", not any(t=="Editor" for h,t in items), items)
ck("Tools menu: no Back up my projects", not any("Back up" in t for h,t in items), items)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={"width":1280,"height":900},device_scale_factor=2)
    errs=[]; pg.on("pageerror",lambda e: errs.append(str(e)))
    pg.goto("file://"+ROOT+"/web/editor/index.html"); pg.wait_for_timeout(600)
    ck("snake frame not shown", pg.evaluate("getComputedStyle(document.getElementById('fm1-frame')).display")=="none")
    pg.evaluate("FM1Panel.openPack&&FM1Panel.setPack({title:'T',color:'#1d3992',presets:['A','B']})"); pg.wait_for_timeout(300)
    t=pg.evaluate("[...document.querySelectorAll('#fm1 [data-btn=LEFT] text, #fm1 [data-btn=RIGHT] text')].map(x=>x.textContent)")
    ck("labels PRESET PREV / PRESET NEXT on the arrows", t==["PRESET","PREV","PRESET","NEXT"], t)
    pg.screenshot(path="/tmp/job1134a.png",clip={"x":300,"y":100,"width":720,"height":420})
    ck("no page errors", not errs, errs)
    b.close()
print("ALL OK" if not fails else "FAILED: "+", ".join(fails)); sys.exit(1 if fails else 0)
