#!/usr/bin/env python3
"""Build the Haru Korean free worksheet site into dist/.

Pages come from src/data.py; PDFs and images from site-assets/ (made by src/make_assets.py).
Usage: python3 build.py
"""
import json
import shutil
import sys
from datetime import date
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "src"))
import data  # noqa: E402

DIST = ROOT / "dist"
SITE_URL = "https://simonaipick.github.io/haru-korean"
SITE_NAME = "Haru Korean"
TODAY = date.today().isoformat()
CFG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))


def amazon_url(book):
    if book["asin"]:
        return f"https://www.amazon.com/dp/{book['asin']}"
    return "https://www.amazon.com/s?k=" + book["title"].replace(" ", "+").replace("&", "%26") + "+Daekyoum+Hwang"


def head_extras():
    out = []
    if CFG.get("google_site_verification"):
        out.append(f'<meta name="google-site-verification" content="{escape(CFG["google_site_verification"])}">')
    if CFG.get("bing_site_verification"):
        out.append(f'<meta name="msvalidate.01" content="{escape(CFG["bing_site_verification"])}">')
    return "\n".join(out)


def layout(*, base, path, title, description, body, image=None, jsonld=None):
    full_title = title if title == SITE_NAME else f"{title} | {SITE_NAME}"
    canonical = f"{SITE_URL}/{path}"
    og_image = f'<meta property="og:image" content="{SITE_URL}/{image}">' if image else ""
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(full_title)}</title>
<meta name="description" content="{escape(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_NAME}">
<meta property="og:title" content="{escape(full_title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{canonical}">
{og_image}
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}style.css?v={TODAY.replace('-', '')}">
{head_extras()}
{ld}
</head>
<body>
<header class="top"><div class="wrap">
<a class="brand" href="{base}"><span class="mark">하루</span> Haru Korean</a>
<nav><a href="{base}#worksheets">Worksheets</a><a href="{base}books/">Books</a></nav>
</div></header>
<main class="wrap">
{body}
</main>
<footer class="foot"><div class="wrap">
<p>Free printable Korean worksheets for English speakers, taken from the <a href="{base}books/">Haru Korean Workbooks</a> by Daekyoum Hwang. Free for personal and classroom use.</p>
<p>© 2026 Daekyoum Hwang. Amazon and the Amazon logo are trademarks of Amazon.com, Inc. or its affiliates.</p>
</div></footer>
</body>
</html>
"""


def card(ws, base):
    book = data.BOOKS[ws["book"]]
    return f"""<a class="card" href="{base}worksheets/{ws['slug']}/">
<img src="{base}img/{ws['slug']}-1.jpg" alt="Preview of {escape(ws['title'])}" loading="lazy" width="425" height="550">
<span class="card-body"><span class="card-title">{escape(ws['title'])}</span>
<span class="card-meta">Free PDF · {len(ws['pages']) + 1} pages · from {escape(book['title'])}</span></span>
</a>"""


def book_tile(key, base, compact=False):
    b = data.BOOKS[key]
    n = data.SERIES_ORDER.index(key) + 1
    free = [w for w in data.WORKSHEETS if w["book"] == key]
    free_links = "".join(f'<li><a href="{base}worksheets/{w["slug"]}/">{escape(w["title"])}</a></li>' for w in free)
    extra = "" if compact or not free else f'<p class="small">Free worksheets from this book:</p><ul class="small">{free_links}</ul>'
    return f"""<div class="book">
