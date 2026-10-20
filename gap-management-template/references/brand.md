# GAP brand for management documents

Source: growthaccelerationpartners.com theme CSS (captured Oct 2026 via the Wayback Machine — the live site blocks scripted requests) and the official logo SVG (`assets/gap-logo.svg`).

## Palette

| Token | Hex | Where it comes from | Use in documents |
|---|---|---|---|
| GAP blue | `#006489` | logo mark; links on the site | primary: section numbers, h2, diagram titles, borders, top bars |
| Deep navy | `#03203A` | site dark sections | cover band, table heads, h1 text, dark "actor" boxes |
| Navy 2 | `#063762` | site | sparingly, secondary dark |
| Bright blue | `#0D7FA9` | site | secondary bars, "works" status |
| Light blue | `#A5CAD6` | site CTA hover | muted bars (context lanes), text on navy |
| Cyan | `#5CE4FF` | site accent on dark | **only on navy** — tagline highlight, kicker text in dark boxes |
| Amber | `#FEBD12` | site CTA button | accent bar under h1, cover accent, gates/approval, "amber" stat |
| Ink | `#453F3E` | logo wordmark; body copy | body text (warm charcoal — not blue-grey) |
| Strong | `#313131` | headings | bold text, card titles |
| Slate | `#757575` | secondary copy | captions, meta, footers |
| Paper alt | `#F7F5F5` | section bands | zebra rows |
| Rule | `#E6E6E6` | dividers | borders, separators |

Status colours in diagrams: works `#2E7D5B` (green), partial `#A87200` (dark amber), missing `#B23B2E` (red). Keep them muted — management documents should not look alarming.

## Typography

The site uses **Proxima Nova** (licensed). The CSS stack is `"Proxima Nova", "Avenir Next", Avenir, "Helvetica Neue", Arial` — Avenir Next ships with macOS and is the closest local match, so renders need no network. Do not pull web fonts at render time.

## Logo

- Use `assets/gap-logo.svg` unchanged (teal mark + charcoal wordmark) on white only.
- Never recolor it for dark backgrounds; the cover places it on the white area and keeps the navy band text-only.

## Voice (from the site)

GAP's own lines are useful as cover taglines and framing — echo them, don't overuse them:
- "We transform your products, processes & people with AI."
- "AI transformation is a business redesign."
- "From AI ambition to business capability."
- "We Run On It. We Scale With It." — GAP uses its own AI; good for internal-platform proposals.
- Pitfalls the site names: "tools without workflow redesign", "pilots without a path to production", "training without change management", "automation without business context" — useful to frame why a plan has gates and owners.
