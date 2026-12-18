# Launch film engine

Renders keynote-style 1920×1080, 60 fps H.264 films of product concepts. Each film is a page fully determined by `render(t)`: no CSS transitions, no real-time playback. The renderer steps `t` at 60 fps, screenshots each frame with Playwright and pipes the frames to ffmpeg. All text is HTML, so ffmpeg doesn't need `drawtext`.

```
engine/
  film.html / film.css / film.js   stage, title/outcome/end cards, captions, camera, app shell
  products/<product>.js            product name, logos, theme tokens, fonts, default shell (shared by all films)
  films/<id>.js                    one film per file (each agent edits only its own film)
  render_films.py                  renderer
```

## Render

```sh
uv run --with playwright python render_films.py --list
uv run --with playwright python render_films.py new-environment --stills 2 7 14 20 --stills-dir .qa/new-environment
uv run --with playwright python render_films.py new-environment --out out/new-environment.mp4
```

Needs ffmpeg with libx264. Uses Google Chrome if installed, otherwise Playwright's Chromium (`uv run --with playwright playwright install chromium` once). A 30-second film takes 2–3 minutes. Keep stills in a folder inside the project (`.qa/`) and delete them when done.

## Product file (`products/<name>.js`)

```js
registerProduct({
  name: 'Acme Cloud',
  logo: '<svg …>',            // official mark, inlined, for the title and end cards (default: neutral placeholder)
  headerLogo: '<svg …>',      // white/mono variant for the app header
  showNameInHeader: true,
  theme: {action: '#2563eb', brand: '#4f46e5', font: "'Brand Sans', system-ui, sans-serif"},  // any --var in film.css
  fonts: [{family: 'Brand Sans', src: 'fonts/BrandSans-Regular.woff2', weight: 400}],         // optional, relative path, never committed if licensed
  disclosure: 'Product concept · Illustrative workflow · Not a released feature',
  shell: {org: 'northwind-platform', nav: 'project', project: 'checkout-service', active: 'Overview', avatar: 'JD'},
  navPresets: {project: (sh) => ({back: 'Projects', title: sh.project, sections: [{items: ['Overview', 'Runs', 'Settings']}]})},
  cobrand: {name: 'Acme Insights', logo: '<svg …>'},   // optional: "+ second product" on title and end cards
});
```

Theme tokens (see the top of `film.css`): `action*` for primary actions, focus and selection; `ok`, `warn`, `crit` for status only; `brand` for the logo and caption step pill only; `chrome-*` for the header and sidebar; `font`, `mono`. Replace them with your real design system values.

Built-in nav presets: `org`, `project`, `settings`, or a custom object `{back, title, sections: [{title, items: [label | {label, icon, badge, chevron}]}]}`. `shell.active` is the one highlighted item. Icons available by name: `home folder layers rocket key chart list shield users settings`. For a real product, add your own presets with the real labels and order, and use official icons inline.

## Film file (`films/<id>.js`)

```js
registerFilm({
  uses: ['products/acme.js'],          // product config + any shared helper scripts, loaded before init
  product: {…}, theme: {…},            // optional per-film overrides
  css: `…`,                            // optional extra CSS for this film
  shell: {nav: 'project', active: 'Environments', crumbs: ['northwind-platform', 'Projects', 'checkout-service', 'Environments'], page: 'New environment'},
  beatLens: [5.4, 5.8, 6.8],           // 2–5 beats, ≥ ~5 s each; same length as captions
  title, sub,                          // title card
  captions: ['…', '…', '…'],           // one per beat, 2–5 words each, numbered 01–0N automatically
  outcome,                             // one outcome line
  feature, line, disclosure,           // end card (disclosure defaults to the product's)
  build(main) {},                      // add absolutely positioned content to .main (1360×844; content x 34–1326, y ≥ 140)
  cams(r, fit) { return [[t0, dur, r('#a', '#b', pad)], …]; },  // r() fits the union of elements; fit({x,y,w,h}, pad) fits a raw window rect
  render(t) {},                        // set every animated style for time t; pure, no state
});
```

Timeline (derived from `beatLens`): fade from black, title card 0.3–3.5 s, window in at 3.8 s, N beats (2–5) from 4.4 s (`T.beats`, one start time per beat), outcome card, end card with disclosure, fade to black. The camera pulls back to overview at the end of the last beat. Give `cams` at least one key per beat (or deliberately hold on the overview). The engine refuses to render if `beatLens` and `captions` differ in length or the count is outside 2–5, and warns in the console when the film runs past ~45 s (the fixed cards add ~10.4 s to the sum of `beatLens`).

Helpers: `$`, `$$`, `clamp`, `lerp`, `easeOut`, `easeInOut`, `prog(t, start, dur)`, `enter(el, t, t0, dur, dy)`, `pressBtn(el, pressAmt(t, t0))`, `typeInto(el, text, t, t0, cps)`, `setDot(el, 'ok'|'fail'|'pending'|'run')`, `ICON.check`. Classes: `.ph`, `.card/.card-h/.card-b`, `.btn` (`.secondary`), `.badge` (`green yellow red blue`), `.row`, `.dt` tables, `.codecard` with `.ln`, `.opt` with `.radio`, `.sd` status dots. Add `data-band-fade` to any element that should fade as it slides under the caption band.
