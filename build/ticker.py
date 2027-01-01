#!/usr/bin/env python3
"""Build the scrolling ticker's data from gen.py and headlines.py. Run it after gen.py is up to date.
Writes ../ticker.json (read by ticker.js on the live page and on ticker.html) and
news-ticker.html here (a stand-alone copy for offline use; not committed).
Chinese and Malay versions come from headlines_i18n.py, with dates, totals and the "as at" line translated by i18n.py's rules.
Stops with an error if an organisation has no headline (in any language), or a headline has no organisation."""
import html, json, pathlib, re
import gen
from headlines import HEADLINES
from headlines_i18n import HEADLINES_I18N
import i18n

D = pathlib.Path(__file__).parent
MON = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]
DATE = re.compile(r"\d\d (%s)" % "|".join(MON))

# Find every organisation's disclosure date in gen.py's lists (cards: name first; rows: date first)
dates = {}
for v in list(vars(gen).values()):
    if not isinstance(v, list):
        continue
    for t in v:
        if not isinstance(t, tuple) or len(t) < 3:
            continue
        for name, date in ((t[0], t[2]), (t[1], t[0])):
            if isinstance(name, str) and name in gen.ORGS and isinstance(date, str) and DATE.fullmatch(date):
                dates[html.unescape(name)] = date

orgs = {html.unescape(k) for k in gen.ORGS}
assert orgs == set(dates), ("no date found for", orgs - set(dates))
assert orgs == set(HEADLINES), ("headline missing for", orgs - set(HEADLINES), "headline without an organisation", set(HEADLINES) - orgs)

def key(n):
    d, m = dates[n].split()
    return (2026 if MON.index(m) >= 9 else 2027, MON.index(m), int(d))   # the tracker starts on 24 Oct 2026

assert orgs == set(HEADLINES_I18N), ("zh/ms headline missing for", orgs - set(HEADLINES_I18N), "zh/ms headline without an organisation", set(HEADLINES_I18N) - orgs)
for n, (zh, ms) in HEADLINES_I18N.items():
    assert zh.strip() and ms.strip(), ("empty zh/ms headline for", n)

order = sorted(reversed(list(dates)), key=key, reverse=True)
head = (D / "p1.html").read_text()
records = re.search(r"([\d.]+M\+) RECORDS", head).group(1)
span = html.unescape(re.search(r"<span>(24 OCT.*?)</span>", gen.KICK).group(1)).title().replace(" – ", " to ")
data = {
    "name": "SINGAPORE CYBER INCIDENTS",
    "intro": f"{len(orgs)} organisations, {records} records: cyber incidents disclosed in Singapore, {span}",
    "items": [f"{dates[n]} – {html.unescape(n)}: {HEADLINES[n]}" for n in order],
    "note": f"Based on public disclosures as at {gen.ASAT}. Dates are disclosure dates. Counts are as reported by organisations",
}
# Chinese and Malay: the same order; org names stay in English
n_orgs = len(orgs)
m_rec = float(records.rstrip("M+"))
d1, d2 = re.findall(r"\d{1,2} [A-Z][a-z]{2} \d{4}", span)
data["dates"] = [dates[n] for n in order]          # raw disclosure dates, for grouping by month and the red "latest" items
data["rows"] = [[dates[n], html.unescape(n), HEADLINES[n]] for n in order]
data["label"], data["short"] = "Singapore cyber incidents", "SG cyber"
data["zh"] = {
    "label": "新加坡网络安全事件", "short": "新加坡网安",
    "intro": f"{n_orgs}家机构，{m_rec * 100:g}万+条记录：{i18n.dt(d1, 'zh')}至{i18n.dt(d2, 'zh')}在新加坡公布的网络安全事件",
    "rows": [[i18n.rule(dates[n], "zh"), html.unescape(n), HEADLINES_I18N[n][0]] for n in order],
    "note": f"根据截至{i18n.asat(gen.ASAT, 'zh')}的公开披露。日期为公布日期，人数为机构公布的数字",
}
data["ms"] = {
    "label": "Insiden siber Singapura", "short": "Siber SG",
    "intro": f"{n_orgs} organisasi, {records.replace('M+', ' juta+')} rekod: insiden siber yang didedahkan di Singapura, {i18n.dt(d1, 'ms')} hingga {i18n.dt(d2, 'ms')}",
    "rows": [[i18n.rule(dates[n], "ms"), html.unescape(n), HEADLINES_I18N[n][1]] for n in order],
    "note": f"Berdasarkan pendedahan awam setakat {i18n.asat(gen.ASAT, 'ms')}. Tarikh ialah tarikh pendedahan. Jumlah seperti yang dilaporkan oleh organisasi",
}
(D.parent / "ticker.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")

msgs = [data["intro"], *data["items"], data["note"]]   # the Drive copy stays in English
block = "const MESSAGES = [\n" + ",\n".join("  " + json.dumps(m, ensure_ascii=False) for m in msgs) + "\n];"
tpl = (D / "news-ticker-template.html").read_text()
new, n = re.subn(r"const MESSAGES = \[.*?\n\];", lambda m: block, tpl, flags=re.S)
assert n == 1
(D / "news-ticker.html").write_text(new)
print(f"ticker: {len(order)} headlines (en, zh, ms), {data['note'][:60]}")
