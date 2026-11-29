#!/usr/bin/env python3
"""Scan text for AI-writing tells and rhythm uniformity.

Usage:
    python3 scan.py FILE [FILE ...]
    cat draft.md | python3 scan.py -
    python3 scan.py --json FILE      # machine-readable, one object per input
    python3 scan.py --doc PRD.md     # PRD/spec mode: bold-label bullets and
                                     # "Phase 1: ..." headers don't count

Reports, per input:
  - a length-adjusted summary: tells per 1,000 words against human and AI
    reference ranges
  - word count, em dashes per 1,000 words
  - sentence length mean / spread (low spread = uniform, machine-like rhythm)
  - repeated sentence openers
  - every pattern hit, grouped by category, with line numbers
  - frequency notes: words that are fine once but a tell on repeat

Run it before and after a humanize pass and compare. Hits are prompts to
look, not verdicts: one hit is style, a cluster is a diagnosis.
Stdlib only.
"""

import json
import re
import statistics
import sys
from collections import Counter

# (category, label, regex). Case-insensitive except "formatting", matched per line.
# Use (?-i:...) inside a pattern for a case-sensitive part.
PATTERNS = [
    # Constructions
    ("construction", "negation-reveal", r"\b(it'?s|this is|that'?s|is) not (just |only |merely |about )?[^.?!]{1,60}[,.;:—-]+\s*(it'?s|but|this is)\b"),
    ("construction", "not just / not only", r"\b(not (just|only|merely)|more than just|isn'?t just|aren'?t just)\b"),
    ("construction", "rather-than correction", r"\brather than\b"),
    ("construction", "copula avoidance", r"\b(serves as|stands as|acts as a|functions as|boasts|marks a)\b"),
    ("construction", "hollow -ing tail", r",\s+(highlighting|underscoring|emphasizing|showcasing|ensuring|fostering|reflecting|demonstrating|illustrating|signaling|cementing|solidifying|paving)\b"),
    ("construction", "significance flourish", r"\b(it'?s (important|worth|crucial) (to note|noting)|crucially|a testament to|what'?s (remarkable|notable|interesting) is|plays? a (pivotal|crucial|vital|key) role|setting the stage|key turning point|enduring legacy)\b"),
    ("construction", "register announcement", r"\b(to be honest|honest caveat|let me be (direct|clear)|here'?s the thing|fair question|the short answer|the truth is|the reality is|the uncomfortable truth)\b"),
    ("construction", "hedging filler", r"\b(generally speaking|to some extent|in many ways|it could be argued|arguably)\b"),
    ("construction", "phantom attribution", r"\b(experts (say|argue|agree|believe|suggest)|studies (show|suggest|have shown)|research (shows|suggests)|industry (reports|observers)|observers (have )?(noted|cited)|critics (argue|say)|many (believe|argue)|widely regarded as)\b"),
    ("construction", "signposting", r"\b(let'?s (dive|delve|take a look|explore|break)|here'?s (what you need to know|why|how)|in this (post|article|guide),? (we|i)'?ll|without further ado)\b"),
    ("construction", "wrap-up", r"^\s*(in (summary|conclusion|short)|to (sum up|summarize|wrap up)|overall|ultimately|all in all)\b"),
    ("construction", "stock challenges/outlook", r"\b(despite (its|their|these) [^.]{0,40}(faces|face|challenges)|future outlook|looking ahead|remains to be seen)\b"),
    ("construction", "faux-insight setup", r"\b(what (most|many) people (get wrong|miss|don'?t (realize|know|see))|here'?s what (nobody|no one) (tells|told) you|the part (most people|everyone|nobody) (skips?|miss(es)?)|this is the part (most|everyone|nobody))\b"),
    ("construction", "colon reveal", r"(?:^|[.!?]\s+)(?-i:(?:The|My|Our|One|Your) [a-z][^:\n.!?]{0,40}):\s+(?-i:[a-z])"),
    # Short lead-in + colon + lowercase payoff ("Big news: today we..."), skipping real labels.
    ("construction", "colon reveal", r"(?:^|[.!?]\s+)(?!(?-i:(?:Note|Warning|Tip|Example|Update|Edit|Caveat|Context|Summary|Status|Result|Results|Usage|Step|Fix|Cause|Why|How|Pros|Cons|Input|Output|Source|Sources|Next|Q|A))\s*:)(?-i:[A-Z][a-z]+(?: [a-z]+){1,3}):\s+(?-i:[a-z])"),
    ("construction", "anaphora list", r"(?:^|[.!?]\s+)(no more|no|not|zero|never) [^.!?\n]{1,80}\.\s+\1 [^.!?\n]{1,80}\."),
    # "Not a little faster. Noticeably faster." A short negation, then a short correction.
    ("construction", "negation pair", r"(?:^|[.!?]\s+)not (?:a |an |the |just |only )?[^.!?\n]{1,25}\.\s+(?-i:[A-Z])[a-z]+(?: [^.!?\n]{1,20})?\."),
    ("construction", "deflating closer", r"(?:^|[.!?]\s+)(?:and )?that'?s (?:it|all)[.!]"),
    ("construction", "repeated-word triplet", r"\b([a-z]{4,})\b[^,.;\n]{1,30},\s+\1\b[^,.;\n]{1,30},?\s+(?:and |or )?\1\b"),
    # The most common Claude tic left in Opus 5.5 (Arize, 2026-09-29): announcing that something matters.
    ("construction", "salience flag", r"(?:^|[.!?:]\s+)(?:and )?(?:this|that|which|it|here'?s why (?:this|it)) (?:really |actually |genuinely )?(?:matters|is (?:what matters|the (?:key|crux|point|real (?:point|issue|win))|(?:important|key|crucial|critical|significant)))\b"),
    ("construction", "metadiscourse", r"\b(matters more than (it|you'?d) (sounds?|think)|the key (point|takeaway|insight) (is|here)|as you can see|this distinction matters|that last (part|point|bit|line)|in other words)\b"),
    ("construction", "rhetorical setup", r"(\bwhat if i told you\b|\bthink about it[:.]|\bplot twist\b|\bguess what\b|(?:^|[.!?]\s+)(why|the result|the catch|the answer|the problem|so what|the twist)\?\s+\S)"),
    ("construction", "negative listing", r"\bnot an? [^.!?\n]{1,40}\.\s+not an? [^.!?\n]{1,40}\."),
    ("construction", "dramatic fragmentation", r"(\bthat'?s it\. that'?s\b|(?-i:\.\s+And [^.!?\n]{1,40}\.\s+And\b))"),
    ("construction", "empty phrase", r"\b(at the end of the day|when it comes to|at its core|in today'?s (world|landscape)|in the (age|era) of|going forward|it goes without saying)\b"),
    # Chatbot residue
    ("residue", "placeholder", r"\[(?:your|insert|recipient|company|name|date|first name|link)\b[^\]\n]{0,25}\]"),
    ("residue", "chatbot residue", r"\b(certainly!|great question|i hope this (helps|email finds you)|let me know if|feel free to|don'?t hesitate to|as an ai (?:language model|assistant|model)|based on (the )?available information|while specific details are limited|happy to help)\b"),
    # Vocabulary
    ("vocabulary", "AI-era word", r"\b(delve[sd]?|delving|tapestry|robust|seamless(ly)?|leverag(e|es|ed|ing)|streamline[sd]?|underscor(e|es|ed|ing)|pivotal|crucial|foster(s|ed|ing)?|comprehensive|landscape|empower(s|ed|ing)?|elevate[sd]?|meticulous(ly)?|realm|garner(s|ed)?|showcas(e|es|ed|ing)|testament|intricate|multifaceted|nuanced|holistic|enhanc(e|es|ed|ing)|align(s)? with|navigat(e|ing) the|ever-evolving|game-?changer|cutting-edge|unparalleled|utiliz(e|es|ed|ing)|facilitat(e|es|ed|ing)|paradigm shift|beacon|paramount|transformative|embark(s|ed|ing)?|supercharg(e|es|ed|ing))\b"),
    ("vocabulary", "brochure tone", r"\b(nestled|vibrant|in the heart of|renowned|bustling|breathtaking|rich (history|heritage|tapestry)|commitment to|diverse array|world-class|state-of-the-art)\b"),
    ("vocabulary", "puffery", r"\b(significantly|dramatically|greatly|vastly|remarkabl[ey]|incredibl[ey]|truly) (improv|increas|reduc|enhanc|boost|better|faster|easier)"),
    ("vocabulary", "hype phrase", r"\b(this is huge|this changes everything|game changer|big news|exciting news|huge shout-?out|(thrilled|excited|proud) to (announce|share|introduce)|feel the difference|just got (an upgrade|better|faster|easier)|what (this|that) means for you|stay tuned|let'?s go)\b"),
    # Social-post furniture. Its own category so chat mode (which ignores formatting) still sees it.
    ("social", "arrow bullet", r"^\s*(→|➡️?|👉|✅|🔥|🚀)\s*\S"),
    ("social", "hashtag block", r"(?:^|\s)(#[A-Za-z]\w+\s*){3,}$"),
    ("social", "trailing emoji", r"\S\s*[\U0001F300-\U0001FAFF⚡✨🚀]\s*$"),
    # Formatting
    ("formatting", "em dash", r"—|\s--\s"),
    ("formatting", "emoji lead", r"^\s*([-*]\s*)?[\U0001F300-\U0001FAFF☀-➿]"),
    ("formatting", "emoji header", r"^#{1,6}\s+[^\n]*[\U0001F300-\U0001FAFF☀-➿]"),
    ("formatting", "bold-label bullet", r"^\s*([-*]|\d+\.)\s+\*\*[^*]{1,60}\*\*"),
    ("formatting", "colon-subtitle header", r"^#{1,6}\s+[^:\n]+:\s+\S"),
    ("formatting", "title-case header", r"^#{1,6}\s+([A-Z][a-z]+\s+){2,}[A-Z][a-z]+\s*$"),
]

