from hashlib import sha256
#!/usr/bin/env python3
"""Generate opt-in learning content and validate standalone published pages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
import re
from xml.etree import ElementTree as ET
from publish_astronomy_vi import publish as publish_astronomy_vi

ROOT = Path("site")
BASE = "https://carboevera.com"
LOCALES = ("en", "vi", "fr")

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = self.title = self.description = self.canonical = ""
        self.ids = set()
        self.duplicates = set()
        self.h1 = 0
        self.article = 0
        self.in_title = False
        self.noindex = False
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html": self.lang = a.get("lang", "")
        if tag == "title": self.in_title = True
        if tag == "h1": self.h1 += 1
        if tag == "article": self.article += 1
        if tag == "meta" and a.get("name") == "description": self.description = a.get("content", "")
        if tag == "meta" and a.get("name") == "robots": self.noindex = "noindex" in a.get("content", "").lower()
        if tag == "link" and a.get("rel") == "canonical": self.canonical = a.get("href", "")
        if a.get("id"):
            if a["id"] in self.ids: self.duplicates.add(a["id"])
            self.ids.add(a["id"])
    def handle_endtag(self, tag):
        if tag == "title": self.in_title = False
    def handle_data(self, data):
        if self.in_title: self.title += data

def main():
    entries = []
    errors = []
    for lang in LOCALES:
        for path in sorted((ROOT / lang).rglob("index.html")):
            source = path.read_text(encoding="utf-8")
            # Opt-in only; legacy pages are not modified.
            if not re.search(r'<body\b[^>]*\bdata-content-schema="1"', source):
                continue
            p = Page()
            p.feed(source)
            route = "/" + path.parent.relative_to(ROOT).as_posix() + "/"
            checks = [(p.lang == lang, "locale"), (bool(p.title.strip()), "title"),
                      (bool(p.description.strip()), "description"), (p.canonical == BASE + route, "canonical"),
                      (p.h1 == 1, "exactly one h1"), (p.article >= 1, "static article"),
                      (not p.duplicates, "duplicate IDs")]
            errors.extend(f"{route}: {label}" for ok, label in checks if not ok)
            if not p.noindex:
                entries.append({"locale":lang,"url":route,"title":p.title.strip(),"description":p.description})
    if errors: raise SystemExit("\n".join(errors))
    out = ROOT / "data" / "static-content.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(entries, ensure_ascii=False, indent=2) + "\n"
    if not out.exists() or out.read_text(encoding="utf-8") != data:
        out.write_text(data, encoding="utf-8")
    # Preserve existing sitemap entries and add only approved standalone pages.
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", ns)
    sitemap = ROOT / "sitemap.xml"
    tree = ET.parse(sitemap) if sitemap.exists() else ET.ElementTree(ET.Element(f"{{{ns}}}urlset"))
    root = tree.getroot()
    if root.tag != f"{{{ns}}}urlset":
        raise SystemExit("Expected a URL sitemap; refusing to overwrite a sitemap index")
    existing = {e.text for e in root.findall(f"{{{ns}}}url/{{{ns}}}loc")}
    changed = not sitemap.exists()
    for entry in entries:
        url = BASE + entry["url"]
        if url not in existing:
            node = ET.SubElement(root, f"{{{ns}}}url")
            ET.SubElement(node, f"{{{ns}}}loc").text = url
            existing.add(url)
            changed = True
    if changed:
        tree.write(sitemap, encoding="utf-8", xml_declaration=True)
    print(f"Validated {len(entries)} indexable standalone content pages")

def version_reader_assets():
    """Refresh reader fonts and preferences together after generating HTML."""
    versions = {
        name: sha256((ROOT / name).read_bytes()).hexdigest()[:12]
        for name in ("reader.css", "reader.js")
    }
    asset = re.compile(r'((?:href|src)="/)(reader\.(?:css|js))(?:\?[^"]*)?"')
    for path in ROOT.rglob("*.html"):
        original = path.read_text(encoding="utf-8")
        revised = asset.sub(
            lambda match: f'{match[1]}{match[2]}?v={versions[match[2]]}"',
            original,
        )
        if revised != original:
            path.write_text(revised, encoding="utf-8")


# --- Brand identity (owner decision 2026-12-13): Carbo character icon ---
# Pages generated earlier in the Pages workflow (chapter, listening, apps,
# knowledge review...) do not pass through build_site.py, so ensure every
# deployed HTML page carries the Carbo favicon set + og:image/Twitter card.
# Idempotent: pages that already declare og:image are left untouched.
BRAND_ALT = {
    "en": "Carbo, the blue astronaut Child of Stars, flying beside a black hole",
    "vi": "Carbo, đứa trẻ của những vì sao màu xanh đội mũ phi hành gia, bay cạnh hố đen",
    "fr": "Carbo, l’enfant des étoiles bleu en casque d’astronaute, volant près d’un trou noir",
    "zh-Hans": "Carbo，蓝色的星辰之子宇航员，在黑洞旁飞行",
    "ja": "ブラックホールのそばを飛ぶ、青い宇宙飛行士の星の子カルボ",
}
BRAND_ICON_LINKS = (
    '<link rel="icon" href="/favicon.ico" sizes="any">'
    '<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16x16.png">'
    '<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32x32.png">'
    '<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48x48.png">'
    '<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">'
    '<link rel="icon" type="image/png" sizes="192x192" href="/icon-192.png">'
    '<link rel="icon" type="image/png" sizes="512x512" href="/icon-512.png">'
    '<link rel="apple-touch-icon" sizes="180x180" href="/apple-touch-icon.png">'
)

def _brand_attr(source, pattern):
    match = re.search(pattern, source)
    return match.group(1) if match else ""

def ensure_brand_head():
    """Add Carbo favicon/OG/Twitter (and home JSON-LD logo) where missing."""
    for path in ROOT.rglob("*.html"):
        source = path.read_text(encoding="utf-8")
        if "og:image" in source or "</head>" not in source:
            continue
        if re.search(r'http-equiv="refresh" content="0', source):
            path.write_text(source.replace("</head>", BRAND_ICON_LINKS + "</head>", 1), encoding="utf-8")
            continue
        rel = path.relative_to(ROOT)
        route = "/" + rel.parent.as_posix() + "/" if rel.name == "index.html" and rel.parent.as_posix() != "." else ("/" if rel.name == "index.html" else "/" + rel.as_posix())
        lang = _brand_attr(source, r'<html[^>]*\blang="([^"]+)"') or "en"
        alt = BRAND_ALT.get(lang, BRAND_ALT["en"])
        title = _brand_attr(source, r'<meta property="og:title" content="([^"]*)"')
        if not title:
            title = re.sub(r"\s*\|\s*CarboEvera\s*$", "", _brand_attr(source, r"<title>([^<]*)</title>")).replace('"', "&quot;")
        desc = _brand_attr(source, r'<meta property="og:description" content="([^"]*)"') or _brand_attr(source, r'<meta name="description" content="([^"]*)"')
        canonical = _brand_attr(source, r'<link rel="canonical" href="([^"]+)"') or (BASE + route)
        # Some generators strip og:*/twitter:* when rebuilding a page, so add
        # each tag only when missing (favicon links may already be present).
        block = "" if "favicon-96x96" in source else BRAND_ICON_LINKS
        for marker, tag in (
            ('property="og:title"', f'<meta property="og:title" content="{title}">'),
            ('property="og:description"', f'<meta property="og:description" content="{desc}">' if desc else ""),
            ('property="og:type"', '<meta property="og:type" content="website">'),
            ('property="og:site_name"', '<meta property="og:site_name" content="CarboEvera">'),
            ('property="og:url"', f'<meta property="og:url" content="{canonical}">'),
            ('property="og:image"', '<meta property="og:image" content="https://carboevera.com/og-carbo.jpg">'
             '<meta property="og:image:type" content="image/jpeg">'
             '<meta property="og:image:width" content="1200">'
             '<meta property="og:image:height" content="630">'
             f'<meta property="og:image:alt" content="{alt}">'),
            ('name="twitter:card"', '<meta name="twitter:card" content="summary_large_image">'),
            ('name="twitter:title"', f'<meta name="twitter:title" content="{title}">'),
            ('name="twitter:description"', f'<meta name="twitter:description" content="{desc}">'),
            ('name="twitter:image"', '<meta name="twitter:image" content="https://carboevera.com/og-carbo.jpg">'
             f'<meta name="twitter:image:alt" content="{alt}">'),
        ):
            if marker not in source:
                block += tag
        if route in ("/", "/en/", "/vi/", "/fr/") and "application/ld+json" not in source:
            logo = {"@type": "ImageObject", "url": "https://carboevera.com/icon-512.png", "width": 512, "height": 512}
            data = {"@context": "https://schema.org", "@graph": [
                {"@type": "Organization", "@id": "https://carboevera.com/#organization",
                 "name": "CarboEvera", "url": "https://carboevera.com/", "logo": logo,
                 "image": "https://carboevera.com/og-carbo.jpg"},
                {"@type": "WebSite", "@id": "https://carboevera.com/#website",
                 "name": "CarboEvera", "url": "https://carboevera.com/",
                 "inLanguage": lang if lang in ("en", "vi", "fr") else "en",
                 "publisher": {"@id": "https://carboevera.com/#organization"}}]}
            block += '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + "</script>"
        path.write_text(source.replace("</head>", block + "</head>", 1), encoding="utf-8")


if __name__ == "__main__":
    publish_astronomy_vi(ROOT)
    main()
    version_reader_assets()
    ensure_brand_head()
