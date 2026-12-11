"""Render the static portfolio with the standard library. Run from any directory."""
import json
import re
from html import escape
from pathlib import Path
from string import Template

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "_portfolio"
data = json.loads((SOURCE / "content.json").read_text())

PROFILE_LINKS = {
    "GitHub": "https://github.com/atahabilder1",
    "LinkedIn": "https://www.linkedin.com/in/atahabilder1/",
    "X": "https://x.com/atahabilder1",
    "Google Scholar": "https://scholar.google.com/citations?user=RzSbIO4AAAAJ",
    "ResearchGate": "https://www.researchgate.net/profile/Anik-Tahabilder",
    "ORCID": "https://orcid.org/0000-0002-9555-6727",
    "Kaggle": "https://www.kaggle.com/aniktahabilder",
    "Email": "mailto:tahabilderanik@gmail.com",
}
ICONS = {
    "cube": '<path d="m12 2 9 5v10l-9 5-9-5V7l9-5Zm0 10 9-5m-9 5-9-5m9 5v10m-4.5-17.5 9 5"/>',
    "network": '<circle cx="12" cy="5" r="3"/><circle cx="5" cy="18" r="3"/><circle cx="19" cy="18" r="3"/><path d="m10.6 7.7-4.2 7.6m7-7.6 4.2 7.6M8 18h8"/>',
    "agent": '<rect x="4" y="5" width="16" height="15" rx="3"/><path d="M12 2v3M1 11h3m16 0h3m-15 0h1m6 0h1m-7 5h6"/>',
}
# Mock app windows for projects without a public site to screenshot.
# Each line is (style, text); styles: "" plain, "dim" muted, "ok" success, "bad" alert, "hl" highlight.
# Addresses and AS numbers are documentation/private ranges, so the windows illustrate without claiming real data.
VISUALS = {
    "routing": ("bgp-sentry · validator", "BGP-Sentry route validation log", [
        ("dim", "UPDATE 203.0.113.0/24  AS64500"),
        ("ok", "  ✓ origin matches ledger"),
        ("dim", "UPDATE 198.51.100.0/24 AS64511"),
        ("bad", "  ✗ origin not on ledger"),
        ("hl", "  ↳ hijack alert: 5/7 agree"),
    ]),
    "audit": ("actorai · audit run", "ActorAI audit run with static analysis, agents and human review", [
        ("dim", "contract Vault.sol"),
        ("", "[static] 3 findings"),
        ("ok", "[agent]  reentrancy: confirmed"),
        ("dim", "[agent]  access: false positive"),
        ("hl", "[human]  1 queued for review"),
    ]),
    "triton": ("triton · classify", "Triton vulnerability classification output", [
        ("dim", "input   Token.withdraw()"),
        ("", "signals static+dynamic+text"),
        ("", "model   graph + CodeBERT"),
        ("bad", "class   reentrancy"),
        ("dim", "next    unchecked call"),
    ]),
}


def link(label, url):
    return f'<a href="{escape(url)}">{escape(label)}</a>'


def pills(items):
    return '<ul class="tags">' + ''.join(f'<li>{escape(item)}</li>' for item in items) + '</ul>'


def publication(item, index):
    attrs = " ".join(f'data-{key}="{escape(str(item[key] or ""))}"' for key in ("year", "topic", "kind"))
    hidden = "" if item["featured"] else " hidden"
    title = escape(item["title"])
    author = re.sub(r'\b(?:A\.|Anik) Tahabilder\b', r'<strong>\g<0></strong>', escape(item["authors"]))
    summary = f'<p class="pub-summary">{escape(item["summary"])}</p>' if item.get("summary") else ""
    links = dict(item.get("links", {}))
    if not links and item["status"] != "In review":
        from urllib.parse import urlencode
        links.setdefault("Find paper", "https://scholar.google.com/scholar?" + urlencode({"q": item["title"]}))
    actions = linked(links)
    if item.get("bibtex"):
        actions += f'<button type="button" class="plain copy-bib">Copy BibTeX</button><template>{escape(item["bibtex"])}</template>'
    return f'''<article class="publication" {attrs} data-featured="{str(item["featured"]).lower()}"{hidden}>
      <div class="pub-year">{item["year"] or "In review"}</div>
      <h3 id="publication-{index}">{title}</h3><div class="pub-body"><p class="authors">{author}</p>
      <p class="meta">{escape(item["venue"])} <span>{escape(item["status"])}</span></p>
      {summary}</div><div class="inline-links pub-links">{actions}</div></article>'''


