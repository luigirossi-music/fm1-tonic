// SPDX-License-Identifier: GPL-3.0-only
// fm1tools.js (wip1034): the code the emulator page and the editor page share, moved VERBATIM out of web/emu/index.html.
// PB = the FM-1 project / preset transfer over USB SysEx + the .mtpreset <-> .tnp converter + unzip; Link = a Web MIDI port.
// Classic script (not a module): it defines the globals PB and Link. The tests read the block between the two markers below.
"use strict";
// The FM-1 project transfer over USB (SysEx): the protocol of firmware/src/backup.c, copied from web/backup/index.html
// (tests/host/backup_page_test.mjs tests that page's copy). PB and Link are used by the main script below.
// --- backup protocol: begin (tools/x0x_backup.py, firmware/src/backup.c; tested by tests/host/backup_page_test.mjs)
const PB = (() => {
  const HS_QUERY = [0xF0, 0x00, 0x32, 0x45, 0x00, 0x00, 0x00, 0x40, 0x7F, 0xF7];   // fm1_install.py / fm1ota.js
  const RS_REQ = 0x41, BU_REQ = 0x42, BU_END = 0x43;
  const OK_ADDR = 0xC0000000, ASK_ADDR = 0xC1000000, FAIL_ADDR = 0xCF000000;
  const MAGIC = [0x58, 0x30, 0x58, 0x42], VERSION = 1, NOBJ = 6, HEAD = 16, REC = 8, PAYLOAD_MAX = 3840, MAXDATA = 512;   // "X0XB"
  const OBJ_IDS = [0, 1, 2, 3, 5, 6];       // OBJ_SET, OBJ_SOUND, OBJ_PAT0, OBJ_PAT1, OBJ_SONG, OBJ_MOTION (not OBJ_PANEL)
  const PLAYING = 10, DECLINED = 11;
  const isTonic = (id) => /^FM-1_77\d{6}$/.test(id) || id.startsWith("FM-1_9");   // FM1 Tonic's package identity (from 1.5: FM-1_77XXYYZZ; 1.0-1.4 and X0X: FM-1_9...)
  const DELAY = { poll: 500, idle: 10000, ask: 75000, first: 3000, hs: 1000 };   // ms, as x0x_backup.py
  const ERRORS = {
    1: "the file's size", 2: "the transfer (a piece of the file did not arrive)", 3: "the file's head",
    4: "a part's header", 5: "a part's check (a byte changed on the way)", 6: "the whole file's check",
    7: "erasing the FM-1's memory", 8: "writing the FM-1's memory", 9: "reading back what was written",
    10: "FM1 Tonic is playing", 11: "HOME was pressed on the FM-1",
    12: "writing the last step (FM1 Tonic finishes it when it's switched on again)",
  };

  function fail(code, msg) { const e = new Error(msg); e.code = code; return e; }

  function pack7(data) {
    const out = []; let acc = 0, nb = 0;
    for (const b of data) { acc |= b << nb; nb += 8; while (nb >= 7) { out.push(acc & 0x7F); acc >>>= 7; nb -= 7; } }
    if (nb) out.push(acc & 0x7F);
    return out;
  }
  function unpack7(s) {
    const out = []; let acc = 0, nb = 0;
    for (const b of s) { acc |= (b & 0x7F) << nb; nb += 7; while (nb >= 8) { out.push(acc & 0xFF); acc >>>= 8; nb -= 8; } }
    return out;
  }
  const CRC_T = (() => {
    const t = new Uint32Array(256);
    for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; }
    return t;
  })();
  function crc32(bytes, start = 0, end = bytes.length) {          // zlib's
    let c = 0xFFFFFFFF;
    for (let i = start; i < end; i++) c = CRC_T[(c ^ bytes[i]) & 0xFF] ^ (c >>> 8);
    return (c ^ 0xFFFFFFFF) >>> 0;
  }
  const u16 = (b, o) => b[o] | b[o + 1] << 8;
  const u32 = (b, o) => (b[o] | b[o + 1] << 8 | b[o + 2] << 16 | b[o + 3] << 24) >>> 0;
  const le32 = (v) => [v & 0xFF, (v >>> 8) & 0xFF, (v >>> 16) & 0xFF, (v >>> 24) & 0xFF];

  // a host message in the update's framing (ota.c ota_take)
  function frame(cmd, body) {
    const n = body.length; let s = 0;
    for (const b of body) s += b;
    return [0xF0, ...pack7([0x00, 0x59, cmd, n & 0xFF, (n >> 8) & 0xFF, 0, ...body, ~s & 0xFF]), 0xF7];
  }
  // a device message -> {cmd, body} or null
  function parseFrame(pkt) {
    if (pkt.length < 2 || pkt[0] !== 0xF0 || pkt[pkt.length - 1] !== 0xF7) return null;
    const u = unpack7(pkt.slice(1, -1));
    if (u.length < 7 || u[0] !== 0 || u[1] !== 0x59) return null;
    const n = u[3] | u[4] << 8 | u[5] << 16;
    if (n + 7 !== u.length) return null;
    let s = 0;
    for (let i = 6; i < 6 + n; i++) s += u[i];
    if ((~s & 0xFF) !== u[6 + n]) return null;
    return { cmd: u[2], body: u.slice(6, 6 + n) };
  }
  // the answer to a read request (fm1_install.py response)
  function response(addr, data, fl = 0) {
    const n = data.length;
    const body = [0x00, 0x59, 0x30, (n + 8) & 0xFF, ((n + 8) >> 8) & 0xFF, 0, fl, ...le32(addr), n & 0xFF, (n >> 8) & 0xFF, 0, ...data];
    let s = 0;
    for (let i = 6; i < body.length; i++) s += body[i];
    body.push(~s & 0xFF);
    return [0xF0, ...pack7(body), 0xF7];
  }
  function parseRequest(pkt) {
    if (pkt.length < 2 || pkt[0] !== 0xF0 || pkt[pkt.length - 1] !== 0xF7) return null;
    const u = unpack7(pkt.slice(1, -1));
    if (u.length !== 15 || u[0] !== 0 || u[1] !== 0x59 || u[2] !== 0x30) return null;
    let s = 0;
    for (let i = 6; i < 14; i++) s += u[i];
    if ((~s & 0xFF) !== u[14]) return null;
    return { fl: u[6], addr: u32(u, 7), len: u[11] | u[12] << 8 | u[13] << 16 };
  }
  function parseIdentity(pkt) {
    if (pkt.length < 2 || pkt[0] !== 0xF0 || pkt[pkt.length - 1] !== 0xF7) return null;
    const d = unpack7(pkt.slice(1, -1));
    if (d.length !== 34 || d[0] !== 0 || d[1] !== 0x59 || d[2] !== 0x11) return null;
    const txt = String.fromCharCode(...d.slice(6, 33)).replace(/\0+$/, "");
    return /^[^_]+_\d+$/.test(txt) ? txt : null;
  }

  // a backup file checked whole -> {flags, objs: [{obj, data}]}; throws (code "file") with what is wrong in plain words
  function parse(image) {
    const bad = (m) => fail("file", m);
    if (image.length >= 4 && [0x50, 0x4C, 0x59, 0x42].every((b, i) => image[i] === b)) throw bad("This is a Polly backup, not an FM1 Tonic one.");
    if (image.length < HEAD + NOBJ * REC + 4) throw bad("This file is too short to be an FM1 Tonic backup.");
    if (MAGIC.some((b, i) => image[i] !== b)) throw bad("This file is not an FM1 Tonic backup.");
    const ver = u16(image, 4), n = u16(image, 6), flags = u32(image, 8);
    if (ver !== VERSION || n !== NOBJ) {
      throw bad(`This is a backup from another version of FM1 Tonic (version ${ver}). This FM1 Tonic can't restore it.` +
                (ver > VERSION ? " Update FM1 Tonic first." : ""));
    }
    if (u32(image, 12) !== crc32(image, 0, 12)) throw bad("This backup is damaged (its head).");
    const objs = []; let pos = HEAD;
    for (const want of OBJ_IDS) {
      if (pos + REC > image.length) throw bad("This backup is cut short.");
      const obj = u16(image, pos), ln = u16(image, pos + 2), crc = u32(image, pos + 4);
      pos += REC;
      if (obj !== want || ln > PAYLOAD_MAX || pos + ln + 4 > image.length) throw bad(`This backup is damaged (${nameOf(want)}).`);
      if (crc32(image, pos, pos + ln) !== crc) throw bad(`This backup is damaged (${nameOf(want)}: a byte changed).`);
      objs.push({ obj, data: image.subarray(pos, pos + ln) });
      pos += ln;
    }
    if (pos + 4 !== image.length || u32(image, pos) !== crc32(image, 0, pos)) throw bad("This backup is damaged (the whole file's check).");
    return { flags, objs };
  }
  function nameOf(obj) { return ["the settings", "the sound", "patterns 1", "patterns 2", "", "the song", "the motion"][obj] || `part ${obj}`; }
  function summary(objs) {
    const has = (o) => objs.some((x) => x.obj === o && x.data.length);
    const total = objs.reduce((a, o) => a + o.data.length, 0);
    const parts = [has(0) && "the settings", has(1) && "the sound", has(2) && "the patterns, song and knob motion"].filter(Boolean);
    return `${parts.length ? parts.join(", ") : "an empty project"} (${total.toLocaleString("en")} bytes)`;
  }

  async function handshake(link, tries = 2) {
    link.drain();
    for (let t = 0; t < tries; t++) {
      if (!link.send(HS_QUERY)) return null;
      const end = Date.now() + DELAY.hs;
      while (Date.now() < end) {
        const p = await link.read(end - Date.now());
        if (!p) break;
        const id = parseIdentity(p);
        if (id) return id;
      }
    }
    return null;
  }

  // the first MIDI port pair that answers as an FM-1 (ports named X0X first); a Link from makeLink(input, output)
  async function find(access, makeLink) {
    const ins = [...access.inputs.values()].filter((p) => p.state !== "disconnected" &&
      /x0x|fm-?1|tonic|felucca|composite|sinco|usb-midi/i.test(p.name || ""));             // never probe other gear
    ins.sort((a, b) => /x0x|tonic/i.test(b.name) - /x0x|tonic/i.test(a.name));
    const outs = [...access.outputs.values()];
    const base = (s) => (s || "").replace(/\s+\d+$/, "");
    let other = null;
    for (const input of ins) {
      const same = outs.filter((o) => base(o.name) === base(input.name));
      const output = outs.find((o) => o.name === input.name) || (same.length === 1 ? same[0] : null) || (outs.length === 1 ? outs[0] : null);
      if (!output) continue;
      try { await input.open(); await output.open(); } catch (_) { continue; }
      const link = makeLink(input, output);
      const id = await handshake(link);
      if (id && isTonic(id)) return { link, id, name: input.name };
      if (id) other = other || id;
      link.close();
    }
    if (other) throw fail("model", `The FM-1 runs other firmware (${other}), not FM1 Tonic. Install it first (Install FM1 Tonic Latest Version, above).`);
    throw fail("notfound", "FM1 Tonic not found. Plug the FM-1 in with a USB data cable, close other apps that use its MIDI, and try again.");
  }

  // the device's backup frames until its end frame -> {image, flags} (checked)
  async function backup(link, onProgress = () => {}) {
    link.drain();
    link.send(frame(BU_REQ, MAGIC));
    const got = []; let last = Date.now(), first = true;
    for (;;) {
      const pkt = await link.read(DELAY.poll);
      if (!pkt) {
        if (link.lost) throw fail("lost", "The FM-1 was disconnected. Plug it in and press Back up again.");
        if (Date.now() - last > (first ? DELAY.first : DELAY.idle)) {
          throw fail("stopped", first ? "FM1 Tonic didn't answer. If it is an older firmware without backup, install FM1 Tonic again (above)."
                                      : "FM1 Tonic stopped sending. Press Back up again.");
        }
        continue;
      }
      const f = parseFrame(pkt);
      if (!f) continue;
      last = Date.now();
      if (f.cmd === BU_REQ && f.body.length >= 4) {
        first = false;
        if (u32(f.body, 0) !== got.length) throw fail("lost", "A piece of the backup went missing on the way. Press Back up again.");
        for (let i = 4; i < f.body.length; i++) got.push(f.body[i]);
        onProgress(got.length);
      } else if (f.cmd === BU_END && f.body.length >= 10) {
        const n = u32(f.body, 0), crc = u32(f.body, 4), status = f.body[8], flags = f.body[9];
        if (status) throw fail("flash", `FM1 Tonic could not read its memory (status ${status}). Try again.`);
        const image = Uint8Array.from(got);
        if (n !== image.length || crc !== crc32(image)) throw fail("lost", "The backup arrived damaged. Press Back up again.");
        try { parse(image); } catch (e) { throw fail("lost", `The backup arrived damaged (${e.message}). Press Back up again.`); }
        return { image, flags };
      }
    }
  }

  // send a checked backup image: answer X0X's reads until it reports -> 0 restored, else its code (PLAYING, DECLINED, ...)
  async function restore(link, image, onEvent = () => {}) {
    parse(image);                                                  // (the page checked it already: never send a bad one)
    link.drain();
    link.send(frame(RS_REQ, [...le32(image.length), ...le32(crc32(image))]));
    let last = Date.now(), idle = DELAY.first, asked = 0;
    for (;;) {
      const pkt = await link.read(DELAY.poll);
      if (!pkt) {
        if (link.lost) throw fail("lost", "The FM-1 was disconnected. Nothing changed, unless FM1 Tonic said RESTORED FROM USB.");
        if (Date.now() - last > idle) {
          throw fail("stopped", asked ? "FM1 Tonic stopped asking for the file. Nothing changed."
                                      : "FM1 Tonic didn't answer. If it is an older firmware without restore, install FM1 Tonic again (above).");
        }
        continue;
      }
      const r = parseRequest(pkt);
      if (!r) continue;
      last = Date.now(); idle = DELAY.idle; asked++;
      const top = (r.addr & 0xFF000000) >>> 0;
      if (top === OK_ADDR || top === FAIL_ADDR || top === ASK_ADDR) {
        link.send(response(r.addr, [0x73, 0x75, 0x63, 0x63, 0x65, 0x73, 0x73, 0], r.fl));   // "success\0"
        if (r.addr === ASK_ADDR) { idle = DELAY.ask; onEvent("ask"); continue; }
        return r.addr === OK_ADDR ? 0 : (r.addr & 0xFFFF) || 99;
      }
      if (r.len > MAXDATA || r.addr >= image.length) throw fail("badreq", `FM1 Tonic asked for a part outside the file (${r.addr.toString(16)}+${r.len}). Nothing changed.`);
      const data = Array.from(image.subarray(r.addr, r.addr + r.len));
      while (data.length < r.len) data.push(0);
      if (!link.send(response(r.addr, data, r.fl))) throw fail("lost", "The FM-1 was disconnected. Nothing changed.");
      onEvent("progress", Math.min(r.addr + r.len, image.length) * 100 / image.length);
    }
  }

  // the user places 1-30 (slots 0..21 = places 9-30, slots 32..39 = places 1-8; firmware/src/backup.c, cmds 0x44..0x47; tested by tests/host/presets_page_test.mjs)
  const PG_REQ = 0x44, PG_LIST = 0x45, PG_DATA = 0x46, PG_END = 0x47, PG_SLOTS = 32;
  // wip670: places 1-8 are the device's slots 32..39 (list: sub 4); the SECOND SPOT of a place (song, knob moves, ARP notes) = the same requests with bit 0x80 on the slot byte (lists: sub 5 / 6)
  const PG_X = 0x80;
  const placeNo = (slot) => (slot >= 32 && slot < 40 ? slot - 31 : slot + 9);   // the number the FM-1 shows (1-30)
  const PG_STATUS = { 1: "the slot is empty or damaged", 2: "the FM-1 could not read its memory", 3: "the FM-1 is busy (another transfer)" };
  // which slots hold a preset -> {mask, lens[32]}; the FM-1 does not answer while it is busy: asked again, 3 times
  async function presetList(link, ext = false) {
    for (let t = 0; t < 3; t++) {
      link.drain();
      link.send(frame(PG_REQ, [ext ? 5 : 1, 0]));
      const end = Date.now() + DELAY.first;
      while (Date.now() < end) {
        const pkt = await link.read(end - Date.now());
        if (!pkt) { if (link.lost) throw fail("lost", "The FM-1 was disconnected. Plug it in and try again."); break; }
        const f = parseFrame(pkt);
        if (f && f.cmd === PG_LIST && f.body.length >= 4 + 2 * PG_SLOTS) {
          const lens = [];
          for (let i = 0; i < PG_SLOTS; i++) lens.push(f.body[4 + 2 * i] | f.body[5 + 2 * i] << 8);
          return { mask: u32(f.body, 0), lens };
        }
      }
    }
    throw fail("stopped", "FM1 Tonic didn't answer. If it is an older firmware without preset backup, install FM1 Tonic again (above).");
  }
  // wip670: places 1-8 (slots 32..39): the answer has 17 bytes (u8 mask, 8 x u16 lengths); an older firmware does not answer: null (one try only)
  async function presetListPlaces(link, ext = false) {
    link.drain();
    link.send(frame(PG_REQ, [ext ? 6 : 4, 0]));
    const end = Date.now() + DELAY.first;
    while (Date.now() < end) {
      const pkt = await link.read(end - Date.now());
      if (!pkt) { if (link.lost) throw fail("lost", "The FM-1 was disconnected. Plug it in and try again."); break; }
      const f = parseFrame(pkt);
      if (f && f.cmd === PG_LIST && f.body.length === 17) return { mask: f.body[0], lens: Array.from({ length: 8 }, (_, i) => f.body[1 + 2 * i] | f.body[2 + 2 * i] << 8) };
    }
    return null;
  }
  // one slot's preset (a TNP1 blob), checked: its length and CRC-32 as the FM-1 reports them
  async function presetGet(link, slot, ext = false) {
    const wire = slot | (ext ? PG_X : 0), what = ext ? "Song and notes of place " : "Place ";
    link.drain();
    link.send(frame(PG_REQ, [2, wire]));
    const got = []; let last = Date.now(), first = true;
    for (;;) {
      const pkt = await link.read(DELAY.poll);
      if (!pkt) {
        if (link.lost) throw fail("lost", "The FM-1 was disconnected. Plug it in and try again.");
        if (Date.now() - last > (first ? DELAY.first : DELAY.idle)) throw fail("stopped", "FM1 Tonic stopped sending. Try again.");
        continue;
      }
      const f = parseFrame(pkt);
      if (!f) continue;
      if (f.cmd === PG_DATA && f.body.length >= 5 && f.body[0] === wire) {
        last = Date.now(); first = false;
        if (u32(f.body, 1) !== got.length) throw fail("lost", "A piece of a preset went missing on the way. Try again.");
        for (let i = 5; i < f.body.length; i++) got.push(f.body[i]);
      } else if (f.cmd === PG_END && f.body.length >= 10 && f.body[0] === wire) {
        const n = u32(f.body, 1), crc = u32(f.body, 5), status = f.body[9];
        if (status) throw fail("slot" + status, `${what}${placeNo(slot)}: ${PG_STATUS[status] || "error " + status}.`);
        const blob = Uint8Array.from(got);
        if (n !== blob.length || crc !== crc32(blob)) throw fail("lost", `${what}${placeNo(slot)} arrived damaged. Try again.`);
        return blob;
      }
    }
  }
  // the preset's name (TNP1 header, 24 bytes at 16), safe in a file name
  function presetName(blob) {
    let s = "";
    for (let i = 16; i < 40 && blob[i]; i++) s += String.fromCharCode(blob[i]);
    s = s.replace(/[^A-Za-z0-9 _-]+/g, "_").replace(/\s+/g, " ").trim().replace(/^[_ ]+|[_ ]+$/g, "");
    return s || "preset";
  }
  // every used place -> [{slot, number (1..30; older firmware: up to 40), name, blob, ext}]: places 1-8 first (slots 32..39, newer firmware), then 9-30;
  // ext = the place's second spot (song, knob moves, ARP notes; 'TEX2' bytes) or null
  async function presets(link, onProgress = () => {}) {
    const { mask } = await presetList(link);
    const pl = await presetListPlaces(link);                       // null: an older firmware (no places 1-8, no second spots)
    const slots = [];
    if (pl) for (let i = 0; i < 8; i++) if (pl.mask >>> i & 1) slots.push(32 + i);
    for (let i = 0; i < PG_SLOTS; i++) if (mask >>> i & 1) slots.push(i);
    let xmask = 0, xpl = null;
    if (pl) { xmask = (await presetList(link, true)).mask; xpl = await presetListPlaces(link, true); }
    const hasExt = (slot) => (slot >= 32 ? !!(xpl && xpl.mask >>> (slot - 32) & 1) : !!(xmask >>> slot & 1));
    const out = [];
    for (const slot of slots) {
      onProgress(out.length, slots.length);
      const blob = await presetGet(link, slot);
      const ext = hasExt(slot) ? await presetGet(link, slot, true) : null;
      out.push({ slot, number: placeNo(slot), name: presetName(blob), blob, ext });
    }
    onProgress(out.length, slots.length);
    return out;
  }

  // ---- put one preset into a slot, erase one slot (firmware/src/backup.c, cmds 0x48 / 0x49)
  const PG_PUT = 0x48, PG_ERASE = 0x49;
  const PUT_ERRORS = {
    1: "its size is not a preset's", 2: "a piece did not arrive (cable?)", 3: "it is not a FM1 Tonic preset (TNP1) or its size field is wrong",
    4: "no such slot", 5: "its check (CRC) did not match", 7: "erasing the slot failed", 8: "writing the slot failed",
    9: "reading back what was written failed", 10: "FM1 Tonic is playing: press STOP on the FM-1 first",
  };
  // a TNP1 blob as the firmware takes it: 'TNP1', npat 1..16, the u16 total at 4 == its length == 392 + 196 x npat (+ 80 with the 'TFX1' trailer, + 96 'TFX2', + 112 'TFX3', + 121 'TFX4', + 291 'TFX5', + 307 'TFX6')
  function tnpOk(b) {
    if (b.length < 40 || b[0] !== 0x54 || b[1] !== 0x4E || b[2] !== 0x50 || b[3] !== 0x31) return false;
    const npat = b[9];
    const base = 392 + 196 * npat;   // wip227: or + 80 with the compressor / reverb / delay trailer 'TFX1'
    if (!(npat >= 1 && npat <= 16 && (b[4] | b[5] << 8) === b.length)) return false;
    return b.length === base || (b.length === base + 80 && b[base] === 0x54 && b[base + 1] === 0x46 && b[base + 2] === 0x58 && b[base + 3] === 0x31) ||
           (b.length === base + 96 && b[base] === 0x54 && b[base + 1] === 0x46 && b[base + 2] === 0x58 && b[base + 3] === 0x32) ||   // wip242: 'TFX2' = + the tracks' own sends
           (b.length === base + 112 && b[base] === 0x54 && b[base + 1] === 0x46 && b[base + 2] === 0x58 && b[base + 3] === 0x33) ||
           (b.length === base + 121 && b[base] === 0x54 && b[base + 1] === 0x46 && b[base + 2] === 0x58 && b[base + 3] === 0x34) ||
           (b.length === base + 291 && b[base] === 0x54 && b[base + 1] === 0x46 && b[base + 2] === 0x58 && b[base + 3] === 0x35) ||
           (b.length === base + 307 && b[base] === 0x54 && b[base + 1] === 0x46 && b[base + 2] === 0x58 && b[base + 3] === 0x36);   // wip886: 'TFX6' = + the two points of every track (what SAVE AS writes since wip886)
          //   // wip736: 'TFX4' = + the chorus; wip856: 'TFX5' = + sound B, selector, slider (what SAVE AS writes since wip856)   // wip316: 'TFX3' = + the tracks' shelving cuts (what SAVE AS writes since wip289)
  }
  // ---- Microtonic .mtpreset (text) -> TNP1 (wip243): a port of tools/tnp_pack.c + libpo32's po32_patch_import.c, in 32-bit float with the same
  // log2 / exp2 tables as the C code, so the bytes are the same as tnp_pack's (tests/host/presets_page_test.mjs checks it against factory preset 1)
  const f32 = Math.fround;
  const EXP2T = new Float32Array(1024), LOG2T = new Float32Array(1024);
  for (let i = 0; i < 1024; i++) { EXP2T[i] = Math.pow(2, i / 1024); LOG2T[i] = Math.log2(1 + i / 1024); }
  const FB = new DataView(new ArrayBuffer(4));
  function lutExp2(x) {
    x = f32(x);
    if (x < -126) return 0;
    if (x > 127) return 3.4028234663852886e38;
    let ip = Math.trunc(x); if (x < ip) ip--;
    const fs = f32(f32(x - ip) * 1024); let i0 = Math.trunc(fs); const fr = f32(fs - i0);
    let a, b;
    if (i0 >= 1023) { i0 = 1023; a = EXP2T[1023]; b = 2; } else { a = EXP2T[i0]; b = EXP2T[i0 + 1]; }
    FB.setUint32(0, ((ip + 127) << 23) >>> 0); const sc = FB.getFloat32(0);
    return f32(f32(a + f32(fr * f32(b - a))) * sc);
  }
  function lutLog2(x) {
    x = f32(x);
    if (x <= 0) return -126;
    FB.setFloat32(0, x); const u = FB.getUint32(0);
    const ex = ((u >>> 23) & 0xFF) - 127;
    const fs = f32(f32(u & 0x7FFFFF) * f32(1024 / 8388608)); let i0 = Math.trunc(fs); const fr = f32(fs - i0);
    if (i0 >= 1023) { i0 = 1023; return f32(f32(ex + LOG2T[1023]) + f32(fr * f32(1 - LOG2T[1023]))); }
    return f32(f32(ex + LOG2T[i0]) + f32(fr * f32(LOG2T[i0 + 1] - LOG2T[i0])));
  }
  const K_LN2 = f32(0.69314718055994530942), K_LOG10_2 = f32(0.30102999566398119521), K_LOG2_10 = f32(3.32192809488736234787);
  const lutPow10 = (x) => lutExp2(f32(f32(x) * K_LOG2_10));
  const lutLn = (x) => f32(lutLog2(x) * K_LN2);
  const lutLog10 = (x) => f32(lutLog2(x) * K_LOG10_2);
  const clamp01 = (x) => (x < 0 ? 0 : x > 1 ? 1 : x);
  // libpo32's own float parser (po32_import_strtof): returns the number, or null when there is no digit
  function mtStrtof(s) {
    let p = 0, res = 0, frac = 0, fdiv = 1, sign = 1, got = false, nz = false, es = 1, ex = 0;
    if (s[p] === "-") { sign = -1; p++; } else if (s[p] === "+") p++;
    while (s[p] >= "0" && s[p] <= "9") { const d = s.charCodeAt(p) - 48; res = f32(f32(res * 10) + d); got = true; if (d) nz = true; p++; }
    if (s[p] === ".") {
      p++;
      while (s[p] >= "0" && s[p] <= "9") { const d = s.charCodeAt(p) - 48; fdiv = f32(fdiv * 10); frac = f32(frac + f32(d / fdiv)); got = true; if (d) nz = true; p++; }
    }
    res = f32(sign * f32(res + frac));
    if (got && (s[p] === "e" || s[p] === "E")) {
      let hasd = false; p++;
      if (s[p] === "-") { es = -1; p++; } else if (s[p] === "+") p++;
      while (s[p] >= "0" && s[p] <= "9") { const d = s.charCodeAt(p) - 48; hasd = true; if (ex < 100) { const nx = ex * 10 + d; ex = nx > 100 ? 100 : nx; } p++; }
      if (hasd) {
        if (es > 0) { if (ex > 38) { if (nz) res = sign < 0 ? -3.4028234663852886e38 : 3.4028234663852886e38; } else res = f32(res * lutPow10(ex)); }
        else if (ex > 45) res = 0;
        else if (ex > 38) { res = f32(res / lutPow10(38)); res = f32(res / lutPow10(ex - 38)); }
        else res = f32(res / lutPow10(ex));
      }
    }
    return got ? res : null;
  }
  const mtTrim = (v) => {
    v = v.replace(/^[ \t\r\n]+/, "").replace(/[ \t\r\n]+$/, "");
    if (v.endsWith(",")) v = v.slice(0, -1).replace(/[ \t\r\n]+$/, "");
    if (v.length >= 2 && v[0] === '"' && v[v.length - 1] === '"') v = v.slice(1, -1).replace(/^[ \t\r\n]+/, "").replace(/[ \t\r\n]+$/, "");
    return v;
  };
  const mtNum = (v) => {                                     // po32_patch_import_parse_leading_float; null = parse error
    v = mtTrim(v);
    let n = 0; while (n < v.length && /[0-9+\-.eE]/.test(v[n])) n++;
    if (!n || n >= 64) return null;
    return mtStrtof(v.slice(0, n));
  };
  const hzParam = (hz) => clamp01(f32(lutLn(f32(hz / 20)) / lutLn(1000)));
  const decayParam = (ms) => clamp01(f32(f32(lutLog10(f32(ms / 1000)) + 2) / 3));
  function attackParam(ms) {
    if (ms <= 0) return 0;
    const sec = f32(ms / 1000); let lo = 0, hi = 1;
    for (let i = 0; i < 32; i++) {
      const mid = f32(f32(lo + hi) * 0.5);
      const probe = mid === 0 ? 0 : f32(mid * lutPow10(f32(f32(f32(12 * mid) - 7) / 5)));
      if (probe < sec) lo = mid; else hi = mid;
    }
    return clamp01(f32(f32(lo + hi) * 0.5));
  }
  function levelParam(db) {
    if (db <= -500) return 0;
    let lo = f32(0.0001), hi = 1;
    for (let i = 0; i < 40; i++) {
      const mid = f32(f32(lo + hi) * 0.5);
      const probe = f32(f32(f32(60 * mid) - 49) - f32(1 / mid));
      if (probe < db) lo = mid; else hi = mid;
    }
    return clamp01(f32(f32(lo + hi) * 0.5));
  }
  const MT_KEYS = ["OscWave", "OscFreq", "OscAtk", "OscDcy", "ModMode", "ModRate", "ModAmt", "NFilMod", "NFilFrq", "NFilQ", "NEnvMod",
                   "NEnvAtk", "NEnvDcy", "Mix", "DistAmt", "EQFreq", "EQGain", "Level", "OscVel", "NVel", "ModVel"];
  // the 21 normalised parameters of one drum from its "Key: value" lines (po32_patch_parse_mtdrum_text); throws on a value it cannot read
  function mtDrum(lines) {
    const P = new Float32Array(21), bad = (k) => fail("mtp", `the value of ${k} could not be read`);
    let modHint = 0, nenvHint = 0, seen = 0;
    for (const [key, raw] of lines) {
      const value = mtTrim(raw), starts = (w) => value.startsWith(w);
      const i = MT_KEYS.indexOf(key);
      if (i < 0) continue;
      seen++;
      let r;
      const need = (pos) => { r = mtNum(value); if (r === null || (pos && r <= 0)) throw bad(key); return r; };
      switch (key) {
        case "OscWave": P[0] = starts("Sine") ? 0 : starts("Triangle") ? 0.5 : starts("Saw") ? 1 : (() => { throw bad(key); })(); break;
        case "OscFreq": P[1] = hzParam(need(true)); break;
        case "OscAtk": P[2] = attackParam(need(false)); break;
        case "OscDcy": P[3] = decayParam(need(true)); break;
        case "ModMode":
          if (starts("Decay")) { modHint = 1; P[4] = 0; } else if (starts("Sine")) { modHint = 2; P[4] = 0.5; } else if (starts("Noise")) { modHint = 3; P[4] = 1; } else throw bad(key);
          break;
        case "ModRate":
          if (value.includes("ms") || modHint === 1) {
            if (/^inf/i.test(value)) P[5] = 0; else P[5] = decayParam(need(true));
          } else if (modHint === 2) P[5] = clamp01(f32(need(false) / 2000));
          else { r = mtNum(value); if (r === null || r < 0) throw bad(key); P[5] = r === 0 ? 0 : hzParam(r); }
          break;
        case "ModAmt": P[6] = clamp01(f32(f32(need(false) / 192) + 0.5)); break;
        case "NFilMod": P[7] = starts("LP") ? 0 : starts("BP") ? 0.5 : starts("HP") ? 1 : (() => { throw bad(key); })(); break;
        case "NFilFrq": P[8] = hzParam(need(true)); break;
        case "NFilQ": P[9] = clamp01(f32(lutLog10(f32(need(true) / f32(0.1))) / 5)); break;
        case "NEnvMod":
          if (starts("Exp")) { nenvHint = 1; P[10] = 0; } else if (starts("Lin")) { nenvHint = 2; P[10] = 0.5; } else if (starts("Mod")) { nenvHint = 3; P[10] = 1; } else throw bad(key);
          break;
        case "NEnvAtk": r = need(false); if (nenvHint === 2) r = f32(r * 1.5); P[11] = attackParam(r); break;
        case "NEnvDcy": r = need(true); if (nenvHint === 2) r = f32(r * 1.5); P[12] = decayParam(r); break;
        case "Mix": P[13] = clamp01(f32(1 - f32(need(false) / 100))); break;
        case "DistAmt": P[14] = clamp01(f32(need(false) / 100)); break;
        case "EQFreq": P[15] = hzParam(need(true)); break;
        case "EQGain": P[16] = clamp01(f32(f32(need(false) + 40) / 80)); break;
        case "Level": P[17] = /^-inf/i.test(value) ? 0 : levelParam(need(false)); break;
        case "OscVel": P[18] = clamp01(f32(need(false) / 200)); break;
        case "NVel": P[19] = clamp01(f32(need(false) / 200)); break;
        case "ModVel": P[20] = clamp01(f32(need(false) / 200)); break;
      }
    }
    if (!seen) throw fail("mtp", "no sound parameters found");
    return P;
  }
  const catof = (s) => { const m = /^\s*[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?/.exec(s); return m ? Number(m[0]) : 0; };
  const catoi = (s) => { const m = /^\s*[+-]?\d+/.exec(s); return m ? parseInt(m[0], 10) : 0; };
  // text of a .mtpreset -> { blob: Uint8Array (TNP1, no trailer), name, notes: [..] }; throws a plain message. fallbackName names a preset that has no Name.
  function mtpresetToTnp(text, fallbackName = "") {
    text = text.replace(/^\uFEFF/, "");
    if (text.length > 300000) throw fail("mtp", "the file is too big for a .mtpreset file");
    // wip1103: Microtonic's own saved files ("MicrotonicPresetV3: {", Key: "value unit", quoted names) are rewritten to the style below first; the old style is left as it is
    if (/^MicrotonicPresetV3/.test(text)) {
      text = text.split(/\r?\n/).map((ln) => {
        const t = ln.trim();
        if (t.endsWith("{")) return t.replace(/^"([^"]*)"/, "$1").replace(/^MicrotonicPresetV3/, "MicroTonicPresetV3");
        const m = /^([A-Za-z]\w*):\s+(.*)$/.exec(t);
        if (!m || t.includes(" = ")) return t;
        return m[1] + " = " + m[2].replace(/^"(.*)"$/, "$1");
      }).join("\n");
    }
    if (!text.startsWith("MicroTonicPresetV3")) throw fail("mtp", "it is not a .mtpreset file (MicroTonicPresetV3)");
    const HDR = 40, VOICE = 44, PATH = 196, PBASE = HDR + 8 * VOICE;
    const out = new Uint8Array(HDR + 8 * VOICE + 12 * PATH);
    const path = [], dtxt = Array.from({ length: 8 }, () => []), dpan = new Array(8).fill(0), have = new Array(12).fill(false), notes = [];
    let depth = 0, tempo = 120, swing = 0, fillrate = 0, mast = 0, name = "", rate = "1/16";
    for (const line of text.split(/[\r\n]+/)) {
      const s = line.replace(/^[ \t]+/, "").replace(/[ \t]+$/, "");
      if (!s) continue;
      if (s[0] === "}") { if (depth > 0) depth--; continue; }
      if (s.length >= 2 && s[s.length - 1] === "{") {
        const c = s.indexOf(":"), k = Math.min(c >= 0 ? c : s.length - 1, 47);
        if (depth < 8) { path[depth] = s.slice(0, k); depth++; }
        continue;
      }
      const eq = s.indexOf(" = ");
      if (eq < 0) continue;
      const key = s.slice(0, eq), val = s.slice(eq + 3);
      if (depth === 1) {
        if (key === "Tempo") tempo = catof(val);
        else if (key === "Swing") swing = catof(val);
        else if (key === "FillRate") fillrate = catof(val);
        else if (key === "MastVol") mast = catof(val);
        else if (key === "Name") { const v = val[0] === '"' ? val.slice(1) : val; const q = v.indexOf('"'); name = (q < 0 ? v : v.slice(0, q)).slice(0, 63); }
        else if (key === "StepRate") rate = val;
      } else if (depth === 3 && path[1] === "DrumPatches") {
        const v = catoi(path[2]) - 1;
        if (v < 0 || v > 7) continue;
        if (key === "Pan") dpan[v] = catof(val);
        if (MT_KEYS.includes(key)) dtxt[v].push([key, val]);
      } else if (depth === 3 && path[1] === "Patterns") {
        const pi = (path[2] || "\0").charCodeAt(0) - 97;
        if (pi < 0 || pi >= 12) continue;
        if (key === "Length") { out[PBASE + pi * PATH] = catoi(val) & 255; have[pi] = true; }
        else if (key === "Chained") out[PBASE + pi * PATH + 1] = val === "true" ? 1 : 0;
      } else if (depth === 4 && path[1] === "Patterns") {
        const pi = (path[2] || "\0").charCodeAt(0) - 97, pv = catoi(path[3]) - 1;
        if (pi < 0 || pi >= 12 || pv < 0 || pv > 7) continue;
        const pp = PBASE + pi * PATH, len = out[pp] ? out[pp] : 16;
        const w = [0, 0];
        for (let i = 0; i < len && i < 64 && i < val.length; i++) if (val[i] === "#") w[i >> 5] = (w[i >> 5] | (1 << (i & 31))) >>> 0;
        const off = key === "Triggers" ? 0 : key === "Accents" ? 8 : key === "Fills" ? 16 : -1;
        if (off >= 0) for (let h = 0; h < 2; h++) for (let b = 0; b < 4; b++) out[pp + 4 + 24 * pv + off + 4 * h + b] = (w[h] >>> (8 * b)) & 255;
      }
    }
    let npat = 0;
    for (let i = 0; i < 12; i++) if (have[i]) npat = i + 1;
    if (!npat) throw fail("mtp", "no patterns found");
    if (npat > 8) { notes.push(`${npat} patterns: the FM-1 keeps the first 8`); npat = 8; }
    for (let i = 0; i < npat; i++) if (!have[i]) throw fail("mtp", `pattern ${String.fromCharCode(97 + i)} is missing (patterns must run a, b, c ...)`);
    for (let v = 0; v < 8; v++) {
      let P;
      try { P = mtDrum(dtxt[v]); } catch (e) { throw fail("mtp", `drum ${v + 1}: ${e.message}`); }
      for (let i = 0; i < 21; i++) { const q = Math.trunc(f32(f32(P[i] * 65535) + 0.5)); out[HDR + v * VOICE + 2 * i] = q & 255; out[HDR + v * VOICE + 2 * i + 1] = (q >> 8) & 255; }
      const pan = Math.trunc(64 + dpan[v] * 0.63 + (dpan[v] < 0 ? -0.5 : 0.5));
      out[HDR + v * VOICE + 42] = pan < 0 ? 0 : pan > 127 ? 127 : pan;
    }
    const total = HDR + 8 * VOICE + npat * PATH, u16 = (o, v) => { out[o] = v & 255; out[o + 1] = (v >> 8) & 255; };
    out.set([0x54, 0x4E, 0x50, 0x31], 0);
    u16(4, total);
    u16(6, Math.trunc(tempo * 10 + 0.5));
    out[8] = swing < 0 ? 0 : swing > 100 ? 100 : Math.trunc(swing + 0.5);
    out[9] = npat;
    const RATES = { "1/16": 0, "1/16T": 1, "1/32": 2, "1/8T": 3 };
    if (rate in RATES) out[10] = RATES[rate]; else { out[10] = 0; notes.push(`step rate ${rate} is not supported, 1/16 used`); }
    u16(12, Math.trunc(fillrate * 100 + 0.5));
    u16(14, Math.trunc(mast * 10 + (mast < 0 ? -0.5 : 0.5)));
    if (!name) name = fallbackName;
    // wip320: 8 letters at most, the same as the made-up names of SAVE (so it shows as big as they do): a trailing " (121)" tag goes first, then the rest is cut
    if (name.length > 8) { const t = name.lastIndexOf("("); if (t > 0 && name[t - 1] === " ") name = name.slice(0, t - 1); }
    name = name.replace(/[^\x20-\x7E]/g, "?").slice(0, 8).replace(/ +$/, "");
    for (let i = 0; i < name.length; i++) out[16 + i] = name.charCodeAt(i);
    return { blob: out.slice(0, total), name: name || "preset", notes };
  }
  // ---- wip322: TNP1 -> text of a .mtpreset (the reverse of mtpresetToTnp). The 21 normalised parameters of each drum go back through the
  // inverse of the import's curves (in plain doubles: re-importing gives the same 16-bit values, give or take one), then the patterns.
  // Lost on the way out (a .mtpreset has no place for them): everything the FM1 Tonic added (ARP notes, late hits, per-track cuts and sends,
  // compressor, reverb, delay) and the name's letters beyond what Microtonic keeps; a drum's own name is made up ("Drum n").
  function tnpToMtpreset(blob) {
    if (!(blob instanceof Uint8Array) || blob.length < 40 || blob[0] !== 0x54 || blob[1] !== 0x4E || blob[2] !== 0x50 || blob[3] !== 0x31) throw fail("tnp", "it is not a TNP1 preset");
    const HDR = 40, VOICE = 44, PATH = 196, PBASE = HDR + 8 * VOICE;
    const rd16 = (o) => blob[o] | (blob[o + 1] << 8);
    const npat = blob[9];
    if (!npat || npat > 16 || blob.length < PBASE + npat * PATH) throw fail("tnp", "the preset is cut short");
    const num = (x) => { let t = Number(x.toPrecision(14)).toString(); if (/e/.test(t)) t = x.toFixed(12).replace(/0+$/, "").replace(/\.$/, ""); return t === "-0" ? "0" : t; };
    const hzOf = (P) => 20 * Math.pow(1000, P);
    const decMs = (P) => 1000 * Math.pow(10, 3 * P - 2);
    const atkMs = (P) => (P <= 0 ? 0 : 1000 * P * Math.pow(10, (12 * P - 7) / 5));
    const three = (P, a, b, c) => (P < 0.25 ? a : P < 0.75 ? b : c);
    const lvl = (P) => { if (P <= 0) return "-inf"; const db = 60 * P - 49 - 1 / P; return db <= -500 ? "-inf" : num(db); };
    const RATES = ["1/16", "1/16T", "1/32", "1/8T"];
    let nm = ""; for (let i = 16; i < 40 && blob[i]; i++) nm += String.fromCharCode(blob[i] >= 32 && blob[i] < 127 && blob[i] !== 34 ? blob[i] : 63);
    const L = [];
    const T = (d, t) => L.push("\t".repeat(d) + t);
    L.push("MicroTonicPresetV3: {");
    T(1, `FillRate = ${num(rd16(12) / 100)}`);
    T(1, `MastVol = ${num(((rd16(14) << 16) >> 16) / 10)}`);
    T(1, `Name = "${nm || "preset"}"`);
    T(1, "Pattern = a");
    T(1, `StepRate = ${RATES[blob[10]] || "1/16"}`);
    T(1, `Swing = ${num(blob[8])}`);
    T(1, `Tempo = ${num(rd16(6) / 10)}`);
    T(1, "Mutes: { Off, Off, Off, Off, Off, Off, Off, Off }");
    T(1, "DrumPatches: {");
    for (let v = 0; v < 8; v++) {
      const P = []; for (let i = 0; i < 21; i++) P.push(rd16(HDR + v * VOICE + 2 * i) / 65535);
      const modMode = three(P[4], "Decay", "Sine", "Noise"), nenv = three(P[10], "Exp", "Lin", "Mod");
      const modRate = modMode === "Decay" ? (P[5] === 0 ? "inf" : num(decMs(P[5]))) : modMode === "Sine" ? num(P[5] * 2000) : (P[5] === 0 ? "0" : num(hzOf(P[5])));
      const pv = blob[HDR + v * VOICE + 42];                    // the import rounds a negative pan down by one (trunc(64 + pan * 0.63 - 0.5)), so the left side is written one step over
      const pan = pv > 63 ? (pv - 64) / 0.63 : pv === 63 ? -0.01 : (pv - 63) / 0.63;
      T(2, `${v + 1}: {`);
      T(3, `DistAmt = ${num(P[14] * 100)}`);
      T(3, `EQFreq = ${num(hzOf(P[15]))}`);
      T(3, `EQGain = ${num(P[16] * 80 - 40)}`);
      T(3, `Level = ${lvl(P[17])}`);
      T(3, `Mix = ${num((1 - P[13]) * 100)}`);
      T(3, `ModAmt = ${num((P[6] - 0.5) * 192)}`);
      T(3, `ModMode = ${modMode}`);
      T(3, `ModRate = ${modRate}`);
      T(3, `ModVel = ${num(P[20] * 200)}`);
      T(3, `NEnvAtk = ${num(atkMs(P[11]))}`);   // (the import scales a Lin envelope by 1.5 only when NEnvMod comes BEFORE them; in a real file it comes after, so no scaling)
      T(3, `NEnvDcy = ${num(decMs(P[12]))}`);
      T(3, `NEnvMod = ${nenv}`);
      T(3, `NFilFrq = ${num(hzOf(P[8]))}`);
      T(3, `NFilMod = ${three(P[7], "LP", "BP", "HP")}`);
      T(3, `NFilQ = ${num(0.1 * Math.pow(10, 5 * P[9]))}`);
      T(3, "NStereo = Off");
      T(3, `NVel = ${num(P[19] * 200)}`);
      T(3, `Name = "Drum ${v + 1}"`);
      T(3, `OscAtk = ${num(atkMs(P[2]))}`);
      T(3, `OscDcy = ${num(decMs(P[3]))}`);
      T(3, `OscFreq = ${num(hzOf(P[1]))}`);
      T(3, `OscVel = ${num(P[18] * 200)}`);
      T(3, `OscWave = ${three(P[0], "Sine", "Triangle", "Saw")}`);
      T(3, "Output = A");
      T(3, `Pan = ${num(pan)}`);
      T(2, "}");
    }
    T(1, "}");
    T(1, "Patterns: {");
    for (let i = 0; i < npat; i++) {
      const pp = PBASE + i * PATH, len = blob[pp] || 16;
      T(2, `${String.fromCharCode(97 + i)}: {`);
      T(3, `Chained = ${blob[pp + 1] ? "true" : "false"}`);
      T(3, `Length = ${len}`);
      for (let v = 0; v < 8; v++) {
        const row = (off) => { let t = ""; for (let k = 0; k < len; k++) { const h = k >> 5, byte = blob[pp + 4 + 24 * v + off + 4 * h + ((k & 31) >> 3)]; t += (byte >> (k & 7)) & 1 ? "#" : "-"; } return t; };
        T(3, `${v + 1}: {`);
        T(4, `Accents = ${row(8)}`);
        T(4, `Fills = ${row(16)}`);
        T(4, `Triggers = ${row(0)}`);
        T(3, "}");
      }
      T(2, "}");
    }
    T(1, "}");
    L.push("}");
    return L.join("\r\n") + "\r\n";
  }
  // slot 0..31: the FM-1 pulls the blob (answer its reads, twice) and reports -> 0 stored, else its code
  // wip670: ext = true: the place's second spot ('TEX2' bytes, 21..3840) goes to the same slot number with bit 0x80
  const extOk = (b) => b.length >= 21 && b.length <= 3840 && b[0] === 0x54 && b[1] === 0x45 && b[2] === 0x58 && b[3] === 0x32;
  async function presetPut(link, slot, blob, onEvent = () => {}, ext = false) {
    if (ext ? !extOk(blob) : !tnpOk(blob)) throw fail("head", ext ? "That is not a FM1 Tonic song and notes part (TEX2)." : "That is not a FM1 Tonic preset (.tnp).");
    link.drain();
    link.send(frame(PG_PUT, [slot | (ext ? PG_X : 0), ...le32(blob.length), ...le32(crc32(blob))]));
    let last = Date.now(), idle = DELAY.first, asked = 0;
    for (;;) {
      const pkt = await link.read(DELAY.poll);
      if (!pkt) {
        if (link.lost) throw fail("lost", "The FM-1 was disconnected. The slot may be empty now: send the preset again.");
        if (Date.now() - last > idle) {
          throw fail("stopped", asked ? "FM1 Tonic stopped asking for the preset. The slot may be empty now: send it again."
                                      : "FM1 Tonic didn't answer. If it is an older firmware without preset restore, install FM1 Tonic again (above).");
        }
        continue;
      }
      const r = parseRequest(pkt);
      if (!r) continue;
      last = Date.now(); idle = DELAY.idle; asked++;
      const top = (r.addr & 0xFF000000) >>> 0;
      if (top === OK_ADDR || top === FAIL_ADDR || top === ASK_ADDR) {
        link.send(response(r.addr, [0x73, 0x75, 0x63, 0x63, 0x65, 0x73, 0x73, 0], r.fl));   // "success\0"
        if (r.addr === ASK_ADDR) continue;
        return r.addr === OK_ADDR ? 0 : (r.addr & 0xFFFF) || 99;
      }
      if (r.len > MAXDATA || r.addr >= blob.length) throw fail("badreq", `FM1 Tonic asked for a part outside the preset (${r.addr.toString(16)}+${r.len}).`);
      const data = Array.from(blob.subarray(r.addr, r.addr + r.len));
      while (data.length < r.len) data.push(0);
      if (!link.send(response(r.addr, data, r.fl))) throw fail("lost", "The FM-1 was disconnected. The slot may be empty now: send the preset again.");
      onEvent("progress", Math.min(r.addr + r.len, blob.length) * 100 / blob.length);
    }
  }
  // slot 0..31 cleared -> 0; else a message (playing, failed, no answer). Asked twice: erasing again does no harm.
  async function presetErase(link, slot, ext = false) {
    const wire = slot | (ext ? PG_X : 0);
    for (let t = 0; t < 2; t++) {
      link.drain();
      link.send(frame(PG_ERASE, [wire]));
      const end = Date.now() + DELAY.first;
      while (Date.now() < end) {
        const pkt = await link.read(end - Date.now());
        if (!pkt) { if (link.lost) throw fail("lost", "The FM-1 was disconnected. Plug it in and try again."); break; }
        const f = parseFrame(pkt);
        if (f && f.cmd === PG_END && f.body.length >= 10 && f.body[0] === wire) {
          const st = f.body[9];
          if (st === 0) return 0;
          throw fail("slot" + st, st === 4 ? "FM1 Tonic is playing: press STOP on the FM-1 first." : st === 1 ? `No such slot (${placeNo(slot)}).` : `Clearing slot ${placeNo(slot)} failed.`);
        }
      }
    }
    throw fail("stopped", "FM1 Tonic didn't answer. If it is an older firmware without preset restore, install FM1 Tonic again (above).");
  }
  // wip673: place number (1..30) -> slot (1-8 -> 32..39, 9-30 -> 0..21); anything else -> -1
  const slotOf = (n) => (n >= 1 && n <= 8 ? 31 + n : n >= 9 && n <= 30 ? n - 9 : -1);
  // one place of a restore: the preset first, then its second spot (item.ext) or, when the item has none, the old second spot of that place is erased
  // (newExt = false: an older firmware without second spots: nothing to erase). -> 0 stored, else the FM-1's code of the failed put
  async function restorePlace(link, slot, item, onEvent = () => {}, newExt = true) {
    const rc = await presetPut(link, slot, item.blob, onEvent);
    if (rc) return rc;
    if (item.ext) {
      if (!newExt) throw fail("head", `${item.name} has a song and notes part, but this FM-1's firmware cannot take it. Install FM1 Tonic again (above).`);
      return presetPut(link, slot, item.ext, onEvent, true);
    }
    if (newExt) await presetErase(link, slot, true);
    return 0;
  }
  // which slots are filled: [{slot -> true}] as a Set of main-spot slots (0..31 and 32..39) and of second-spot slots, one look at the FM-1
  async function presetFilled(link) {
    const { mask } = await presetList(link), pl = await presetListPlaces(link);
    const main = new Set(), ext = new Set();
    for (let i = 0; i < PG_SLOTS; i++) if (mask >>> i & 1) main.add(i);
    if (pl) {
      for (let i = 0; i < 8; i++) if (pl.mask >>> i & 1) main.add(32 + i);
      const xm = (await presetList(link, true)).mask, xp = await presetListPlaces(link, true);
      for (let i = 0; i < PG_SLOTS; i++) if (xm >>> i & 1) ext.add(i);
      if (xp) for (let i = 0; i < 8; i++) if (xp.mask >>> i & 1) ext.add(32 + i);
    }
    return { main, ext, places: !!pl };
  }
  // J10 (wip1053): the NAME and size of what is in each used place, to tell a preset that is already on the FM-1 ('already there, not sent twice').
  // f = what presetFilled gave. -> { place (1..30): {name, size} }; a place that cannot be read is left out (it is then simply never taken for a copy).
  async function presetNames(link, f, onProgress = () => {}) {
    const out = {}, todo = [];
    for (let k = 1; k <= 30; k++) if (f.main.has(slotOf(k))) todo.push(k);
    for (let i = 0; i < todo.length; i++) {
      onProgress(i, todo.length);
      try { const blob = await presetGet(link, slotOf(todo[i])); out[todo[i]] = { name: presetName(blob), size: blob.length }; }
      catch (e) { if (link.lost) throw e; }
    }
    onProgress(todo.length, todo.length);
    return out;
  }
  // a .zip (stored or deflate) -> [{name, data}] (folders skipped); throws a plain message on anything else
  async function unzip(bytes) {
    const dv = new DataView(bytes.buffer, bytes.byteOffset, bytes.byteLength), bad = () => fail("zip", "That zip file could not be read.");
    let e = -1;
    for (let i = bytes.length - 22; i >= Math.max(0, bytes.length - 22 - 65535); i--) if (dv.getUint32(i, true) === 0x06054b50) { e = i; break; }
    if (e < 0) throw bad();
    const n = dv.getUint16(e + 10, true); let p = dv.getUint32(e + 16, true);
    const out = [];
    for (let k = 0; k < n; k++) {
      if (p + 46 > bytes.length || dv.getUint32(p, true) !== 0x02014b50) throw bad();
      const method = dv.getUint16(p + 10, true), csize = dv.getUint32(p + 20, true), usize = dv.getUint32(p + 24, true);
      const nl = dv.getUint16(p + 28, true), xl = dv.getUint16(p + 30, true), cl = dv.getUint16(p + 32, true), lh = dv.getUint32(p + 42, true);
      const name = new TextDecoder().decode(bytes.subarray(p + 46, p + 46 + nl));
      p += 46 + nl + xl + cl;
      if (name.endsWith("/")) continue;
      if (lh + 30 > bytes.length || dv.getUint32(lh, true) !== 0x04034b50) throw bad();
      const start = lh + 30 + dv.getUint16(lh + 26, true) + dv.getUint16(lh + 28, true);
      if (start + csize > bytes.length) throw bad();
      let data = bytes.subarray(start, start + csize);
      if (method === 8) {
        if (typeof DecompressionStream === "undefined") throw fail("zip", "This browser cannot open a compressed zip. Use Chrome or Edge, or a zip without compression.");
        data = new Uint8Array(await new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream("deflate-raw"))).arrayBuffer());
      } else if (method !== 0) throw bad();
      if (data.length !== usize) throw bad();
      out.push({ name, data: Uint8Array.from(data) });
    }
    return out;
  }
  // wip671 / wip672: ONE file per place: NN_name.tnp = the preset (TNP1, its length is the u16 at byte 4) followed by the place's second spot (song, knob moves,
  // ARP notes: 'TEX2' bytes) when it has one. splitTnp takes such a file apart again; a plain .tnp (no second spot) is the same as before.
  function splitTnp(b) {
    if (b.length < 40) return { main: b, ext: null };
    const n = b[4] | b[5] << 8;
    if (n >= 40 && n < b.length && extOk(b.subarray(n))) return { main: b.subarray(0, n), ext: b.subarray(n) };
    return { main: b, ext: null };
  }
  function presetBackupFiles(list) {
    return list.map((p) => {
      const d = new Uint8Array(p.blob.length + (p.ext ? p.ext.length : 0));
      d.set(p.blob, 0);
      if (p.ext) d.set(p.ext, p.blob.length);
      return { name: `${String(p.number).padStart(2, "0")}_${p.name}.tnp`, data: d };
    });
  }
  // zip, .tnp or .mtpreset -> [{number (9..40 or 0 = not in the name), name, blob, notes}] with a reason per skipped file (wip243: .mtpreset is converted here)
  async function presetFiles(fileName, bytes) {
    const items = [], skipped = [];
    const add = (nm, data) => {
      const base = nm.split("/").pop();
      if (!base || base[0] === "." || /(^|\/)__MACOSX\//.test(nm)) return;                 // hidden files of a mac zip
      const m = /^(\d{1,2})[_ -]/.exec(base), number = m ? +m[1] : 0;
      let blob, name, notes = [], ext = null;
      if (/\.tnp$/i.test(base)) {
        const sp = splitTnp(data);
        if (!tnpOk(sp.main)) { skipped.push(`${base}: not a FM1 Tonic preset`); return; }
        blob = sp.main; name = presetName(blob); ext = sp.ext;
      } else if (/\.mtpreset$/i.test(base)) {
        try {
          const r = mtpresetToTnp(new TextDecoder().decode(data), base.replace(/\.mtpreset$/i, "").replace(/^\d{1,2}[_ -]/, ""));
          blob = r.blob; name = presetName(blob); notes = r.notes;
        } catch (e) { skipped.push(`${base}: ${(e && e.message) || e}`); return; }
        if (!tnpOk(blob)) { skipped.push(`${base}: the conversion did not give a valid preset`); return; }
      } else { skipped.push(`${base}: not a .tnp or .mtpreset file`); return; }
      if (m && (number < 1 || number > 30)) { skipped.push(`${base}: the number must be 1 to 30` + (number > 30 && number <= 40 ? " (an old backup: places 31-40 do not exist any more)" : "")); return; }
      items.push({ number, name, file: base, blob, notes, ext });
    };
    if (/\.zip$/i.test(fileName)) { for (const f of await unzip(bytes)) add(f.name, f.data); }
    else add(fileName, bytes);
    return { items, skipped };
  }

  return { HS_QUERY, RS_REQ, BU_REQ, BU_END, OK_ADDR, ASK_ADDR, FAIL_ADDR, MAGIC, VERSION, NOBJ, PLAYING, DECLINED, DELAY, ERRORS,
           pack7, unpack7, crc32, frame, parseFrame, response, parseRequest, parseIdentity, parse, summary, find, backup, restore, presetList, presetListPlaces, placeNo, slotOf, restorePlace, presetFilled, presetNames, extOk, presetGet, presetName, presets, presetBackupFiles, splitTnp, tnpOk, mtpresetToTnp, tnpToMtpreset, presetPut, presetErase, unzip, presetFiles, PUT_ERRORS };
})();
// --- backup protocol: end
class Link {
  constructor(input, output) {
    this.input = input; this.output = output; this.q = []; this.waiter = null;
    input.onmidimessage = (ev) => {
      if (ev.data[0] !== 0xF0) return;
      this.q.push(Array.from(ev.data));
      if (this.waiter) { const w = this.waiter; this.waiter = null; w(); }
    };
  }
  get lost() { return this.input.state === "disconnected" || this.output.state === "disconnected"; }
  send(bytes) { try { this.output.send(bytes); return true; } catch (_) { return false; } }
  drain() { this.q.length = 0; }
  async read(ms) {
    if (!this.q.length) {
      let tm;
      await Promise.race([new Promise((r) => { this.waiter = r; }), new Promise((r) => { tm = setTimeout(r, Math.max(ms, 0)); })]);
      clearTimeout(tm);
      this.waiter = null;
    }
    return this.q.shift() || null;
  }
  close() { this.input.onmidimessage = null; }
}
