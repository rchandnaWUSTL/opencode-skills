# Notes for a future market-map-post skill

Notes from writing two posts for The Takeoff (agent sandboxes; the machine image stack) on 2026-11-29. The skill turns a market map from the `market-map` skill into a blog post written to the standard of Sequoia's market-map posts. The research behind it is summarized here so the skill doesn't have to redo it.

## The mistakes that shaped this (don't repeat them)

Every draft was written argument-first and then broken by facts found later. Each fix came from a check that should have come before drafting.

1. **Called a three-year-old category a "new market."** Agent sandboxes date to 2023 (E2B, ChatGPT Code Interpreter). Check the category's age before framing it.
2. **Claimed a gap the clouds already fill.** "Nobody knows which servers run which image." Every EC2, Azure and GCE instance records its source image. Check what the platforms already provide before claiming something is unsolved.
3. **Claimed a problem nobody names, when a standard names it.** "Nobody treats lineage as its own problem." SLSA provenance exists for exactly this. Check standards bodies (OpenSSF, CNCF, IETF) and specs before claiming novelty.
4. **Restated the consensus as the thesis.** "The money is in proving images are safe" was already said by Chainguard's CEO and two RedMonk analysts. Search for existing takes before choosing the argument.
5. **Missed the live debate.** "Sandboxes are dead" (E2B's co-founder, Fly.io, LangChain vs Pydantic) was the argument everyone was having; the first draft ignored it.
6. **Unverified superlatives.** "Packer is the only multi-cloud builder" and "only two products track machine images" were true of the map, not the market (KIWI and Red Hat's image builder also target clouds). Before drafting, list every "only / first / largest / most" claim. Either verify it against the whole market or scope it explicitly ("on this map"). This matters most when the claim favors the author's employer.
6b. **Invented or unverified specifics.** Several Haiku summaries had wrong dates or mixed-up deals (Echo/Minimus date, Conductor "hire" vs acquisition, Ona not closed). Verify every date, deal and quote against a primary source; grep fetched pages for exact quotes.
7. **Didn't ask for the author's own material first.** The author's old internal product plan had the strongest insight (the real competitor was DIY: spreadsheets, email threads, one person's memory), the lineage framing, and the SLSA work, all before we found them the hard way. Ask up front for the author's docs and first-hand stories, mine them for point of view, and strip anything confidential (revenue, customer counts, roadmap, internal names).
8. **Framed the author's known views as surprises.** A former product lead wrote "what surprised me" about things in their own two-year-old plan (the DIY competitor, Azure's builder running on Packer, the hardened-image players). Match section framing to what the author actually knew: an insider gets "What the map shows," and first-hand knowledge goes in as experience, not discovery.
9. **Wrote the author as a follower of experts.** "The leaders agree… I agree with him" made the author sound like someone reporting on leaders. Show authority, don't claim it: state the view in the author's own voice first, back it with first-hand detail, and cite others as corroboration ("Lorenc framed it the same way"). Cut deference ("weigh my view accordingly") once the disclosure is up top.
10. **Passed off vendor claims as consensus.** Every quote behind "the industry agrees" came from companies selling the product. When the consensus comes from vendors, say so, add a verified independent caveat (an analyst, a database gap, a vendor criticizing its own market), and let the author weigh it.
11. **Metaphor and abstraction the scanner misses.** "The image was plumbing," "moving the work earlier," "patched on a published clock," "haven't crossed over," "the whole package" and "trust is what this market sells" all passed `humanize-writing`'s scan. After the scan, read every heading and sentence and ask: does this say what actually happens? Replace vague references ("this," "it," "its approach") with the noun.

## Workflow order (the fix)

1. **Inputs.** Map PNG plus a facts file from `market-map` (company, one-line description, deal and date, source). Today `market-map` only saves PNGs, so its verification is lost; add a `facts.md` output.
2. **Domain research before any argument** (cheap agents, in parallel):
   - Category age and history (first products, dated).
   - What platforms and clouds already provide.
   - Standards and specs in the space.
   - Existing market maps and opinion posts from the last 2–3 years: what they agree on, the live debate, named people to answer.
