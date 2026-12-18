---
name: launch-film
description: Make a short, keynote-style launch film (1920×1080, 60 fps MP4) of a product concept or feature, rendered frame by frame from HTML with a realistic app shell, 2–5 captioned beats and an eased camera. Use when asked for a launch film, concept video, feature teaser, sizzle clip, or "a video of this prototype", or to build several such films in parallel. Not for terminal recordings (use terminal-demo) or slide decks.
---

# Skill: Launch film

A launch film is 25–35 seconds that makes one feature obvious to someone who has never seen it. It is judged in the first viewing, often on a projector, by people looking for a reason to doubt it. Accuracy and restraint matter more than motion.

The engine lives in `engine/`. Copy the whole folder into the project, then add one product file and one film file per feature.

## When to use

- A concept or prototype needs a polished video for a keynote, review or launch.
- Several features need a consistent set of films (each one standalone).
- Not for real product recordings, terminal demos or slide decks.

## Inputs (ask if missing)

- The feature, its buyer, and the real painful scenario it fixes
- The product: name, official logo SVG, design system tokens (action, status, brand colors, fonts), real nav labels and where the feature lives
- The prototype or screenshots to match
- Disclosure wording (default: "Product concept · Illustrative workflow · Not a released feature")
- Output folder and file naming

## Workflow

```
Launch film:
- [ ] 1. Story: scenario, title, beat count + one caption per beat, outcome line, end-card line
- [ ] 2. Copy engine/ into the project; write products/<product>.js
- [ ] 3. Write films/<id>.js: shell, build(), cams(), render(t)
- [ ] 4. Render stills per beat; fix; repeat
- [ ] 5. Render the MP4; pull frames from it; watch it in real time
- [ ] 6. QA pass against references/qa-checklist.md and references/design-rubric.md
- [ ] 7. Deliver the MP4 and a few lines on what was checked
```

### 1. Story first

Write the words before any pixels:
- **Title:** the customer value, not the mechanism. "From request to reviewable Terraform." beats "Drafts that already pass your policies."
- **Sub:** one line, ≤ ~10 words, naming the stakes.
- **Beats:** choose the count from the real workflow: one beat per distinct step the viewer must see. 2 for a simple feature, 3 is typical, 4–5 for overviews or vision stories. More than 5? Split into two films.
- **Captions:** one per beat, 2–5 words each ("Find every consumer"). Never caption what the screen already shows.
- **Outcome line:** one sentence answering "so what?".
- **End card:** feature name, short line, disclosure. Decide on the concept/disclosure label on purpose; keep it for anything shared outside the team.

Pick a real painful scenario the buyer recognizes (days waiting for a test environment, drift before an audit, a launch blocked in security review). Keep copy calm and factual: no hype, no exclamation marks, no fake urgency.

### 2–3. Build

Read `engine/README.md` for the product and film contracts. Start from `engine/films/new-environment.js` and `engine/products/acme.js`.

### 4–5. Render

```sh
uv run --with playwright python render_films.py <id> --stills 2 7 12 18 24 --stills-dir .qa/<id>
uv run --with playwright python render_films.py <id> --out out/<id>.mp4
ffmpeg -ss 12 -i out/<id>.mp4 -frames:v 1 -vf scale=960:-1 .qa/<id>-mp4-12.png
```

Print `T.beats` (the stills command does) and pick still times at each beat's start, middle and end.

## Rules

### Rendering
- **Never screen-record.** Every frame is `render(t)` at a fixed time, screenshotted by Playwright and encoded by ffmpeg to H.264. Results are deterministic and frame-perfect.
- `render(t)` is pure: it sets every animated style from `t`. No CSS transitions, animations, timers or state carried between frames.
- Render headless only. Never open a visible browser window while rendering or during QA.
- All text is HTML. System ffmpeg builds often lack `drawtext`; don't depend on it.
- Fonts are configurable with system fallbacks. Don't commit licensed font files; point `fonts` at a local, git-ignored path.

### Structure (fixed)
Fade from black → title card → app window with 2–5 numbered caption beats and an eased camera → one outcome line → end card with disclosure → fade to black. Never open on the product and then show the title. Never end abruptly.

