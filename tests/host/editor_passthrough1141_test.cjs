// wip1141: the Technostalgia files (made on the FM-1: preset 3835 bytes + 'TEX2') go through the editor's file path UNCHANGED:
// splitTnp -> main + ext, tnpOk / extOk accept both, and the pair (presetBackupFiles) gives back the same bytes.
const fs = require("fs"), path = require("path"), vm = require("vm");
const ROOT = path.join(__dirname, "..", "..");
const src = fs.readFileSync(path.join(ROOT, "web", "fm1tools.js"), "utf8");
const ctx = { console, TextEncoder, TextDecoder, Uint8Array, DataView, Math, Date, Promise, setTimeout, clearTimeout, navigator: {}, window: {} };
ctx.window = ctx; ctx.self = ctx; vm.createContext(ctx); vm.runInContext(src + "\n;this.__PB = PB;", ctx);
const T = ctx.__PB;
let fails = 0; const ck = (n, c, i) => { console.log((c ? "ok   " : "FAIL ") + n + (c ? "" : " " + (i || ""))); if (!c) fails++; };
const dir = path.join(ROOT, "packs", "technostalgia");
const files = fs.readdirSync(dir).filter((f) => f.endsWith(".tnp")).sort();
ck("4 files", files.length === 4, files.length);
for (const f of files) {
  const b = new Uint8Array(fs.readFileSync(path.join(dir, f)));
  const sp = T.splitTnp(b);
  ck(f + ": split into the preset (3835) and the second spot", sp.main.length === 3835 && sp.ext && sp.ext.length === b.length - 3835, sp.main.length);
  ck(f + ": the preset is accepted (tnpOk)", T.tnpOk(sp.main));
  ck(f + ": the second spot is accepted (extOk)", T.extOk(sp.ext));
  const back = T.presetBackupFiles([{ number: 9, name: "x", blob: sp.main, ext: sp.ext }])[0].data;
  ck(f + ": put back together = the same bytes", back.length === b.length && back.every((v, i) => v === b[i]));
}
console.log(fails ? "FAILED " + fails : "ALL OK"); process.exit(fails ? 1 : 0);