# Words that are fine once and a tell on repeat. Detection is frequency, not presence.
FREQUENCY = [
    # (label, regex, min count, min per 1k words)
    ("often-empty adverb", r"\b(just|literally|honestly|simply|actually|truly|fundamentally|inherently|inevitably|importantly)\b", 3, 15.0),
    # Verdict intensifiers: the third most common Opus 5.5 tic family (Arize).
    ("verdict intensifier", r"\b(genuinely|absolutely|incredibly|remarkably|deeply|hugely|massively|really) (good|great|useful|important|helpful|clean|solid|elegant|impressive|valuable|different|matters)\b", 2, 0.0),
    ("register tic", r"\b(land(s|ed|ing)?|ship(s|ped|ping)?|surfac(e|es|ed|ing)|unlock(s|ed|ing)?|unpack(s|ed|ing)?|double-click|lean(s|ed|ing)? into|crisp|north star|the ask)\b", 3, 0.0),
]

COMPILED = [(c, l, re.compile(p, re.IGNORECASE if c != "formatting" else 0)) for c, l, p in PATTERNS]
FREQ_COMPILED = [(l, re.compile(p, re.IGNORECASE), n, d) for l, p, n, d in FREQUENCY]
CATEGORIES = ("residue", "construction", "vocabulary", "social", "formatting")

