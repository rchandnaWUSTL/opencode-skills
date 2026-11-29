#!/bin/bash
# Combine rendered PNGs into one PDF, one page per image, each page sized to its image. No browser needed.
# Usage: to_pdf.sh out.pdf 1-market-map.png 2-segment-map.png ...
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
BIN="${XDG_CACHE_HOME:-$HOME/.cache}/market-map/to-pdf"
if [ ! -x "$BIN" ] || [ "$HERE/to_pdf.swift" -nt "$BIN" ]; then
  mkdir -p "$(dirname "$BIN")" && swiftc -O "$HERE/to_pdf.swift" -o "$BIN" || exit 1
fi
"$BIN" "$@" || exit 1
ls -la "$1"
