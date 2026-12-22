#!/usr/bin/env python3
"""Search and AI-retrieval layer for the whole generated site. Runs last.

Every generator writes its own <head>; this step reads the finished pages and makes the
facts agree: one H1, one title and description, self canonical, reciprocal hreflang
between translations that really exist, matching Open Graph / Twitter tags, one JSON-LD
graph per page, a sitemap index and llms.txt. It never invents authors, dates or ratings:
a fact that is not on the page or in publishing/ is left out. Settings: publishing/seo/.
"""
from collections import defaultdict
from html import escape, unescape
from pathlib import Path
import json
import re
from xml.sax.saxutils import escape as xml

BASE = Path(__file__).resolve().parents[1]
SITE = BASE / "site"
HOST = "https://carboevera.com"
ORG, WEB = f"{HOST}/#organization", f"{HOST}/#website"
OG_LOCALE = {"en": "en_US", "vi": "vi_VN", "fr": "fr_FR", "ja": "ja_JP", "zh-Hans": "zh_CN"}
PREFIXED = {"en", "vi", "fr", "ja", "zh-Hans"}
NAMES = {"en": "English", "vi": "Tiếng Việt", "fr": "Français"}
SERIES = {"en": "The Child of Stars", "vi": "Đứa trẻ của những vì sao", "fr": "L’Enfant des étoiles"}
DEFAULT_IMAGE = {
    "image": f"{HOST}/og-carbo.jpg", "image:type": "image/jpeg", "image:width": "1200", "image:height": "630",
    "image:alt": "Carbo, the blue astronaut Child of Stars, flying beside a black hole",
}

MANAGED = re.compile(
    r'\s*<(?:link rel="(?:canonical|alternate)"(?![^>]*type="application/rss)|'
    r'meta (?:name="(?:description|robots|keywords|twitter:[^"]*)"|property="og:[^"]*"))[^>]*>', re.I)
LD = re.compile(r'\s*<script type="application/ld\+json">(.*?)</script>', re.S)
OUTLINE = re.compile(r"^/(?:en|vi|fr)/learn/(?:astronomy|biology|geography|physics)/\d\d-\d\d-")
WIKI = {"en": "Encyclopedia", "vi": "Bách khoa tri thức", "fr": "Encyclopédie"}
RECORD_LINE = re.compile(r"^(?:Knowledge domains?|Domains?|Fields?|Lĩnh vực|Domaines?|Epistemic status|Trạng thái nhận thức|Statut épistémique)\b[^:]{0,30}:", re.I)
SOURCES = {
    "en": (r"The numbers behind this page follow (.*?), so you can check them at the source\.",
           r"This lesson has not been written yet. Reference sources for the subject: \1."),
    "vi": (r"(?:Số liệu thật theo nguồn uy tín bên dưới\. )?Số liệu trong trang này theo (.*?), bạn có thể kiểm chứng ngay tại nguồn\.",
           r"Bài học này chưa được viết. Nguồn tham khảo của môn học: \1."),
    "fr": (r"(?:Données réelles dans les sources ci-dessous\. )?Les chiffres de cette page suivent (.*?), vérifiables à la source\.",
           r"Cette leçon n’est pas encore rédigée. Sources de référence de la matière : \1."),
}
COUNTERS = {"en": {"chapters": "chapter", "topics": "topic"}, "vi": {"chương": "chương số", "chủ đề": "chủ đề số"},
            "fr": {"chapitres": "chapitre", "sujets": "sujet"}}


def text_of(html):
    html = re.sub(r"<(script|style)\b.*?</\1>", " ", html, flags=re.S)
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", html))).strip()


def attr(tag, name):
    found = re.search(rf'\b{name}="([^"]*)"', tag)
    return unescape(found[1]) if found else ""


def main_of(html):
    found = re.search(r"<main\b[^>]*>(.*?)</main>", html, re.S)
    return found[1] if found else ""


