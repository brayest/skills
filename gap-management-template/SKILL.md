---
name: gap-management-template
description: Create GAP-branded (Growth Acceleration Partners) explanatory specification documents for management — soft-technical PDFs with a branded cover, overview, dependencies and nexus-style landscape exhibit diagrams (PNG) — from technical plans, assessments, roadmaps or meeting notes. Use this whenever Brayan (or anyone at GAP) needs leadership, management, executives, a department head, HR or legal to understand a plan or system: "write this up for management", "lay down the spec for leadership", "explain this to non-technical stakeholders", "executive overview", "turn the plan/IMP docs into something management can read", or wants GAP branding, GAP colors, the GAP logo, or diagrams "like the nexus one". Also use it to restyle, extend or fix an existing GAP management document, or when the user gives feedback on one of these documents.
---

# GAP management document template

Produces a print-ready PDF (US Letter) plus standalone PNG exhibits, using GAP's palette, logo and voice. The reader is a busy, non-technical leader who needs to understand what is being built: they read the overview, look at the exhibits, and skim the rest. Documents **explain a specification** — they never ask for approval, validation or acceptance, and they carry no dates or schedules.

## Before you start

1. **Read `FEEDBACK.md`** in this skill folder. It records what the user liked and disliked in earlier documents; apply it. When the user gives new feedback, add it there (see "Feedback loop").
2. Identify, from the conversation or source files: the audience, what must be understood, the source material (technical plans, assessments, transcripts), owners, dates, and any numbers the owners gave. Don't invent costs or savings — if a number is missing, leave it out or mark it as a target with its source.
3. Look at one finished example in `references/examples/` (`platform-readiness` = platform/engineering plan; `people-ops-agents` = department use-case specification; `agentic-delivery-vision` = strategy/vision document, kicker "Vision", levels without dates) to calibrate tone, length and exhibit style.

## Workflow

1. **Scaffold** a folder next to the source material (e.g. `<Project>/Management/<doc-slug>/`):
   ```bash
   python3 ~/.claude/skills/gap-management-template/scripts/new_doc.py <folder> --diagrams flow-and-status,matrix,lanes
   ```
   Starters: `flow-and-status`, `matrix`, `lanes` (and `timeline` only with `allow_dates`) — details in `references/diagrams.md`.
2. **Write `doc.json`** — title ("… — Specification"), short_title (running header), kicker ("Specification"), subtitle (what it explains, one sentence), prepared_for, prepared_by, tagline (GAP voice, one `<em>` highlight — see `references/brand.md`), band_small, output_name.
3. **Write `body.html`** using the standard structure in `references/writing.md` and the components in `references/components.md`:
   overview (lead ×2, 4 stats, "In this document") → Exhibits 1–3 (landscape, right after the overview) → context → specification → safeguards → conditions/prerequisites → who benefits / success measures / risks → dependencies (provided by, why) → glossary.
   **Explain, don't ask**: no "for approval", "proposal", "we propose", asks or decision checklists (the build fails on them unless `doc.json` sets `"allow_asks": true`).
   **These are specifications, not schedules**: no dates, timelines, milestones, deadlines or durations (the build fails on them unless `doc.json` sets `"allow_dates": true` because the user asked for a schedule).
4. **Design 2–4 exhibits** in `diagrams/*.html` following `references/diagrams.md`. Titles state the conclusion; every flow shows the human approval gate; labels stay short; notes explain.
5. **Build:**
   ```bash
   python3 ~/.claude/skills/gap-management-template/scripts/build.py <folder>            # diagrams + PDF
   python3 ~/.claude/skills/gap-management-template/scripts/build.py <folder> --only-pdf  # text edits only
   ```
   Output goes to `<folder>/out/` (`<output_name>.pdf`, `.html`, `diagrams/*.png`). The build refuses to run while any `TODO` remains and fails loudly on broken images or render errors.
6. **Inspect every page and every PNG** (Read the PDF with `pages="1-6"`, then the rest; Read each PNG). Fix before delivering:
   - half-empty pages caused by card rows or landscape breaks → convert cards to a table, move exhibits to after the summary, or drop a forced `page-break`;
   - a heading stranded at a page bottom → make sure it is followed by a `<p>`;
   - clipped bar labels or crowded boxes in diagrams → shorten labels, move detail to notes;
   - text that leaks jargon → translate (table in `references/writing.md`).
7. **Deliver**: copy the final PDF one level up (e.g. `<Project>/Management/<Title>.pdf`), and tell the user the path, page count and the exhibits. Mention any facts you could not verify.

## Content principles (why they matter)

- **Explain the system, don't seek approval.** External needs are dependencies with a named provider; the document informs, it does not ask.
- **Plain language, real substance.** Translate mechanisms into outcomes ("each component can only reach what it needs") but never hide a problem — pair each finding with its fix and date, plus a calm context line if it could alarm.
- **People decide, agents/systems prepare.** GAP leadership cares that humans approve what reaches employees and clients; show the gate in text and in every flow diagram.
- **Honest, unscheduled.** Name who carries the work and the priority order, attribute external facts, and state conditions instead of dates.
- **Consistency across a set.** When several documents go to the same leaders (e.g. a platform plan and department proposals), reuse the same terms, workstream names and prerequisite names, and point to the companion document by title.

## Requirements

- Google Chrome (or `CHROME_PATH`) and Node with puppeteer reachable (the renderer finds a cached `~/.npm/_npx/*/node_modules/puppeteer`, or set `PUPPETEER_MODULE`, or `npm i puppeteer-core` in the skill folder). No network needed at render time.
- Python 3 standard library only.

## Feedback loop

The user tunes this template through feedback on real documents. When feedback arrives:
1. Apply it to the document at hand and rebuild.
2. Decide whether it is **document-specific** (fix only there) or a **template rule** (styles, structure, tone, diagram conventions). For template rules, change the skill itself — `assets/css/*`, `assets/templates/*`, `references/*.md` — so future documents inherit it.
3. Append an entry to `FEEDBACK.md` (date, document, feedback in the user's words, what changed and where).
Rebuild the examples in `references/examples/` when a CSS change might affect them, and check they still look right.

## Files

- `scripts/new_doc.py` — scaffold a document folder from templates.
- `scripts/build.py` — render diagrams (PNG, 2×) and the PDF; keeps headings with their first paragraph; arrow shortcode.
- `scripts/render.cjs` — headless Chrome renderer (PDF / element screenshot).
- `assets/css/gap-doc.css`, `assets/css/gap-diagram.css` — the brand system; `assets/gap-logo.svg`.
- `assets/templates/` — doc.json, body.html and diagram starters.
- `references/brand.md` — palette, type, logo rules, GAP voice lines.
- `references/writing.md` — structure, the explain-don't-ask and specs-not-schedules rules, jargon translation, honesty and style.
- `references/components.md` — document component snippets.
- `references/diagrams.md` — exhibit anatomy, patterns, defect-prevention rules.
- `references/examples/` — two complete example documents (sources only; build them to see the output).
- `FEEDBACK.md` — accumulated user feedback; read first.
