---
name: spec-generator
description: Generate a short V1 spec (a mini-PRD) from an idea, notes, or a conversation -- overview, personas, requirements flow, scope, and considerations on about one page. Use when asked to write a spec, mini-PRD, lightweight PRD, one-pager, or "draft a V1" for a feature, and there isn't (or doesn't need to be) customer evidence behind it. Supports "--think" flag to run thought-partner first.
---

# Skill: Spec Generator

Generate a one-page V1 spec: what we're building, for whom, the core flow, where V1 stops, and what's still unsettled. It uses the same vocabulary as `prd-generator` but drops the evidence requirements and scaffolding.

---

## Input

- **Topic**: The feature, tool, or capability
- **Context** (optional): Notes, a rough idea, a conversation, related docs -- whatever exists

No customer evidence is required. Don't run an evidence threshold check.

If the goal or the primary user is unclear and can't be reasonably inferred, ask once (at most 3 short questions). Otherwise draft immediately and mark gaps as Considerations.

If the user has substantial customer evidence (multiple customers, call notes, research) and wants it reflected, suggest `prd-generator` instead.

If the request is really an engineering design (APIs, schemas, data models, architecture), say so and don't force it into a spec. That belongs in an engineering design doc.

---

## Document Structure

### Canonical Section Order

Use bold inline labels, not `##` headings, so the spec stays compact:

1. **## Draft V1 spec: [Title]**
2. **Overview:** (one paragraph)
3. **Personas** (bulleted)
4. **Requirements** (numbered flow)
5. **Out of Scope:**
6. **Considerations:**

### Optional Sections

Only include when the topic explicitly warrants it:

- **Problem:** -- after Overview. One JTBD line (*When ... I want ... so that ...*) when the problem isn't obvious from the Overview.
- **Future Possibilities:** -- after Out of Scope, or folded into it as a single sentence when short.
- **Measuring Success:** -- after Out of Scope. One or two observable signals, only if the user cares about them.

### Prohibited Sections

Same as `prd-generator`, plus these PRD sections that are too heavy for a spec:

- Background
- Phases & Requirements Table (V1 is the only phase)
- User Research
- Per-requirement Acceptance Criteria blocks
- Open Questions (use "Considerations")
- Executive Summary, Solution Overview, Technical Considerations, Risks & Mitigations, Dependencies, Timeline

---

## Section Rules

### Overview
1-2 sentences, starting with a verb ("Help...", "Let..."). Name the user, the job, and the manual work it removes.

### Personas
2-4 bullets. Format: `**Role:** what they do in this flow.` One line each. Include non-primary actors (vendors, approvers) when they touch the flow.

### Requirements
3-7 numbered steps that walk the core flow in order. Each step is one or two sentences of user-visible or system behavior, using "must" language only where the behavior is a hard requirement.

- **Bold** any states, labels, or outcomes the system must expose (e.g. **met**, **not met**, **can't confirm**). Define the full set of states the first time they appear.
- State when the system asks the user versus infers on its own.
- Cover the unhappy path: at least one step must say what happens when input is missing, unclear, or wrong (in the example, **can't confirm** and asking the coordinator when documents aren't clear).
- The last step should describe what the user ends up with.
- No API specs, schemas, component names, or architecture. Those belong in an engineering design doc.

### Out of Scope
1-3 sentences, not a long list. Say what V1 does not assume, then name the later possibilities that aren't commitments. Keep the reader from over-reading the requirements.

### Considerations
2-5 genuine open questions or trade-offs, written inline as questions in one paragraph. Prefer questions that change the requirements depending on the answer (ownership, edge-case labeling, who sees what first). Don't fabricate them for completeness.

---

## Example

```markdown
## Draft V1 spec: COI compliance checker

**Overview:** Help a property management ops coordinator check whether a vendor's certificate of insurance (COI) meets the insurance requirements in the applicable contract, without comparing the documents by hand.

**Personas**

-   **Ops coordinator:** reviews the result and handles exceptions.
-   **Vendor:** submits a COI and learns what needs fixing.

**Requirements**

1.  Take in the COI and the property's contract insurance requirements.
2.  Identify the vendor, property, and vendor type where possible; ask the coordinator only when the documents aren't clear. Map vendor type to the property's requirement tier.
3.  Check each applicable requirement against the COI, including coverage limits and policy dates. Label each **met**, **not met**, or **can't confirm**.
4.  Show an overall result: **pass** only when all requirements are met; otherwise show the gaps or missing evidence, with optional reasoning for the coordinator. Generate a gap list they can forward to the vendor or broker.

**Out of Scope:** Keep the coordinator's work minimal, but don't assume fully automated vendor submission or email intake. Owner reporting, broker accounts, and automatic COI collection are later possibilities, not V1 commitments.

**Considerations:** Who maintains the property's insurance requirements? What evidence is needed for additional-insured terms that a COI alone can't confirm? Should a missing document be labeled **not met** or **can't confirm**? Who receives the result first?
```

---

## Voice & Style

Same as `prd-generator`:

1. **Plain language** -- no marketing language.
2. **Default state off** -- new toggles or settings default to off unless there's a compelling reason.
3. **Specific over vague** -- name the thing.
4. **Honest about unknowns** -- put them in Considerations rather than guessing in Requirements.
5. **No filler** -- omit optional sections without real content.

Additionally:

6. **Fits on one page** -- aim for under 300 words. If it won't fit, the scope is probably bigger than V1; say so and suggest `prd-generator` or splitting the spec.
7. **Never fabricate** -- don't invent customers, quotes, metrics, or numbers. Don't cite evidence that wasn't provided.

---

## Behavior

1. If `--think` is present, run `thought-partner` on the topic first and wait for the user to choose a direction
2. Gather context from whatever the user has provided
3. Ask clarifying questions only if the goal or primary user can't be inferred (one round, max 3)
4. Generate the spec draft
5. Display it to the user
6. Ask for approval before saving to a file
7. On approval, save to `[topic-slug]-spec-[YYYY-MM-DD].md` in the current directory (or wherever the user specifies)
