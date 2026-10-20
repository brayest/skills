#!/usr/bin/env python3
"""Build a GAP-branded management document (PDF) and its exhibits/diagrams (PNG).

Layout of a document folder:
    <doc>/doc.json          metadata (see REQUIRED below)
    <doc>/body.html         document body (sections, components from gap-doc.css)
    <doc>/diagrams/*.html   diagram fragments (inner HTML of the .canvas; use {{LOGO}} for the logo URI)

Output (<doc>/out/):
    <output_name>.pdf, <output_name>.html, diagrams/<name>.png, diagrams/<name>.html

Usage: python3 build.py <doc-folder> [--only-diagrams | --only-pdf]
Fails loudly on any missing field, file or render error.
"""
from __future__ import annotations

import base64
import html
import json
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
REQUIRED = ["title", "short_title", "kicker", "subtitle", "prepared_for", "prepared_by", "author",
            "tagline", "band_small", "output_name"]
# Documents are explanatory specifications, not requests for approval (user feedback 2026-10-15).
# Approval-seeking framing fails the build unless doc.json sets "allow_asks": true.
ASK_PATTERNS = [
    r"(?i)\bfor approval\b", r"(?i)\bdecisions? requested\b", r"(?i)\bwhat we are asking\b",
    r"(?i)\bwe propose\b", r"(?i)\bwe ask\b", r"(?i)\bplease approve\b", r"(?i)\bproposal\b",
]
# Management documents are specifications: no dates, schedules or milestones unless doc.json sets
# "allow_dates": true (user feedback 2026-10-15). The guard below enforces it.
DATE_PATTERNS = [
    r"\b(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?[ \t]+\d{1,2}\b",
    r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December)\b",
    r"\b20[2-3]\d\b",
    r"\bQ[1-4]\b",
    r"\b\d+\s*(?:-|–|to)?\s*\d*\s*(?:weeks?|wks?|months?)\b",
]


def die(msg: str) -> None:
    raise SystemExit(f"build.py: {msg}")


def logo_uri() -> str:
    svg = (KIT / "assets" / "gap-logo.svg").read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(svg).decode()


def render(mode: str, src: Path, out: Path) -> None:
    cmd = ["node", str(KIT / "scripts" / "render.cjs"), mode, str(src), str(out)]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        die(f"render {mode} failed for {src.name}: {res.stderr.strip() or res.stdout.strip()}")
    print(res.stdout.strip())


ARROW_SVG = ('<svg viewBox="0 0 100 14" preserveAspectRatio="none"><line x1="0" y1="7" x2="91" y2="7" '
             'stroke="{c}" stroke-width="2.2"/><polygon points="90,1.5 100,7 90,12.5" fill="{c}"/></svg>')
ARROW_COLORS = {"": "#006489", "amber": "#C98A00", "green": "#2E7D5B", "gray": "#8C8C8C"}


def expand_shortcodes(text: str) -> str:
    """[[arrow|label above|label below|class]] -> arrow element (class: short|long + amber|green|gray)."""
    import re

    def arrow(m: "re.Match[str]") -> str:
        parts = (m.group(1).split("|") + ["", "", ""])[:3]
        above, below, cls = (p.strip() for p in parts)
        color = next((ARROW_COLORS[c] for c in cls.split() if c in ARROW_COLORS and c), ARROW_COLORS[""])
        al = f'<span class="al">{above}</span>' if above else ""
        bl = f'<span class="bl">{below}</span>' if below else ""
        return f'<div class="arrow {cls}">{al}{ARROW_SVG.format(c=color)}{bl}</div>'

    return re.sub(r"\[\[arrow\|?([^\]]*)\]\]", arrow, text)


def build_diagrams(doc: Path, out: Path, allow_dates: bool, allow_asks: bool) -> None:
    src_dir = doc / "diagrams"
    if not src_dir.is_dir():
        return
    css = (KIT / "assets" / "css" / "gap-diagram.css").read_text(encoding="utf-8")
    (out / "diagrams").mkdir(parents=True, exist_ok=True)
    for frag in sorted(src_dir.glob("*.html")):
        raw = frag.read_text(encoding="utf-8")
        if "TODO" in raw:
            die(f"diagram {frag.name} still contains TODO placeholders")
        if not allow_dates:
            check_no_dates(f"diagram {frag.name}", raw)
        if not allow_asks:
            check_no_asks(f"diagram {frag.name}", raw)
        inner = expand_shortcodes(raw.replace("{{LOGO}}", logo_uri()))
        page = (f"<!doctype html><html><head><meta charset='utf-8'><style>{css}</style></head>"
                f"<body><div class='canvas'>{inner}</div></body></html>")
        page_path = out / "diagrams" / frag.name
        page_path.write_text(page, encoding="utf-8")
        render("png", page_path, out / "diagrams" / (frag.stem + ".png"))


def check_no_dates(label: str, text: str) -> None:
    import re
    plain = re.sub(r"<[^>]+>", " ", text)
    hits = sorted({m.group(0) for p in DATE_PATTERNS for m in re.finditer(p, plain)})
    if hits:
        die(f"{label} contains dates or schedule terms {hits} — management documents are specs "
            "(no dates/milestones). Remove them, or set \"allow_dates\": true in doc.json if the user asked for a schedule.")


