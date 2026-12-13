// SPDX-License-Identifier: GPL-3.0-only
// wip1103: the converter reads Microtonic's own saved style (MicrotonicPresetV3, Key: "value unit", quoted names) and gives the SAME bytes as the old style.
//   node tests/host/mtstyle_1103_test.mjs   (from the project folder)
import fs from "fs";
const src=fs.readFileSync("web/fm1tools.js","utf8");
const m=/\/\/ --- backup protocol: begin[^\n]*\n([\s\S]*?)\/\/ --- backup protocol: end/.exec(src);
const PB=new Function(`"use strict";\n${m[1]}\nreturn PB;`)();
let fails=0; const ck=(n,ok)=>{console.log((ok?"ok   ":"FAIL ")+n); if(!ok)fails++;};
const old=fs.readFileSync("tests/fixtures/Rostoma_Hieroglycepha__121_.mtpreset","utf8");
const a=PB.mtpresetToTnp(old,"x");
// re-style the old file the way Microtonic saves it
const restyled=old.replace(/^\uFEFF/,"").split(/\r?\n/).map(l=>{
  const t=l.trim(), ind=l.match(/^\s*/)[0];
  if(t.endsWith("{")) return ind+t.replace(/^MicroTonicPresetV3/,"MicrotonicPresetV3").replace(/^(\d+|[a-l]):/,'"$1":');
  const k=/^(\w+) = (.*)$/.exec(t); if(k) return ind+k[1]+': "'+k[2].replace(/^"(.*)"$/,"$1")+'"';
  return l;}).join("\r\n");
ck("the re-styled text really is in the new style", /^MicrotonicPresetV3/.test(restyled) && /\t"1": \{/.test(restyled) && /Tempo: "/.test(restyled));
const b=PB.mtpresetToTnp(restyled,"x");
ck("new style = old style, same bytes", Buffer.compare(Buffer.from(a.blob),Buffer.from(b.blob))===0 && a.name===b.name);
ck("old style still gives the factory bytes", Buffer.compare(Buffer.from(a.blob),fs.readFileSync("tests/fixtures/Rostoma_Hieroglycepha_121.tnp"))===0);
const dir="packs/ibiza-old-school"; const files=fs.readdirSync(dir).filter(f=>f.endsWith(".tnp")).sort();
ck("the Ibiza pack has 10 presets", files.length===10);
const real="/home/claude/w/ibiza/IBIZA OLD SCHOOL"; 
if(fs.existsSync(real)){ let same=0; fs.readdirSync(real).sort().forEach((f,i)=>{ const r=PB.mtpresetToTnp(fs.readFileSync(real+"/"+f,"utf8"),f.replace(/\.mtpreset$/,"")); if(Buffer.compare(Buffer.from(r.blob),fs.readFileSync(dir+"/"+files[i]))===0) same++; }); ck("the shipped Ibiza .tnp files = the converter's output for the 10 .mtpreset files", same===10); }
let bad=false; try{PB.mtpresetToTnp("hello")}catch(e){bad=true} ck("a non-preset text is still refused", bad);
console.log(fails?"FAILED":"ALL OK"); process.exit(fails?1:0);
