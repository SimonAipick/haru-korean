#!/usr/bin/env python3
"""Build the free worksheet PDFs, page previews and book cover images.

Output goes to ../site-assets/ (committed, then copied into dist/ by build.py):
  pdf/<slug>.pdf        intro page + pages taken from the book
  img/<slug>-<n>.jpg    preview images of chosen pages
  img/cover-<book>.jpg  front cover of each book

Usage: python3 make_assets.py [slug ...]
"""
import subprocess
import sys
import tempfile
from html import escape
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

import data

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site-assets"
PDFX = str(ROOT / "tools" / "pdfx")
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SITE = "simonaipick.github.io/haru-korean"


def amazon_url(book):
    if book["asin"]:
        return f"https://www.amazon.com/dp/{book['asin']}"
    return "https://www.amazon.com/s?k=" + book["title"].replace(" ", "+").replace("&", "%26") + "+Daekyoum+Hwang"


def intro_html(ws, book):
    url = amazon_url(book).replace("https://www.", "")
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@page {{ size: 8.5in 11in; margin: 0 }}
body {{ margin: 0; font-family: -apple-system, 'Apple SD Gothic Neo', Helvetica, sans-serif; color: #1d1d1f }}
.p {{ width: 8.5in; height: 11in; box-sizing: border-box; padding: 1.1in 1in; display: flex; flex-direction: column }}
.tag {{ font-size: 11pt; letter-spacing: .08em; text-transform: uppercase; color: #6e6e73 }}
h1 {{ font-size: 28pt; line-height: 1.15; margin: .18in 0 .25in }}
p {{ font-size: 12.5pt; line-height: 1.55; margin: 0 0 .16in }}
.box {{ margin-top: auto; border: 1.5pt solid #1d1d1f; border-radius: 10pt; padding: .3in .35in }}
.box b {{ font-size: 14pt }}
.small {{ font-size: 9.5pt; color: #6e6e73; margin-top: .3in }}
</style></head><body><div class="p">
<div class="tag">Free worksheet · Haru Korean</div>
<h1>{escape(ws['title'])}</h1>
<p>{escape(ws['summary'])}</p>
<p>These {len(ws['pages'])} pages come from <b>{escape(book['title'])}</b> ({book['pages']} pages), part of the Haru Korean Workbooks series.</p>
<p>Print on letter or A4 paper at 100% (or "fit to page"). You are welcome to print as many copies as you need for yourself, your family or your class.</p>
<div class="box"><b>Want the whole book?</b>
<p style="margin:.12in 0 0">{escape(book['title'])}: {escape(book['short'])}. Large 8.5 x 11 in paperback.<br>{escape(url)}</p></div>
<div class="small">© 2026 Daekyoum Hwang. Free for personal and classroom use. Please share a link to {SITE} instead of re-uploading this file. More free worksheets: {SITE}</div>
</div></body></html>"""


def run(*args):
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit(f"failed: {args}\n{r.stdout}{r.stderr}")
    return r.stdout


def make_cover(key, book, tmp):
    out = OUT / "img" / f"cover-{key}.jpg"
    src = Path(book["cover"])
    if src.exists():
        im = Image.open(src).convert("RGB")
    else:  # fall back to the right part (front) of the full cover PDF
        cover_pdf = Path(book["pdf"]).with_name(Path(book["pdf"]).name.replace("_interior", "_cover"))
        png = Path(tmp) / f"cover-{key}.png"
        run(PDFX, "render", str(cover_pdf), "0", str(png), "2400")
        full = Image.open(png).convert("RGB")
        w, h = full.size
        front_w = round(w * 8.625 / (full.width / full.height * 11.25))  # 8.5in + 0.125in bleed
        im = full.crop((w - front_w, 0, w, h))
    im.thumbnail((600, 800))
    im.save(out, "JPEG", quality=85, optimize=True)


def make_worksheet(ws, pw_page, tmp):
    book = data.BOOKS[ws["book"]]
    intro_pdf = Path(tmp) / f"{ws['slug']}-intro.pdf"
    pages_pdf = Path(tmp) / f"{ws['slug']}-pages.pdf"
    out_pdf = OUT / "pdf" / f"{ws['slug']}.pdf"
    pw_page.set_content(intro_html(ws, book))
    pw_page.pdf(path=str(intro_pdf), width="8.5in", height="11in", print_background=True)
    run(PDFX, "extract", book["pdf"], str(pages_pdf), ",".join(map(str, ws["pages"])))
    run(PDFX, "merge", str(intro_pdf), str(out_pdf), str(pages_pdf))
    for n, idx in enumerate(ws["previews"], 1):
        png = Path(tmp) / f"{ws['slug']}-{n}.png"
        run(PDFX, "render", book["pdf"], str(ws["pages"][idx]), str(png), "1100")
        im = Image.open(png).convert("RGB")
        im.thumbnail((850, 1100))
        im.save(OUT / "img" / f"{ws['slug']}-{n}.jpg", "JPEG", quality=82, optimize=True)
    return out_pdf.stat().st_size


def main():
    only = set(sys.argv[1:])
    (OUT / "pdf").mkdir(parents=True, exist_ok=True)
    (OUT / "img").mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
        if not only:
            for key, book in data.BOOKS.items():
                make_cover(key, book, tmp)
        browser = p.chromium.launch(executable_path=CHROME, headless=True)
        page = browser.new_page()
        for ws in data.WORKSHEETS:
            if only and ws["slug"] not in only:
                continue
            size = make_worksheet(ws, page, tmp)
            print(f"{ws['slug']}: {len(ws['pages']) + 1} pages, {size / 1e6:.1f} MB")
        browser.close()


if __name__ == "__main__":
    main()