def linked(links):
    return ''.join(link(label, url) for label, url in links.items())


# Filled brand marks (24px grid, currentColor) for the profile buttons.
PROFILE_ICONS = {
    "GitHub": '<path d="M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 .405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627-5.373-12-12-12"/>',
    "LinkedIn": '<path d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 2.062 2.062 0 0 1 0 4.125zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/>',
    "X": '<path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/>',
    "Google Scholar": '<path d="M5.242 13.769 0 9.5 12 0l12 9.5-5.242 4.269C17.548 11.249 14.978 9.5 12 9.5c-2.977 0-5.548 1.748-6.758 4.269zM12 10a7 7 0 1 0 0 14 7 7 0 0 0 0-14z"/>',
    "ResearchGate": '<rect width="24" height="24" rx="4"/><text x="12" y="16.2" text-anchor="middle" font-family="Georgia,serif" font-size="10.5" font-weight="700" style="fill:var(--surface)">R<tspan font-size="7.5" dy="-3.2">G</tspan></text>',
    "ORCID": '<path fill-rule="evenodd" d="M12 0C5.372 0 0 5.372 0 12s5.372 12 12 12 12-5.372 12-12S18.628 0 12 0zM7.369 4.378c.525 0 .947.431.947.947s-.422.947-.947.947a.95.95 0 0 1-.947-.947c0-.525.422-.947.947-.947zm-.722 3.038h1.444v10.041H6.647V7.416zm3.562 0h3.9c3.712 0 5.344 2.653 5.344 5.025 0 2.578-2.016 5.025-5.325 5.025h-3.919V7.416zm1.444 1.303v7.444h2.297c3.272 0 4.022-2.484 4.022-3.722 0-2.016-1.284-3.722-4.097-3.722h-2.222z"/>',
    "Kaggle": '<path d="M18.825 23.859c-.022.092-.117.141-.281.141h-3.139c-.187 0-.351-.082-.492-.248l-5.178-6.589-1.448 1.374v5.111c0 .235-.117.352-.351.352H5.505c-.236 0-.354-.117-.354-.352V.353c0-.233.118-.353.354-.353h2.431c.234 0 .351.12.351.353v14.343l6.203-6.272c.165-.165.33-.246.495-.246h3.239c.144 0 .236.06.281.18.046.149.034.233-.036.297l-6.555 6.344 6.836 8.507c.095.104.117.208.075.296"/>',
    "Email": '<path d="M2 4h20a2 2 0 0 1 2 2v.35l-12 7.2-12-7.2V6a2 2 0 0 1 2-2zm-2 4.68 12 7.2 12-7.2V18a2 2 0 0 1-2 2H2a2 2 0 0 1-2-2z"/>',
}
PROFILE_NAMES = {"X": "X (Twitter)"}
# Official brand colours; GitHub and X are black marks, so they follow the text colour (white in dark mode).
PROFILE_COLORS = {
    "GitHub": "var(--ink)", "LinkedIn": "#0A66C2", "X": "var(--ink)", "Google Scholar": "#4285F4",
    "ResearchGate": "#00CCBB", "ORCID": "#A6CE39", "Kaggle": "#20BEFF", "Email": "#EA4335",
}


def profile_links(links):
    """Square icon buttons; the name is the accessible label and hover tooltip."""
    out = []
    for label, url in links.items():
        name = escape(PROFILE_NAMES.get(label, label))
        out.append(f'<a class="social" href="{escape(url)}" aria-label="{name}" title="{name}" style="--brand:{PROFILE_COLORS[label]}">'
                   f'<svg viewBox="0 0 24 24" aria-hidden="true">{PROFILE_ICONS[label]}</svg></a>')
    return ''.join(out)


