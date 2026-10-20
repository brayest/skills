# Writing soft-technical specification documents for GAP management

The reader is a leader who needs to understand what is being built and how it works. They are smart, busy and not an engineer; they will read page 2, look at the exhibits, and skim the rest. Write so that the overview and the exhibits alone explain the whole thing. The document explains — it does not ask for approval, validation or acceptance.

## Structure that works

1. **Cover** — title says what is specified ("… — Specification"); subtitle says what the document explains, in one sentence. Kicker "Specification"; no status.
2. **Overview (one page)** — two short lead paragraphs (what and for whom; what is built and the conditions before it is used), four stat cards, an "In this document" list.
3. **Exhibits 1–3 (landscape, right after the overview)** — the whole specification in pictures. Placing them here also keeps the text sections free of half-empty pages.
4. **Body sections** — context (what we heard / what exists), the specification (what is built: inputs, rules, outputs, approvals, data kept), safeguards (how it protects people), conditions/prerequisites, who benefits, success measures, risks.
5. **Dependencies** — a neutral table: dependency · provided by · why it is needed. (The `.decisions` checklist component is not part of the standard structure.)
6. **Appendix — terms used** — 4–6 plain definitions + a pointer to the technical documents.

Target 8–12 pages including the three landscape exhibits.

## Explain, don't ask (user rule)

Lay down the specification; never frame the document as seeking approval, validation or acceptance. No "for approval", "proposal", "we propose", "what we are asking for", "decisions requested", checkboxes or sign-off lines for the reader. External needs (mailboxes, access, sign-offs by HR/Legal) are described as **dependencies** — what the system relies on and who provides it. Human approval steps *inside the system* (an owner approves each email) are part of the spec and stay. `build.py` fails on approval-seeking phrases unless `doc.json` has `"allow_asks": true`.

## Specs, not schedules (user rule)

These documents specify **what** will be built and under which **conditions** — never **when**. No dates, timelines, milestones, gates with dates, deadlines on decisions, or durations ("~9 weeks", "Q1", "by Nov 7"). Replace schedule language with:
- sequence by priority ("security first, then …"), not by date;
- conditions/prerequisites ("no real data until A, B and C are true and signed off");
- frequencies that describe the process itself are fine ("weekly sweep", "each awards cycle", "1–2 hours a week of the owner's time").
`build.py` enforces this and fails on date-like text unless `doc.json` has `"allow_dates": true` (only when the user explicitly asks for a schedule).

## Translate, don't dumb down

Keep the substance; change the vocabulary. Every technical finding becomes *what we found → why it matters → what we will do*.

| Engineering term | Say instead |
|---|---|
| RLS / IAM / least privilege | "each component can only reach what it needs" |
| route authorization gap | "some admin functions check that a person is an employee, but not which team they belong to" |
| HITL / interrupt | "a person approves it before it takes effect" |
| PII, data minimization | "only the columns the task needs are kept; the rest are dropped" |
| idempotency / dedup | "never sent twice to the same person for the same reason" |
| rule engine / DSL | "rules the business writes and approves; the AI applies them, it cannot change them" |
| RAG / vector search | "answers from our documents, with a link to the source" |
| deployment / pod / cluster | "the platform", "a private space for the department" |
| PoC / pilot / prod | "proof of concept with test data", "pilot with real data", "live" |
| sandbox mode | "emails go only to the owner while we test" |
| "we propose / we ask you to approve" | "the specification is…", "it depends on…" |

Use the jargon only in the appendix pointer to the engineering documents.

## Honesty rules

- Say plainly what is missing and why it matters; pair every problem with the fix. Add a calm context line ("no incident has occurred…") when findings could alarm.
- Say who carries the work and in what priority order ("one engineer, security first") — without durations.
- Attribute uncertain external facts ("reported by the vendor") rather than stating them as certain.
- Never invent costs, savings or headcount. Use the owner's own numbers ("10+ hours per awards cycle", from the interview) and label targets as targets.
- Name who provides each dependency and who owns each rule.

## Style

- Lead with the outcome; one idea per paragraph; sentences under ~25 words.
- Bold the 3–6 words a skimmer must see in each paragraph — no more.
- Tables for comparisons, lists of findings, risks and phases; cards for 2–4 parallel ideas; prose for the argument.
- Names of people as they are used internally (first names are fine for internal docs).
- Spanish only when the document is for a Spanish-speaking audience; otherwise English with Spanish terms in quotes where the team uses them.
