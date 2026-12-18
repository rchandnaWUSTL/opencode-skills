# Design review rubric: design system fidelity

Apply this to every prototype screen and every film frame. The reference is your product's real design system and the shipping UI. (For example, a team using HashiCorp's Helios/HDS would compare against HDS components and tokens as used in the product.)

## Color carries meaning
- The action color is the design system's primary action color. Use it for primary buttons, checkboxes, radios, toggles, selected rows and cards, the current step, links and focus. Never for decorative borders on static content.
- Status colors follow the design system: success green, warning amber, critical red, neutral gray. Yellow or amber backgrounds only for real warnings; an informational banner in yellow reads as a problem.
- Brand colors appear only in official logos and brand chrome (in films: the caption step pill). Never as action color, fills or banners.

## Hierarchy and emphasis
- One primary action per view; others use secondary or tertiary styles.
- Static facts are neutral: key-value rows or plain tables, not bordered stat tiles or boxes inside boxes.
- At most one emphasized element per card. Remove duplicate information.
- Spacing and type scale match the product: page header, section headings, body, helper text.

## Components
- Badges use the system's colors and sizes with short labels ("Revoked", "Passed", "Drifted").
- Buttons, inputs, tabs, alerts, tables and code blocks look like their real counterparts.
- Icons are the official icon set, inlined as SVG, at consistent sizes. Product logos are official marks, never redrawn.
- Alerts only for things that need attention; informational notes use helper text.

## Copy
- Sentence case, plain words, no jargon stacks.
- Labels as nouns, actions as verbs. No redundant labels. Readable units and values.
- Simulated labeling stays clear but quiet.

## Layout
- Content aligns to a consistent grid; no orphaned or empty half-columns; no truncated important text.
- Long IDs are muted and truncated sensibly.

## Process
1. Screenshot every state.
2. Compare side by side with similar real product screens; list concrete issues per screen.
3. Fix and re-check screenshots.
4. Re-render the affected films and check frames.
