"""Render a deterministic launch film (films/<id>.js) to MP4, or to PNG stills for QA.

Usage:
  uv run --with playwright python render_films.py --list
  uv run --with playwright python render_films.py new-environment --stills 2 7 12 18 --stills-dir .qa/new-environment
  uv run --with playwright python render_films.py new-environment --out out/new-environment.mp4

Needs ffmpeg with libx264. Uses installed Google Chrome if present, else Playwright's Chromium
(run `uv run --with playwright playwright install chromium` once).
"""
import argparse
import subprocess
from pathlib import Path

from playwright.sync_api import sync_playwright

ENGINE = Path(__file__).resolve().parent
FILM_PAGE = ENGINE / "film.html"
FPS = 60


def launch(p):
    args = ["--allow-file-access-from-files", "--font-render-hinting=none"]
    try:
        return p.chromium.launch(channel="chrome", args=args)
    except Exception:
        return p.chromium.launch(args=args)


def open_film(browser, film):
    page = browser.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(f"{FILM_PAGE.as_uri()}?film={film}")
    page.evaluate("window.filmReady")
    if errors:
        raise SystemExit(f"{film}: {errors}")
    return page


def render_video(browser, film, target, fps):
    page = open_film(browser, film)
    duration = page.evaluate("window.FILM_DURATION")
    frames = round(duration * fps)
    target.parent.mkdir(parents=True, exist_ok=True)
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(fps), "-i", "-",
         "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
         str(target)],
        stdin=subprocess.PIPE,
    )
    for i in range(frames):
        page.evaluate(f"window.render({i / fps})")
        ff.stdin.write(page.screenshot(type="png"))
        if i % 300 == 0:
            print(f"{film}: frame {i}/{frames}", flush=True)
    ff.stdin.close()
    if ff.wait() != 0:
        raise SystemExit(f"ffmpeg failed for {film}")
    page.close()
    print(f"wrote {target} ({duration:.1f}s)")


def render_stills(browser, film, times, out_dir):
    page = open_film(browser, film)
    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"{film}: duration {page.evaluate('window.FILM_DURATION'):.1f}s, {page.evaluate('T.beats.length')} beats at {page.evaluate('T.beats')}")
    for t in times:
        page.evaluate(f"window.render({t})")
        path = out_dir / f"{film}-{t:05.2f}.png"
        page.screenshot(path=str(path))
        print(path)
    page.close()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("film", nargs="?", help="film id (films/<id>.js)")
    ap.add_argument("--out", type=Path, help="output .mp4 path")
    ap.add_argument("--fps", type=int, default=FPS)
    ap.add_argument("--stills", type=float, nargs="+", help="render PNG stills at these times instead of video")
    ap.add_argument("--stills-dir", type=Path, default=Path(".qa"))
    ap.add_argument("--list", action="store_true", help="list available films")
    args = ap.parse_args()
    if args.list or not args.film:
        print("\n".join(sorted(p.stem for p in (ENGINE / "films").glob("*.js"))))
        return
    if not (ENGINE / "films" / f"{args.film}.js").exists():
        raise SystemExit(f"no films/{args.film}.js")
    with sync_playwright() as p:
        browser = launch(p)
        if args.stills:
            render_stills(browser, args.film, args.stills, args.stills_dir)
        else:
            render_video(browser, args.film, (args.out or Path("out") / f"{args.film}.mp4").resolve(), args.fps)
        browser.close()


if __name__ == "__main__":
    main()
