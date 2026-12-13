// SPDX-License-Identifier: GPL-3.0-only
// J8b1 (wip1048): the kit player AS WEBASSEMBLY, run in Node the way the AudioWorklet will (128-frame blocks, the page writes the .tnp into
// kit_buf(), calls kit_load / kit_play / kit_render, reads kit_left / kit_right). Compares its first bar with the native run's (build/kit/bar1.f32,
// written by tests/host/kit_web_test.sh): the same C, so the audio must agree up to the libm differences (musl in the wasm, glibc natively).
// usage: node tests/host/kit_web_wasm_test.mjs KIT_WEB.wasm KIT.tnp build/kit/bar1.f32
import fs from 'node:fs';
const [,, wasmFile, tnpFile, refFile] = process.argv;
const { instance } = await WebAssembly.instantiate(fs.readFileSync(wasmFile), {});
const X = instance.exports;
let fails = 0;
const ck = (name, cond, info = '') => { console.log((cond ? 'ok   ' : 'FAIL ') + name + (!cond && info ? ' ' + info : '')); if (!cond) fails++; };
ck('no imports needed (the module instantiated with {})', true);
const tnp = fs.readFileSync(tnpFile);
const mem = () => new Uint8Array(X.memory.buffer);
mem().set(tnp, X.kit_buf());
ck('kit_load ok', X.kit_load(tnp.length) === 0 && X.kit_loaded() === 1);
X.kit_play();
const FR = 84672, out = new Float32Array(FR * 2);
for (let done = 0; done < FR; ) {
  const n = Math.min(128, FR - done);
  X.kit_render(n);                                  // the views are made after each call: the memory could have grown
  const L = new Float32Array(X.memory.buffer, X.kit_left(), n), R = new Float32Array(X.memory.buffer, X.kit_right(), n);
  for (let i = 0; i < n; i++) { out[2 * (done + i)] = L[i]; out[2 * (done + i) + 1] = R[i]; }
  done += n;
}
ck('playing', X.kit_playing() === 1);
const ref = new Float32Array(fs.readFileSync(refFile).buffer.slice(0, FR * 8));
let pk = 0, dmax = 0, dsq = 0, rsq = 0, bad = 0;
for (let i = 0; i < FR * 2; i++) { const x = out[i]; if (!Number.isFinite(x)) { bad++; continue; } pk = Math.max(pk, Math.abs(x)); const d = x - ref[i]; dmax = Math.max(dmax, Math.abs(d)); dsq += d * d; rsq += ref[i] * ref[i]; }
console.log(`     wasm first bar: peak ${pk.toFixed(3)}; against the native run: max difference ${dmax.toFixed(6)}, rms difference ${Math.sqrt(dsq / (FR * 2)).toExponential(2)} (signal rms ${Math.sqrt(rsq / (FR * 2)).toFixed(4)})`);
ck('no NaN / inf, not silent', bad === 0 && pk > 0.1);
ck('the wasm agrees with the native run (rms difference < 0.001, max < 0.01)', Math.sqrt(dsq / (FR * 2)) < 1e-3 && dmax < 1e-2);
X.kit_stop();
for (let i = 0; i < 344 * 3; i++) X.kit_render(128);
let tp = 0; for (let i = 0; i < 344; i++) { X.kit_render(128); const L = new Float32Array(X.memory.buffer, X.kit_left(), 128); for (const v of L) tp = Math.max(tp, Math.abs(v)); }
ck('stopped and silent after 3 s', X.kit_playing() === 0 && tp < 1e-3, `tail ${tp}`);
console.log(fails ? 'FAILED' : 'ALL OK');
process.exit(fails ? 1 : 0);
