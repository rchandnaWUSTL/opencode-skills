"""Render a picture book headlessly: a print-ready PDF plus one PNG per page for QA.

Usage:
  uv run --with playwright python render.py path/to/index.html --pdf book.pdf --pngs .qa/pages

Never opens a visible window. Uses installed Google Chrome if present, else Playwright's
Chromium (run `uv run --with playwright playwright install chromium` once).
Prints a warning for any page whose content overflows the screen, and for broken <use> refs.
"""
import argparse
from pathlib import Path

from playwright.sync_api import sync_playwright


def launch(p):
    args = ["--allow-file-access-from-files", "--font-render-hinting=none"]
    try:
        return p.chromium.launch(channel="chrome", headless=True, args=args)
    except Exception:
        return p.chromium.launch(headless=True, args=args)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book")
    ap.add_argument("--pdf", help="output PDF (11x8.5in landscape, one page per spread)")
    ap.add_argument("--pngs", help="directory for page-01.png, page-02.png, ...")
    ap.add_argument("--width", type=int, default=1320)
    ap.add_argument("--height", type=int, default=1020)
    a = ap.parse_args()
    url = Path(a.book).resolve().as_uri()

    with sync_playwright() as p:
        browser = launch(p)
        page = browser.new_page(viewport={"width": a.width, "height": a.height})
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(url)
        page.wait_for_load_state("networkidle")
        if errors:
            raise SystemExit(f"JavaScript errors: {errors}")

        broken = page.evaluate(
            """[...document.querySelectorAll('use')].map(u=>u.getAttribute('href'))
               .filter(h=>h && !document.querySelector(h))"""
        )
        if broken:
            print("WARNING broken shape refs:", sorted(set(broken)))

        count = page.evaluate("P.length")
        if a.pngs:
            out = Path(a.pngs)
            out.mkdir(parents=True, exist_ok=True)
            for n in range(count):
                page.evaluate(f"show({n})")
                over = page.evaluate(
                    "(()=>{const s=P[i];return s.scrollHeight>s.clientHeight+2||s.scrollWidth>s.clientWidth+2})()"
                )
                if over:
                    print(f"WARNING page {n + 1} overflows the screen: cut text or shrink the art")
                page.screenshot(path=str(out / f"page-{n + 1:02d}.png"))
            print(f"{count} page images in {out}")
        if a.pdf:
            page.emulate_media(media="print")
            page.pdf(path=a.pdf, prefer_css_page_size=True, print_background=True)
            print(f"PDF: {a.pdf}")
        browser.close()


if __name__ == "__main__":
    main()