<a href="{amazon_url(b)}" rel="noopener" target="_blank"><img src="{base}img/cover-{key}.jpg" alt="Cover of {escape(b['title'])}" loading="lazy" width="300" height="388"></a>
<div><p class="book-n">Book {n}</p>
<h3><a href="{amazon_url(b)}" rel="noopener" target="_blank">{escape(b['title'])}</a></h3>
<p>{escape(b['short'][0].upper() + b['short'][1:])}. {b['pages']} pages, 8.5 x 11 in paperback.</p>
{extra}
<a class="btn ghost" href="{amazon_url(b)}" rel="noopener" target="_blank">See it on Amazon</a></div>
</div>"""


def build_index():
    base = ""
    groups = []
    for g in data.GROUPS:
        cards = "\n".join(card(w, base) for w in data.WORKSHEETS if w["group"] == g)
        groups.append(f'<h2 class="group">{escape(g)}</h2>\n<div class="grid">\n{cards}\n</div>')
    n = len(data.WORKSHEETS)
    body = f"""<section class="hero">
<h1>Free printable Korean worksheets</h1>
<p class="lead">Learn to read and write Korean on paper. {n} free PDF worksheets for English speakers: Hangul tracing, numbers, food words, travel phrases, particles and short stories. No sign-up, just download and print.</p>
<p class="small">Every worksheet has romanization and English meanings, so you can start with no Korean at all.</p>
</section>
<section id="worksheets">
{''.join(groups)}
</section>
<section class="about">
<h2>Where these worksheets come from</h2>
<p>Each worksheet is a set of real pages from the <a href="books/">Haru Korean Workbooks</a>, a series of large-format Korean workbooks for beginners. If a worksheet helps, the full book continues where it stops, with more pages, practice sets and an answer key.</p>
<h2>How to get the most out of them</h2>
<ol>
<li>Print at 100% on letter or A4 paper.</li>
<li>Say each letter or word out loud before you write it.</li>
<li>Trace the gray letters first, then write in the empty boxes from memory.</li>
<li>Do a little every day. Ten minutes daily beats an hour once a week.</li>
</ol>
</section>"""
    jsonld = {"@context": "https://schema.org", "@type": "WebSite", "name": SITE_NAME, "url": SITE_URL + "/",
              "description": "Free printable Korean worksheets for English speakers."}
    return layout(base=base, path="", title="Free Printable Korean Worksheets (PDF) for Beginners",
                  description=f"{n} free printable Korean worksheets: Hangul consonant and vowel tracing, numbers, food words, travel phrases, particles and beginner short stories. PDF, no sign-up.",
                  body=body, image="img/hangul-consonants-tracing-1.jpg", jsonld=jsonld)


def build_worksheet(ws):
    base = "../../"
    book = data.BOOKS[ws["book"]]
    pdf = f"{base}pdf/{ws['slug']}.pdf"
    size_mb = (ROOT / "site-assets" / "pdf" / f"{ws['slug']}.pdf").stat().st_size / 1e6
    previews = "".join(
        f'<img src="{base}img/{ws["slug"]}-{i}.jpg" alt="{escape(ws["title"])}, sample page {i}" width="425" height="550" loading="{"eager" if i == 1 else "lazy"}">'
        for i in range(1, len(ws["previews"]) + 1))
    related = [w for w in data.WORKSHEETS if w["slug"] != ws["slug"] and (w["group"] == ws["group"] or w["book"] == ws["book"])][:3]
    related_html = "\n".join(card(w, base) for w in related)
    body = f"""<nav class="crumb"><a href="{base}">Home</a> › <a href="{base}#worksheets">Worksheets</a> › {escape(ws['title'])}</nav>
