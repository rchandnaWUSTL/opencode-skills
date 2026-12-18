# opencode-skills

A collection of [OpenCode](https://opencode.ai) skills for PMs and technical folks who build demos and presentations.

## Skills

| Skill | What it does |
|---|---|
| [`terminal-demo`](./skills/terminal-demo/SKILL.md) | Create polished terminal/CLI demo recordings as mp4 or gif |
| [`thought-partner`](./skills/thought-partner/SKILL.md) | Structured product thinking framework -- JTBD, friction diagnosis, SCAMPER -- before committing to a solution |
| [`prd-generator`](./skills/prd-generator/SKILL.md) | Generate a Product Requirements Document from customer evidence and context |
| [`spec-generator`](./skills/spec-generator/SKILL.md) | Generate a one-page V1 spec (mini-PRD) -- overview, personas, requirements flow, scope, considerations -- without needing customer evidence |
| [`prfaq-generator`](./skills/prfaq-generator/SKILL.md) | Generate a working-backwards PRFAQ -- press release plus external and internal FAQs -- from a PRD or raw evidence |
| [`create-presentation`](./skills/create-presentation/SKILL.md) | Build an editable HashiCorp presentation (pptx) with a Helios-inspired layout kit and reproducible Python script |
| [`humanize-writing`](./skills/humanize-writing/SKILL.md) | Remove AI-writing tells from prose and UI copy so text reads like a person wrote it |
| [`learn-by-building`](./skills/learn-by-building/SKILL.md) | Turn "I want to learn X" into a lean project where the AI teaches and quizzes instead of doing the work, and scaffold a repo that runs each 30-minute session (includes `templates/` and `references/`, so install the whole folder) |
| [`market-map`](./skills/market-map/SKILL.md) | Build a verified, VC-style market map PNG of any company's space: layered bands of logo tiles in the subject's brand colors, with a per-company M&A check (includes `scripts/` and `templates/`, so install the whole folder) |
| [`launch-film`](./skills/launch-film/SKILL.md) | Render keynote-style 1080p/60fps launch films of product concepts frame by frame from HTML: realistic app shell, three captioned beats, eased camera, and a QA checklist (includes `engine/` and `references/`, so install the whole folder) |
| [`picture-book-explainer`](./skills/picture-book-explainer/SKILL.md) | Turn a technical concept into a children's picture book (page-turn HTML, PDF, page PNGs) so you get the intuition before presenting it. Classic read-aloud voice by default, optional "In This Town" voice, painted-paper or blocky art (includes `template/`, `art/` and `scripts/`, so install the whole folder) |

---

## Install

### Create HashiCorp presentations

Install the complete skill, including its reusable Helios layout kit, with the [skills CLI](https://github.com/vercel-labs/skills) (requires Node.js):

```bash
npx skills add rchandnaWUSTL/opencode-skills --skill create-presentation --global
```

Choose your coding agent when prompted, then start a new session and try:

```text
Use the create-presentation skill to make a short, self-contained deck about [topic].
Audience: [who]. Include [key points]. Make it editable, render it, and check every slide.
```

The skill generates a PowerPoint and a reproducible Python build script. You provide the source material and review the facts and design before sharing. It requires Python, `python-pptx`, and Pillow; LibreOffice and Poppler enable slide rendering for visual review. HashiCorp Sans is optional and is not embedded in the presentation.

To install manually, copy the **entire** [`skills/create-presentation`](./skills/create-presentation) directory, including `reference/`, into your agent's skills directory. Copying `SKILL.md` alone leaves out the layout kit. For OpenCode, use `~/.config/opencode/skills/create-presentation/` and start a new session.

### Launch films

Install the whole skill, including its render engine and QA references:

```bash
npx skills add rchandnaWUSTL/opencode-skills --skill launch-film --global
```

Then try:

```text
Use the launch-film skill to make a 30-second film of [feature] in [product].
The customer problem is [scenario]. Match our real design system and nav.
```

It requires Python with [`uv`](https://docs.astral.sh/uv/), ffmpeg, and Google Chrome or Playwright's Chromium. Fonts and logos are not bundled: point the product file at your own font files and inline your official logo SVG.

To install manually, copy the **entire** [`skills/launch-film`](./skills/launch-film) directory, including `engine/` and `references/`, into your agent's skills directory (for OpenCode, `~/.config/opencode/skills/launch-film/`).

### Picture-book explainers

```bash
npx skills add rchandnaWUSTL/opencode-skills --skill picture-book-explainer --global
```

Then try:

```text
Use the picture-book-explainer skill to explain [feature] as a picture book.
Here are the docs: [links]. I'm presenting it to [audience] next week.
```

It requires Python with [`uv`](https://docs.astral.sh/uv/) and Google Chrome or Playwright's Chromium for the headless render. To install manually, copy the **entire** [`skills/picture-book-explainer`](./skills/picture-book-explainer) directory into your agent's skills directory (for OpenCode, `~/.config/opencode/skills/picture-book-explainer/`).

### One skill at a time

```bash
npx skills add rchandnaWUSTL/opencode-skills@terminal-demo -g
```

### Manually (no CLI needed)

1. Create the skills directory if it doesn't exist:
   ```bash
   mkdir -p ~/.config/opencode/skills/terminal-demo
   ```

2. Copy the skill file:
   ```bash
   curl -fsSL https://raw.githubusercontent.com/rchandnaWUSTL/opencode-skills/main/skills/terminal-demo/SKILL.md \
     -o ~/.config/opencode/skills/terminal-demo/SKILL.md
   ```

3. Restart OpenCode.

---

## Usage

Once installed, OpenCode will automatically load the skill when relevant. You can also trigger it explicitly:

```
Make a terminal demo showing how to search and filter workspaces
```

Or load it manually in any session:

```
/skill terminal-demo
```

---

## What the `terminal-demo` skill does

Gives OpenCode a complete playbook for creating professional terminal recordings:

- Formats API output as clean tables instead of raw JSON
- Applies a consistent color system (purple headers, green commands, teal success)
- Times each line to reading speed so demos feel natural
- Uses JetBrains Mono at 20px -- survives h264 compression
- Produces a `.cast` -> `.gif` -> `.mp4` pipeline using `agg` and `ffmpeg`
- Keeps demos under 90 seconds for presentation embeds

---

## Requirements

To run the full pipeline you'll need:

- [`agg`](https://github.com/asciinema/agg) -- converts asciinema casts to gif
- [`ffmpeg`](https://ffmpeg.org) -- converts gif to mp4
- [`JetBrains Mono`](https://www.jetbrains.com/legalforms/fonts/) -- font for rendering
- [`python-pptx`](https://python-pptx.readthedocs.io/) -- for `create-presentation`

Install on macOS:
```bash
brew install agg ffmpeg
```

---

## Contributing

PRs welcome. Each skill lives in `skills/<name>/SKILL.md`.
