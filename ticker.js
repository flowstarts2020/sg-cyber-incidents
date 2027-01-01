/* Scrolling headline ticker. Reads ticker.json and checks it for changes every 5 minutes.
   If ticker.json can't be loaded at the start, nothing is shown. Headlines are plain text, never markup. */
(() => {
  const q = new URLSearchParams(location.search);
  const only = document.documentElement.hasAttribute("data-ticker-only");
  const speed = Math.min(600, Math.max(20, Number(q.get("speed")) || 120));   // pixels per second
  const latest = Math.max(0, parseInt(q.get("latest"), 10) || 0);             // 0 = all
  const css = document.createElement("style");
  css.textContent = `
  #tk{--f:15px;position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;align-items:stretch;background:#fff;color:#1a1f2b;border-top:1px solid #d5d9e2;font:500 var(--f)/1.3 Inter,"Segoe UI",Arial,sans-serif}
  #tk .n{flex:none;display:flex;align-items:center;background:#0b1430;color:#fff;font-weight:600;font-size:.87em;padding:0 14px;white-space:nowrap}
  #tk .n .s{display:none}
  #tk .v{flex:1;min-width:0;overflow:hidden;white-space:nowrap}
  #tk .t{display:inline-flex;will-change:transform}
  #tk .t:hover{animation-play-state:paused!important}
  #tk .g{display:flex;flex:none}
  #tk .i{padding:.5em 0;white-space:pre}
  #tk .i b{font-weight:700}
  #tk .i::after{content:"\\2022";color:#9aa3b5;margin:0 1em}
  #tk .tk-new{color:#c8102e}
  #tk button{flex:none;width:40px;border:0;background:transparent;color:#4a5265;font:500 20px/1 Arial,sans-serif;cursor:pointer}
  [data-ticker-only] #tk{--f:17px}
  [data-ticker-only]:not(.list) #tk{--f:24px}
  @media(max-width:600px){#tk,[data-ticker-only].list #tk{--f:14px}#tk .n{padding:0 10px}#tk .n .l{display:none}#tk .n .s{display:inline}}
  @keyframes tk{to{transform:translateX(-50%)}}
  @media(prefers-reduced-motion:reduce){#tk .v{overflow-x:auto}#tk .t{animation:none!important}}`;
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };
  let data = null, seen = "", bar, name, track, width = 0;

  function build() {
    if (!data || !bar) return;
    width = innerWidth;
    name.replaceChildren(el("span", "l", "Singapore cyber incidents"), el("span", "s", "SG cyber"));
    const newest = data.items[0].slice(0, 6);   // the latest disclosure date; its incidents are shown in red
    const headline = m => {
      const at = m.indexOf(" – "), cut = m.indexOf(": ", at);
      const e = el("span", m.startsWith(newest) ? "i tk-new" : "i");
      e.append(m.slice(0, at) + "  ", el("b", "", m.slice(at + 3, cut)), m.slice(cut));
      return e;
    };
    const items = latest ? data.items.slice(0, latest) : data.items;
    const g = el("div", "g");
    track.style.animation = "none";
    track.replaceChildren(g);
    do { g.append(el("span", "i", data.intro), ...items.map(headline), el("span", "i", data.note)); }
    while (g.offsetWidth < innerWidth && g.children.length < 400);
    const copy = g.cloneNode(true);
    copy.setAttribute("aria-hidden", "true");
    track.append(copy);
    track.style.animation = `tk ${g.offsetWidth / speed}s linear infinite`;
    if (!only) document.body.style.paddingBottom = bar.offsetHeight + "px";
  }
  function show() {
    document.head.append(css);
    bar = el("aside"); bar.id = "tk"; bar.setAttribute("aria-label", "Headline ticker");
    name = el("div", "n"); track = el("div", "t");
    const view = el("div", "v"); view.append(track); bar.append(name, view);
    if (!only) {
      const x = el("button", "", "×"); x.type = "button"; x.setAttribute("aria-label", "Close ticker");
      x.addEventListener("click", () => { bar.remove(); bar = null; clearInterval(timer); document.body.style.paddingBottom = ""; });
      bar.append(x);
    }
    document.body.append(bar);
  }
  async function load() {
    try {
      const r = await fetch("ticker.json?t=" + Date.now(), { cache: "no-store" });
      if (!r.ok) return;
      const text = await r.text();
      if (text === seen) return;
      const d = JSON.parse(text);
      if (!Array.isArray(d.items) || !d.items.length) return;
      seen = text; data = d;
      dispatchEvent(new CustomEvent("ticker-data", { detail: d }));   // ticker.html lists the incidents from this
      if (!bar) show();
      build();
    } catch (e) { /* keep showing the last good headlines */ }
  }
  const timer = setInterval(load, 5 * 60 * 1000);
  addEventListener("resize", () => { if (innerWidth !== width) build(); });
  if (document.fonts) document.fonts.ready.then(build);
  load();
})();
