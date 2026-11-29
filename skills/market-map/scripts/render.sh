#!/bin/bash
# Render an HTML file to a 2x PNG with the system WebKit (macOS). No browser app launches.
# Usage: render.sh in.html out.png width height
# The Swift renderer is compiled once and cached; Chrome is only a fallback when swiftc is unavailable.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
BIN="${XDG_CACHE_HOME:-$HOME/.cache}/market-map/render-webkit"
if command -v swiftc >/dev/null 2>&1; then
  if [ ! -x "$BIN" ] || [ "$HERE/render.swift" -nt "$BIN" ]; then
    mkdir -p "$(dirname "$BIN")" && swiftc -O "$HERE/render.swift" -o "$BIN" || exit 1
  fi
  "$BIN" "$1" "$2" "$3" "$4" 2 || exit 1
else
  IN=$(cd "$(dirname "$1")" && pwd)/$(basename "$1")
  CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
  "$CH" --headless=new --disable-gpu --hide-scrollbars --force-device-scale-factor=2 \
    --allow-file-access-from-files --window-size="$3,$4" --screenshot="$2" "file://$IN" >/dev/null 2>&1
fi
ls -la "$2"
