"""SEO/readability fix for science Wiki articles (Astronomy/Cosmology/Planetary).

Idempotent post-processor for generated article HTML:
- indexable robots, meta description = og description, twitter aligned,
  og:locale, canonical + hreflang vi/en/fr/x-default verified/added.
- Drawer/lightbox pseudo-headings demoted so h1 is the first heading.
- h3 subsections get stable anchor ids.
- Long wall paragraphs split into short <p> chunks; semicolon enumerations
  become real <ul> lists. Article region only; figures/nav untouched.
- Every bullet/numbered list item (<li>) starts with a capital letter
  (chốt Thọ 2026-12-17), except terms whose casing is meaningful
  (pH, mRNA, e.g., i.e.).
Run: python3 tools/wiki_seo_fix.py
"""
import re
from html import escape, unescape
from pathlib import Path
import unicodedata

BASE = Path(__file__).resolve().parents[1]
HOST = "https://carboevera.com"
SLUGS = ("astronomy", "cosmology", "planetary-science", "geography")
LOCALES = ("vi", "en", "fr")
OG_LOCALE = {"vi": "vi_VN", "en": "en_US", "fr": "fr_FR"}


def text_of(html):
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", html))).strip()


def slugify(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60] or "section"


def sentences(html):
    # Split inner HTML at sentence ends outside tags (strong/em/a only here).
    parts = re.split(
        r"(?<=[.!?])\s+(?=(?:<[^>]+>)*[A-ZÀ-Ỹ0-9“«\"'(])"
        r"|(?<=</strong>)\s+(?=[A-ZÀ-Ỹ0-9])"
        r"|\s+(?=<strong>[A-ZÀ-Ỹ0-9][^<]{0,60}[.:]</strong>)",
        html.strip())
    return [p.strip() for p in parts if p.strip()]


def split_paragraph(attrs, inner):
    plain = text_of(inner)
    if len(plain) <= 380:
        return f"<p{attrs}>{inner}</p>"
    # Semicolon enumeration -> intro paragraph + real list.
    if inner.count("; ") >= 3 and "<a " not in inner:
        segs = [s.strip() for s in inner.split("; ") if s.strip()]
        if len(segs) >= 4 and all(len(text_of(s)) >= 12 for s in segs[1:]):
            intro, items = segs[0], segs[1:]
            # Keep a leading label sentence with the intro when present.
            out = ""
            if intro:
                out += f"<p{attrs}>{intro.rstrip('.') + ('.' if not intro.endswith(('.', ':')) else '')}</p>"
            lis = "".join(
                f"<li>{i if i.endswith(('.', '!', '?')) else i + '.'}</li>"
                for i in items)
            return out + f'<ul class="ce-wiki-list">{lis}</ul>'
    chunks, cur = [], ""
    for sent in sentences(inner):
        if cur and len(text_of(cur)) + 1 + len(text_of(sent)) > 330:
            chunks.append(cur)
            cur = sent
        else:
            cur = f"{cur} {sent}" if cur else sent
    if cur:
        chunks.append(cur)
    if len(chunks) <= 1:
        return f"<p{attrs}>{inner}</p>"
    return "".join(f"<p{attrs if i == 0 else ''}>{c}</p>"
                   for i, c in enumerate(chunks))


# Terms whose initial casing is meaningful; never force-capitalise these.
KEEP_CASE = ("pH", "mRNA", "tRNA", "rRNA", "e.g.", "i.e.", "etc.")


def capitalise_li(match):
    """Bullet/numbered item must start with a capital letter (§21.1)."""
    attrs, inner = match.group(1), match.group(2)
    # Walk past leading tags/entities/quotes to the first real character.
    pos = 0
    while True:
        tag = re.match(r"\s*(?:<[^>]+>|&[a-zA-Z#0-9]+;|[\s\"“«'(\u2018])", inner[pos:])
        if not tag:
            break
        pos += tag.end()
    if pos >= len(inner) or not inner[pos].isalpha():
        return match.group(0)  # starts with a digit/symbol: leave as is
    if inner[pos:].startswith(KEEP_CASE):
        return match.group(0)
    return f"<li{attrs}>{inner[:pos]}{inner[pos].upper()}{inner[pos+1:]}</li>"