class Page:
    def __init__(self, path):
        self.path = path
        relative = path.relative_to(SITE).as_posix()
        self.url = "/" + (relative[:-10] if relative.endswith("index.html") else relative)
        self.html = path.read_text("utf-8")
        self.head = self.html.split("</head>", 1)[0]
        self.lang = attr(re.search(r"<html[^>]*>", self.html)[0], "lang") or "en"
        self.title = unescape(re.search(r"<title>(.*?)</title>", self.head, re.S)[1]).strip()
        metas = {}
        for tag in re.findall(r"<meta [^>]*>", self.head):
            metas.setdefault(attr(tag, "name") or attr(tag, "property"), attr(tag, "content"))
        self.metas = metas
        self.description = metas.get("description", "").strip()
        self.noindex = "noindex" in metas.get("robots", "")
        refresh = re.search(r'http-equiv="refresh"[^>]*url=([^">]+)', self.head, re.I)
        self.refresh = refresh[1].strip().replace(HOST, "") if refresh else None
        if not self.refresh and re.search(r"<script>location\.replace\(", self.html):
            self.refresh = "script"
        links = re.findall(r"<link [^>]*>", self.head)
        self.canonical = next((attr(x, "href").replace(HOST, "") for x in links if attr(x, "rel") == "canonical"), "")
        self.alternates = {attr(x, "hreflang"): attr(x, "href").replace(HOST, "") for x in links
                           if attr(x, "rel") == "alternate" and attr(x, "hreflang")}
        self.siblings, self.modified = {}, None

    @property
    def is_document(self):
        return self.path.name == "index.html"

    @property
    def self_canonical(self):
        return self.canonical in ("", self.url)

    @property
    def indexable(self):
        return self.is_document and not self.noindex and not self.refresh and self.self_canonical

    @property
    def name(self):
        return re.sub(r"\s*\|[^|]*$", "", self.title)

    @property
    def label(self):
        """Short name for breadcrumbs and title suffixes."""
        if re.fullmatch(r"/\w\w/wiki/", self.url):
            return WIKI[self.lang]
        return self.name.split(" — ")[0]

    @property
    def key(self):
        """Address without its language, so translations of one page share it."""
        parts = self.url.strip("/").split("/")
        return "/".join(parts[1:] if parts[0] in PREFIXED else parts)


def is_outline(page):
    """A topic address that has a title and one template sentence but no lesson."""
    if not OUTLINE.match(page.url):
        return False
    body = main_of(page.html)
    return not re.search(r"<(?:iframe|canvas|h2|table|figure|img)\b", body) and len(text_of(body).split()) < 260


def one_h1(page):
    html = page.html
    # The print-only header of a story repeats the visible title.
    html = re.sub(r'(<div class="obs-print-head">.*?)<h1>(.*?)</h1>', r'\1<p class="obs-print-title">\2</p>', html, flags=re.S)
    html = html.replace(".obs-print-head h1{", ".obs-print-head .obs-print-title{")
    if not re.search(r"<h1\b", html):
        start = html.find("<main")
        found = re.compile(r'<(h2|div)( class="(?:sec|subj-title)"[^>]*)>(.*?)</\1>', re.S).search(html, max(start, 0))
        if found:
            html = html[:found.start()] + f"<h1{found[2]}>{found[3]}</h1>" + html[found.end():]
    html = re.sub(r'<div class="chap-title">(.*?)</div>', r'<h2 class="chap-title">\1</h2>', html, flags=re.S)
    page.html = html


FONTS = re.compile(r'<link href="(https://fonts\.googleapis\.com/css2[^"]*)" rel="stylesheet">')


def page_basics(page):
    """The skip link needs a target, a page has one main region, and web fonts must not hold back the text."""
    html = page.html
    mains = list(re.finditer(r"<main\b[^>]*>", html))
    if len(mains) == 2 and "</main>" not in html[mains[0].end():mains[1].start()]:
        inner_end = html.index("</main>", mains[1].end())
        html = html[:inner_end] + "</div>" + html[inner_end + 7:]
        html = html[:mains[1].start()] + "<div" + html[mains[1].start() + 5:]
    if 'href="#main"' in html and not re.search(r'\bid="main"', html):
        html = re.sub(r"<main\b(?![^>]*\bid=)", '<main id="main" tabindex="-1"', html, count=1)
    page.html = FONTS.sub(r'''<link rel="stylesheet" href="\1" media="print" onload="this.media='all'"><noscript><link rel="stylesheet" href="\1"></noscript>''', html)


def outline_text(page):
    pattern, wording = SOURCES[page.lang]
    page.html = re.sub(pattern, wording, page.html, count=1, flags=re.S)
    for old, new in COUNTERS[page.lang].items():
        page.html = page.html.replace(f"</strong><span>{old}</span>", f"</strong><span>{new}</span>", 1)


