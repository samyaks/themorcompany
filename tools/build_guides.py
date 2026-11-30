#!/usr/bin/env python3
"""Build the Flywheel guide pages from content/guides/*.md.

Writes public/flywheel/guides/index.html, one page per guide at
public/flywheel/guides/<slug>/index.html, and public/sitemap.xml.

Needs Python 3 and pandoc. Run from the repo root:

    python3 tools/build_guides.py

Commit the generated files: Cloudflare has no build step and serves public/ as is.
"""
import html
import json
import shutil
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "guides"
PUBLIC = ROOT / "public"
OUT = PUBLIC / "flywheel" / "guides"
SITE = "https://themorcompany.com"
PUBLISHED = "2026-11-29"
UPDATED = "2026-11-29"
UPDATED_LABEL = "November 29, 2026"

# Order on the hub page, short name, meta description (155 characters at most) and two related guides.
GUIDES = [
    ("home-services", "Home services",
     "How HVAC, plumbing, electrical and roofing companies get found on Google Maps, ChatGPT and other AI assistants, with a checklist and sources.",
     ["auto-repair", "real-estate"]),
    ("restaurants", "Restaurants and cafes",
     "How restaurants and cafes get found on Google Maps and in AI answers, and booked by Google's AI Mode, with a checklist, menu schema and FAQ.",
     ["retail", "fitness"]),
    ("dental", "Dental practices",
     "How dental practices get found on Google and ChatGPT: treatment pages, health directories and reviews you can answer without breaking HIPAA.",
     ["law-firms", "salons-spas"]),
    ("law-firms", "Small law firms",
     "How small law firms get found on Google and in AI answers: legal directories, practice-area pages, fast callbacks and state advertising rules.",
     ["accounting", "dental"]),
    ("fitness", "Fitness studios and gyms",
     "How fitness studios and gyms get found and booked on Google and AI assistants: live schedules, intro offers, class pages and reviews.",
     ["salons-spas", "restaurants"]),
    ("salons-spas", "Salons, spas and med spas",
     "How salons, spas and med spas get found and booked on Google and in AI answers, through booking apps and their own Google profile.",
     ["fitness", "dental"]),
    ("auto-repair", "Auto repair shops",
     "How independent auto repair shops get found on Google and AI search, including what to do when Google's AI calls your shop.",
     ["home-services", "retail"]),
    ("real-estate", "Real estate agents",
     "How real estate agents get found online and in AI answers: portal profiles, closed-sale reviews, neighborhood pages and advertising rules.",
     ["home-services", "law-firms"]),
    ("accounting", "Accounting and tax firms",
     "How accounting and tax firms get found on Google and AI assistants: niche pages, verifiable credentials, consistent listings and reviews.",
     ["law-firms", "real-estate"]),
    ("retail", "Independent retail stores",
     "How independent retail stores get found on Google, Maps and AI shopping: show your local inventory, fix your profile and let AI crawlers in.",
     ["restaurants", "auto-repair"]),
]

HUB_TITLE = "How small businesses get found on Google, Maps and AI answers"
HUB_DESCRIPTION = ("Ten free, sourced guides on how local businesses get found on Google, Maps and AI answers, "
                   "one for each industry, with checklists and FAQs.")
HUB_LEDE = (
    "Ten free, sourced guides, one for each of ten kinds of local business. Each one starts "
    "with the short answer, then gives a checklist, the structured data to add and "
    "answers to the questions owners ask most."
)

ORG = {"@type": "Organization", "name": "The Mor Company", "url": SITE + "/",
       "logo": {"@type": "ImageObject", "url": SITE + "/logo.svg"}}

CTA = """      <aside class="guide-cta">
        <h2>See how your business shows up</h2>
        <p>Flywheel, now in early access, shows where your business appears on Google Maps and in AI answers, and what to fix.</p>
        <p class="cta"><a class="button" href="/go/flywheel">Ask for early access</a></p>
      </aside>"""

HEADER = """  <header class="site">
    <div class="wrap">
      <a class="brand" href="/" aria-label="The Mor Company home"><img src="/logo.svg" alt="mor" height="32"></a>
      <nav class="main" aria-label="Main"><a href="/#products">Products</a><a href="/recap/">Studio Recap</a><a href="/flywheel/" aria-current="true">Flywheel</a><a href="/contact/">Contact</a></nav>
    </div>
  </header>"""

FOOTER = """  <footer class="site">
    <div class="wrap cols">
      <div>
        <p>&copy; 2026 Masala Club LLC, doing business as The Mor Company</p>
        <p>Bellingham, Washington, USA</p>
        <p><a href="mailto:hello@themorcompany.com">hello@themorcompany.com</a></p>
      </div>
      <nav aria-label="Policies">
        <a href="/terms/">Terms</a>
        <a href="/privacy/">Privacy</a>
        <a href="/refunds/">Refunds and cancellations</a>
        <a href="/contact/">Contact</a>
      </nav>
    </div>
  </footer>"""


