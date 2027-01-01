#!/usr/bin/env python3
"""Build the scrolling ticker's data from gen.py and headlines.py. Run it after gen.py is up to date.
Writes ../ticker.json (read by ticker.js on the live page and on ticker.html) and
news-ticker.html here (a stand-alone copy for offline use; not committed).
Stops with an error if an organisation has no headline, or a headline has no organisation."""
import html, json, pathlib, re
import gen
from headlines import HEADLINES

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
(D.parent / "ticker.json").write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")

msgs = [data["intro"], *data["items"], data["note"]]
block = "const MESSAGES = [\n" + ",\n".join("  " + json.dumps(m, ensure_ascii=False) for m in msgs) + "\n];"
tpl = (D / "news-ticker-template.html").read_text()
new, n = re.subn(r"const MESSAGES = \[.*?\n\];", lambda m: block, tpl, flags=re.S)
assert n == 1
(D / "news-ticker.html").write_text(new)
print(f"ticker: {len(order)} headlines, {data['note'][:60]}")
