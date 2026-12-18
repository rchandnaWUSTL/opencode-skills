# Launch film QA checklist

Every film must pass all of these before it is shown. Reviewers: the film's author (or agent), then an independent review pass.

## 1. Feels like the real product
- Header, org/project navigation, labels, icons, spacing and colors match the shipping product, not an approximation. Build from your real design system tokens and components.
- The feature sits where it would actually live in the product, and only that nav item is active.
- Terminology is the product's real vocabulary.
- No other concept names, no "1 of N" numbering, nothing that implies a set of concepts forms one workflow.

## 2. Customer value is obvious
- The title states the outcome for the customer in plain language.
- The beat count (2–5) matches the real workflow: one beat per distinct step the viewer must see; no padding beats, no two ideas crammed into one. More than 5 means two films.
- Each beat shows one thing the user does or sees, and why it matters.
- The outcome line answers "so what?" for the buyer.
- Someone who has never seen the prototype can say what the feature does after one viewing.
- **The "I need this now" bar:** the scenario is a real, painful situation the buyer recognizes immediately, not a toy demo (a team waiting days for a test environment, drift found right before an audit, a change nobody can explain to a regulator, a launch blocked in security review).
- Name the stakes in the title or problem line without inventing statistics or customer claims.
- Show the before-and-after contrast: the painful way today versus the one moment where the feature removes the pain.
- The hero moment (the frame a viewer would screenshot) is unmistakable and held long enough to land.
- Ask: would the budget holder want this next quarter? If the answer is "nice demo", rework the story.
- **Show, don't tell.** The UI does the explaining. A short title, captions of 2–5 words, one outcome line. Never caption what the screen already makes obvious. If a beat needs a sentence, fix the visuals.
- **Restrained copy.** Plain and factual. No hype words, fear-mongering, exclamation marks or fake urgency.

## 3. Visual and motion quality
- 1920×1080, 60 fps, H.264. No dropped, duplicated or blank frames.
- Motion eases; no bounce, jitter or sudden jumps. The camera never crops focal content.
- No overlapping, clipped, truncated or blurry text; code is legible at 1080p and on a projector.
- Consistent type scale, spacing and color across a film set; captions don't cover key UI.
- Opens on the title (never on the product), ends on the end card plus fade (never abruptly).

## 4. Pacing
- Captions 2–5 words, held at least 2.5 seconds; on-screen reading ≤ about 4 words per second.
- Every state change is visible long enough to register before the next one starts.
- Caption numbers run 01–0N with no gaps, one per beat, and each beat is ≥ ~5 s.
- Total length ≲ 45 s; trim or split anything longer.

## 5. Survives scrutiny
- Data is internally consistent (names, versions, counts, values match across beats).
- Nothing technically wrong (valid code, plausible output, realistic names). Verify every claim.
- Nothing implies real AI calls, live infrastructure, real PRs or release status; simulated artifacts are labeled; the disclosure appears on the end card.
- Security and governance claims are defensible: humans approve, automation can't bypass review.

## 6. Review angles
- Check stills at each beat's start, middle and end, plus the transitions, then frames pulled from the final MP4.
- Look at full size and downscaled to 960 px (projector or thumbnail).
- Watch the whole film once in real time and once at half speed.
- Review as a skeptical engineer, a security reviewer, a product marketer and a product designer.
