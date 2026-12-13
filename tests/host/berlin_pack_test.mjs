// SPDX-License-Identifier: GPL-3.0-only
// wip1104: the BERLIN SPOTS pack. node tests/host/berlin_pack_test.mjs  (from the project folder)
import fs from "fs";
let fails=0; const ck=(n,ok)=>{console.log((ok?"ok   ":"FAIL ")+n); if(!ok)fails++;};
const d="packs/berlin-spots", idx=JSON.parse(fs.readFileSync("packs/index.json","utf8")).packs;
const pk=idx.find(p=>p.id==="berlin-spots");
ck("index lists Ibiza first, Berlin second", idx[0].id==="ibiza-old-school" && idx[1].id==="berlin-spots");
ck("4 presets with the full names in his order", JSON.stringify(pk.presets.map(x=>x.name))===JSON.stringify(["Schlesisches Tor","Kotti","Ostbahnhof","Warschauer Str"]));
ck("tempos 135 / 118 / 128 / 122", JSON.stringify(pk.presets.map(x=>x.bpm))==="[135,118,128,122]");
ck("cover listed and present, title + colour", pk.cover==="berlin-spots/cover.jpg" && fs.existsSync("packs/"+pk.cover) && pk.title==="BERLIN SPOTS" && /^#[0-9a-f]{6}$/.test(pk.color));
for(const p of pk.presets){
  const b=fs.readFileSync("packs/"+p.file), tot=b[4]|b[5]<<8, base=392+196*b[9];
  ck(p.name+": TNP1, 1 pattern of 32 steps, TFX4 trailer, size field right", b.toString("latin1",0,4)==="TNP1" && b[9]===1 && b[392]===32 && tot===b.length && b.length===base+121 && b.toString("latin1",base,base+4)==="TFX4");
  ck(p.name+": reverb / delay / chorus sends are set on some track", [80,88,113].every(o=>{for(let v=0;v<8;v++) if(b[base+o+v]>0) return true; return false;}) );
  ck(p.name+": preset name is 8 letters at most", b.toString("latin1",16,40).split("\0")[0].length<=8);
}
console.log(fails?"FAILED":"ALL OK"); process.exit(fails?1:0);