def image(item):
    if item.get("image"):
        return f'<div class="shot"><img class="project-image" src="{escape(item["image"])}" alt="{escape(item["alt"])}" loading="lazy" decoding="async"></div>'
    if item.get("visual"):
        title, label, lines = VISUALS[item["visual"]]
        body = "".join(f'<span class="{style}">{escape(text)}</span>' if style else f'<span>{escape(text)}</span>' for style, text in lines)
        return (f'<div class="shot" role="img" aria-label="{escape(label)}"><div class="mock" aria-hidden="true">'
                f'<div class="mock-bar"><i></i><i></i><i></i><span>{escape(title)}</span></div><pre>{body}</pre></div></div>')
    return ""


# Proof under each research area: the projects and papers that came out of it (open in a new tab).
RESEARCH_WORK = {
    "Smart contract security": {"ActorAI": "https://github.com/atahabilder1/Actor", "Triton": "https://github.com/atahabilder1/Triton", "ZKScan": "https://doi.org/10.1109/AIBThings71029.2026.11771470"},
    "Network & internet security": {"BGP-Sentry": "https://github.com/atahabilder1/BGP-Sentry"},
    "LLM & AI agent security": {"ActorAI": "https://github.com/atahabilder1/Actor", "AuditAgent": "https://github.com/atahabilder1/AuditAgent"},
}


def research_work(title):
    work = RESEARCH_WORK.get(title)
    if not work:
        return ""
    links = '<span aria-hidden="true"> · </span>'.join(f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(name)}</a>' for name, url in work.items())
    return f'<p class="research-work"><span>Work</span>{links}</p>'


# Outline icons for card headings (24px grid, currentColor strokes, Lucide-style).
HEAD_ICONS = {
    "shield": '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 19 5a1 1 0 0 1 1 1z"/>',
    "search": '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    "flag": '<path d="M4 15s1-1 4-1 5 2 8 2 4-1 4-1V3s-1 1-4 1-5-2-8-2-4 1-4 1z"/><path d="M4 22v-7"/>',
    "graph": '<circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="m8.6 13.5 6.8 4M15.4 6.5l-6.8 4"/>',
    "file": '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/><path d="M16 13H8M16 17H8M10 9H8"/>',
    "pull": '<circle cx="18" cy="18" r="3"/><circle cx="6" cy="6" r="3"/><path d="M13 6h3a2 2 0 0 1 2 2v7"/><path d="M6 9v12"/>',
    "code": '<path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/>',
    "cap": '<path d="M21.42 10.922a1 1 0 0 0-.019-1.838L12.83 5.18a2 2 0 0 0-1.66 0L2.6 9.08a1 1 0 0 0 0 1.832l8.57 3.908a2 2 0 0 0 1.66 0z"/><path d="M22 10v6"/><path d="M6 12.5V16a6 3 0 0 0 12 0v-3.5"/>',
    "book": '<path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/>',
    "chart": '<path d="M3 3v18h18"/><path d="M18 17V9M13 17V5M8 17v-3"/>',
    "archive": '<rect width="20" height="5" x="2" y="3" rx="1"/><path d="M4 8v11a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8"/><path d="M10 12h4"/>',
}
CARD_ICONS = {
    "BGP-Sentry": "shield", "AuditAgent": "search", "ActorAI": "agent", "HackTheDeFi": "flag", "Triton": "graph", "DocuMind": "file",
    "Pull requests": "pull", "CSC 5991 notebooks": "book", "AI notebooks and datasets": "chart", "BGP-Sentry artifact": "archive",
}


def card_head(title, fallback="code", extra=""):
    name = CARD_ICONS.get(title, fallback)
    paths = HEAD_ICONS.get(name) or ICONS[name]
    return f'<div class="card-head"><svg viewBox="0 0 24 24" aria-hidden="true">{paths}</svg><h3>{escape(title)}</h3>{extra}</div>'