def link_translations(pages):
    groups = defaultdict(dict)
    parent = {}

    def root(u):
        while parent.setdefault(u, u) != u:
            u = parent[u]
        return u

    live = {p.url: p for p in pages if p.indexable}
    by_key = defaultdict(list)
    for p in live.values():
        by_key[p.key].append(p)
    for same in by_key.values():
        if len({p.lang for p in same}) == len(same):
            for p in same[1:]:
                parent[root(p.url)] = root(same[0].url)
    for p in live.values():
        for lang, target in p.alternates.items():
            other = live.get(target)
            if lang != "x-default" and other and other is not p and other.lang == lang \
                    and p.alternates.get(p.lang, p.url) == p.url and other.alternates.get(p.lang) == p.url:
                parent[root(other.url)] = root(p.url)
    for p in live.values():
        group = groups[root(p.url)]
        if p.lang in group:
            raise ValueError(f"Two {p.lang} pages in one translation group: {p.url} {group[p.lang].url}")
        group[p.lang] = p
    for group in groups.values():
        for p in group.values():
            p.siblings = group


def unique_titles(pages, live):
    """Add the section to titles that several indexable pages share."""
    for p in pages:
        if re.search(r"/sagas/saga-\d+/$", p.url) and p.lang in SERIES:
            p.title = f"{p.name} | {SERIES[p.lang]}"
    for _ in range(2):
        shared = defaultdict(list)
        for p in pages:
            if p.indexable:
                shared[p.title].append(p)
        for same in shared.values():
            if len(same) < 2:
                continue
            for p in same:
                trail = ancestors(p, live)
                section = trail[-1].label if trail else ""
                if section and section not in p.title:
                    p.title = f"{p.name} · {section} | CarboEvera"


def ancestors(page, live):
    parts, out = page.url.strip("/").split("/"), []
    home = f"/{page.lang}/" if page.lang in PREFIXED else "/en/"
    urls = [home] + ["/" + "/".join(parts[:i]) + "/" for i in range(1, len(parts))]
    for url in dict.fromkeys(urls):
        if url in live and url != page.url and live[url].lang == page.lang:
            out.append(live[url])
    return out


def clip(text, limit=300):
    return text if len(text) <= limit else text[:limit - 1].rsplit(" ", 1)[0].rstrip(",;:") + "…"


def describe(page, config):
    """Keep the page's own description; repair the ones that say nothing about it."""
    page.description = config["descriptions"].get(page.url, page.description)
    saga = re.search(r"/sagas/saga-\d+/$", page.url)
    if saga and not page.description.startswith(page.name):
        page.description = f"{page.name}. {page.description}"
    if RECORD_LINE.match(page.description):
        definition = re.search(r'<p\b[^>]*id="definition"[^>]*>(.*?)</p>', page.html, re.S)
        page.description = clip(text_of(definition[1])) if definition else ""
    if page.description:
        return
    for paragraph in re.findall(r"<p\b[^>]*>(.*?)</p>", main_of(page.html), re.S):
        words = text_of(paragraph)
        if len(words) > 60 and not RECORD_LINE.match(words):
            page.description = clip(words)
            return


def kind(url):
    """Schema.org page type; only hubs and the About page have a more precise one."""
    if url.endswith("/about/"):
        return "AboutPage"
    if re.match(r"^/(?:\w\w/)?(?:wiki|observatory|learn|apps|read|adventure)/$", url) or \
            re.match(r"^/\w\w/(?:wiki/astronomy|learn/[a-z-]+)/$", url):
        return "CollectionPage"
    return "WebPage"


