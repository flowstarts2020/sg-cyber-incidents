#!/usr/bin/env python3
import pathlib, sys
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter, PdfReader

D = pathlib.Path(__file__).parent
out = pathlib.Path(sys.argv[1])
parts = []
with sync_playwright() as p:
    b = p.chromium.launch(executable_path="/usr/bin/google-chrome")
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    for n in ("p1", "p2", "p3"):
        pg.goto((D / f"{n}.html").as_uri())
        pg.wait_for_timeout(300)
        h = pg.evaluate("document.querySelector('.page').getBoundingClientRect().height")
        pg.screenshot(path=str(D / f"{n}.png"), full_page=True)
        f = D / f"{n}.pdf"
        pg.pdf(path=str(f), width="1440px", height=f"{int(h)+2}px", print_background=True,
               margin={"top": "0", "bottom": "0", "left": "0", "right": "0"}, page_ranges="1")
        parts.append(f)
        print(n, h)
    b.close()
w = PdfWriter()
for f in parts:
    for pgx in PdfReader(str(f)).pages:
        w.add_page(pgx)
w.write(str(out))
