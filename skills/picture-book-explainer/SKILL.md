---
name: picture-book-explainer
description: Make a children's-picture-book explainer of a technical concept (a feature, an architecture, an incident) so a PM or other grown-up builds intuition before presenting it. Produces a page-turn HTML book, a print PDF and page PNGs, in painted-paper or blocky art. The default voice is a classic read-aloud picture book; an optional "In This Town" voice (rule hook, exact story numbers, deadpan micro-sentences) is available on request. Use when asked for a picture book, children's book, storybook, "explain it like a kids' book", or "In This Town" explainer.
---

# Skill: Picture Book Explainer

A grown-up reads it in one sitting and comes away with the right picture in their head. The story carries the explanation. The real terms wait on the "Grown-up words" pages at the back.

Reference books, built the way this skill describes: `childrens-books/robos-notebook`, `childrens-books/hyok`, `childrens-books/agents` (each has `index.html` and a PDF).

## What's in this folder

| Path | What it is |
|---|---|
| `template/index.html` | Single-file book: page CSS, print rules, page-turn script, the painted-paper art kit between `ART:START`/`ART:END` markers, and a 13-page sample in the default voice |
| `art/painted-paper.svg` | Default art kit: torn-paper shapes with a paint-texture filter (`#p`). 46 shapes: cast, places, props, icons |
| `art/blocky.svg` | Blocky kit: flat isometric blocks, dark outlines, square-headed figures. Same ids as the painted kit for the core shapes, plus `#cube` and `#slab` building blocks |
| `scripts/set_style.py` | Swaps the art kit in a book and lists any shapes the new kit lacks |
| `scripts/render.py` | Headless render: print PDF plus `page-NN.png` per page. Warns on overflowing pages and broken shape refs |

## Input

- The concept, and the official docs or source material for it
- Who reads it and what they need to come away believing
- Voice: **classic** (default) or **In This Town**
- Art: **painted paper** (default) or **blocky**
- Whether to reuse the example cast below

## Workflow

1. **Check the facts first.** Read the official docs for every mechanism the book will show. Write a short fact list: what it does, what it needs, what it doesn't do, limits and tiers. Mark anything you couldn't verify. The story can't be more accurate than this list.
2. **Pick the metaphor.** It has to match the real system on page one. Terraform builds things, so it's a robot in a workshop, not a librarian. If you find yourself writing a page that says "the library is really a workshop", the metaphor is wrong. Change it and start the outline again.
3. **Outline in parts, in time order.** For example: How things work → What went wrong → The plan → The same trouble again, with the plan in place. One line per page. Check the outline against the rules below before drawing anything.
4. **Copy the template.** `cp -r template/ <book-dir>/`. For blocky art, run `python3 scripts/set_style.py <book-dir>/index.html blocky`. Put book-specific shapes in the second `<defs>` block so a later style swap keeps them.
5. **Write and draw page by page.** Each `<section class="page">` is one picture (an SVG built from `<use href="#shape">`) plus two or three short lines.
6. **Render headless.** Never open a visible browser window.
   ```bash
   uv run --with playwright python scripts/render.py <book-dir>/index.html --pdf <book-dir>/book.pdf --pngs <book-dir>/.qa
   ```
7. **Look at every page image.** Open each PNG and check: text fits one screen, nothing overlaps a face or a label, each character looks the same as last time, the picture shows what the words say.
8. **Iterate with the reader page by page.** When they're confused, don't answer in chat and move on. Change the story so the page explains itself. Then re-render and look again.

## Voices

Both voices share every rule in the next section. Only the sound changes.

### Classic (default)

A real picture book, the kind you read aloud at bedtime. Gentle story voice, past or present tense, simple sentences. Rhythm and repetition carry the idea ("Read, then build. Read, then build."), and a refrain can come back changed at the end. The ending is warm and quiet: the trouble is over, everyone is home, goodnight.

Example page:

> But Robo cannot see.
> So Robo keeps a notebook.
> Every time Robo builds, Robo writes it down.

### In This Town (optional, on request)

Adapted from the "In This Town" short-video format: a whole town lives under one odd rule, a kid narrator is the exception, and the story runs from rule to trouble to twist to payoff. In the videos the rule lands in the first two seconds and stays visible in almost every shot. A book turns those beats into pages:

