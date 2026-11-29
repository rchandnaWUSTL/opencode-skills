#!/bin/bash
# Fetch 256px favicons for each domain into a logos dir.
# Usage: fetch_logos.sh logos_dir domain1 domain2 ...
# Saves <domain>.png. Files under 1KB are usually Google's generic globe: replace them
# (Simple Icons: https://cdn.simpleicons.org/<slug> saved as si_<slug>.svg, or the site's own favicon).
DIR=$1; shift; mkdir -p "$DIR"
for d in "$@"; do
  curl -sL "https://www.google.com/s2/favicons?domain=$d&sz=256" -o "$DIR/$d.png"
  s=$(stat -f%z "$DIR/$d.png" 2>/dev/null || stat -c%s "$DIR/$d.png")
  [ "$s" -lt 1000 ] && echo "CHECK $d ($s bytes, probably the generic globe)" || echo "ok $d"
done
