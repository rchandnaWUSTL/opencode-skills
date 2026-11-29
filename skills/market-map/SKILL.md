---
name: market-map
description: Build a VC-style market map PNG of the space a company or product plays in, as layered colored bands of logo tiles, in the subject's own brand colors, with every company verified and a fresh M&A check. Use when asked for a market map, competitive landscape, "who competes with X", "map the space", or an investor-style landscape. Also covers a zoomed map of one segment and bundling several visuals into one PDF.
---

# Skill: Market map

A market map earns trust or loses it on accuracy. One missed acquisition on the page and the reader stops believing the rest. Layout comes second, and the template mostly solves it.

## Input

- The subject: a company, product, or URL
- Optional: a reference style to copy, a segment to zoom into, an output folder (default `~/Downloads/<subject>-visuals/`)

## Workflow

```
Market map:
- [ ] 1. Learn the subject from primary sources (its site, docs, launch posts, talks)
- [ ] 2. Research the market from every angle; build a candidate list
- [ ] 3. Group by function into bands and cells
- [ ] 4. Verify every company + run an M&A sweep on every company
- [ ] 5. Brand: pull the subject's palette and logo
- [ ] 6. Fetch logos; fix blanks and stale brands
- [ ] 7. Fill templates/map.html, render, zoom-check
- [ ] 8. Humanize every word on the page
- [ ] 9. Offer a zoomed map of the subject's segment
- [ ] 10. Deliver PNG (+ PDF if there are several visuals)
```

### 1–2. Research

Read what the subject does before mapping anyone against it. Then search wide, in parallel:
- Direct competitors: same job, same buyer
- Substitutes: a different product the buyer could use instead, including open source they'd host themselves
- Adjacent layers the same buyer also purchases (the rest of the stack)
- Incumbents bundling the feature into a larger suite
- Platforms that ship it built in

**"Direct", "indirect" and "first/second/third-order" are research guidance only. Never put them on the map as labels.** Top VC market maps group by function, not by closeness to one company.

### 3. Structure

Copy how the best-known VC stack maps are built. The template reproduces this:
- Big title naming the market (not the subject), a one-line subtitle, and a `MARKET MAP / MON YYYY` mark top right
- Horizontal colored **bands**, one per functional layer, ordered like a stack
- Dark **cells** inside each band, with uppercase, wide-spaced monospace headers naming the sub-category
- **Logo + name** tiles only: no descriptions, arrows, scores or commentary
- A small **parent tag** on acquired companies; footer legend `PARENT COMPANY · NON-EXHAUSTIVE`
- The subject outlined with a glow so the eye finds it first

Group cells by how buyers choose (for example identity-led vs security-led vs open-source self-hosted). Each company appears once. If the map must show "in both categories", use a matrix (A only / Both / B only), never overlapping shapes.

Give each map a real name and a subheader saying what it covers, such as "The <Market> Stack / Every layer between <buyer> and <thing>". On a zoomed map: "Inside <Segment> / <Subject>'s direct competitors, grouped by how buyers choose". No "v1" or "draft" tags.

If the user names a reference style, look at two or three of that firm's real published maps first and copy their structure, not your idea of it.

### 4. Verify (non-negotiable)

For **every** company, big incumbents included:
- It exists, the product name is current (products get renamed often), and it belongs in that cell. Keep a primary-source link for anything surprising.
- **M&A sweep:** search "<company> acquired", "<company> acquisition" and "<company> acquires", plus one search limited to the last 7 days. Check whether it bought, was bought, is being bought, merged or shut down. Do this per company. A broad "<category> acquisitions this year" search misses a deal announced yesterday.
- Tag announced and closed deals with the parent's name only. Don't write "pending".
- Acquired brands sometimes ship under the parent's name now. Show "Parent (Brand)" with the parent's icon.
- Large sweeps can go to parallel subagents, but spot-check their claims yourself.

Tell the user plainly which companies were checked one by one and which were covered only by broad searches.

### 5. Brand for the subject

Use the subject's colors, not the reference firm's. Pull the palette from the subject's site CSS and logo, then set `--bg`, `--accent`, `--accent-2` and the band colors from it. Get the subject's logo from its favicon or press kit. Keep the amber parent tag unless it clashes with the brand.

### 6. Logos

`scripts/fetch_logos.sh <dir> domain1 domain2 ...` pulls 256px favicons. Then:
- Files flagged `CHECK` are generic globe icons. Replace them with Simple Icons (`https://cdn.simpleicons.org/<slug>` saved as `si_<slug>.svg`) or the site's own icon.
- White-on-transparent logos disappear on the white tile. Add them to `DARK_LOGOS`.
- Product lines of big vendors use the parent's icon.

### 7. Build, render, zoom-check

Copy `templates/map.html` next to a `logos/` folder and edit only the THEME vars and the DATA block. Then render:

```
scripts/render.sh map.html map.png 1600 1570
```

Chrome may exit with code 2 after writing the file, so trust the `ls` line. Open the PNG and check:
- The footer shows in full. Wrapped parent tags push it down, so raise the height.
- No logo is blank or wrong, and no name or tag is clipped or awkwardly wrapped.
- Dense cells hold up when cropped and zoomed. Check this before calling it done.

### 8. Words

Run the humanize-writing skill on titles, subtitles and cell headers. Use few words. Cell headers are labels ("Model routers"), not sentences.

### 9. Zoom map

If most of the subject's real competition sits in its own band, offer a second map where that band fills the whole page, broken into its own bands and cells. It gets the same verification and M&A sweep, because it adds companies.

### 10. Deliver

- Save PNGs to `~/Downloads/<subject>-visuals/`, numbered in reading order (`1-market-map.png`, `2-<segment>-map.png`).
- For several visuals, make one PDF. Build an HTML doc with one section per visual. Give each section a named `@page` sized to that visual's aspect ratio (`@page sq { size: 12in 11.8in }` with `section.sq { page: sq }`), then print it with `scripts/to_pdf.sh doc.html out.pdf`. Check every page.
- Reply in a few lines: where the files are, what's on them, and what was verified and how.

## Companion visuals (often requested with a map)

- **Explainer for non-experts:** a three-panel story (Before / With <subject> / After) with named people and emoji-level pictures. Give each panel one caption and end with a rule-of-three value strip. It must stand alone, with no footnotes and no symbols that need explaining. Every "Before" claim must be true, not dramatized.
- **Architecture sketch:** a hand-drawn look (SVG feTurbulence filter, a handwriting font) with one box per component and one job per box. Draw the write path and the read path in different colors and line styles. Give shapes a meaning (box = job, diamond = yes/no gate, cylinder = store, cloud = outside service) and number the steps. Take the components and their order from the subject's docs or talks, never from guesses. The only footnote is the docs link.
