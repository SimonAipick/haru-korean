# Haru Korean: free printable Korean worksheets

Static site at https://simonaipick.github.io/haru-korean. Free PDF worksheets
for English-speaking beginners, taken from the Haru Korean Workbooks series on
Amazon, with a link to each full book.

## Layout

- `src/data.py`: books (title, ASIN, page count) and worksheets (which book pages, page text)
- `src/make_assets.py`: makes `site-assets/pdf/*.pdf` and `site-assets/img/*.jpg` from the book PDFs
- `build.py`: makes the HTML pages, sitemap and robots.txt into `dist/`
- `assets/`: stylesheet and favicon
- `tools/pdfx.swift`: small PDFKit tool used by make_assets.py (extract, merge, render pages)
- `config.json`: Google / Bing site verification codes (empty until set up)

## Add or change a worksheet

1. Edit `WORKSHEETS` in `src/data.py` (pages are 0-based indexes into the book's interior PDF).
2. Build the tool once: `swiftc -O tools/pdfx.swift -o tools/pdfx`
3. `python3 src/make_assets.py <slug>` (needs Playwright, Pillow and the book PDFs in `../products/`, or set `HARU_PRODUCTS`)
4. `python3 build.py`, then check `dist/` with `python3 -m http.server --directory dist`
5. Commit `site-assets/` and the code. Pushing to `main` deploys through GitHub Actions.

When a book goes live on Amazon, put its ASIN in `BOOKS` and run
`python3 src/make_assets.py` again so the PDF intro pages link to it.