def esc(s):
    return html.escape(s, quote=True)


def plain(md):
    """Markdown to plain text, for JSON-LD that must match the visible text."""
    out = subprocess.run(["pandoc", "-f", "gfm", "-t", "plain", "--wrap=none"],
                         input=md, capture_output=True, text=True, check=True).stdout
    return re.sub(r"\s+", " ", out).strip()


def jsonld(obj):
    s = json.dumps(obj, ensure_ascii=False, indent=2)
    return '  <script type="application/ld+json">\n' + s.replace("</", "<\\/") + "\n  </script>"


def parse(md_text):
    lines = md_text.splitlines()
    assert lines[0].startswith("# "), "first line must be the H1"
    title = lines[0][2:].strip()
    body = lines[1:]
    # Drop a doc byline ("Nov 29, 2026 · @name") right under the title; the page shows its own date line.
    head = [l for l in body[:3] if not re.match(r"^\w{3} \d{1,2}, \d{4} · ", l)]
    body = head + body[3:]
    text = "\n".join(body).strip() + "\n"
    paras = re.split(r"\n[ \t]*\n", text)
    lede_md = paras[0].strip()
    assert not re.match(r"^(#|-|\||```|\d+\.)", lede_md), "the guide must open with an intro paragraph"
    rest = "\n\n".join(paras[1:])
    # FAQ: each question is a paragraph that starts with a bold question. Any paragraph
    # that doesn't is more of the current answer.
    faq = []
    m = re.search(r"^##\s+FAQs?\s*$(.*?)(?=^## |\Z)", rest, re.S | re.M)
    assert m, "the guide needs a ## FAQ section"
    for block in re.split(r"\n[ \t]*\n", m.group(1).strip()):
        q = re.match(r"^\*\*(.+?)\*\*\s*(.*)$", block.strip(), re.S)
        if q:
            assert q.group(1).strip().endswith("?"), f"FAQ question should end in ?: {q.group(1)}"
            faq.append([q.group(1).strip(), q.group(2).strip()])
        elif faq:
            faq[-1][1] += "\n\n" + block.strip()
    assert faq, "the FAQ section has no questions"
    faq = [(plain(q), plain(a)) for q, a in faq]
    return title, lede_md, rest, faq


def pandoc(md, inline=False):
    out = subprocess.run(
        ["pandoc", "-f", "gfm", "-t", "html5", "--no-highlight", "--wrap=none"],
        input=md, capture_output=True, text=True, check=True,
    ).stdout.strip()
    if inline:
        out = re.sub(r"^<p>(.*)</p>$", r"\1", out, flags=re.S)
    # Let wide tables and code scroll sideways on phones without losing table semantics.
    out = re.sub(r"<table>(.*?)</table>",
                 r'<div class="table-scroll" tabindex="0" role="region" aria-label="Table">'
                 r"<table>\1</table></div>", out, flags=re.S)
    out = re.sub(r"<pre(?=[ >])", '<pre tabindex="0"', out)
    return out