FENCE = re.compile(r"^\s*(```|~~~)")


def strip_code(lines):
    """Blank out fenced code blocks and inline code so they don't count."""
    out, in_fence = [], False
    for line in lines:
        if FENCE.match(line):
            in_fence = not in_fence
            out.append("")
            continue
        out.append("" if in_fence else re.sub(r"`[^`]*`", "", line))
    return out


def sentences(text):
    text = re.sub(r"^\s*\|.*$", "", text, flags=re.MULTILINE)  # table rows aren't sentences
    text = re.sub(r"^\s*([-*#>]+|\d+\.)\s*", "", text, flags=re.MULTILINE)
    parts = re.split(r"(?<=[.!?])\s+|\n{2,}", text)
    return [p.strip() for p in parts if len(p.split()) >= 3]


# Standard structure in PRDs, specs and runbooks ("- **Owner:** ...", "## Phase 1: MVP").
# Skipped with --doc; in a blog post or announcement they still count.
DOC_STRUCTURE = {"bold-label bullet", "colon-subtitle header"}

# Tells per 1,000 words (formatting and em dashes excluded), measured on the HAP-E
# corpus (academic, news and blog texts, 200+ words): human median 0.0, 90th
# percentile 4.5; GPT-4o / GPT-4o-mini / Llama 3 70B median 9.4.
HUMAN_P90, AI_MEDIAN = 4.5, 9.4


def density_band(per_1k):
    if per_1k <= HUMAN_P90:
        return "in the normal range for human writing"
    if per_1k < AI_MEDIAN:
        return "above most human writing; worth a pass"
    return "at or above typical AI writing; do a full pass"


