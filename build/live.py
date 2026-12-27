#!/usr/bin/env python3
"""Combine p1.html, p2.html and p3.html (made by gen.py) into one live web page: live.html.
Scales the fixed 1440px design to fit any screen width."""
import pathlib, re, datetime

D = pathlib.Path(__file__).parent
css = (D / "style.css").read_text()

def body(n):
    h = (D / f"{n}.html").read_text()
    return re.search(r"<body>(.*)</body>", h, re.S).group(1)

stamp = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).strftime("%d %b %Y, %H:%M")

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Singapore cyber incidents tracker</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
<meta name="claude:search" content="A live dark-themed infographic tracking disclosed cyber incidents and data breaches at organisations in Singapore since late October 2026. Colour-coded incident cards by month, a bar chart of the largest disclosed record counts, and a status legend. Also known as a breach tracker or incident timeline.">
<style>{css}
html,body{{margin:0;background:#070b18;overflow-x:hidden}}
.wrap{{width:1440px;transform-origin:0 0}}
.live{{background:#4d8dff;color:#06122e;font:700 18px/1.4 Inter,sans-serif;padding:12px 68px;width:1440px}}
.gap{{height:28px;background:#070b18}}
</style></head><body>
<div class="wrap" id="w">
<div class="live">Live page &middot; refreshed {stamp} SGT &middot; updated automatically when new Singapore disclosures are found</div>
{body("p1")}
<div class="gap"></div>
{body("p2")}
<div class="gap"></div>
{body("p3")}
</div>
<script>
{{
const w=document.getElementById('w');
function fit(){{const s=Math.min(1,document.documentElement.clientWidth/1440);w.style.transform='scale('+s+')';document.body.style.height=(w.offsetHeight*s)+'px';}}
addEventListener('resize',fit);addEventListener('load',fit);fit();
}}
</script>
</body></html>'''
(D / "live.html").write_text(page)
print("live.html written", stamp)
