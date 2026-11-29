#!/bin/bash
# Print a combined HTML doc (one <section> per page, named @page sizes) to PDF.
# Usage: to_pdf.sh doc.html out.pdf
IN=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
CH=$(ls -d "$HOME"/Library/Caches/ms-playwright/chromium-*/chrome-mac-arm64/"Google Chrome for Testing.app"/Contents/MacOS/"Google Chrome for Testing" 2>/dev/null | tail -1)
[ -z "$CH" ] && CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --allow-file-access-from-files --no-pdf-header-footer \
  --print-to-pdf="$2" "file://$IN" >/dev/null 2>&1
ls -la "$2"
