# Create a landing page (notes for a future skill)

Working notes from building the MustFix landing page (October 2026), to turn into
`skills/create-landing-page/SKILL.md` later. MustFix is an early-stage B2B security product: it takes a
vulnerability scanner export and narrows 1,360 findings to the 39 that need patching now. Most of this applies to
any early B2B product page.

The owner corrected the page several times. The lessons that came out of those corrections are in **The rules the
owner set** below. Read them first.

---

## The rules the owner set

1. **One audience: the buyer.** Don't write for investors or job candidates on the product page. Remove "why
   we're building this," careers and investor links, and "Invest / Join the team" form options. An investor
   judges the page by how well it sells to a buyer. Recruiting and investor relations belong somewhere else.
2. **The main path is "Try it now."** For a product that can run on a sample, the primary button in the hero and
   the nav runs the real product right away. One click should get the visitor to a result, with no signup. The
   waitlist comes second, after they have seen what it does ("Run it on your full estate →").
3. **Show, don't tell.** Every claim gets a visible artifact. Cut section labels that only name the section.
   Details below.
4. **Much less text.** The first draft had about 1,800 visible words, and the owner said it was hard to read.
   The cut to about 800 was better. Aim for a headline plus at most one short sentence per section, and let
   the visuals carry the rest.
5. **Write like a person.** Run the `humanize-writing` skill over every string.
6. **A landing page, not a research report.** Use the hero's number once, as the hook. Don't echo the demo's
   numbers in later headlines ("Sorting by CVSS would miss 27 of the 39", "Run the engine on a 1,360-finding
   scan", "Get your own 39", "before December 7"); the owner called that research-report-y and "cheugy."
   Section headlines are plain statements a buyer would agree with ("Sorting by CVSS sends you after the wrong
   bugs," "Each step removes what can't hurt you"). The visuals hold the specifics.
7. **Cut anything extra.** Fine print like "No sales calls unless you ask," a "download the sample" link,
   helper text that explains internals ("Without an inventory, every host gets this setting"), notes about the
   sample ("A sample scan from Acme Corp, a made-up company with 64 servers"), and sublines that narrate a
   visual all got removed. If a line needs explaining, delete it.
8. **Light theme only** unless asked otherwise. One designed look beats two half-designed ones.
9. **Use the words buyers use.** "Crown jewel" is security jargon people say out loud, but tools label the field
   **Asset criticality: Critical / High / Medium / Low** (Tenable, Qualys, ServiceNow). Use the vocabulary from
   the buyer's own tools in any UI label.

---

## Inputs to collect first

- **What the product does, in one sentence a buyer would say out loud.** If you can't write it, the page
  won't fix that.
- **The one number that proves it.** For MustFix: "1,360 findings → 39 need patching now." Every strong page in
  the research led with a specific, measured outcome.
- **A runnable sample.** A real input the visitor can process in one click that reproduces the headline number
  exactly. Without one, the main path falls back to a waitlist or a demo booking.
- **Why now.** A deadline, a regulation, a market shift. MustFix had CISA BOD 26-04, in force Dec 7, 2026.
- **Competitors and the wedge.** Do market research before writing copy (see the `thought-partner` skill).
- **What's real.** List the claims you can back: customers, data, tests, prices. Anything not on this
  list stays off the page.

---

## Show, don't tell

Sources: NN/g on layer-cake scanning and headings; Julian Shapiro's landing page guide; Harry Dry (Marketing
Examples); Copyhackers; Evil Martians' study of 100 dev-tool landing pages; Semgrep's reachability challenge.

**Principles**
- **Headings carry the page.** People scan headings in a "layer-cake" pattern (NN/g). A heading has to state the
  takeaway, with the words that carry meaning first.
- **Headlines state the takeaway in plain words.** Not a label ("How it works"), and not a stat dump ("From
  1,360 to 39 in 4 cuts"; the owner rejected those as report-like). Example: "Each step removes what can't hurt
  you." Put numbers in the visual, not the heading.
- **Harry Dry's three tests for every line:**
  - Can I picture it?
  - Could it be proven false?
  - Could only we say it?
- **Say it, then prove it.** Copyhackers: showing without telling gets misread. A plain claim goes in the
  heading and the proof sits right under it: real UI, real data, a working demo.
- **A live, working embed is the strongest proof** for a narrow tool (Evil Martians).
- **Captions say what to notice,** not what the picture is. For example: "The highlighted rows decide each verdict."

**Eyebrow labels ("HOW IT WORKS", "THE PROBLEM", "WHY NOW").** Cut them. They name the section instead of making
a point, they sit right on the scanning path, and no evidence says they help. Keep one only when it adds a fact
the heading lacks, such as a date ("Effective Dec 7, 2026 · 56 days"), a step number, or a data source. "FAQ" can be
a plain H2.

**Claims turned into proof (what MustFix did)**

Final headlines after the owner's "not a research report" note. The visuals stayed the same:
"See it work on a real scan" · "Sorting by CVSS sends you after the wrong bugs" · "A critical that can wait,
and a medium that can't" · "Each step removes what can't hurt you" · "CISA's new patch deadlines depend on
exposure" · "Run it on your full scan." The table below shows the first pass; its number-heavy headlines were
later replaced with these.

| Claim it replaced | What the page shows instead |
|---|---|
| "Severity is not exploitability" plus three stat cards | The actual top 39 by CVSS next to MustFix's 39 as tiles. The 27 high scores that aren't exploitable are struck through, and the 27 findings a CVSS sort misses are red. Headline: "Sorting by CVSS would miss 27 of the 39 that matter." |
| "Two findings from the sample" | Two evidence cards: "A 9.8 that can wait, and a 6.5 that can't." The rows that decide each verdict are highlighted and tagged "why." |
| "Six questions for every finding" plus six icon cards | A clickable funnel: "From 1,360 to 39 in 4 cuts." Clicking a stage shows "−1,122" and the one-line reason those findings dropped. |
| "Why now" plus a paragraph about the directive | "21 of the 39 have a 3-day deadline under CISA BOD 26-04," with a bar for each deadline counting the sample's findings. |
| Trust cards: "Nothing to install," "Your file stays local" | A line under the live result: "Scored in 0.4s · 0 bytes uploaded." |
| Compare table | One FAQ answer. Tables only help when you compete on doing the same job better. |
| "Get early access" closing headline | "Get your own 39." |

---

## What the research says

Most of these figures come from vendors measuring their own customers. Treat them as direction, not proof.

**Conversion basics**
- Median SaaS landing page converts at about 3.8% (Unbounce 2024). The top quartile is several times that.
- Copy at a 5th–7th grade reading level converted at 11.1%, versus 5.3% at a professional reading level
  (Unbounce 2024, correlational). Short words win.
- One CTA converted better than two, and two better than three (Unbounce, 18k pages). Use one primary action
  plus at most one secondary link per section.
- Every extra form field costs conversions. A phone field costs the most. Ask for email only, then ask
  qualifiers after the signup lands.
- A page that loads in 1s converts about 3x better than one that loads in 5s (Portent). Keep the landing
  bundle small and lazy-load anything heavy, such as the demo engine and its data.
- Interactive demos convert about 3x better than static product pages (Navattic 2025). Completion drops past
  about 12 steps (Arcade 2026).

**What security buyers look for and distrust** (Wynter CISO panel on Cynet's homepage; Sophos 2026 vendor-trust
survey; Expert Insights CISO interviews)
- They want to know, above the fold, what it is and who it's for. Vague pages get deleted.
- Clichés kill trust: "cybersecurity made easy," "AI-powered," "single pane of glass," "next-gen."
- They want proof and method: how the result is produced, what data it touches, effort and cost.
- 95% of organizations don't fully trust their security vendors. Verifiable artifacts help most: standards,
  methodology, tests, independent data.
- 61% of B2B buyers prefer a rep-free buying experience (Gartner 2025), and 46% want to try before talking to
  sales. This is why "Try it now" is the main path.
- Data handling is the top trust barrier for any "upload your file" flow. Run it client-side and show it (the
  "0 bytes uploaded" line).

---

## Section blueprint (buyer-only, try-first)

Cut any section you can't fill honestly or show with something real.

1. **Nav.** Logo, 3 anchor links, a "Live demo" text link, and the primary button **"Try it now"**.
2. **Hero.**
   - Eyebrow, only if it carries a fact: the why-now deadline with a live countdown.
   - H1: the measured outcome. Pattern: "Your [input] has [big number]. [Small number] [need action]."
   - Lede: one sentence, at most 20 words.
   - Primary button "Try it now": it scrolls to the try section and runs the sample automatically. Secondary
     link "Upload your own scan." Fine print: "No signup. Runs in your browser."
   - Visual: the real product working. An animated console that sorts real rows into tiers.
3. **Logo strip.** "Works with exports from" plus the input vendors' logos in their official colors (Tenable,
   Qualys, Wiz), with light and dark variants. Showing vendor logos to mean "works with" is normal. **Never use
   government seals or standards bodies' logos** (the CISA seal, FIRST). They imply an endorsement you don't
   have. Use small icons plus the standard's name instead.
4. **Try it.** Directly after the hero. Headline: "Run the real engine on a 1,360-finding scan." Result: the
   tier counts, the top 3 findings with their reason, the "Scored in 0.4s · 0 bytes uploaded" line, export,
   and then the waitlist link.
5. **Problem as proof.** The two actual ranked lists side by side, with the difference highlighted.
6. **Contrast.** Two real items where the old method and yours disagree, with the deciding evidence highlighted.
7. **How it works.** An interactive funnel. Each stage shows how many findings it removed and why.
8. **Why now.** The deadline in the headline, plus a chart of your own sample counted against it.
9. **FAQ.** Each answer starts with yes, no, or a number. It also absorbs the comparison against other tool
   types and the accuracy claim.
10. **Final CTA.** "Get your own [number]," three concrete things they get, and the email form.
11. **Footer.** Live demo and the sample file. No careers, investor links, or disclaimers that add noise.

---

## Waitlist (the second path)

| CTA | Lead quality | Volume | Use when |
|---|---|---|---|
| Book a demo | Highest | Lowest | Enterprise sale, product can't self-serve |
| Self-serve try | High intent | Medium | The product can run on a sample or the user's own file. **Make this primary when you can.** |
| Waitlist | Weak unless qualified | Highest | Pre-launch. Put it after the try result. |

The form has two steps:
1. **Email only.** The button says what they get.
2. **Optional one-tap qualifiers** after signup: role, the tool they use today, volume, regulatory scope. Chips
   beat dropdowns. Buyer questions only.

Show the queue position and a "send to a peer" share link. Skip leaderboards and gamified referrals.

**Backend.** Any store with a public insert-only path works. MustFix uses Convex: a `join` mutation (idempotent
per email, returns position plus a secret token) and a `qualify` mutation that requires the token. Add a
honeypot field. Never expose a public query that returns emails.

---

## Analytics events

Wire a small `track()` shim that forwards to PostHog, Vercel Analytics, or the GTM dataLayer, whichever is loaded:

`landing_view` → `cta_try` (with `where`) → `try_parsed` → `try_scored` → `try_export` → `cta_access` →
`waitlist_submit` → `waitlist_success` → `waitlist_qualify` → `waitlist_share`, plus `faq_open` and `how_stage`.
Capture UTM params and the referrer on signup. The north-star funnel is visit → try_scored → waitlist.

---

## Copy rules

Run the `humanize-writing` skill over every string before shipping. Patterns that came up on this page:

- Headlines tend to turn into fragment pairs ("A 9.8 that can wait. A 6.5 that can't."). Join them into one
  sentence ("A 9.8 that can wait, and a 6.5 that can't").
- Taglines tend to become negation-reveals ("Teams don't need more X. They need Y."). State Y.
- Comparison paragraphs fall into three parallel "A does X but Y" sentences. Cut them, or put them in a FAQ answer.
- Replace "Nothing is a black box" and similar lines with the concrete thing you show.
- Cut any line that narrates what the visitor can already see.
- Spell out acronyms once. Name standards specifically (CISA KEV, SSVC, EPSS).
- Words to avoid: AI-powered, robust, seamless, leverage, unlock, holistic, next-gen, single pane of glass,
  "made easy," "eliminate risk."
- Use your own measured numbers, not borrowed industry claims.

---

## Honesty checklist

These are the claims that nearly shipped unbacked:

- "We're working with a handful of security teams" when there were none yet.
- "Run it open-source." It was an idea, not a decision.
- Customer logos and testimonials: don't invent them. Use your own data as proof until real ones exist.
- Logos of government agencies or standards bodies: they imply endorsement.
- Commercial promises ("free during early access"): confirm with the owner before shipping.
- Sample data: say it's a sample where it's used (the FAQ, the try section).

---

## Engineering notes

- **Keep the demo consistent with the hero.** The first sample run scored 327 findings as patch-now, because
  it applied one exposure setting to every host, while the hero said 39. Make the sample path use the same
  inventory and inputs as the headline run, and check in a script that it reproduces the hero number.
- **The try path has to handle real input, not just the sample.** The first version only knew the sample's
  1,166 CVEs, so a buyer's real scan matched almost nothing. The fix was to shard about 386k CVEs of facts by year
  and number into static files. The browser fetches only the shards its scan needs, so nothing leaves the page.
  It also falls back to the CVSS vector in the scanner export. Test with a synthetic real-world input, not
  only the sample.
- **Generate the page's numbers.** A script extracts a small JSON from the analysis fixture: counts, the two
  ranked lists, the deadline buckets. The page imports it, so the numbers can't drift.
- **Lazy-load the demo engine and data** with dynamic `import()` on first click.
- **"Try it now" runs the sample.** The button dispatches an event, and the try section listens and runs
  immediately. Time the run and show it.
- **Multi-page Vite:** landing at `/index.html`, app at `/app/index.html`, with `build.rollupOptions.input`
  listing both. Use absolute asset paths.
- **Class-name collisions:** a section named `.final` and a funnel stage named `.final` merged into a 300px
  bar. Give styles unique names.
- **Theme:** build on design-system tokens (Material 3 here) so light and dark modes come free. Logos need
  separate light and dark files, swapped by `[data-theme]`.
- **Verify before shipping:**
  - Playwright full-page screenshots in light, dark and mobile
  - a scan for `pageerror` and console errors
  - `scrollWidth - innerWidth === 0`
  - clicking "Try it now" and asserting the result text matches the hero number
- **Respect `prefers-reduced-motion`.**
- **Ship order:** deploy previews while iterating. Promote to production only after the waitlist backend works.
- **Meta and brand assets:** redraw the chosen logo as SVG paths, not text, so it doesn't depend on fonts. Then
  render the PNG icons with Playwright: favicon 32, apple-touch 180 (square, no transparency), 192/512 for the
  manifest, and a 1200×630 OG card with the wordmark and the hero line. OG and Twitter image URLs must be
  absolute or iMessage won't show the card. Previews cache, so test with a fresh link.
- **Cross-page CTAs:** "Try it now" on secondary pages (Coming soon, Security) must link to `/#try`, and the landing
  page must auto-run the sample when it opens with `#try`.
- **Analytics proxy on Vercel:** `/ingest/:path*` does not match trailing-slash paths, and posthog-js posts to
  `/ingest/e/`, so production events silently returned 404. Add `"/ingest/:path*/"` → `https://us.i.posthog.com/:path*/`
  before the catch-all, and check with a curl POST to `/ingest/e/` after deploying.
- **Accept the formats buyers actually export.** CSV wasn't enough: the first real file the owner tried was Wiz
  CLI JSON. Sniff JSON, XML, or CSV and map the common scanners (Wiz CLI, Trivy, Grype, Snyk, Inspector,
  Nessus, Qualys, Nexpose, OpenVAS). DefectDojo's `unittests/scans/` folder is a good free test corpus.

---

## Process notes

- Parallelize with subagents when the owner asks: research, domain and name search, logo prompts, data
  coverage, copy cuts. When two of them would edit the same file, send the new instructions to the agent
  already in that file, or finish one before starting the other.
- Order of operations that worked: research → build → cut text → focus on the buyer → show-don't-tell pass →
  name → logo.

---

## Open items for the real skill

- A starter template: React + Vite, the sections above as components, token-based CSS, a `track()` shim, and a
  Convex waitlist.
- A pre-ship script: screenshots, overflow check, console errors, a humanize grep, an eyebrow-label grep, a
  check that no H2 repeats the hero's demo numbers, and a claims checklist prompt.
- A naming and logo step: domain search (cheap TLDs carry a deliverability cost with security buyers), then an
  image-generation prompt pattern, then an SVG redraw for the favicon and nav.

---

## Later lessons from the owner (same day)

- **Hero:** use the buyer's own words for the pain, then the fix. "You can't patch everything. Patch what's exploitable." came
  straight from the advisor's description of what CISOs worry about. Keep the H1 at two short lines, one sentence per line on
  desktop (`white-space: nowrap` per sentence above 1000px), and the lede at one sentence of about 16 words. Paragraph stacking
  in the hero reads as "terrible."
- **Smoke-test framing:** when the page tests demand, write as if the product exists. Say "how you use MustFix," not "how the
  site is used." No vendor names (Convex, PostHog, Vercel), no "draft" or "demo" labels, no waitlist queue numbers. Disclosures
  stay accurate, just generic.
- **FAQ answers are marketing,** not research. Lead with the buyer outcome ("You get a decision for every finding… so you can
  defend it"), not percentages and methodology. Cut questions that expose internals ("Where does the AI come in?", "Is the
  sample data real?").
- **One hero CTA.** "Try it now" scrolls to the try section and doesn't auto-run anything; the visitor clicks the sample or
  uploads. Put early-access capture inside the results card (the highest-intent moment), plus a text link in the nav. Pricing
  should be an email form ("Get pricing"), not a "coming soon."
- **Device QA:** run Playwright **WebKit** with real device profiles (iPhone SE / 13 mini / 15 / 15 Pro Max, iPad mini / 11th
  gen / Pro 11 / Pro 12.9 in both orientations). On every page, check horizontal overflow, elements wider than the viewport, tap
  targets, and text under 12px, then run the main flow. Animated widgets with fixed heights should start filled, or tablets
  show a blank block.
- **Analytics:** capture bots too (`opt_out_useragent_filter: true`) and split on `$browser_type` in every dashboard insight.
  Headless test browsers are flagged as bots, which also makes them easy to filter.
