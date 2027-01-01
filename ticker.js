/* Scrolling headline ticker. Reads ticker.json and checks it for changes every 5 minutes.
   If ticker.json can't be loaded at the start, nothing is shown. Headlines are plain text, never markup. */
(() => {
  const q = new URLSearchParams(location.search);
  const only = document.documentElement.hasAttribute("data-ticker-only");
  const speed = Math.min(600, Math.max(20, Number(q.get("speed")) || 120));   // pixels per second
  const latest = Math.max(0, parseInt(q.get("latest"), 10) || 0);             // 0 = all
  const css = document.createElement("style");
  css.textContent = `
  #tk{position:fixed;left:0;right:0;bottom:0;z-index:20;font-family:Inter,Arial,sans-serif;color:#111;border-left:12px solid #c8102e}
  #tk .n{background:#fff;font-weight:700;font-size:20px;line-height:1.2;padding:8px 52px 8px 16px}
  #tk .v{background:#e4e4e4;overflow:hidden;white-space:nowrap}
  #tk .t{display:inline-flex;will-change:transform}
  #tk .t:hover{animation-play-state:paused!important}
  #tk .g{display:flex;flex:none}
  #tk .i{font-size:20px;line-height:1.3;padding:9px 0;white-space:pre}
  #tk .i::after{content:"\\\\";color:#c8102e;font-weight:900;margin:0 20px}
  #tk button{position:absolute;top:0;right:0;width:44px;height:40px;border:0;background:transparent;color:#111;font:700 22px/1 Arial,sans-serif;cursor:pointer}
  [data-ticker-only] #tk .n{font-size:28px}[data-ticker-only] #tk .i{font-size:26px}
  @media(max-width:600px){#tk .n{font-size:15px;padding-block:10px}#tk .i{font-size:16px}}
  @keyframes tk{to{transform:translateX(-50%)}}
  @media(prefers-reduced-motion:reduce){#tk .v{overflow-x:auto}#tk .t{animation:none!important}}`;
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text) e.textContent = text; return e; };
  let data = null, seen = "", bar, name, track, width = 0;

  function build() {
    if (!data || !bar) return;
    width = innerWidth;
    name.textContent = data.name;
    const items = latest ? data.items.slice(0, latest) : data.items;
    const g = el("div", "g");
    track.style.animation = "none";
    track.replaceChildren(g);
    do { for (const m of [data.intro, ...items, data.note]) g.append(el("span", "i", m)); }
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