def graph(page, live, config, library):
    url = HOST + page.url
    org = config["organization"]
    nodes = [
        {"@type": "Organization", "@id": ORG, "name": org["name"], "url": HOST + "/", "description": org["description"],
         "logo": {"@type": "ImageObject", "url": org["logo"], "width": 512, "height": 512}, "knowsAbout": org["knowsAbout"]},
        {"@type": "WebSite", "@id": WEB, "name": org["name"], "url": HOST + "/", "inLanguage": ["en", "vi", "fr"],
         "publisher": {"@id": ORG}},
    ]
    web = {"@type": kind(page.url), "@id": url + "#webpage", "url": url, "name": page.name, "inLanguage": page.lang,
           "isPartOf": {"@id": WEB}, "publisher": {"@id": ORG}}
    if page.description:
        web["description"] = page.description
    if page.modified:
        web["dateModified"] = page.modified
    kept, terms = [], []
    for raw in LD.findall(page.html):
        data = json.loads(raw)
        for node in data.get("@graph", [data]):
            name = node.get("@type")
            where = (node.get("@id") or node.get("url") or node.get("mainEntityOfPage") or url)
            where = where.get("@id", url) if isinstance(where, dict) else where
            if name in ("Organization", "WebSite", "BreadcrumbList", "WebPage") or where.split("#")[0] != url:
                continue  # rebuilt here, or a leftover describing some other page
            if name == "CollectionPage":
                if "mainEntity" in node:
                    web["mainEntity"] = node["mainEntity"]
                continue
            node = {k: v for k, v in node.items() if k != "@context"}
            node["@id"] = node.get("@id") or f"{url}#{name.lower()}"
            node.setdefault("inLanguage", page.lang)
            if name in ("Article", "LearningResource"):
                node["publisher"] = {"@id": ORG}
                node["isAccessibleForFree"] = True
                node["mainEntityOfPage"] = {"@id": web["@id"]}
            kept.append(node)
            terms.append(node["@id"])
    body = main_of(page.html)
    if re.match(r"^/\w\w/wiki/astronomy/[^/]+/$", page.url):
        kept.append({"@type": "Article", "@id": url + "#article", "headline": page.name, "description": page.description,
                     "inLanguage": page.lang, "publisher": {"@id": ORG}, "isAccessibleForFree": True,
                     "mainEntityOfPage": {"@id": web["@id"]},
                     "citation": sorted(set(re.findall(r'href="(https://[^"]+)"', body.split("</article>")[0])))})
    age = re.match(r"^/(\w\w)/ages/(vol-\d+)/$", page.url)
    if age:
        book = library[age[2].upper()]
        kept.append({"@type": "Book", "@id": url + "#book", "name": page.name, "position": book["number"],
                     "inLanguage": page.lang, "genre": "Science-inspired fiction", "publisher": {"@id": ORG},
                     "isPartOf": {"@type": "BookSeries", "name": SERIES[age[1]], "publisher": {"@id": ORG}}})
    if re.search(r"/adventure/games/[^/]+/$", page.url):
        kept.append({"@type": "VideoGame", "@id": url + "#game", "name": page.name, "description": page.description, "url": url,
                     "inLanguage": page.lang, "gamePlatform": "Web browser", "isAccessibleForFree": True,
                     "publisher": {"@id": ORG}})
    main_nodes = [n for n in kept if n["@type"] != "FAQPage"]
    if main_nodes:
        web.setdefault("mainEntity", {"@id": main_nodes[0]["@id"]})
    if re.match(r"^/\w\w/wiki/[^/]+", page.url):
        related = [u for u in dict.fromkeys(re.findall(r'href="(/\w\w/(?:wiki|learn/wiki)/[^"#?]+/)', body.split("</article>")[0]))
                   if u in live and u != page.url and u != f"/{page.lang}/wiki/"]
        if related:
            web["mentions"] = [{"@type": "WebPage", "@id": HOST + u + "#webpage", "name": live[u].name, "url": HOST + u} for u in related]
    trail = ancestors(page, live)
    if trail:
        web["breadcrumb"] = {"@id": url + "#breadcrumb"}
        crumbs = [("CarboEvera" if i == 0 else p.label, p.url) for i, p in enumerate(trail)] + [(page.name, page.url)]
        kept.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": n, "item": HOST + u} for i, (n, u) in enumerate(crumbs, 1)]})
    return {"@context": "https://schema.org", "@graph": nodes + [web] + kept}


