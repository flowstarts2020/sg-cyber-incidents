/* Scrolling headline ticker. Reads ticker.json and checks it for changes every 5 minutes.
   If ticker.json can't be loaded at the start, nothing is shown. Headlines are plain text, never markup.
   Language: ?lang=zh or ?lang=ms, otherwise the page's <html lang> (the live page's language buttons set it, and the bar follows). */
(() => {
  const q = new URLSearchParams(location.search);
  const only = document.documentElement.hasAttribute("data-ticker-only");
  const speed = Math.min(600, Math.max(20, Number(q.get("speed")) || 120));   // pixels per second
  const latest = Math.max(0, parseInt(q.get("latest"), 10) || 0);             // 0 = all
  const lang = () => {
    const l = (q.get("lang") || document.documentElement.lang || "en").toLowerCase();
    return l.startsWith("zh") ? "zh" : l.startsWith("ms") ? "ms" : "en";
  };
  // The text for one language; falls back to English if ticker.json has no rows for it yet
  const pick = d => {
    const l = lang(), t = (l !== "en" && d[l] && Array.isArray(d[l].rows)) ? d[l] : d;
    const rows = Array.isArray(t.rows) ? t.rows : d.items.map(m => {            // older ticker.json: "01 JAN – Org: headline"
      const at = m.indexOf(" – "), cut = m.indexOf(": ", at);
      return [m.slice(0, at), m.slice(at + 3, cut), m.slice(cut + 2)];
    });
    const dates = Array.isArray(d.dates) ? d.dates : d.items.map(m => m.slice(0, 6));
    return { lang: t === d ? "en" : l, label: t.label || "Singapore cyber incidents", short: t.short || "SG cyber", intro: t.intro, note: t.note, rows, dates };
  };
  const css = document.createElement("style");
  css.textContent = `
  #tk{--f:15px;position:fixed;left:0;right:0;bottom:0;z-index:20;display:flex;align-items:stretch;background:#fff;color:#1a1f2b;border-top:1px solid #d5d9e2;font:500 var(--f)/1.3 Inter,"Noto Sans SC","Segoe UI","PingFang SC","Microsoft YaHei",Arial,sans-serif}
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
  let data = null, seen = "", bar, name, track, width = 0, shown = "";

  function build() {
    if (!data || !bar) return;
    width = innerWidth;
    const t = pick(data);
    shown = lang();
    bar.lang = t.lang === "zh" ? "zh-Hans" : t.lang;
    name.replaceChildren(el("span", "l", t.label), el("span", "s", t.short));
    const newest = t.dates[0];   // the latest disclosure date; its incidents are shown in red
    const colon = t.lang === "zh" ? "：" : ": ";
    const headline = ([date, org, text], i) => {
      const e = el("span", t.dates[i] === newest ? "i tk-new" : "i");
      e.append(date + "  ", el("b", "", org), colon + text);
      return e;
    };
    const items = latest ? t.rows.slice(0, latest) : t.rows;
    const g = el("div", "g");
    track.style.animation = "none";
    track.replaceChildren(g);
    do { g.append(el("span", "i", t.intro), ...items.map(headline), el("span", "i", t.note)); }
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
      dispatchEvent(new CustomEvent("ticker-data", { detail: Object.assign(pick(d), { raw: d }) }));   // ticker.html lists the incidents from this
      if (!bar) show();
      build();
    } catch (e) { /* keep showing the last good headlines */ }
  }
  const timer = setInterval(load, 5 * 60 * 1000);
  addEventListener("resize", () => { if (innerWidth !== width) build(); });
  // Follow the live page's language buttons
  new MutationObserver(() => { if (data && lang() !== shown) { build(); dispatchEvent(new CustomEvent("ticker-data", { detail: Object.assign(pick(data), { raw: data }) })); } })
    .observe(document.documentElement, { attributes: true, attributeFilter: ["lang"] });
  if (document.fonts) document.fonts.ready.then(build);
  load();
})();
