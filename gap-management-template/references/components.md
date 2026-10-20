# Document components (`assets/css/gap-doc.css`)

Body HTML is a fragment — no `<html>`/`<head>`. The build adds the cover (from `doc.json`), running header (`GAP · short_title`, plus the date only if `doc.json` has one) and footer (`footer` field, default `GAP Internal`, + `Page X of Y`).

## Headings
```html
<h1 class="section"><span class="num">2</span>Section title</h1>   <!-- numbered, amber underline -->
<h2>Sub-section</h2>                                              <!-- GAP blue -->
```
Headings never end a page alone: section headings can't split, all headings keep with the next block (paragraph, table, list, cards), and the build additionally wraps a heading with a following `<p>`. An intro sentence is still good writing before a table, but it is not required for layout. Use `class="section page-break"` only when a section must start a page (rarely needed).

## Summary box, lead text
```html
<div class="summary">
  <p class="lead">Outcome-first paragraph.</p>
  <p class="lead" style="margin-bottom:0">What it takes and when.</p>
</div>
```

## Stat cards (4 per row; `.stats.three` for 3)
```html
<div class="stats">
  <div class="stat"><span class="n">3</span><span class="l">what the number means, one line (no durations or dates)</span></div>
  <div class="stat amber"><span class="n">0</span><span class="l">…</span></div>
</div>
```
Keep `.n` to ≤ 8 characters (e.g. `< 15 min`, `10+ h → < 3 h` wraps to two lines — acceptable once).

## Callouts
```html
<div class="callout"><span class="title">Note</span>Text.</div>             <!-- amber -->
<div class="callout blue"><span class="title">Context</span>Text.</div>     <!-- blue -->
```

## Cards (3 per row; `.cards.two` for 2)
```html
<div class="cards">
  <div class="card"><div class="tag">Works today</div><h3>Title</h3><p>Text.</p></div>
</div>
```
A card row never splits across pages; if a row would leave a big gap, use a table instead (tables break by row).

## Tables
```html
<table class="gap">
  <thead><tr><th style="width:24%">Area</th><th>What we found</th><th class="nowrap">Priority</th></tr></thead>
  <tbody><tr><td><strong>Permissions</strong></td><td>…</td><td><span class="pill high">High</span></td></tr></tbody>
</table>
```
Two-column "label | text" tables without `<thead>` work well for per-item profiles (What it does / What stays with people / Safeguards).

Pills: `ok`, `partial`, `missing`, `high`, `medium`, `low`.

## Exhibits (landscape diagram pages)
```html
<div class="figure landscape"><img src="diagrams/x1-name.png" alt="…">
  <div class="caption"><b>Exhibit 1.</b> What it shows (sections 2–3).</div></div>
```
Each landscape figure gets its own landscape page. Group all exhibits right after the executive summary. Inline (portrait) figures: `<div class="figure">` with the same inner markup.

## Decisions checklist (not in the standard structure — only with `allow_asks`)
```html
<div class="decisions">
  <div class="decision"><div class="box"></div>
    <div class="what">Approve X<span class="why">Detail in one or two lines.</span></div>
    <div class="who">Owner</div></div>
</div>
```

## Dependencies table (standard)
```html
<table class="gap">
  <thead><tr><th style="width:30%">Dependency</th><th style="width:22%">Provided by</th><th>Why it is needed</th></tr></thead>
  <tbody><tr><td>Dedicated sender mailbox</td><td>IT</td><td>Emails leave from a team address, not a person's.</td></tr></tbody>
</table>
```

## Glossary
```html
<dl class="glossary" style="columns:2; column-gap:8mm">
  <dt>Term</dt><dd>Plain definition.</dd>
</dl>
```

## Misc
`.muted`, `.small`, `.quote`, `.keep` (avoid breaking inside), `.page-break`.