def contribution_link(url):
    """Small button with the platform's logo, opening in a new tab."""
    if "github.com/search" in url:
        text, icon = "GitHub", "GitHub"
    elif "github.com" in url:
        text, icon = "GitHub", "GitHub"
    elif "kaggle.com" in url:
        text, icon = "Kaggle", "Kaggle"
    else:
        text, icon = "Live site", None
    logo = f'<svg viewBox="0 0 24 24" aria-hidden="true">{PROFILE_ICONS[icon]}</svg>' if icon else ""
    return (f'<a class="card-main card-btn" href="{escape(url)}" target="_blank" rel="noopener noreferrer">{logo}{text}'
            f'<span class="sr"> (opens in a new tab)</span><span aria-hidden="true" class="ext">↗</span></a>')


def two_rows(items):
    """Split tags into two lines of about equal text length, so each skill group fills exactly two full rows."""
    total = sum(len(item) + 3 for item in items)
    best = min(range(1, len(items)), key=lambda i: abs(sum(len(x) + 3 for x in items[:i]) * 2 - total))
    return pills(items[:best]).replace('class="tags"', 'class="tags tag-row"', 1) + pills(items[best:]).replace('class="tags"', 'class="tags tag-row"', 1)


def project(item, index):
    visual = image(item)
    title = escape(item["name"])
    # The card has one link, opening in a new tab: the GitHub repository, or the first link when there is none.
    label, url = next(((k, v) for k, v in item["links"].items() if k == "GitHub"), next(iter(item["links"].items())))
    icon = f'<svg viewBox="0 0 24 24" aria-hidden="true">{PROFILE_ICONS["GitHub"]}</svg>' if label == "GitHub" else ""
    card_link = (f'<a class="card-main" href="{escape(url)}" target="_blank" rel="noopener noreferrer">{icon}{escape(label)}'
                 f'<span class="sr"> (opens in a new tab)</span><span aria-hidden="true" class="ext">↗</span></a>')
    return f'''<article class="project-card" data-category="{escape(item["category"])}"{" hidden" if index >= 4 else ""}>
      {visual}<div class="project-body"><p class="project-meta">{escape(item["category"])} <span>{escape(item["status"])}</span></p>
      {card_head(item["name"], extra=card_link)}<p>{escape(item["summary"])}</p>
      <div class="card-foot">{pills(item["tags"])}</div></div></article>'''


def options(key, label, values):
    choices = ''.join(f'<option>{escape(str(value))}</option>' for value in values)
    return f'<label>{label} <select id="pub-{key}" data-filter="{key}"><option value="">All {label.lower()}s</option>{choices}</select></label>'


def certificate(item):
    name = escape(item["name"])
    heading = f'<h3>{name}</h3>'
    return f'''<article class="certificate" data-topic="{escape(item["topic"])}">
      <img src="{escape(item["image"])}" alt="" width="560" height="400" loading="lazy" decoding="async">
      <div>{heading}<p class="meta">{escape(item["issuer"])}<br>{escape(item["date"])}</p>
      <div class="inline-links"><a class="certificate-preview" href="{escape(item["pdf"])}">Preview certificate</a>{link("Verify", item["verify"])}</div>
      <template><h3 id="dialog-title">{name}</h3><img class="certificate-full" src="{escape(item["image"])}" alt="{name} certificate"><div class="inline-links">{link("Open certificate PDF", item["pdf"])}{link("Verify credential", item["verify"])}</div></template></div></article>'''


def timeline(title, rows):
    items = ''.join(f'<li><span class="period">{escape(period)}</span><div><strong>{escape(role)}</strong><p>{escape(description.rstrip("."))}.</p></div></li>' for period, role, description in rows)
    return f'<div class="timeline-group"><h3 class="subhead">{escape(title)}</h3><ol class="timeline">{items}</ol></div>'


def news(rows):
    def listing(entries):
        return '<ul>' + ''.join(f'<li><span>{escape(date)}</span><span>{escape(update)}</span></li>' for date, update in entries) + '</ul>'
    if not rows:
        return ""
    earlier = f'<details><summary>Earlier updates</summary>{listing(rows[2:])}</details>' if len(rows) > 2 else ""
    return f'<aside class="news" aria-labelledby="news-title"><h2 id="news-title">Latest updates</h2><div>{listing(rows[:2])}{earlier}</div></aside>'