<article>
<h1>{escape(ws['h1'])}</h1>
<p class="lead">{escape(ws['summary'])}</p>
<p><a class="btn" href="{pdf}" download>Download the free PDF</a> <span class="small">{len(ws['pages']) + 1} pages · {size_mb:.1f} MB · letter size, prints fine on A4</span></p>
<div class="previews">{previews}</div>
<div class="guide">{ws['guide']}</div>
<aside class="cta">
<img src="{base}img/cover-{ws['book']}.jpg" alt="Cover of {escape(book['title'])}" width="300" height="388" loading="lazy">
<div><h2>Want to keep going?</h2>
<p>This worksheet is {len(ws['pages'])} pages from <b>{escape(book['title'])}</b>, a {book['pages']}-page paperback with {escape(book['short'])}.</p>
<a class="btn" href="{amazon_url(book)}" rel="noopener" target="_blank">Get the full book on Amazon</a></div>
</aside>
</article>
<section><h2 class="group">More free worksheets</h2><div class="grid">
{related_html}
</div></section>"""
    jsonld = [
        {"@context": "https://schema.org", "@type": "LearningResource", "name": ws["title"],
         "description": ws["meta"], "learningResourceType": "Worksheet", "inLanguage": ["en", "ko"],
         "isAccessibleForFree": True, "educationalLevel": "Beginner",
         "url": f"{SITE_URL}/worksheets/{ws['slug']}/",
         "image": f"{SITE_URL}/img/{ws['slug']}-1.jpg",
         "author": {"@type": "Person", "name": "Daekyoum Hwang"},
         "isPartOf": {"@type": "Book", "name": book["title"], "author": {"@type": "Person", "name": "Daekyoum Hwang"}}},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": ws["title"], "item": f"{SITE_URL}/worksheets/{ws['slug']}/"}]},
    ]
    return layout(base=base, path=f"worksheets/{ws['slug']}/", title=ws["title"] + " (Free PDF)",
                  description=ws["meta"], body=body, image=f"img/{ws['slug']}-1.jpg", jsonld=jsonld)


def build_books():
    base = "../"
    tiles = "\n".join(book_tile(k, base) for k in data.SERIES_ORDER)
    body = f"""<nav class="crumb"><a href="{base}">Home</a> › Books</nav>
<h1>The Haru Korean Workbooks</h1>
<p class="lead">Large-format Korean workbooks for English-speaking beginners, one topic per book. Start with the alphabet, then pick what you need. Every book uses romanization and English meanings, with practice pages and an answer key.</p>
<div class="books">
{tiles}
</div>"""
    return layout(base=base, path="books/", title="Haru Korean Workbooks: Korean Workbooks for Beginners",
                  description="Nine large-format Korean workbooks for English-speaking beginners: Hangul handwriting, numbers, food words, K-drama phrases, travel phrases, kids' tracing, verbs, particles and reading.",
                  body=body, image="img/cover-hangul.jpg")


def build_404():
    body = """<h1>Page not found</h1><p>The page you were looking for isn't here. <a href="/haru-korean/">See all free worksheets</a>.</p>"""
    return layout(base="/haru-korean/", path="404.html", title="Page not found", description="Page not found.", body=body)


def main():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir()
    shutil.copytree(ROOT / "site-assets" / "pdf", DIST / "pdf")
    shutil.copytree(ROOT / "site-assets" / "img", DIST / "img")
    shutil.copy(ROOT / "assets" / "style.css", DIST / "style.css")
    shutil.copy(ROOT / "assets" / "favicon.svg", DIST / "favicon.svg")
    (DIST / "index.html").write_text(build_index(), encoding="utf-8")
    (DIST / "books").mkdir()
    (DIST / "books" / "index.html").write_text(build_books(), encoding="utf-8")
    urls = [SITE_URL + "/", SITE_URL + "/books/"]
    for ws in data.WORKSHEETS:
        d = DIST / "worksheets" / ws["slug"]
        d.mkdir(parents=True)
        (d / "index.html").write_text(build_worksheet(ws), encoding="utf-8")
        urls.append(f"{SITE_URL}/worksheets/{ws['slug']}/")
    (DIST / "404.html").write_text(build_404(), encoding="utf-8")
    sitemap = "".join(f"<url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>" for u in urls)
    (DIST / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sitemap}</urlset>',
        encoding="utf-8")
    (DIST / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n", encoding="utf-8")
    (DIST / ".nojekyll").write_text("")
    print(f"built {len(urls)} pages into dist/")


if __name__ == "__main__":
    main()
