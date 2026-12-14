// SPDX-License-Identifier: GPL-3.0-only
// FM1 Tonic: the "Buy me a coffee" pop-up (wip1120). On every page with the yellow #coffee link: a plain click opens the Ko-fi donation
// panel in a window over the page (an iframe), so people do not leave the site. The link stays a real link: ctrl / shift / middle click,
// "open in new tab", no JavaScript, or a browser / ad blocker that refuses the Ko-fi frame all still go to ko-fi.com.
// The address is read from the link itself (DONATE_URL in the page): change it there, nothing here. Plain script, no module.
(function () {
  "use strict";
  var link = document.getElementById("coffee");
  if (!link || !/^https:\/\/ko-fi\.com\/[^\/?#]+/.test(link.href)) return;
  var base = link.href.replace(/[?#].*$/, "").replace(/\/+$/, "");
  var box = null, frame = null, lastFocus = null, timer = 0;

  function css() {
    if (document.getElementById("kofi-css")) return;
    var s = document.createElement("style");
    s.id = "kofi-css";
    s.textContent =
      "#kofi-pop{position:fixed;inset:0;z-index:2147483000;display:flex;align-items:center;justify-content:center;padding:12px;background:rgba(0,0,0,.65)}" +
      "#kofi-pop[hidden]{display:none}" +
      "#kofi-pop .kofi-card{position:relative;display:flex;flex-direction:column;width:min(430px,100%);max-height:100%;background:#f9f9f9;color:#1c1c1e;border-radius:16px;box-shadow:0 0 0 2px #fff1a0,0 0 24px rgba(255,221,0,.55),0 12px 40px rgba(0,0,0,.6);overflow:hidden;font:14px -apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif}" +
      "#kofi-pop .kofi-bar{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:8px 8px 8px 16px;background:#ffdd00;font-weight:600}" +
      "#kofi-pop .kofi-bar a{color:#1c1c1e;font-weight:500;text-decoration:underline}" +
      "#kofi-pop .kofi-x{flex:none;width:36px;height:36px;border:0;border-radius:18px;background:rgba(0,0,0,.12);color:#1c1c1e;font:600 20px/1 Arial,sans-serif;cursor:pointer}" +
      "#kofi-pop .kofi-x:hover,#kofi-pop .kofi-x:focus-visible{background:rgba(0,0,0,.25)}" +
      "#kofi-pop iframe{display:block;border:0;width:100%;height:min(712px,calc(100vh - 130px));min-height:360px;background:#f9f9f9}" +
      "#kofi-pop .kofi-note{margin:0;padding:8px 16px 10px;font-size:12.5px;background:#f9f9f9;border-top:1px solid #e3e3e3}" +
      "#kofi-pop .kofi-note a{color:#1c1c1e}";
    document.head.appendChild(s);
  }

  function build() {
    css();
    box = document.createElement("div");
    box.id = "kofi-pop";
    box.hidden = true;
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-modal", "true");
    box.setAttribute("aria-label", "Buy me a coffee");
    box.innerHTML =
      '<div class="kofi-card">' +
      '<div class="kofi-bar"><span>&#9749; Buy me a coffee</span><button type="button" class="kofi-x" aria-label="Close">&times;</button></div>' +
      '<p class="kofi-note">Nothing loading, or blocked by your browser? <a target="_blank" rel="noopener"></a></p>' +
      "</div>";
    box.querySelector(".kofi-note a").href = base;
    box.querySelector(".kofi-note a").textContent = "Open it on Ko-fi instead";
    box.addEventListener("click", function (e) { if (e.target === box) close(); });
    box.querySelector(".kofi-x").addEventListener("click", close);
    document.body.appendChild(box);
  }

  function open() {
    if (!box) build();
    lastFocus = document.activeElement;
    if (!frame) {                                   // the frame is made on the first click only (nothing from Ko-fi loads before)
      frame = document.createElement("iframe");
      frame.title = "Buy me a coffee on Ko-fi";
      frame.setAttribute("allow", "payment");
      frame.src = base + "/?hidefeed=true&widget=true&embed=true&preview=true";
      box.querySelector(".kofi-card").insertBefore(frame, box.querySelector(".kofi-note"));
    }
    box.hidden = false;
    document.documentElement.style.overflow = "hidden";
    box.querySelector(".kofi-x").focus();
  }

  function close() {
    if (!box || box.hidden) return;
    box.hidden = true;
    document.documentElement.style.overflow = "";
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  // wip1166: window.KofiOpen() = the same coffee pop-up as the yellow link (the plain one, untouched), opened by the editor AFTER a send to the FM-1 went well.
  // (The 1164 / 1165 question before the send is gone.)
  window.KofiOpen = function () { open(); };

  link.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.ctrlKey || e.metaKey || e.shiftKey || e.altKey) return;   // those go to ko-fi.com as a normal link
    e.preventDefault();
    open();
  });
  document.addEventListener("keydown", function (e) {
    if (!box || box.hidden) return;
    if (e.key === "Escape") { e.stopPropagation(); close(); return; }
    if (e.key === "Tab") {                           // keep the focus on the close button and the fallback link (the frame is Ko-fi's)
      var f = [box.querySelector(".kofi-x"), box.querySelector(".kofi-note a")], i = f.indexOf(document.activeElement);
      if (i < 0) { e.preventDefault(); f[0].focus(); return; }
      e.preventDefault(); f[(i + (e.shiftKey ? f.length - 1 : 1)) % f.length].focus();
    }
  }, true);
})();