| Video beat | Book page |
|---|---|
| Rule hook ("In this town, …") | Page 1 text, rule stated in present tense |
| Scale | One page with an exact story number |
| World gags | One or two pages of everyday life under the rule, all picture |
| Named hero, age, one prop | One page: name, age, the single object they carry everywhere |
| The turn ("Then one Tuesday…") | The first page of "What went wrong" |
| Secret / loophole | The mechanism the book is about, shown as an event |
| Payoff | The replay with the plan in place; last line echoes the first |

Style: micro-sentences. Exact numbers. Deadpan, no exclamation marks. Present tense for the rule, past tense for the turn. Literal visual verbs (stamps, drops, locks, reads), never abstract ones (manages, handles, ensures). Parallel rhythm across pages. No town-wide voiceover narration and no horror twist; the payoff is the system working.

Example page:

> In this town, Robo builds every house.
> Robo has no eyes.
> Robo reads one notebook before every brick.

Story numbers ("Robo builds 400 houses a day") are fine in either voice, but label them: a `<div class="note">Story numbers, not real ones.</div>` on the page or a line on the cover. Never present an invented figure as a real one.

Don't use any game-company branding, logos or trademarked names. "Blocky" art is fine.

## Rules for every book

**Sound like a children's book.**
- Short sentences. Two or three lines per page. One idea per page.
- Story pages hold story. No question pages ("What happens when…?"), no bullet lists, no "Grown-ups are asking…" pages, and no jargon. Real terms appear only on the Grown-up words pages.

**Tell it in time order.**
- Use part headers (`.page.part` plus a `.tag` on each page) so the reader always knows where they are.
- Never introduce the solution before the problem.
- Nobody suddenly has something. If the builder has a locked box in Part 3, a page shows where it came from.
- Introduce each character on its own page before they act.

**Explain why through events.**
- Every mechanism a reader might question gets shown happening. Robo can't see, so Robo reads the notebook before building. The helper calls out, so the gate never has to open.
- If you need a correction page ("Actually, the library is a workshop"), the metaphor is wrong. Change it.

**Keep characters straight.**
- Same character, same drawing, every page. A second robot must look clearly different (size, colour, shape).
- Keep characters neutral and inclusive. Refer to them by name rather than by gendered pronoun when you can.
- No animals or extras without a role. A raccoon that wanders through makes readers hunt for a meaning that isn't there.

**Back matter.**
- 2–4 "Grown-up words" pages: a picture-dictionary grid with the icon, the story word, the real term, and one short line. Each page fits one screen (four to six entries).
- No "questions to ask" page in the book. Put those in your reply if the user wants them.

**Facts.**
- Everything the story shows must be true of the real system, or marked on the Grown-up words page as simplified.
- In the final report, list facts you corrected from the user's brief and anything you couldn't verify.

## Art styles

**Painted paper (default).** Torn-paper shapes with soft edges and paper grain, from the `#p` SVG filter. Warm, hand-made, rounded font (Chalkboard SE / Comic Sans fallback). Works out of the box with the template.

**Blocky.** Flat isometric blocks with dark outlines and light from the top left: simple block towns, square-headed figures, bright saturated colours, a pale sky background and a bold rounded sans font. Build new shapes from `#cube` and `#slab`, coloured with the `color` attribute:

```html
<use href="#cube" color="#59c36a" transform="translate(50 -50) scale(.7 1.4)"/>
```

`set_style.py` prints any shape the blocky kit lacks; draw those in the book's own `<defs>` from cubes and slabs.

Both kits use the same ids for the cast and common props, so a book can switch style without editing its pages.

## Example cast (optional)

For a series about HashiCorp Terraform, these characters carry over between books. Reuse them only if they fit the topic.

| Character | Look | Stands for |
|---|---|---|
| Robo | Grey robot, dark visor, red antenna light. Can't see, so keeps the notebook | Terraform |
| The notebook | Small red book | State file |
| Little Builder | Kid, 8, blue hard hat, orange shirt | The customer |
| Mini | Small yellow robot with a blue antenna light, lives at Little Builder's home | Self-hosted HCP Terraform agent |
| The Big Workshop | Red building with a chimney | HCP Terraform |
| The locked box | Blue chest with a gold lock | A storage bucket the customer owns |

Facts behind the cast, checked against developer.hashicorp.com (December 2026): agents need only outbound connectivity to HCP Terraform; the HCP Terraform plan sets how many agents you can run; Terraform Enterprise also supports agents. Recheck before you reuse them.

## Report back

- Paths to `index.html`, the PDF and the page images
- Voice and art style used
- The fact list: corrections to the brief, simplifications, anything unverified
- Pages the reader should look at first, and any open questions
