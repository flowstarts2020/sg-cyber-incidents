#!/usr/bin/env python3
"""Combine p1.html, p2.html and p3.html (made by gen.py) into one live web page: live.html.
Scales the fixed 1440px design to fit any screen width.
Has English / 中文 / Bahasa Melayu buttons: the Chinese and Malay versions come from i18n.py.
Open with ?lang=zh or ?lang=ms to start in that language."""
import pathlib, re, datetime
import i18n

D = pathlib.Path(__file__).parent
css = (D / "style.css").read_text()

def body(n):
    h = (D / f"{n}.html").read_text()
    return re.search(r"<body>(.*)</body>", h, re.S).group(1)

now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))
stamp = now.strftime("%d %b %Y, %H:%M")
STAMP = {
    "en": stamp,
    "zh": f"{now.year}年{now.month}月{now.day}日 {now:%H:%M}",
    "ms": f"{now.day} {i18n.MS_MON[now.month - 1].title()} {now.year}, {now:%H:%M}",
}
LANGS = [("en", "English"), ("zh", "中文"), ("ms", "Bahasa Melayu")]

pages = "\n".join(body(n) if n else '<div class="gap"></div>' for n in ("p1", None, "p2", None, "p3"))
views = "\n".join(
    f'<div class="lv" data-l="{l}"{" hidden" if l != "en" else ""}>'
    f'<div class="live"><span>{i18n.UI[l].format(s=STAMP[l])}</span></div>\n{i18n.translate(pages, l)}</div>'
    for l, _ in LANGS)
buttons = "".join(f'<button type="button" data-l="{l}">{name}</button>' for l, name in LANGS)

miss = i18n.missing()
if miss:
    print(f"i18n: {len(miss)} text(s) still in English on the zh/ms pages; add them to TR in i18n.py:")
    for k in miss:
        print("  -", k[:120])

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Singapore cyber incidents tracker</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&family=Noto+Sans+SC:wght@400;500;700;900&display=swap" rel="stylesheet">
<meta name="claude:search" content="A live dark-themed infographic tracking disclosed cyber incidents and data breaches at organisations in Singapore since late October 2026, in English, Chinese and Malay. Colour-coded incident cards by month, a bar chart of the largest disclosed record counts, a sector map, and a status legend. Also known as a breach tracker or incident timeline.">
<style>{css}
html,body{{margin:0;background:#070b18;overflow-x:hidden}}
.wrap{{width:1440px;transform-origin:0 0;position:relative}}
.live{{background:#4d8dff;color:#06122e;font:700 18px/1.4 Inter,sans-serif;padding:12px 470px 12px 68px;width:1440px;box-sizing:border-box;min-height:52px}}
.gap{{height:28px;background:#070b18}}
.lang{{position:absolute;top:8px;right:68px;display:flex;gap:6px;z-index:5}}
.lang button{{font:700 15px/1 Inter,"Noto Sans SC",sans-serif;padding:9px 14px;border-radius:999px;border:2px solid #06122e;background:transparent;color:#06122e;cursor:pointer}}
.lang button[aria-pressed=true]{{background:#06122e;color:#fff}}
.lv[hidden]{{display:none}}
.lv[data-l=zh] *{{font-family:"Inter","Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif!important}}
.lv[data-l=zh] h1{{letter-spacing:0}}
.lv[data-l=zh] h1:not(.h1b){{font-size:100px;white-space:nowrap}}
.lv[data-l=zh] .zh,.lv[data-l=ms] .zh{{letter-spacing:.4px;font-size:10.5px}}
</style></head><body>
<div class="wrap" id="w">
<div class="lang" role="group" aria-label="Language">{buttons}</div>
{views}
</div>
<script>
{{
const w=document.getElementById('w');
function fit(){{const s=Math.min(1,document.documentElement.clientWidth/1440);w.style.transform='scale('+s+')';document.body.style.height=(w.offsetHeight*s)+'px';}}
const names={{en:'en',zh:'zh-Hans',ms:'ms'}};
function setLang(l){{
  if(!names[l])l='en';
  document.querySelectorAll('.lv').forEach(v=>{{v.hidden=v.dataset.l!==l;}});
  document.querySelectorAll('.lang button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l===l));
  document.documentElement.lang=names[l];
  try{{localStorage.setItem('sgci-lang',l);}}catch(e){{}}
  try{{const u=new URL(location.href);if(l==='en')u.searchParams.delete('lang');else u.searchParams.set('lang',l);history.replaceState(null,'',u);}}catch(e){{}}
  fit();
}}
document.querySelectorAll('.lang button').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.l)));
let start='en';
try{{start=new URL(location.href).searchParams.get('lang')||localStorage.getItem('sgci-lang')||'en';}}catch(e){{}}
setLang(start);
addEventListener('resize',fit);addEventListener('load',fit);
}}
</script>
<script src="ticker.js?v=3" defer></script>
</body></html>'''
(D / "live.html").write_text(page)
print("live.html written", stamp)
