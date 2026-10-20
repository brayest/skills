# Feedback log — gap-management-template

Read this before writing a new document. Newest entries first. Each entry: date · document · feedback (user's words) · decision (template rule or document-only) · what changed.

## Standing preferences (from the request that created the skill, 2026-10-15)

- Audience is GAP management who need to understand a plan or system: **soft-technical** — understandable without engineering background, but with real substance.
- Follow the GAP website's colors and design (growthaccelerationpartners.com) and use the GAP logo.
- Diagrams in the style of the "nexus domain model" sheet (thin top bar, blue title, ruled panels with uppercase labels, notes, footer line) — **improved and in the context of the document**, delivered as PNG.
- The user iterates fast and gives terse feedback; apply it, then generalize it here.
- **Specs, not schedules:** no dates, timelines, milestones, deadlines or durations — describe what is built, the conditions and who provides what.
- **Explain, don't ask:** purely explanatory; no approval/validation framing, no asks, no decision checklists.

## Entries

- **2026-10-15 · all four management documents** — "add my name to it, Brayan Estaurdo Lemus Salgado, to all". **Template rule.** `author` is now a required doc.json field rendered as a third cover column ("Author") next to Prepared for / Prepared by; the starter doc.json defaults it to **Brayan Estuardo Lemus Salgado** (spelling as in the meeting records; the request's "Estaurdo" read as a typo). Markdown doc-set headers (Improvements, Onboarding/Plans, Promotions/Plans, Vision) carry an `Author:` line too.

- **2026-10-15 · all documents (not code)** — "change all references of Central AI or Central AI System … to Agentic Delivery System". **Naming rule.** The platform is called the **Agentic Delivery System** in every document (titles, prose, diagram meta and footers, file names); use "the Agentic Delivery System" in running prose. Code identifiers stay (`central-system-v2`, `central_*` roles, the `Central AI` account tags in infrastructure). Renamed outputs: *Agentic-Delivery-System-Readiness-Specification.pdf* (title "Agentic Delivery System — Platform Readiness Specification"), *Agentic-Delivery-System-Vision.pdf*.

- **2026-10-15 · all three management documents** — "Lets not do, for approval. Just lay done the spec. Purely explanatory, don't set it to be looking for validation or acceptance." **Template rule.** Documents explain a specification; they never seek approval. Changes: kicker "Specification", titles "… — Specification", no Status field (optional in `build.py`), footer "GAP Internal" (overridable via `footer`); "Executive summary" → "Overview" with an "In this document" list; "What we are asking for" and "Decisions requested" removed — external needs become a neutral **Dependencies** table (dependency · provided by · why); diagram footers/meta say "Specification". `build.py` fails on approval-seeking phrases ("for approval", "proposal", "we propose", "what we are asking", "decisions requested", "we ask", "please approve") unless `"allow_asks": true`. Human approval steps inside the system (owners approve each email) remain — they are part of the spec. Applied to the platform readiness and People Ops documents (renamed to *…-Specification.pdf*); Promotions updated by its session.

- **2026-10-15 · all three management documents** — "no dates no milestoes, just spec". **Template rule** (the guard in `scripts/build.py` enforces it; `"allow_dates": true` in doc.json only when the user asks for a schedule). Applied to Promotions: removed the timeline exhibit, the timeline/gates section, all dates in asks, tables and decisions (owners only), the cover date field; added a "Specification" section (inputs, eligibility checks, outputs, controls) so the document specifies *what* is built, not *when*. Applied to the platform readiness plan (timeline exhibit replaced by a capabilities exhibit; "Timeline and gates" replaced by "Real-data prerequisites" — conditions, not dates) and the People Ops proposal (rollout exhibit replaced by an agent-specification matrix; "Rollout" replaced by "Conditions for real data"). Template: `date` is optional and omitted by default; templates, starters and guides updated; the timeline starter is only for documents with `allow_dates`.

- **2026-10-15 · Promotions proposal (peer session)** — a section h1 followed directly by a table stranded the heading at a page bottom. **Template rule.** Root cause: the numbered h1 split between its text and the amber underline. Fix: `h1.section { break-inside: avoid }` in `gap-doc.css` (headings already `break-after: avoid`); verified with a synthetic near-bottom test. No intro-paragraph requirement needed.

_Documents built with this template:_
- `CentralSystem/Improvements/Management/Agentic-Delivery-System-Readiness-Specification.pdf` (11 pages, 3 exhibits)
- `CentralSystem/Onboarding/Management/People-Ops-AI-Agents-Specification.pdf` (11 pages, 3 exhibits)
- `CentralSystem/Promotions/Management/Promotions-Assistant-Specification.pdf` (10 pages; source `promotions-specification/`, built by the Promotions session)
- `CentralSystem/Vision/Management/Agentic-Delivery-System-Vision.pdf` (14 pages, 4 exhibits; kicker "Vision" — strategy/vision variant of the same rules: no dates, no asks; source in `references/examples/agentic-delivery-vision/`)
