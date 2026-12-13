// SPDX-License-Identifier: GPL-3.0-only
// FM1 Tonic: the version check. On every page of the site: when a plugged-in FM-1 runs an older FM1 Tonic (or the original firmware),
// a pop-up says so and offers the backup and the update. It asks the FM-1 "who are you" over Web MIDI SysEx (the same question the
// installer asks: a pure read, answered by the running firmware even while it plays, it changes nothing), and compares the answer with
// version.json (written next to this file by tools/make_pages.py).
//   - permission already given to the site: the check runs by itself, nothing is shown unless a newer version is out;
//   - permission not given: a small card in the bottom right corner (never over the top of the page) asks "Check my FM-1 version" (the browser then asks once).
// Chrome / Edge only (no Web MIDI SysEx elsewhere): on other browsers it does nothing. Plain script, no module.
(function () {
  "use strict";
  var HS_QUERY = [0xF0, 0x00, 0x32, 0x45, 0x00, 0x00, 0x00, 0x40, 0x7F, 0xF7];
  var PORTS = /x0x|fm-?1|tonic|felucca|ota|composite|sinco|usb-midi/i;   // never probe other gear (as fm1ota.js)
  var T = {
    ask: "Is your FM-1 plugged in?",
    askBtn: "Check my FM-1 version",
    askNote: "(Chrome or Edge; the browser will ask once to use MIDI)",
    title: "A newer FM1 Tonic is out",
    old: function (v, n) { return "Your FM-1 runs FM1 Tonic " + v + ". Version " + n + " is out. Back up your projects first, then update."; },
    stockTitle: "FM1 Tonic for your FM-1",
    stock: function (n) { return "Your FM-1 runs the original firmware. FM1 Tonic " + n + " is ready to install."; },
    otherText: "Your FM-1 runs firmware we do not recognize. You can install FM1 Tonic.",
    otherRed: "Back up your FM-1 first. Everything on it could be lost.",
    backup: "Back up my projects", update: "Update", install: "Install FM1 Tonic", later: "Later",
    newest: function (n) { return "Your FM-1 runs the newest FM1 Tonic, " + n + "."; },
    none: "The FM-1 did not answer. Plug it in, close other apps that use MIDI, and try again.",
    nomidi: "MIDI was not allowed. Allow MIDI in the site settings (the address bar), then try again."
  };

  // ---- the logic (also used by the test) ----
  function unpack7(s) {
    var out = [], acc = 0, nb = 0, i;
    for (i = 0; i < s.length; i++) {
      acc |= (s[i] & 0x7F) << nb; nb += 7;
      while (nb >= 8) { out.push(acc & 0xFF); acc >>>= 8; nb -= 8; }
    }
    return out;
  }
  // the identity answer -> "FM-1_77010901" or null
  function parseIdentity(pkt) {
    if (!pkt || pkt[0] !== 0xF0 || pkt[pkt.length - 1] !== 0xF7) return null;
    var d = unpack7(pkt.slice(1, -1));
    if (d.length !== 34 || d[0] !== 0 || d[1] !== 0x59 || d[2] !== 0x11) return null;
    var txt = "", i;
    for (i = 6; i < 33; i++) txt += String.fromCharCode(d[i]);
    txt = txt.replace(/\0+$/, "");
    var m = /^([^_]+)_(\d+)$/.exec(txt);
    return m ? { text: txt, model: m[1], digits: m[2] } : null;
  }
  // digits -> {n: comparable number, text: "1.9.1"} for a Tonic, else null
  // 77 + major, minor, patch (2 digits each) since wip468; 9 + the same six digits for 1.0-1.4 (and X0X 0.x); the 1.8 versions use a letter as the patch (1.8h = patch 8)
  function tonicVersion(digits) {
    var s, a, b, c;
    if (/^77\d{6}$/.test(digits)) s = digits.slice(2);
    else if (/^9\d{6}$/.test(digits)) s = digits.slice(1);
    else return null;
    a = parseInt(s.slice(0, 2), 10); b = parseInt(s.slice(2, 4), 10); c = parseInt(s.slice(4, 6), 10);
    var text = a + "." + b;
    if (a === 1 && b === 8 && c >= 1 && c <= 26) text += String.fromCharCode(96 + c);   // 1.8h
    else if (c) text += "." + c;
    return { n: a * 10000 + b * 100 + c, text: text, legacy: digits.charAt(0) === "9" };
  }
  // what to show: "newest", "update" (older Tonic), "stock", "other" (another firmware: install + red warning), or "ours" (a newer or other loader: say nothing)
  function decide(id, newest) {
    if (!id || /^ota-/i.test(id.model)) return { kind: "none" };
    var v = tonicVersion(id.digits), nv = tonicVersion(newest.digits);
    if (!v) {
      if (!/^FM-?1$/i.test(id.model)) return { kind: "none" };
      // wip822: the original firmware names itself with a short number (FM-1_15); a long number that is not ours = another firmware
      return /^\d{1,6}$/.test(id.digits) ? { kind: "stock", newest: nv.text } : { kind: "other", newest: nv.text };
    }
    if (v.n < nv.n) return { kind: "update", have: v.text, newest: nv.text, legacy: v.legacy };
    return { kind: "newest", have: v.text, newest: nv.text };
  }
  function sleep(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  // one in/out pair: ask, wait for the answer (3 tries of 1 s)
  function ask(input, output, tries) {
    return new Promise(function (resolve) {
      var done = false, t = 0, timer;
      function finish(v) { if (done) return; done = true; clearTimeout(timer); input.onmidimessage = null; resolve(v); }
      input.onmidimessage = function (ev) {
        if (ev.data && ev.data[0] === 0xF0) { var id = parseIdentity(Array.prototype.slice.call(ev.data)); if (id) finish(id); }
      };
      function once() {
        if (done) return;
        if (t++ >= tries) return finish(null);
        try { output.send(HS_QUERY); } catch (e) { return finish(null); }
        timer = setTimeout(once, 1000);
      }
      once();
    });
  }
  // every matching pair of the access; the first one that answers
  async function readIdentity(access, tries) {
    var outs = [], inputs = [], it, x;
    access.outputs.forEach(function (o) { outs.push(o); });
    access.inputs.forEach(function (i) { inputs.push(i); });
    for (it = 0; it < inputs.length; it++) {
      var input = inputs[it], output;
      if (input.state === "disconnected" || !PORTS.test(input.name || "")) continue;
      output = null;
      for (x = 0; x < outs.length; x++) if (outs[x].name === input.name) { output = outs[x]; break; }
      if (!output && outs.length === 1) output = outs[0];
      if (!output) continue;
      try { await input.open(); await output.open(); } catch (e) { continue; }
      var id = await ask(input, output, tries);
      try { await input.close(); await output.close(); } catch (e) { /* the page that needs the ports opens them again */ }
      if (id) return id;
    }
    return null;
  }
  var api = { parseIdentity: parseIdentity, tonicVersion: tonicVersion, decide: decide, readIdentity: readIdentity, unpack7: unpack7, T: T };
  if (typeof document === "undefined") { if (typeof module !== "undefined") module.exports = api; return; }

  // ---- the page ----
  var script = document.currentScript, base = script ? script.src.replace(/[^\/]*$/, "") : "";
  var root = base;   // the site's root (this file lives there)
  var bar = null, pop = null, newest = null;
  function today() { return new Date().toISOString().slice(0, 10); }
  function later() { try { return localStorage.getItem("fm1check_later") === today(); } catch (e) { return false; } }
  function setLater() { try { localStorage.setItem("fm1check_later", today()); } catch (e) { /* works without it */ } }
  function css() {
    if (document.getElementById("fm1c-css")) return;
    var s = document.createElement("style");
    s.id = "fm1c-css";
    s.textContent =
      ".fm1c{--bg:#fff;--fg:#1b1d20;--mu:#5b6068;--ac:#1d6fd8;--bd:#c9cdd3;font:15px/1.45 system-ui,sans-serif;color:var(--fg)}" +
      "@media(prefers-color-scheme:dark){.fm1c{--bg:#25282d;--fg:#eceef1;--mu:#a6abb3;--ac:#6aa8ff;--bd:#464b53}}" +
      ".fm1c-bar{position:fixed;right:12px;bottom:12px;left:auto;top:auto;max-width:17rem;z-index:99998;display:flex;flex-wrap:wrap;gap:.35rem .6rem;align-items:center;justify-content:flex-start;padding:.5rem .7rem;font-size:.85em;background:var(--bg);border:1px solid var(--bd);border-radius:8px;box-shadow:0 2px 10px rgba(0,0,0,.25)}" +
      ".fm1c-bar small{color:var(--mu)}" +
      ".fm1c-ov{position:fixed;inset:0;z-index:99999;display:flex;align-items:center;justify-content:center;padding:16px;background:rgba(0,0,0,.5)}" +
      ".fm1c-box{max-width:30rem;width:100%;background:var(--bg);border:1px solid var(--bd);border-radius:14px;padding:1.2rem 1.3rem;box-shadow:0 10px 40px rgba(0,0,0,.4)}" +
      ".fm1c-box h2{margin:0 0 .5rem;font-size:1.15rem}.fm1c-box p{margin:0 0 1rem}" +
      ".fm1c-red{color:#d32020;font-weight:600}@media(prefers-color-scheme:dark){.fm1c-red{color:#ff6b6b}}" +
      ".fm1c-btns{display:flex;flex-wrap:wrap;gap:.5rem}" +
      ".fm1c a.fm1c-b,.fm1c button.fm1c-b{font:inherit;cursor:pointer;text-decoration:none;display:inline-block;padding:.45rem .9rem;border-radius:8px;border:1px solid var(--ac);color:var(--ac);background:transparent}" +
      ".fm1c a.fm1c-main,.fm1c button.fm1c-main{background:var(--ac);color:#fff}@media(prefers-color-scheme:dark){.fm1c a.fm1c-main,.fm1c button.fm1c-main{color:#101214}}";
    document.head.appendChild(s);
  }
  function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; }
  function btn(text, cls, fn) { var b = el("button", "fm1c-b " + (cls || ""), text); b.type = "button"; b.addEventListener("click", fn); return b; }
  function link(text, href, cls) { var a = el("a", "fm1c-b " + (cls || ""), text); a.href = href; return a; }
  function clear() { if (bar) { bar.remove(); bar = null; } if (pop) { pop.remove(); pop = null; } }
  // where a button goes: on the emulator page (it has its own Install and Back up sections) the pop-up closes and the page scrolls to them;
  // on the other pages (the editor) it opens the emulator page at those sections. The Install and Back up pages never run this check (see start()).
  function dest(page, id, text, cls) {
    if (document.getElementById(id)) {
      var a = link(text, "#" + id, cls);
      a.addEventListener("click", function () { clear(); });
      return a;
    }
    return link(text, root + "emu/#" + id, cls);      // wip1111: the Install and Back up pages are gone: the emulator page has both sections
  }
  function showBar(text, withButton, note) {
    css(); clear();
    bar = el("div", "fm1c fm1c-bar");
    bar.setAttribute("role", "status");
    bar.appendChild(el("span", "", text));
    if (withButton) bar.appendChild(btn(T.askBtn, "fm1c-main", function () { run(false); }));
    if (note) bar.appendChild(el("small", "", note));
    bar.appendChild(btn("✕", "", function () { setLater(); clear(); }));
    bar.lastChild.setAttribute("aria-label", T.later);
    document.body.appendChild(bar);
  }
  function showPop(title, text, buttons, warn) {
    css(); clear();
    pop = el("div", "fm1c fm1c-ov");
    var box = el("div", "fm1c-box");
    box.setAttribute("role", "dialog"); box.setAttribute("aria-modal", "true");
    box.appendChild(el("h2", "", title));
    box.appendChild(el("p", "", text));
    if (warn) box.appendChild(el("p", "fm1c-red", warn));
    var row = el("div", "fm1c-btns");
    buttons.forEach(function (b) { row.appendChild(b); });
    box.appendChild(row);
    pop.appendChild(box);
    document.body.appendChild(pop);
  }
  async function run(auto) {
    var access, id, r;
    try { access = await navigator.requestMIDIAccess({ sysex: true }); }
    catch (e) { if (!auto) showBar(T.nomidi, false); return; }
    id = await readIdentity(access, auto ? 2 : 3);
    if (!id) { if (!auto) showBar(T.none, false); else clear(); return; }
    r = decide(id, newest);
    if (r.kind === "update") {
      if (later()) { clear(); return; }
      showPop(T.title, T.old(r.have, r.newest),
        [dest("backup", "pbk-go", T.backup, "fm1c-main"), dest("install", "flash-h", T.update), btn(T.later, "", function () { setLater(); clear(); })]);
    } else if (r.kind === "stock") {
      if (later()) { clear(); return; }
      showPop(T.stockTitle, T.stock(r.newest), [dest("install", "flash-h", T.install, "fm1c-main"), btn(T.later, "", function () { setLater(); clear(); })]);
    } else if (r.kind === "other") {
      if (later()) { clear(); return; }
      // always the Install page (it asks for the tick box); never the emulator page's own Install section
      showPop(T.stockTitle, T.otherText, [link(T.install, root + "emu/", "fm1c-main"), btn(T.later, "", function () { setLater(); clear(); })], T.otherRed);
    } else if (r.kind === "newest") {
      if (auto) clear(); else showBar(T.newest(r.newest), false);
    } else if (!auto) showBar(T.none, false);
  }
  async function start() {
    var st = null, v;
    if (!navigator.requestMIDIAccess || !root) return;   // other browsers: nothing
    if (/\/(install|backup)(\/|\/index\.html)?$/.test(location.pathname)) return;   // these pages talk to the FM-1 themselves: the check must never touch the ports they use
    try {
      var rs = await fetch(root + "version.json", { cache: "no-store" });
      if (!rs.ok) return;
      v = await rs.json();
      newest = { digits: String(v.product).replace(/^[^_]*_/, "") };
      if (!tonicVersion(newest.digits)) return;
    } catch (e) { return; }
    try { st = await navigator.permissions.query({ name: "midi", sysex: true }); } catch (e) { st = null; }
    if (st && st.state === "granted") run(true);
    else if (st && st.state === "denied") return;
    else if (!later()) showBar(T.ask, true, T.askNote);
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
})();