def head_block(page, live, config, library):
    def meta(key, name, value):
        return f'<meta {key}="{name}" content="{escape(value)}">' if value else ""

    title = page.name
    image = {k[3:]: v for k, v in page.metas.items() if k.startswith("og:image")} or DEFAULT_IMAGE
    if not image.get("image"):
        image = DEFAULT_IMAGE
    out = [meta("name", "description", page.description)]
    if page.noindex:
        out.append('<meta name="robots" content="noindex,follow">')
    canonical = page.canonical if not page.self_canonical else page.url
    if page.is_document and page.url != "/":
        out.append(f'<link rel="canonical" href="{HOST}{canonical}">')
    if page.indexable and len(page.siblings) > 1:
        order = sorted(page.siblings, key=lambda x: (x not in ("en", "vi", "fr"), ["en", "vi", "fr"].index(x) if x in ("en", "vi", "fr") else 0, x))
        out += [f'<link rel="alternate" hreflang="{x}" href="{HOST}{page.siblings[x].url}">' for x in order]
        if "en" in page.siblings:
            out.append(f'<link rel="alternate" hreflang="x-default" href="{HOST}{page.siblings["en"].url}">')
    article = re.search(r"/(?:wiki|observatory|read)/[^/]+/", page.url)
    out += [meta("property", "og:type", "article" if article else "website"), meta("property", "og:site_name", "CarboEvera"),
            meta("property", "og:title", title), meta("property", "og:description", page.description),
            meta("property", "og:url", HOST + canonical), meta("property", "og:locale", OG_LOCALE.get(page.lang, ""))]
    out += [meta("property", "og:" + k, v) for k, v in image.items()]
    out += [meta("name", "twitter:card", "summary_large_image"), meta("name", "twitter:title", title),
            meta("name", "twitter:description", page.description), meta("name", "twitter:image", image["image"]),
            meta("name", "twitter:image:alt", image.get("image:alt", ""))]
    if page.indexable:
        data = json.dumps(graph(page, live, config, library), ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        out.append(f'<script type="application/ld+json">{data}</script>')
    return "".join(x for x in out if x)


def write_page(page, live, config, library):
    block = head_block(page, live, config, library)
    head, body = page.html.split("</head>", 1)
    head = LD.sub("", MANAGED.sub("", head))
    head = re.sub(r"<title>.*?</title>", lambda _: f"<title>{escape(page.title, quote=False)}</title>", head, count=1, flags=re.S)
    page.html = head + block + "</head>" + LD.sub("", body)
    page.path.write_text(page.html, "utf-8")


def dates(pages):
    """Real update dates only: the Wiki registry cards and dates printed on stories."""
    known = {}
    for loc in ("en", "vi", "fr"):
        home = SITE / loc / "wiki" / "index.html"
        for card in re.findall(r"<article class=\"wiki-card\".*?</article>", home.read_text("utf-8"), re.S):
            link, day = re.search(r'href="(/[^"#]+)"', card), re.search(r'data-updated="(\d{4}-\d\d-\d\d)"', card)
            if link and day:
                known[link[1]] = day[1]
    for p in pages:
        for raw in LD.findall(p.html):
            for node in json.loads(raw).get("@graph", [json.loads(raw)]):
                day = str(node.get("dateModified", ""))[:10]
                if re.fullmatch(r"\d{4}-\d\d-\d\d", day):
                    known.setdefault(p.url, day)
        p.modified = known.get(p.url)


def group_of(url):
    for name in ("wiki", "learn", "observatory", "adventure"):
        if re.match(rf"^/(?:[\w-]+/)?{name}/", url):
            return {"observatory": "stories", "adventure": "games"}.get(name, name)
    return "stories" if re.search(r"/(?:ages|sagas|read|preface)/", url) else "pages"


def sitemaps(pages):
    groups = defaultdict(list)
    for p in pages:
        if p.indexable and p.url != "/":
            groups[group_of(p.url)].append(p)
    folder = SITE / "sitemaps"
    folder.mkdir(exist_ok=True)
    for old in folder.glob("*.xml"):
        old.unlink()
    index = []
    for name, items in sorted(groups.items()):
        rows = []
        for p in sorted(items, key=lambda x: x.url):
            row = f"<url><loc>{xml(HOST + p.url)}</loc>"
            if p.modified:
                row += f"<lastmod>{p.modified}</lastmod>"
            if len(p.siblings) > 1:
                row += "".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{xml(HOST + q.url)}"/>' for x, q in sorted(p.siblings.items()))
                if "en" in p.siblings:
                    row += f'<xhtml:link rel="alternate" hreflang="x-default" href="{xml(HOST + p.siblings["en"].url)}"/>'
            rows.append(row + "</url>")
        (folder / f"{name}.xml").write_text(
            '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n", "utf-8")
        newest = max((p.modified for p in items if p.modified), default=None)
        index.append(f"<sitemap><loc>{HOST}/sitemaps/{name}.xml</loc>" + (f"<lastmod>{newest}</lastmod>" if newest else "") + "</sitemap>")
    (SITE / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(index) + "\n</sitemapindex>\n", "utf-8")
    return {k: len(v) for k, v in sorted(groups.items())}


def llms(live, config):
    def line(p, depth=""):
        text = clip(p.description, 220)
        return f"{depth}- [{p.name}]({HOST}{p.url})" + (f": {text}" if text else "")

    def section(title, urls):
        rows = [line(live[u]) for u in urls if u in live]
        return [f"## {title}", ""] + rows + [""] if rows else []

    wiki = sorted(u for u in live if re.match(r"^/en/wiki/[^/]+/$", u))
    terms = [u for u in wiki if "CE-CON-" in live[u].html]
    out = ["# CarboEvera", "", "> " + config["organization"]["description"], "",
           "Definitions with a CE-CON code are original CarboEvera proposals open to critique, not established science. "
           "The Child of Stars and the Observatory stories are fiction. Science explainers list their own sources.", ""]
    out += section("Start here", ["/en/", "/en/about/", "/en/wiki/", "/en/learn/", "/en/read/", "/en/observatory/", "/adventure/"])
    out += section("Original CarboEvera definitions", terms)
    out += section("Encyclopedia: the sciences", [u for u in wiki if u not in terms])
    out += section("Astronomy explainers", sorted(u for u in live if re.match(r"^/en/wiki/astronomy/[^/]+/$", u)))
    out += section("Learning", sorted(u for u in live if re.match(r"^/en/learn/[^/]+/$", u)))
    out += ["## Languages", ""]
    out += [f"- [{NAMES[x]}]({HOST}/{x}/): {live[f'/{x}/'].description}" for x in ("en", "vi", "fr") if f"/{x}/" in live]
    out += ["", "## Optional", "", f"- [Sitemap]({HOST}/sitemap.xml)", ""]
    (SITE / "llms.txt").write_text("\n".join(out), "utf-8")


def language_gate():
    """The bare domain picks a language from the reader's own settings, not from an IP lookup."""
    path = SITE / "index.html"
    html = path.read_text("utf-8")
    script = ("<script>(function(){var l=null;try{l=localStorage.getItem('ce-lang');}catch(e){}"
              "if(['en','vi','fr'].indexOf(l)<0){l='en';(navigator.languages||[navigator.language||'']).some(function(x){"
              "x=String(x).slice(0,2).toLowerCase();if(['en','vi','fr'].indexOf(x)>=0){l=x;return true;}return false;});}"
              "location.replace('/'+l+'/');})();</script>")
    new = re.sub(r"<script>\(function\(\)\{function go\(l\).*?</script>", lambda _: script, html, count=1, flags=re.S)
    if "ipapi.co" in new:
        raise ValueError("The language gate in site/index.html changed; update language_gate()")
    path.write_text(new, "utf-8")


def main():
    config = json.loads((BASE / "publishing/seo/config.json").read_text("utf-8"))
    library = {b["id"]: b for b in json.loads((BASE / "publishing/library-canon.json").read_text("utf-8"))["books"]}
    language_gate()
    pages = [Page(p) for p in sorted(SITE.rglob("*.html")) if "simulations/" not in p.relative_to(SITE).as_posix() or p.name == "index.html"]
    by_url = {p.url: p for p in pages}
    outlines = 0
    for p in pages:
        if p.refresh:
            continue
        if p.url in config["public_review_pages"]:
            p.noindex = not config["index_public_review"]
        if p.url in config["placeholder_pages"] + config["private_pages"]:
            p.noindex = True
        if is_outline(p):
            outlines += 1
            outline_text(p)
            p.noindex = p.noindex or not config["index_topic_outlines"]
        elif p.lang in SOURCES:
            for old, new in COUNTERS[p.lang].items():
                if OUTLINE.match(p.url):
                    p.html = p.html.replace(f"</strong><span>{old}</span>", f"</strong><span>{new}</span>", 1)
        # A canonical must name the final address, not one that forwards again.
        hops = 0
        while not p.self_canonical and by_url.get(p.canonical) and by_url[p.canonical].refresh in by_url and hops < 5:
            p.canonical, hops = by_url[p.canonical].refresh, hops + 1
        one_h1(p)
        page_basics(p)
        describe(p, config)
    dates(pages)
    live = {p.url: p for p in pages if p.indexable and p.url != "/"}
    link_translations([p for p in pages if p.url != "/"])
    unique_titles(pages, live)
    for p in pages:
        if not p.refresh and p.url != "/":
            write_page(p, live, config, library)
    counts = sitemaps(pages)
    llms(live, config)
    print(f"SEO layer: {len(pages)} pages, {len(live)} indexable, {outlines} topic outlines, sitemaps {counts}")


if __name__ == "__main__":
    main()
