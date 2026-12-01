// The version check pop-up's logic (web/fm1check.js): identity parsing, version text, the decision, and the MIDI ask with fake ports.
// web/ is "type": "module", so the plain script is run in a vm with a module stub
const vm = require("vm"), fs = require("fs"), path = require("path");
const mod = { exports: {} };
vm.runInNewContext(fs.readFileSync(path.join(__dirname, "../../web/fm1check.js"), "utf8"), { module: mod, setTimeout, clearTimeout, Promise, String, Array, parseInt, JSON, Date });
const C = mod.exports;
let fail = 0;
const eq = (a, b, m) => { if (JSON.stringify(a) !== JSON.stringify(b)) { console.log("FAIL", m, JSON.stringify(a), "!=", JSON.stringify(b)); fail = 1; } else console.log("  ok", m); };
function pack7(data) { const out = []; let acc = 0, nb = 0; for (const b of data) { acc |= b << nb; nb += 8; while (nb >= 7) { out.push(acc & 0x7F); acc >>>= 7; nb -= 7; } } if (nb) out.push(acc & 0x7F); return out; }
function identity(text) {
  const id = Array.from({ length: 27 }, (_, i) => (i < text.length ? text.charCodeAt(i) : 0));
  let s = 0; id.forEach((b) => (s += b));
  return [0xF0, ...pack7([0, 0x59, 0x11, 27, 0, 0, ...id, ~s & 0xFF]), 0xF7];
}
eq(C.parseIdentity(identity("FM-1_77010901")), { text: "FM-1_77010901", model: "FM-1", digits: "77010901" }, "parse 1.9.1");
eq(C.parseIdentity([0xF0, 1, 2, 0xF7]), null, "garbage");
eq(C.tonicVersion("77010901").text, "1.9.1", "1.9.1 text");
eq(C.tonicVersion("77010808").text, "1.8h", "1.8h letter");
eq(C.tonicVersion("77010809").text, "1.8i", "1.8i letter");
eq(C.tonicVersion("77010800").text, "1.8", "1.8");
eq(C.tonicVersion("9010400").text, "1.4", "legacy 1.4");
eq(C.tonicVersion("9001000").text, "0.10", "legacy 0.10");
eq(C.tonicVersion("12345"), null, "not a tonic");
const nw = { digits: "77010901" };
eq(C.decide(C.parseIdentity(identity("FM-1_77010808")), nw), { kind: "update", have: "1.8h", newest: "1.9.1", legacy: false }, "1.8h is old");
eq(C.decide(C.parseIdentity(identity("FM-1_77010809")), nw).kind, "update", "1.8i is old");
eq(C.decide(C.parseIdentity(identity("FM-1_77010901")), nw).kind, "newest", "same version");
eq(C.decide(C.parseIdentity(identity("FM-1_77010902")), nw).kind, "newest", "newer than the site: no pop-up");
eq(C.decide(C.parseIdentity(identity("FM-1_9010400")), nw).kind, "update", "legacy tonic is old");
eq(C.decide(C.parseIdentity(identity("FM-1_15")), nw).kind, "stock", "short number = original firmware");
eq(C.decide(C.parseIdentity(identity("FM-1_123456")), nw).kind, "stock", "original firmware");
eq(C.decide(C.parseIdentity(identity("FM-1_8123456")), nw).kind, "other", "a long number that is not ours = another firmware");
eq(C.decide(C.parseIdentity(identity("Loom-1_8123456")), nw).kind, "none", "not an FM-1 model: silent");
eq(C.decide(C.parseIdentity(identity("ota-1_77010901")), nw), { kind: "none" }, "the update loader: silent");
eq(C.decide(null, nw), { kind: "none" }, "no answer");
// fake ports: one other device (never probed), one FM-1 that answers
const sent = [];
function fakePair(name, reply) {
  const input = { name, state: "connected", onmidimessage: null, open: async () => {}, close: async () => {} };
  const output = { name, state: "connected", open: async () => {}, close: async () => {}, send: (d) => { sent.push([name, d.length]); if (reply) setTimeout(() => input.onmidimessage && input.onmidimessage({ data: Uint8Array.from(reply) }), 5); } };
  return { input, output };
}
(async () => {
  const other = fakePair("Some Synth", identity("FM-1_77010901")), fm1 = fakePair("FM-1 MIDI", identity("FM-1_77010808"));
  const access = { inputs: new Map([["a", other.input], ["b", fm1.input]]), outputs: new Map([["a", other.output], ["b", fm1.output]]) };
  const id = await C.readIdentity(access, 3);
  eq(id && id.digits, "77010808", "the FM-1 answered");
  eq(sent.every((s) => s[0] === "FM-1 MIDI"), true, "other gear is never probed");
  const quiet = fakePair("FM-1 MIDI", null);
  const none = await C.readIdentity({ inputs: new Map([["x", quiet.input]]), outputs: new Map([["x", quiet.output]]) }, 1);
  eq(none, null, "no answer = null");
  process.exit(fail);
})();
