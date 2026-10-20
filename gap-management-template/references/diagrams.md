# Exhibit diagrams (nexus-style, `assets/css/gap-diagram.css`)

The reference style (the user's "nexus domain model" sheet) is a single landscape page that a manager can read without the text: a thin GAP-blue top bar, a blue title that states the conclusion, a grey subtitle that says how to read it, two ruled panels with small uppercase colored labels, plain-language notes under each panel, and a footer line ("Program · Specification" left, a caveat right). Improve on it by keeping every label short, putting the explanation in notes, and making the human approval step visible.

Diagram files are fragments: the inner HTML of a 1280px `.canvas`. Render with `build.py` (PNG at 2×). Use `{{LOGO}}` for the logo image source and the arrow shortcode `[[arrow|label above|label below|classes]]` (classes: `short`/`long`, colour `amber`/`green`/`gray`; default blue).

## Anatomy
```html
<div class="head">
  <div><h1>Conclusion as the title</h1><div class="sub">How to read this picture.</div></div>
  <div class="meta"><img src="{{LOGO}}">Program · Team<br>Specification</div>
</div>
<div class="panel green">  <!-- panel | panel green | panel amber | panel plain -->
  <div class="label">Uppercase label — what this panel shows</div>
  … content …
  <div class="note">The sentence that matters, with a <b>bold phrase</b>.</div>
  <div class="note muted">Secondary detail.</div>
</div>
<div class="foot"><span>Program · Specification</span><span>Caveat (illustrative)</span></div>
```

## Building blocks
| Block | Markup | Meaning |
|---|---|---|
| Box | `<div class="box [blue|green|amber|red|navy|dashed]"><div class="k">KICKER</div><div class="t">Title</div><div class="d">detail</div></div>` | a thing, step or system |
| Gate | `<div class="gate"><div class="t">Person approves</div><div class="d">what</div></div>` | human approval / checkpoint (amber) |
| Chip | `<span class="chip ok|partial|missing|blue">text</span>` | status |
| Row / column | `.row .center .gap-16`, `.col .grow` | layout |
| Sub-label | `<div class="sublabel">1 · Group</div>` | column header inside a panel |
| Actor | `<div class="actor"><div class="k">Weekly</div><div class="t">Name</div><div class="d">Owner</div></div>` | dark row header in lanes |

## Patterns (starters in `assets/templates/diagrams/`)
1. **flow-and-status** — top: how it works (actor → steps → gate → outcome); bottom: what must be ready, three columns of status boxes. Use for "today vs needed".
2. **matrix** — workstream cards + a needs matrix (`.mx` rows; ● needed, ○ optional, — not needed; optional last column for owner or department — never dates). Use for "what unlocks what".
3. **timeline** — *only when the user asked for a schedule (`allow_dates`)*. Half-week grid (`.tg`, 20 columns = 10 weeks), bars per lane, gates row with amber markers, an "enables" panel below. Bar spanning half-weeks a..b → `grid-column: (a+1) / (b+2)`.
4. **lanes** — one row per agent/actor over the same stages (input → work → approval → result). Use for "N things, one pattern".
5. **boundary** (see `references/examples/people-ops-agents/diagrams/pb2-privacy.html`) — a private-space panel in the middle, outsiders left/right with arrows, a handling flow below. Use for privacy/access.
6. **spec matrix** (see `references/examples/people-ops-agents/diagrams/pb3-specs.html`) — rows = agents/components, columns = starts from · rules · produces · who approves · data kept. Use to summarize a specification.
7. **capability flows** (see `references/examples/platform-readiness/diagrams/pa3-capabilities.html`) — one short flow per capability, each ending in its control. Use to explain how new capabilities protect people.
8. **strategy matrix** (see `references/examples/agentic-delivery-vision/diagrams/v1-strategy.html`) — a 2×2 of impact × complexity with the starting quadrant highlighted, arrows to where it leads, plus a row of selection criteria. Use for "why these first".
9. **layer stack** (see `…/agentic-delivery-vision/diagrams/v2-building-blocks.html`) — full-width bands read bottom-up: works today (green) → being built (navy) → vision (dashed); one amber "hinge" box for the piece that unlocks the next layer. Use for "what we have, what we add, where it leads".
10. **levels staircase** (see `…/agentic-delivery-vision/diagrams/v3-levels.html`) — 4 columns rising left to right, each with what runs / people decide / adds / example rows, a "you are here" marker, and an amber "constant at every level" panel. Use for maturity or progression without dates.

## Rules that prevent the usual defects
- **Titles state the conclusion** ("The AI prepares, people decide"), not the topic ("Timeline").
- **Bar labels ≤ ~2 words per 2 half-weeks** — bars clip text (`overflow: hidden`). Put detail in the lane's `<small>`.
- **≤ 6 boxes per row**; box titles ≤ ~6 words; details ≤ ~15 words.
- **Every flow shows the human gate** in amber — it is the core message for management.
- **Status chips must be truthful** and come from the source assessment; use "partial" with a specific note ("schedule only") rather than vague labels.
- **Height**: aim for a 1280×900–1150 canvas; taller canvases shrink on the landscape page. Split into two exhibits rather than cramming.
- After rendering, **open every PNG** and check: clipped labels, overlapping arrows, empty panels, text below ~12px.