def build():
    sections = ("Research", "Publications", "Projects", "Contributions", "Experience", "Contact")
    nav = ''.join(f'<a href="#{name.lower()}">{name}</a>' for name in sections) + '<a href="/blog/">Blog</a>'
    downloads = '<a href="documents/anik-tahabilder-security-researcher-resume.pdf" download>Résumé PDF</a><a href="cv.html">Full CV page</a>'
    research = ''.join(f'<article class="research-card"><div class="rc-head"><svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[icon]}</svg><h3>{escape(title)}</h3></div><p>{escape(description)}</p>{pills(tags)}{research_work(title)}</article>' for icon, title, description, tags in data["research"])
    skills = ''.join(f'<div><dt>{escape(name)}</dt><dd>{two_rows(value.split(", "))}</dd></div>' for name, value in data["skills"].items())
    publications = data["publications"]
    filters = options("year", "Year", sorted({item["year"] for item in publications if item["year"]}, reverse=True))
    filters += options("topic", "Topic", sorted({item["topic"] for item in publications}))
    filters += options("kind", "Type", sorted({item["kind"] for item in publications}))
    categories = ["All projects", *dict.fromkeys(item["category"] for item in data["projects"])]
    project_filters = ''.join(f'<button type="button" data-category="{escape(name) if i else ""}" aria-pressed="{str(i == 0).lower()}">{escape(name)}</button>' for i, name in enumerate(categories))
    tabs = []
    contributions = []
    for index, (title, rows) in enumerate((key, rows) for key, rows in data["contributions"].items() if rows):
        tabs.append(f'<button type="button" id="tab-{index}" role="tab" aria-selected="{str(index == 0).lower()}" aria-controls="panel-{index}" tabindex="{0 if index == 0 else -1}">{escape(title)}</button>')
        items = ''.join(f'<article>{card_head(name, "cap" if title == "Teaching" else "code", extra=contribution_link(url))}<p>{escape(description)}</p></article>' for name, description, url, label in rows)
        contributions.append(f'<div id="panel-{index}" class="contribution-grid" role="tabpanel" aria-labelledby="tab-{index}" tabindex="0"{" hidden" if index else ""}>{items}</div>')
    certificates = [certificate(item) for item in data["certificates"]]
    cert_topics = ["All", *dict.fromkeys(item["topic"] for item in data["certificates"])]
    cert_filters = ''.join(f'<button type="button" data-topic="{escape(name) if i else ""}" aria-pressed="{str(i == 0).lower()}">{escape(name)}</button>' for i, name in enumerate(cert_topics))
    page = Template((SOURCE / "page.html").read_text()).substitute(
        nav=nav, downloads=downloads, profiles=profile_links(PROFILE_LINKS), updates=news(data["updates"]),
        research=research, skills=skills, pub_filters=filters,
        publications=''.join(publication(item, i) for i, item in enumerate(publications)),
        projects=''.join(project(item, i) for i, item in enumerate(data["projects"])),
        project_filters=project_filters, contribution_tabs=''.join(tabs), contributions=''.join(contributions),
        experience='<div class="timeline-groups">' + ''.join(timeline(title, rows) for title, rows in data["experience"].items()) + '</div>',
        certificates=''.join(certificates), cert_filters=cert_filters,
    )
    (ROOT / "index.html").write_text("<!-- Generated by _portfolio/build.py -->\n" + page)
    from blog import build_blog
    template = (SOURCE / "page.html").read_text()
    start = template.index('<button class="theme"')
    theme_button = template[start:template.index("</button>", start) + len("</button>")]
    versions = re.search(r'portfolio\.css\?v=(\d+).*?portfolio\.js\?v=(\d+)', template, re.S)
    print("blog posts:", build_blog(theme_button, versions.group(1), versions.group(2)))


if __name__ == "__main__":
    build()