def analyze(raw, doc=False):
    """Return a dict describing the tells in raw text. Used by the CLI and by hooks.

    doc=True skips DOC_STRUCTURE patterns that are normal in PRDs and specs."""
    lines = strip_code(raw.splitlines())
    text = "\n".join(lines)
    words = len(re.findall(r"\b\w[\w'-]*\b", text))
    result = {"words": words, "em_dashes": 0, "em_dashes_per_1k": 0.0, "sentences": 0,
              "length_mean": None, "length_sd": None, "cv": None,
              "repeated_openers": [], "hits": [], "frequency": [], "notes": []}
    if words == 0:
        return result

    dashes = len(re.findall(r"—|\s--\s", text))
    result["em_dashes"] = dashes
    result["em_dashes_per_1k"] = round(dashes * 1000 / words, 1)

    sents = sentences(text)
    lens = [len(s.split()) for s in sents]
    result["sentences"] = len(lens)
    if len(lens) >= 4:
        mean = statistics.mean(lens)
        sd = statistics.pstdev(lens)
        result["length_mean"] = round(mean, 1)
        result["length_sd"] = round(sd, 1)
        result["cv"] = round(sd / mean, 2) if mean else 0

    openers = Counter(s.split()[0].lower().strip("\"'*") for s in sents)
    result["repeated_openers"] = [
        {"word": w, "count": n} for w, n in openers.most_common(5)
        if n >= 3 and n / max(len(sents), 1) >= 0.15
    ]

    for i, line in enumerate(lines, 1):
        for cat, label, rx in COMPILED:
            if doc and label in DOC_STRUCTURE:
                continue
            for m in rx.finditer(line):
                result["hits"].append({"category": cat, "label": label, "line": i,
                                       "col": m.start(), "match": m.group(0).strip()})

    for label, rx, min_n, min_density in FREQ_COMPILED:
        found = [(i, m.group(0)) for i, line in enumerate(lines, 1) for m in rx.finditer(line)]
        density = len(found) * 1000 / words
        if len(found) >= min_n and density >= min_density:
            counts = Counter(w.lower() for _, w in found)
            result["frequency"].append({"label": label, "count": len(found),
                                        "per_1k": round(density, 1),
                                        "words": dict(counts.most_common()),
                                        "lines": sorted({i for i, _ in found})})

    words_hit = Counter(h["match"].lower() for h in result["hits"] if h["label"] == "AI-era word")
    if len(words_hit) >= 3 or any(n >= 2 for n in words_hit.values()):
        result["notes"].append("AI-era vocabulary is clustering; one word is noise, several is a tell")
    if result["cv"] is not None and result["cv"] < 0.4:
        result["notes"].append("uniform sentence rhythm; vary sentence length")

    # Length-adjusted summary, so a 10,000-word PRD isn't judged by raw hit count.
    tells = sum(1 for h in result["hits"] if h["category"] != "formatting")
    tells += sum(f["count"] for f in result["frequency"])
    result["tells_per_1k"] = round(tells * 1000 / words, 1)
    result["summary"] = density_band(result["tells_per_1k"])
    return result


def report(name, r):
    print(f"=== {name} ===")
    if r["words"] == 0:
        print("  (no prose)\n")
        return
    print(f"  summary: {r['tells_per_1k']} tells per 1k words, {r['summary']}"
          f" (human writing: median 0, 90th pct {HUMAN_P90}; AI median {AI_MEDIAN})")
    print(f"  words: {r['words']}   em dashes: {r['em_dashes']} ({r['em_dashes_per_1k']:.1f} per 1k words)")
    if r["cv"] is not None:
        flag = "  <- uniform rhythm, vary it" if r["cv"] < 0.4 else ""
        print(f"  sentences: {r['sentences']}   length mean {r['length_mean']}, sd {r['length_sd']}, spread (cv) {r['cv']:.2f}{flag}")
    if r["repeated_openers"]:
        print("  repeated openers: " + ", ".join(f"'{o['word']}' x{o['count']}" for o in r["repeated_openers"]))

    hits = r["hits"]
    print(f"  pattern hits: {len(hits)} ({len(hits) * 1000 / r['words']:.1f} per 1k words)")
    by_label = Counter((h["category"], h["label"]) for h in hits)
    for cat in CATEGORIES:
        group = [h for h in hits if h["category"] == cat]
        if not group:
            continue
        print(f"  [{cat}]")
        for (c, label), n in sorted(by_label.items(), key=lambda kv: -kv[1]):
            if c != cat:
                continue
            where = [f"L{h['line']}:{h['match']!r}" for h in group if h["label"] == label][:6]
            more = f" (+{n - 6} more)" if n > 6 else ""
            print(f"    {label} x{n}: " + ", ".join(where) + more)
    if r["frequency"]:
        print("  [frequency]")
        for f in r["frequency"]:
            ws = ", ".join(f"{w} x{n}" for w, n in f["words"].items())
            print(f"    {f['label']} x{f['count']} ({f['per_1k']} per 1k): {ws}")
    for note in r["notes"]:
        print(f"  note: {note}")
    print()


def main(argv):
    as_json = "--json" in argv
    doc = "--doc" in argv
    paths = [a for a in argv if a not in ("--json", "--doc")]
    if not paths:
        print(__doc__)
        return 2
    results = []
    for path in paths:
        if path == "-":
            name, raw = "stdin", sys.stdin.read()
        else:
            with open(path, encoding="utf-8") as f:
                name, raw = path, f.read()
        r = analyze(raw, doc=doc)
        if as_json:
            results.append({"name": name, **r})
        else:
            report(name, r)
    if as_json:
        print(json.dumps(results if len(results) > 1 else results[0], indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