3. **Choose the argument.** It must be something people are already arguing about, which the research shows isn't consensus, and which survives "doesn't X already do this?" Say what the platforms and standards already cover and point the claim at what's left.
4. **Fact-check** every date, deal, number and quote (Haiku), then spot-check quotes by downloading the page and grepping it.
5. **Draft** to the template below.
5b. **Independent audit before showing the user:** a fresh agent (Opus) gets only the post and the map and lists every factual claim, including the author's connecting sentences. It checks each one against its link and hunts for counterexamples to every general claim. Fix what it finds before the user sees the draft.
6. **Humanize:** run `humanize-writing`'s scan with `--doc`, then a manual pass for metaphors, restating kickers and wrap-ups.
7. **Disclosure** for any tie to a company on the map, plus employer review if the author works for one.

## Template (Sequoia structure, Jaya Gupta moves, solo voice)

Sequoia's two map posts ("Generative AI: A Creative New World," 2022; "Generative AI's Act Two," 2023) run about 2,600 words. The map sits 17–30% in. Jaya Gupta (Foundation Capital) adds market sizing and a named counterpart.

1. **Title and subtitle.** The subtitle states the argument in one or two sentences.
2. **Disclosure and credibility,** if the author has a tie (first person, early).
3. **Hook.** A plain contrast or a real first-hand story (the sticky-note customer beat any number).
4. **Name the existing view and the person behind it, then say where it stops.** This is the arguable claim.
5. **History in dated waves.** Name the frame. Include consolidation if relevant.
6. **Market map.** One plain sentence ("Below is my map…") plus how it's organized; no caption.
7. **Walkthrough by layer** with bold run-in labels. First mention: "X, which builds Y" plus a verified number. After that, the bare name.
8. **"What the map shows":** 3–5 bold-led claims, counts taken from the map. Use "What surprised me" only for things that were actually new to the author.
9. **The hard problem:** a labeled hypothetical scenario, the named views and where each stops, then where the gap is. Flag the author's bias here.
10. **Parting thoughts:** one prediction (no restating), an invitation to readers, "if I missed you, tell me," and "this map is a living document."

## Style rules (measured from the full text of Sequoia's posts)

- Sentences average 17–21 words; follow long sentences with short ones. Paragraphs run about 50 words.
- No emoji. Use bold for run-in labels and claims, italics for coined terms.
- Name companies in prose; most companies only appear on the map.
- Hard numbers as evidence, each verified. One contrast that sizes the market (Gupta: "$35 billion" vs "$1.1 trillion"; ours: IBM's $6.4B for HashiCorp vs Google's $32B for Wiz).
- Voice: Sequoia and Gupta both use the firm "we". A solo newsletter uses "I", consistently across posts.
- Headings: sentence case, claim-style where possible (Gupta).
- Never: invented specifics, cute metaphors, restating kickers, "new market" without checking age.

## What makes posts travel (thin evidence: 5 posts, HN points, one tweet, press pickup)

- A claim people can argue with, in plain English, beats a big number (Sequoia 2023's "value problem" vs a16z's "$3 trillion").
- A short, repeatable frame ("Act 1 / Act 2", "context graphs"). Naming alone isn't enough (Act o1 flopped).
- Timing to a moment when people are already arguing.
- Admitting what you got wrong, for a second edition.
- Visuals: 4–6 per post. The map, a diagram of the post's own frame, and 1–3 data charts that carry the skeptical claim.

## Open items

- Add `facts.md` output to `market-map`.
- `market-map` highlights the subject company and uses its brand colors. For a post whose author is affiliated with that company, render a neutral version (no `isSubject` highlight, neutral palette) so the map doesn't read as promotion.
- Decide length: drafts landed at 1,300–1,500 words against Sequoia's ~2,600; the gap is evidence (charts, data), not padding.