def fix_article(html):
    m = re.search(r'(<article class="reader" id="scrollReader">)(.*?)(</article>)',
                  html, re.S)
    if not m:
        return html
    art = m.group(2)
    # Stable ids on h3 subsections.
    seen = set(re.findall(r'id="([^"]+)"', html))

    def h3(match):
        attrs, inner = match.group(1), match.group(2)
        if "id=" in attrs:
            return match.group(0)
        base = slugify(text_of(inner))
        sid, n = base, 2
        while sid in seen:
            sid = f"{base}-{n}"; n += 1
        seen.add(sid)
        return f'<h3 id="{sid}"{attrs}>{inner}</h3>'

    art = re.sub(r"<h3([^>]*)>(.*?)</h3>", h3, art, flags=re.S)
    art = re.sub(r"<p([^>]*)>(.*?)</p>",
                 lambda mm: split_paragraph(mm.group(1), mm.group(2)),
                 art, flags=re.S)
    art = re.sub(r"<li([^>]*)>(.*?)</li>", capitalise_li, art, flags=re.S)
    return html[:m.start(2)] + art + html[m.end(2):]


def set_meta(html, attr, key, value):
    pat = re.compile(rf'<meta {attr}="{re.escape(key)}" content="[^"]*">')
    tag = f'<meta {attr}="{key}" content="{escape(value, quote=True)}">'
    if pat.search(html):
        return pat.sub(lambda _: tag, html, count=1)
    return html.replace("</head>", tag + "</head>", 1)


def fix_head(html, loc, slug):
    url = f"{HOST}/{loc}/wiki/{slug}/"
    og = re.search(r'<meta property="og:description" content="([^"]*)"', html)
    desc = unescape(og.group(1)) if og else ""
    if len(desc) > 158:
        desc = desc[:155].rsplit(" ", 1)[0] + "…"
    title = re.search(r"<title>(.*?)</title>", html, re.S)
    title = unescape(title.group(1)).strip() if title else "CarboEvera"
    # Indexable: generated shell carried noindex from the preface template.
    html = re.sub(r'<meta name="robots" content="[^"]*">',
                  '<meta name="robots" content="index,follow">', html, count=1)
    if 'name="robots"' not in html:
        html = html.replace("</head>",
                            '<meta name="robots" content="index,follow"></head>', 1)
    html = set_meta(html, "name", "description", desc)
    html = set_meta(html, "property", "og:description", desc)
    html = set_meta(html, "property", "og:title", title)
    html = set_meta(html, "property", "og:url", url)
    html = set_meta(html, "property", "og:locale", OG_LOCALE[loc])
    html = set_meta(html, "name", "twitter:title", title)
    html = set_meta(html, "name", "twitter:description", desc)
    # og:image: first article figure when available (not the Reality cover).
    fig = re.search(r'<figure[^>]*>.*?<img[^>]+src="([^"]+)"', html, re.S)
    if fig:
        img = fig.group(1)
        if img.startswith("/"):
            img = HOST + img
        if img.startswith("http"):
            html = set_meta(html, "property", "og:image", img)
            html = set_meta(html, "name", "twitter:image", img)
            html = re.sub(r'<meta property="og:image:type" content="[^"]*">',
                          "", html)
    # Canonical + hreflang set.
    html = re.sub(r'<link rel="(?:canonical|alternate)"[^>]*>', "", html)
    links = f'<link rel="canonical" href="{url}">'
    for lang in LOCALES:
        links += (f'<link rel="alternate" hreflang="{lang}" '
                  f'href="{HOST}/{lang}/wiki/{slug}/">')
    links += (f'<link rel="alternate" hreflang="x-default" '
              f'href="{HOST}/en/wiki/{slug}/">')
    if "ce-wiki-list" not in html.split("</head>")[0]:
        links += ("<style>.reader .ce-wiki-list{margin:.4em 0 1em 1.2em;"
                  "padding:0;list-style:disc}.reader .ce-wiki-list li{"
                  "margin:.35em 0;line-height:1.65}</style>")
    return html.replace("</head>", links + "</head>", 1)


def demote_chrome_headings(html):
    """Drawer/lightbox h3s sit before/after the article; h1 must lead."""
    def repl(m):
        return f'<p class="ce-chrome-title"{m.group(1)}>{m.group(2)}</p>'
    # Everything before <main>, plus the lightbox title after </main>.
    head, sep, rest = html.partition('<main id="main">')
    head = re.sub(r"<h3([^>]*)>(.*?)</h3>", repl, head, flags=re.S)
    main, sep2, tail = rest.partition("</main>")
    tail = re.sub(r'<h3 id="wikiLightboxTitle"([^>]*)>(.*?)</h3>',
                  r'<p id="wikiLightboxTitle"\1>\2</p>', tail, flags=re.S)
    return head + sep + main + sep2 + tail


def main():
    for slug in SLUGS:
        for loc in LOCALES:
            p = BASE / "site" / loc / "wiki" / slug / "index.html"
            if not p.exists():
                print("missing", p); continue
            html = p.read_text("utf-8")
            fixed = fix_head(demote_chrome_headings(fix_article(html)), loc, slug)
            if fixed != html:
                p.write_text(fixed, "utf-8")
            print(loc, slug, "ok", len(fixed))


if __name__ == "__main__":
    main()