def check_no_asks(label: str, text: str) -> None:
    import re
    plain = re.sub(r"<[^>]+>", " ", text)
    hits = sorted({m.group(0) for p in ASK_PATTERNS for m in re.finditer(p, plain)})
    if hits:
        die(f"{label} reads as a request for approval {hits} — these documents explain a specification. "
            "Rephrase, or set \"allow_asks\": true in doc.json if the user asked for an approval document.")


def keep_headings(body: str) -> str:
    """Wrap each h1/h2 with the paragraph that follows it so a heading never ends a page alone."""
    import re
    pattern = r"(<h([12])[^>]*>(?:(?!</h\2>).)*</h\2>\s*<p[^>]*>(?:(?!</p>).)*</p>)"
    return re.sub(pattern, r'<div class="keep">\1</div>', body, flags=re.S)


def build_pdf(doc: Path, out: Path) -> None:
    meta_path = doc / "doc.json"
    body_path = doc / "body.html"
    if not meta_path.is_file() or not body_path.is_file():
        die(f"{doc} must contain doc.json and body.html")
    meta = json.loads(meta_path.read_text(encoding="utf-8"))
    missing = [k for k in REQUIRED if not str(meta.get(k, "")).strip()]
    if missing:
        die(f"doc.json missing fields: {missing}")
    css = (KIT / "assets" / "css" / "gap-doc.css").read_text(encoding="utf-8")
    date = str(meta.get("date", "")).strip()
    top_right = ("@top-right { content: \"" + date.replace('"', '\\"') + "\"; font-size: 7.5pt; color: #757575; } "
                 if date else "")
    footer = str(meta.get("footer", "GAP Internal")).replace('"', '\\"')
    page_rule = ("@page { @top-left { content: \"GAP  \\00B7  " +
                 meta["short_title"].replace('"', '\\"') + "\"; font-size: 7.5pt; color: #757575; "
                 "letter-spacing: .08em; } " + top_right + "@bottom-left { content: \"" + footer + "\"; font-size: 7.5pt; color: #757575; } "
                 "@bottom-right { font-size: 7.5pt; color: #757575; } }")
    esc = html.escape
    cover = f"""
<section class="cover">
  <div class="topbar"></div>
  <img class="logo" src="{logo_uri()}" alt="GAP">
  <div class="kicker">{esc(meta['kicker'])}</div>
  <h1>{esc(meta['title'])}</h1>
  <div class="subtitle">{esc(meta['subtitle'])}</div>
  <div class="meta">
    <div><span class="k">Prepared for</span><span class="v">{esc(meta['prepared_for'])}</span></div>
    <div><span class="k">Prepared by</span><span class="v">{esc(meta['prepared_by'])}</span></div>
    <div><span class="k">Author</span><span class="v">{esc(meta['author'])}</span></div>
    {f'<div><span class="k">Date</span><span class="v">{esc(date)}</span></div>' if date else ''}
    {f'<div><span class="k">Status</span><span class="v">{esc(meta["status"])}</span></div>' if str(meta.get("status", "")).strip() else ''}
  </div>
  <div class="band"><div class="accent"></div>
    <div class="tagline">{meta['tagline']}</div>
    <div class="small">{esc(meta['band_small'])}</div>
  </div>
</section>"""
    raw_body = body_path.read_text(encoding="utf-8")
    for label, text in (("doc.json", meta_path.read_text(encoding="utf-8")), ("body.html", raw_body)):
        if "TODO" in text:
            die(f"{label} still contains TODO placeholders — replace them before building")
    if not meta.get("allow_dates"):
        check_no_dates("body.html", raw_body)
        for k in ("title", "subtitle", "tagline", "band_small", "date"):
            check_no_dates(f"doc.json {k}", str(meta.get(k, "")))
    if not meta.get("allow_asks"):
        check_no_asks("body.html", raw_body)
        for k in ("title", "kicker", "subtitle", "tagline", "band_small", "status", "footer"):
            check_no_asks(f"doc.json {k}", str(meta.get(k, "")))
    body = keep_headings(raw_body)
    page = (f"<!doctype html><html lang='en'><head><meta charset='utf-8'><title>{esc(meta['title'])}</title>"
            f"<style>{css}\n{page_rule}</style></head><body>{cover}\n{body}</body></html>")
    html_path = out / f"{meta['output_name']}.html"
    html_path.write_text(page, encoding="utf-8")
    pdf_path = out / f"{meta['output_name']}.pdf"
    render("pdf", html_path, pdf_path)
    import re as _re
    pages = len(_re.findall(rb"/Type\s*/Page[^s]", pdf_path.read_bytes()))
    print(f"pages: {pages}  ->  inspect every page before delivering (Read the PDF with pages=...)")


def main() -> None:
    if len(sys.argv) < 2:
        die("usage: build.py <doc-folder> [--only-diagrams | --only-pdf]")
    doc = Path(sys.argv[1]).resolve()
    flags = set(sys.argv[2:])
    out = doc / "out"
    out.mkdir(exist_ok=True)
    meta_path = doc / "doc.json"
    meta0 = json.loads(meta_path.read_text(encoding="utf-8")) if meta_path.is_file() else {}
    if "--only-pdf" not in flags:
        build_diagrams(doc, out, bool(meta0.get("allow_dates")), bool(meta0.get("allow_asks")))
    if "--only-diagrams" not in flags:
        build_pdf(doc, out)


if __name__ == "__main__":
    main()
