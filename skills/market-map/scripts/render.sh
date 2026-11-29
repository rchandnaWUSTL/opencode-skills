#!/bin/bash
# Render an HTML file to a 2x PNG with headless Chrome.
# Usage: render.sh in.html out.png width height
# Chrome often exits with code 2 after writing the file (teardown watchdog); the ls below is the real check.
set -u
IN=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
CH=$(ls -d "$HOME"/Library/Caches/ms-playwright/chromium-*/chrome-mac-arm64/"Google Chrome for Testing.app"/Contents/MacOS/"Google Chrome for Testing" 2>/dev/null | tail -1)
[ -z "$CH" ] && CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
  --allow-file-access-from-files --window-size="$3,$4" --screenshot="$2" "file://$IN" >/dev/null 2>&1
ls -la "$2"