def page(title, description, canonical, head_jsonld, main_html):
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title) if len(title) > 60 else esc(title) + " | The Mor Company"}</title>
  <meta name="description" content="{esc(description)}">
  <link rel="canonical" href="{canonical}">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:site_name" content="The Mor Company">
  <link rel="icon" href="/favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="/styles.css">
{head_jsonld}
</head>
<body>
{HEADER}
  <main>
    <div class="wrap">
{main_html}
    </div>
  </main>
{FOOTER}
</body>
</html>
"""


def breadcrumbs(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u}
                                for i, (n, u) in enumerate(items)]}


def crumb_html(items):
    links = []
    for i, (name, url) in enumerate(items):
        if i == len(items) - 1:
            links.append(f'<span aria-current="page">{esc(name)}</span>')
        else:
            links.append(f'<a href="{url.replace(SITE, "")}">{esc(name)}</a>')
    sep = ' <span aria-hidden="true">/</span> '
    return '      <nav class="crumbs" aria-label="Breadcrumb">' + sep.join(links) + "</nav>"


def build():
    listed = {g[0] for g in GUIDES}
    for md in CONTENT.glob("*.md"):
        if md.stem not in listed:
            print(f"Warning: {md.name} is not in GUIDES, so it isn't built.")
    # Start clean so a removed or renamed guide doesn't stay live.
    if OUT.exists():
        shutil.rmtree(OUT)
    data = {}
    for slug, short, description, related in GUIDES:
        assert len(description) <= 155, slug
        title, lede_md, rest, faq = parse((CONTENT / f"{slug}.md").read_text(encoding="utf-8"))
        data[slug] = dict(slug=slug, short=short, related=related, title=title,
                          lede_md=lede_md, rest=rest, faq=faq,
                          description=description)

    hub_url = f"{SITE}/flywheel/guides/"
    base_crumbs = [("The Mor Company", SITE + "/"), ("Flywheel", SITE + "/flywheel/"), ("Guides", hub_url)]

    for d in data.values():
        url = f"{hub_url}{d['slug']}/"
        crumbs = base_crumbs + [(d["short"], url)]
        graph = [
            {"@context": "https://schema.org", "@type": "Article", "headline": d["title"],
             "description": d["description"], "datePublished": PUBLISHED, "dateModified": UPDATED,
             "author": ORG, "publisher": ORG, "mainEntityOfPage": url, "inLanguage": "en-US",
             "isPartOf": {"@type": "CollectionPage", "@id": hub_url, "name": HUB_TITLE}},
            breadcrumbs(crumbs),
        ]
        if d["faq"]:
            graph.append({"@context": "https://schema.org", "@type": "FAQPage",
                          "mainEntity": [{"@type": "Question", "name": q,
                                          "acceptedAnswer": {"@type": "Answer", "text": a}}
                                         for q, a in d["faq"]]})
        related = "\n".join(
            f'        <li><a href="/flywheel/guides/{r}/">{esc(data[r]["title"])}</a></li>' for r in d["related"])
        main_html = "\n".join([
            crumb_html(crumbs),
            f"      <h1>{esc(d['title'])}</h1>",
            f'      <p class="updated">By The Mor Company. Updated {UPDATED_LABEL}.</p>',
            f'      <p class="lede">{pandoc(d["lede_md"], inline=True)}</p>',
            '      <article class="guide">',
            pandoc(d["rest"]),
            "      </article>",
            CTA,
            "      <h2>Related guides</h2>",
            '      <ul class="related">',
            related,
            f'        <li><a href="/flywheel/guides/">All guides for local businesses</a></li>',
            "      </ul>",
            '      <p class="updated">This guide is general information, not legal advice. Rules differ by state and change over time, so check the ones that apply to you.</p>',
        ])
        out = OUT / d["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(d["title"], d["description"], url,
                            "\n".join(jsonld(g) for g in graph), main_html), encoding="utf-8")

    # Hub page
    cards = "\n".join(
        f"""        <a class="card guide-card" href="/flywheel/guides/{d['slug']}/">
          <h3>{esc(d['short'])}</h3>
          <p>{esc(d['description'])}</p>
        </a>""" for d in data.values())
    hub_graph = [
        {"@context": "https://schema.org", "@type": "CollectionPage", "@id": hub_url, "url": hub_url,
         "name": HUB_TITLE, "description": HUB_LEDE, "publisher": ORG, "inLanguage": "en-US",
         "hasPart": [{"@type": "Article", "headline": d["title"], "url": f"{hub_url}{d['slug']}/"}
                     for d in data.values()]},
        breadcrumbs(base_crumbs),
        {"@context": "https://schema.org", **ORG},
    ]
    hub_main = "\n".join([
        crumb_html(base_crumbs),
        f"      <h1>{esc(HUB_TITLE)}</h1>",
        f'      <p class="updated">By The Mor Company. Updated {UPDATED_LABEL}.</p>',
        f'      <p class="lede">{esc(HUB_LEDE)}</p>',
        "      <h2>Pick your industry</h2>",
        '      <div class="cards">',
        cards,
        "      </div>",
        "      <h2>What most of the guides agree on</h2>",
        "      <ul>",
        "        <li>Start with your Google Business Profile and its primary category. Real estate agents start with Zillow and Realtor.com.</li>",
        "        <li>Recent reviews, and your replies to them, weigh heavily when people choose who to call.</li>",
        "        <li>AI assistants read listings and directories, not only your website, so keep your name, address and phone the same everywhere.</li>",
        "        <li>Let the AI search crawlers in. An llms.txt file is optional, and Google Search ignores it.</li>",
        "      </ul>",
        CTA,
    ])
    (OUT / "index.html").write_text(
        page(HUB_TITLE, HUB_DESCRIPTION, hub_url, "\n".join(jsonld(g) for g in hub_graph), hub_main)
        .replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">'),
        encoding="utf-8")

    # Sitemap of every page on the site
    urls = []
    for p in sorted(PUBLIC.rglob("index.html")):
        rel = p.parent.relative_to(PUBLIC).as_posix()
        urls.append(SITE + "/" + ("" if rel == "." else rel + "/"))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        lastmod = f"<lastmod>{UPDATED}</lastmod>" if "/flywheel/guides/" in u else ""
        xml.append(f"  <url><loc>{u}</loc>{lastmod}</url>")
    xml.append("</urlset>")
    (PUBLIC / "sitemap.xml").write_text("\n".join(xml) + "\n", encoding="utf-8")
    print(f"Built {len(data)} guides, the hub and a sitemap with {len(urls)} pages.")


if __name__ == "__main__":
    build()
