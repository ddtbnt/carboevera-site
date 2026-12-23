#!/usr/bin/env python3
"""Wiki reading layer: one calm, navigable layout for every /wiki/ article.

Runs last on the generated site. It rearranges presentation only: no sentence is
added to, removed from or reworded in an article. What it does per article:

* real <h2> section headings with stable ids (some generators emit <p role=heading>);
* a section list with an estimated reading time per section, usable without JavaScript;
* quiet styling hooks for the record line, the knowledge status and the definition;
* long paragraphs broken at sentence ends (see split_paragraph);
* a button that shows or hides the section list (open on desktop, closed on phones);
* localized breadcrumb, compact reading controls, wiki-reading.css / wiki-reading.js.

It also adds the reading shelves to the three Wiki home pages. Idempotent.
"""
from hashlib import sha256
from html import escape, unescape
from html.parser import HTMLParser
from pathlib import Path
import re

BASE = Path(__file__).resolve().parents[1]
LOCALES = ("en", "vi", "fr")
VOID = {"area", "br", "col", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
# Whitespace-separated tokens per minute. Vietnamese writes one token per syllable.
SPEED = {"en": 200, "fr": 200, "vi": 260}
SPLIT_ABOVE = {"en": 90, "fr": 90, "vi": 110}

TEXT = {
    "en": dict(wiki="Encyclopedia", astro="Astronomy Library", crumbs="Breadcrumb", contents="Contents", hide="Hide", show_toc="Show contents", hide_toc="Hide contents",
               total="About {m} min · {n} sections", minute="{m} min", skim="Skim", full="Read in full",
               layout="Layout", prev="Previous section", next="Next section", close="Close", top="Top",
               more="Continue this section · {m} min", left="about {m} min left", done="Read",
               rest="A good place to pause", rest_text="You have reached section {i} of {n}. Rest your eyes for a moment; your place on this device is saved automatically.",
               lang={"vi": "Tiếng Việt", "fr": "Français"},
               shelves="Where would you like to start?", shelves_text="Pick a shelf by the time you have. Reading times are estimates."),
    "vi": dict(wiki="Bách khoa tri thức", astro="Kho thiên văn", crumbs="Đường dẫn", contents="Mục lục", hide="Ẩn", show_toc="Mở mục lục", hide_toc="Ẩn mục lục",
               total="Khoảng {m} phút · {n} phần", minute="{m} phút", skim="Lướt nhanh", full="Đọc đầy đủ",
               layout="Cách trình bày", prev="Phần trước", next="Phần sau", close="Đóng", top="Đầu trang",
               more="Đọc tiếp phần này · {m} phút", left="còn khoảng {m} phút", done="Đã đọc",
               rest="Có thể nghỉ ở đây", rest_text="Bạn đã đến phần {i} trên {n}. Hãy cho mắt nghỉ một chút; chỗ đang đọc được tự động lưu trên thiết bị này.",
               lang={"en": "English", "fr": "Français"},
               shelves="Hôm nay bạn muốn đọc gì?", shelves_text="Chọn theo thời gian bạn có. Số phút chỉ là ước tính."),
    "fr": dict(wiki="Encyclopédie", astro="Bibliothèque d’astronomie", crumbs="Fil d’Ariane", contents="Sommaire", hide="Masquer", show_toc="Afficher le sommaire", hide_toc="Masquer le sommaire",
               total="Environ {m} min · {n} parties", minute="{m} min", skim="Survoler", full="Tout lire",
               layout="Présentation", prev="Partie précédente", next="Partie suivante", close="Fermer", top="Haut de page",
               more="Lire la suite de cette partie · {m} min", left="encore {m} min environ", done="Lu",
               rest="Un bon endroit pour faire une pause", rest_text="Vous êtes à la partie {i} sur {n}. Reposez-vous les yeux un instant ; votre position est enregistrée automatiquement sur cet appareil.",
               lang={"en": "English", "vi": "Tiếng Việt"},
               shelves="Par où commencer ?", shelves_text="Choisissez selon le temps dont vous disposez. Les durées sont des estimations."),
}

SHELVES = [
    ({"en": "A short read", "vi": "Đọc trong vài phút", "fr": "Lecture courte"},
     ["astronomy/dark-matter", "astronomy/moon-formation", "astronomy/first-stars",
      "astronomy/galaxy-shapes", "astronomy/solar-system-formation"]),
    ({"en": "Ideas from everyday life", "vi": "Chuyện gần gũi hằng ngày", "fr": "Idées du quotidien"},
     ["good-luck", "bad-luck", "good", "bad", "relative", "absolute"]),
    ({"en": "Foundations, one step at a time", "vi": "Nền tảng, đi từng bước", "fr": "Les fondements, pas à pas"},
     ["reality", "existence", "entity", "relation", "subject", "object", "subjectivity", "objectivity", "cognition"]),
    ({"en": "The sciences", "vi": "Các ngành khoa học", "fr": "Les sciences"},
     ["geography", "geology", "planetary-science", "astronomy", "cosmology"]),
]

ARTICLE = re.compile(r'(<article class="reader" id="scrollReader">)(.*?)(</article>)', re.S)
META = re.compile(r"^(knowledge domains?|domains?|fields?|term (code|id)|article( code)?\b|lĩnh vực|mã (thuật ngữ|bài)|"
                  r"domaines?|identifiant|code|CE-[A-Z]+-\d+)", re.I)
STATUS = re.compile(r"^(epistemic status|knowledge status|trạng thái (nhận thức|tri thức)|statut épistémique)", re.I)
SENTENCE = re.compile(r'(?<=[.!?…])(["”»’)]*)\s+(?=["“«(]?[A-ZÀ-ÖØ-ÞĐĂƠƯẠ-Ỹ])')
ABBREVIATION = re.compile(r"(?:^|[\s(])(?:\w{1,3}|etc|[A-Z]\.\w+|(?:\w\.)+\w?|\d+)\.$")


class Blocks(HTMLParser):
    """Split an HTML fragment into its top-level nodes, source text untouched."""

    def __init__(self, source):
        super().__init__(convert_charrefs=False)
        self.source, self.stack, self.cuts = source, [], [0]
        self.lines = [0]
        for line in source.split("\n"):
            self.lines.append(self.lines[-1] + len(line) + 1)
        self.feed(source)
        self.close()
        if self.stack:
            raise ValueError(f"Unclosed tags in article: {self.stack}")
        self.cuts.append(len(source))

    def position(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        if not self.stack:
            self.cuts.append(self.position())
        if tag not in VOID:
            self.stack.append(tag)
        elif not self.stack:
            self.cuts.append(self.position() + len(self.get_starttag_text()))

    def handle_startendtag(self, tag, attrs):
        if not self.stack:
            self.cuts += [self.position(), self.position() + len(self.get_starttag_text())]

    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop() != tag:
            raise ValueError(f"Unexpected </{tag}> in article")
        if not self.stack:
            self.cuts.append(self.source.index(">", self.position()) + 1)

    def nodes(self):
        return [self.source[a:b] for a, b in zip(self.cuts, self.cuts[1:]) if b > a]


def plain(html):
    text = re.sub(r"<(script|style|dialog)\b.*?</\1>", " ", html, flags=re.S)
    return re.sub(r"\s+", " ", unescape(re.sub(r"<[^>]+>", " ", text))).strip()


def words(html):
    return len(plain(html).split())


def minutes(count, loc):
    return max(1, round(count / SPEED[loc]))


def add_class(node, name):
    head, rest = node.split(">", 1)
    if 'class="' in head:
        return head.replace('class="', f'class="{name} ', 1) + ">" + rest
    return head + f' class="{name}">' + rest


def split_paragraph(node, loc):
    """Break one long plain paragraph at sentence ends; inline markup is never cut."""
    if not re.match(r"<p>", node) or "<br" in node or words(node) <= SPLIT_ABOVE[loc]:
        return [node]
    inner = node[3:node.rindex("</p>")]
    pieces, start = [], 0
    for m in SENTENCE.finditer(inner):
        before = inner[:m.start()]
        depth = len(re.findall(r"<(?!/)[^>]+>", before)) - len(re.findall(r"</[^>]+>", before))
        if depth or before.rfind("<") > before.rfind(">") or ABBREVIATION.search(before[-12:]):
            continue
        if words(inner[start:m.end()]) >= 45 and words(inner[m.end():]) >= 25:
            pieces.append(inner[start:m.end()].rstrip())
            start = m.end()
    pieces.append(inner[start:])
    return [f"<p>{p}</p>" for p in pieces]


def rebuild(body, loc):
    """Return (article html, sections) with sections = [(id, title, words)]."""
    nodes = [n for n in Blocks(body).nodes() if not re.match(r'<nav class="ce-toc"', n)]
    out, sections, count, seen, defined = [], [], 0, set(re.findall(r'\bid="([^"]+)"', body)), 'id="definition"' in body
    for node in nodes:
        # Two generators leave Markdown bold in a few fields; readers saw the asterisks.
        node = re.sub(r"\*\*(?=\S)([^*]+?)(?<=\S)\*\*", r"<strong>\1</strong>", node)
        heading = re.match(r'<(p role="heading" aria-level="2"|h2)(?=[\s>])([^>]*)>(.*)</(?:p|h2)>\s*$', node, re.S)
        if heading and "wiki-interactive" not in heading[2]:
            attrs, inner = heading[2], heading[3]
            inner = re.sub(r"^\s*<strong>(.*)</strong>\s*$", r"\1", inner, flags=re.S)
            found = re.search(r'\bid="([^"]+)"', attrs)
            key = found[1] if found else f"sec-{len(sections) + 1}"
            if not found:
                while key in seen:
                    key += "-b"
                seen.add(key)
            if sections:
                sections[-1][2] = count
            sections.append([key, plain(inner), 0])
            count = 0
            out.append(f'<h2 id="{key}">{inner}</h2>')
            continue
        count += words(node)
        if not sections:
            if node.startswith("<p") and STATUS.match(plain(node)):
                node = add_class(node, "wr-status")
            elif node.startswith("<p") and META.match(plain(node)):
                node = add_class(node, "wr-meta")
            out.append(node)
            continue
        if node.startswith('<p id="definition"') or (
                not defined and len(sections) == 1 and re.match(r"<(p|blockquote)\b", node) and words(node) > 12):
            node, defined = add_class(node, "wr-definition"), True
        elif node.startswith("<p>") and re.match(r"CE-[A-Z]+-\d+ · ", plain(node)):
            node = add_class(node, "wr-meta")
        out += split_paragraph(node, loc)
    if sections:
        sections[-1][2] = count
    return "".join(out), [tuple(s) for s in sections], sum(words(n) for n in nodes)


def navigation(loc, sections, total):
    t = TEXT[loc]
    long = minutes(total, loc) > 5  # per-section times say nothing on a short page
    items = "".join(f'<li><a href="#{k}" data-words="{count}"><span>{escape(title, quote=False)}</span>'
                    + (f'<small>{t["minute"].format(m=minutes(count, loc))}</small>' if long else "<small></small>")
                    + '</a></li>' for k, title, count in sections)
    summary = t["total"].format(m=minutes(total, loc), n=len(sections))
    data = "".join(f' data-{key}="{escape(t[key])}"' for key in ("more", "left", "done", "rest", "close", "hide", "show_toc", "hide_toc")).replace("_toc=", "-toc=")
    data += f' data-speed="{SPEED[loc]}" data-rest-text="{escape(t["rest_text"])}"'
    return (f'<nav class="wr-toc" id="wrToc" aria-labelledby="wrTocTitle"{data}>'
            f'<div class="wr-toc-head"><p id="wrTocTitle"><strong>{t["contents"]}</strong></p>'
            f'<p class="wr-time">{summary}</p>'
            f'<button type="button" class="wr-close" id="wrClose" hidden>{t["close"]}</button></div>'
            f'<ol>{items}</ol></nav>')


def bar(loc):
    t = TEXT[loc]
    return (f'<div class="wr-bar" id="wrBar" hidden><button type="button" id="wrPrev" aria-label="{t["prev"]}">←</button>'
            f'<button type="button" id="wrOpen" aria-expanded="false" aria-controls="wrToc"><b>{t["contents"]}</b>'
            f'<span id="wrWhere"></span></button>'
            f'<button type="button" id="wrNext" aria-label="{t["next"]}">→</button></div>')


def steady_scroll(html):
    """Stop the shared reader from moving a page nobody asked it to move.

    On load it scrolled to the first paragraph, hiding the title and defeating #section
    links; on phones every address-bar resize snapped the text to a paragraph top.
    """
    opening = "\nsetMode(mode,false);\n"
    paint = ("document.querySelectorAll('[data-mode]').forEach(function(b)"
             "{b.setAttribute('aria-pressed',String(b.dataset.mode===mode));});")
    html = html.replace(opening, f"\nif(mode==='continuous'){{{paint}}}else setMode(mode,false);\n", 1)
    # Leaving the paged view has to bring the scrolling text back.
    html = html.replace("});gotoAnchor(a);saveReading();", "});if(mode==='continuous')render();gotoAnchor(a);saveReading();", 1)
    resize = "var rz;window.addEventListener('resize',function(){clearTimeout(rz);"
    return html.replace(resize, "var rz,rw=window.innerWidth;window.addEventListener('resize',function(){"
                        "if(mode==='continuous'&&window.innerWidth===rw)return;rw=window.innerWidth;clearTimeout(rz);", 1)


def breadcrumb(html, loc, slug):
    t = TEXT[loc]
    links = [f'<a href="/{loc}/wiki/">{t["wiki"]}</a>']
    if slug.startswith("astronomy/"):
        links.append(f'<a href="/{loc}/wiki/astronomy/">{t["astro"]}</a>')
    for other, label in t["lang"].items():
        if (BASE / "site" / other / "wiki" / slug / "index.html").is_file():
            links.append(f'<a class="wr-lang" lang="{other}" hreflang="{other}" href="/{other}/wiki/{slug}/">{label}</a>')
    crumb = f'<nav class="wr-crumbs" aria-label="{t["crumbs"]}">{"".join(links)}</nav>'
    head, title = html.split("<h1", 1)
    cut = head.index('<main id="main">')
    lead = head[cut:]
    lead = re.sub(r'<p(?: class="ce-astro-breadcrumbs")?><a href="/\w\w/wiki/">.*?</p>', "", lead, count=1, flags=re.S)
    lead = re.sub(r'(<div class="wrap")[^>]*>', lambda m: m[1] + ">" + crumb, lead, count=1)
    lead = lead.replace(' style="color:var(--gold2)"', "")
    return head[:cut] + lead + "<h1" + title


def article(html, loc, slug, version):
    found = ARTICLE.search(html)
    if not found or 'class="wr-toc"' in html:
        return html
    body, sections, total = rebuild(found[2], loc)
    if not sections:
        raise ValueError(f"No sections in {loc}/wiki/{slug}")
    html = html[:found.start()] + navigation(loc, sections, total) + found[1] + body + found[3] + html[found.end():]
    html = re.sub(r'<nav class="ce-wiki-nav".*?</nav>|<!-- ce-wiki-nav:(?:start|end) -->', "", html, flags=re.S)
    html = re.sub(r'<style id="ce-wiki-nav-css">.*?</style>', "", html, flags=re.S)
    # Paged layouts must carry every block (tables, quotes, sub-headings), not paragraphs only.
    html = re.sub(r"reader\.querySelectorAll\('(?:p|:scope > p[^']*)'\)",
                  "reader.querySelectorAll(':scope > *:not(hr):not(script):not(style):not(dialog):not([data-wr-ui])')", html)
    html = steady_scroll(html)
    # Layout modes move into the settings panel, so reading starts one row sooner.
    modes = re.search(r'<span class="mode-switch".*?</span>\s*', html, re.S)
    t = TEXT[loc]
    if modes:
        html = html.replace(modes[0], f'<button type="button" id="wrToggle" aria-controls="wrToc" aria-expanded="false" hidden>☰ {t["contents"]}</button>\n<span class="wr-depth" role="group"><button type="button" data-wr-depth="full" aria-pressed="true">{t["full"]}</button>'
                            f'<button type="button" data-wr-depth="skim" aria-pressed="false">{t["skim"]}</button></span>\n', 1)
        html = re.sub(r'(<div class="settings-panel"[^>]*>\s*)',
                      lambda m: m[1] + f'<div class="row"><span class="lbl">{t["layout"]}</span>{modes[0].strip()}</div>\n', html, count=1)
    html = breadcrumb(html, loc, slug)
    # Articles built from another page's shell kept its language links and analytics id.
    for other in LOCALES:
        if (BASE / "site" / other / "wiki" / slug / "index.html").is_file():
            html = re.sub(rf'href="[^"]*"( data-ce-lang="{other}")', rf'href="/{other}/wiki/{slug}/"\1', html)
    html = re.sub(r'CE_ROUTE_TYPE="preface";window\.CE_CONTENT_ID="preface"',
                  f'CE_ROUTE_TYPE="knowledge_review";window.CE_CONTENT_ID="wiki/{slug}"', html)
    body_tag = re.search(r"<body\b[^>]*>", html)[0]
    html = html.replace(body_tag, add_class(body_tag, "wr-page"), 1)
    html = html.replace("</head>", f'<link rel="stylesheet" href="/wiki-reading.css?v={version}">'
                        # Set before the first paint, so the phone layout does not jump when the script arrives.
                        "<script>(function(r){r.classList.add('wr-js');try{if(JSON.parse(localStorage.getItem('carboevera.wiki.v1')).toc==='hidden')r.classList.add('wr-notoc')}catch(e){}})(document.documentElement)</script>"
                        f'<script src="/wiki-reading.js?v={version}" defer onerror="document.documentElement.classList.remove(\'wr-js\')"></script></head>', 1)
    return html.replace("</body>", bar(loc) + "</body>", 1)


def shelves(html, loc, version):
    html = re.sub(r"<!-- wr-shelves:start -->.*?<!-- wr-shelves:end -->", "", html, flags=re.S)
    html = re.sub(r'<link rel="stylesheet" href="/wiki-reading\.css[^>]*>', "", html)
    t, columns = TEXT[loc], []
    for names, slugs in SHELVES:
        items = []
        for slug in slugs:
            page = BASE / "site" / loc / "wiki" / slug / "index.html"
            if not page.is_file():
                continue
            source = page.read_text("utf-8")
            title = re.search(r"<h1[^>]*>(.*?)</h1>", source, re.S)[1].strip()
            count = words(ARTICLE.search(source)[2])
            items.append(f'<li><a href="/{loc}/wiki/{slug}/"><span>{title}</span>'
                         f'<small>{t["minute"].format(m=minutes(count, loc))}</small></a></li>')
        if items:
            columns.append(f'<div><h3>{names[loc]}</h3><ol>{"".join(items)}</ol></div>')
    block = (f'<!-- wr-shelves:start --><section class="wr-shelves" aria-labelledby="wrShelves"><h2 class="sec" id="wrShelves">{t["shelves"]}</h2>'
             f'<p>{t["shelves_text"]}</p><div class="wr-shelf-grid">{"".join(columns)}</div></section><!-- wr-shelves:end -->')
    marker = re.search(r'<h2 class="sec" id="wikiSearch">', html)
    if not marker:
        raise ValueError(f"Wiki home search heading moved: {loc}")
    html = html[:marker.start()] + block + html[marker.start():]
    return html.replace("</head>", f'<link rel="stylesheet" href="/wiki-reading.css?v={version}"></head>', 1)


def main():
    site = BASE / "site"
    version = sha256(b"".join((site / f"wiki-reading.{x}").read_bytes() for x in ("css", "js"))).hexdigest()[:12]
    done = 0
    for loc in LOCALES:
        root = site / loc / "wiki"
        for page in sorted(root.rglob("index.html")):
            slug = page.parent.relative_to(root).as_posix()
            old = page.read_text("utf-8")
            if slug == "." or not ARTICLE.search(old):
                continue
            new = article(old, loc, slug, version)
            if new != old:
                page.write_text(new, "utf-8")
                done += 1
        home = root / "index.html"
        home.write_text(shelves(home.read_text("utf-8"), loc, version), "utf-8")
    # The Preface and the chapters share the reader script, and the same jump on opening.
    for file in sorted(p for loc in TEXT for part in ("preface", "read") for p in (BASE / "site" / loc / part).rglob("index.html")):
        html = file.read_text("utf-8")
        if (fixed := steady_scroll(html)) != html:
            file.write_text(fixed, "utf-8")
    print(f"Wiki reading layer: {done} articles, {len(LOCALES)} home pages")


if __name__ == "__main__":
    main()