### Pacing
- Captions 2–5 words, ≤ ~4 words per second, held at least 2.5 s. Beats ≥ ~5 s, each still one idea.
- Keep the total at or under ~45 s (the engine warns above that). The fixed cards add ~10.4 s to the sum of `beatLens`, so 5 beats leave ~6.9 s each at most.
- Every state change stays visible long enough to register before the next.
- List items arrive in a sensible order (newest first for time-ordered rows), about 0.35 s apart. Faster reads as a flicker.
- Slow down the beat that carries the key point. Hold result moments 1–2 s, but avoid long dead holds on the outcome and end cards.

### Story and copy
- Show, don't tell. The UI explains; text is minimal.
- Lead with customer value, not mechanism.
- Never frame the hero as "the AI made a mistake and we fixed it". Show constraints as inputs or provenance (the policy it was built against, the source it came from), not as a correction.
- Don't let a film become a rebuttal to internal critique. Tell the customer's story.
- No internal jargon on screen ("break-glass", "runbook", "override", "serial"). Use the words a customer would use, including in terminal comments.
- Give the key trust claim its own moment, such as a lock pill reading "Decrypted with your KMS key", so nobody can miss it. When the feature handles sensitive data, make the security claims visible (encryption indicators).
- Each film stands alone: the sidebar shows a realistic product nav with only the relevant item active. Never list other concept names, never "1 of N".

### Looks like the real product
- The app shell must be indistinguishable from the shipping product. Use the real design system tokens and the official icon set and logos, inlined as SVG. Never hand-draw a logo. The bundled logo is a neutral placeholder.
- **Color carries meaning.** Primary action color (from the real design system) for actions, selection and focus. Status colors only for status. Brand colors only in logos and the caption pill. No decorative borders or stat tiles. No yellow banners that read as warnings.
- Data is consistent across beats (names, counts, values) and technically correct. Verify every claim.
- Show checks inside the product UI (for example, a verification plan card) when the action happens in the product. Don't pop up a terminal. Use a terminal only for CLI workflows, and keep its style the same across films.
- Label simulated artifacts quietly ("Example diff · not applied"). The disclosure appears only on the end card.

### Camera
- The camera never crops focal content.
- Avoid orphaned sidebar fragments and empty half-frames. Either include the whole sidebar or frame the content area edge to edge (`fit({x: 240, …})` in the example).
- Text that slides under the caption band fades out (band-fade). Add `data-band-fade` to custom headers that need it.

## QA

Follow `references/qa-checklist.md` and `references/design-rubric.md`. At minimum:
1. Stills at the start, middle and end of every beat, plus the title, outcome and end cards and transitions. Look at every one before showing the film to anyone, and re-check after each change.
2. Frames pulled from the final MP4, at full size and downscaled to 960 px.
3. Review as a skeptical engineer, a security reviewer, a product marketer and a designer. Write down what each would object to and fix it.
4. One real-time watch-through of the MP4. Pacing problems only show up at full speed.

## Parallelizing a film set

- One `films/<id>.js` per film; agents edit only their own file. Shared look lives in `products/<product>.js` and the engine; one owner changes those.
- Give every agent the same brief: product file, story table (title, sub, captions, outcome per film), this skill and both references.
- Each agent renders its own stills into `.qa/<id>/` and its own MP4. Then run one independent review across the whole set for consistency (type scale, colors, caption length, disclosure).

## Troubleshooting

| Symptom | Fix |
|---|---|
| `pageerror` on load | A selector in `cams` or `render` doesn't exist; check `build()`. |
| Wrong or fallback font | Check the `fonts` path is relative to `film.html` and the file exists; `document.fonts.ready` waits for it. |
| Chrome not found | The renderer falls back to Playwright Chromium; run `uv run --with playwright playwright install chromium`. |
| `ffmpeg failed` | Install ffmpeg with libx264 (`brew install ffmpeg`). |
| Image reader can't open stills | Write stills inside the project (`.qa/`), not a system temp folder. |
| Half a sidebar at the frame edge | Widen the camera target to the full sidebar or frame the content area edge to edge. |
| Text half-hidden under the caption | Add `data-band-fade` to that element or move the camera target down. |
| Caption flashes | Beat too short; lengthen `beatLens`. |
