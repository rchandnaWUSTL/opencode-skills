"""Swap a book's art kit between painted-paper and blocky.

Usage:
  python3 set_style.py path/to/index.html blocky
  python3 set_style.py path/to/index.html painted-paper

Replaces everything between <!-- ART:START ... --> and <!-- ART:END --> with art/<style>.svg,
sets the <body> class, and lists shapes the pages use that the new kit does not define.
"""
import re
import sys
from pathlib import Path

ART = Path(__file__).resolve().parent.parent / "art"


def main():
    if len(sys.argv) != 3 or sys.argv[2] not in ("painted-paper", "blocky"):
        sys.exit(__doc__)
    book, style = Path(sys.argv[1]), sys.argv[2]
    html = book.read_text()
    kit = (ART / f"{style}.svg").read_text()
    html, n = re.subn(
        r"<!-- ART:START.*?<!-- ART:END -->",
        lambda _: f"<!-- ART:START {style} (swap with scripts/set_style.py) -->\n{kit}<!-- ART:END -->",
        html,
        flags=re.S,
    )
    if n != 1:
        sys.exit("No ART:START/ART:END markers found. Start from template/index.html.")
    html = re.sub(r'<body class="[^"]*">', f'<body class="{"blocky" if style == "blocky" else "painted"}">', html)
    book.write_text(html)

    defined = set(re.findall(r'\bid="([\w-]+)"', html))
    used = set(re.findall(r'href="#([\w-]+)"', html))
    missing = sorted(used - defined)
    print(f"{book}: art kit set to {style}")
    if missing:
        print("Shapes used but not defined in this kit (draw them in the book's own <defs>):", ", ".join(missing))


if __name__ == "__main__":
    main()
