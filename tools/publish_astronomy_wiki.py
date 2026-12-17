"""Publish the editorial astronomy collection with CarboEvera's shared reader."""
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit
from render_astronomy_library import PAGES, ASSETS

BASE = Path(__file__).resolve().parents[1]
HOST = "https://carboevera.com"
SECTIONS = {
    "cosmos": ("The early universe", "Vũ trụ sơ khai"),
    "galaxies": ("Stars and galaxies", "Sao và thiên hà"),
    "solar-system": ("The solar system takes shape", "Hệ Mặt Trời thành hình"),
}
ID = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*\Z")


def pick(locale, en, vi):
    return en if locale == "en" else vi


def route(locale, slug=""):
    return f"/{locale}/wiki/astronomy/" + (f"{slug}/" if slug else "")


def e(text):
    return escape(text, quote=True)


def anchor(url, title):
    return f'<a href="{e(url)}">{e(title)}</a>'


def path(site, url):
    return site / url.strip("/") / "index.html"


def parts(line, size):
    result = [field.strip() for field in line.split("|")]
    if len(result) != size:
        raise ValueError(f"Expected {size} fields in {line!r}")
    return result


def csv(line):
    return tuple(x.strip() for x in line.split(",") if x.strip())


def read_content(root):
    sources = {}
    articles = {}
    directory = root / "publishing" / "astronomy-wiki"
    for line in (directory / "sources.txt").read_text("utf-8").splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        key, url, publisher, en, vi = parts(line, 5)
        parsed = urlsplit(url)
        if not ID.fullmatch(key) or key in sources or parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password or not all((publisher, en, vi)):
            raise ValueError(f"Invalid source: {line!r}")
        sources[key] = {"url": url, "publisher": publisher, "en": en, "vi": vi}
    for group in SECTIONS:
        blocks = re.split(r"^@ ", (directory / f"{group}.txt").read_text("utf-8"), flags=re.M)
        for block in blocks[1:]:
            title, *lines = [line.strip() for line in block.splitlines() if line.strip()]
            key, en, vi, refs, related, records = parts(title, 6)
            if not ID.fullmatch(key) or key in articles or len(lines) != 8 or not en or not vi:
                raise ValueError(f"Invalid article: {title!r}")
            articles[key] = {"title": {"en": en, "vi": vi}, "body": {"en": lines[::2], "vi": lines[1::2]},
                             "group": group, "refs": csv(refs), "related": csv(related), "records": csv(records)}
    if len(articles) < 20:
        raise ValueError("The astronomy Wiki needs at least 20 articles")
    for key, article in articles.items():
        if len(article["refs"]) < 2 or not set(article["refs"]) <= sources.keys():
            raise ValueError(f"Missing sources for {key}")
        if not article["related"] or key in article["related"] or not set(article["related"]) <= articles.keys():
            raise ValueError(f"Broken related article for {key}")
        if min(len(p.split()) for loc in article["body"].values() for p in loc) < 15:
            raise ValueError(f"Reading layer too short for {key}")
    return sources, articles


def language_path(locale, slug):
    return route("en" if locale == "vi" else "vi", slug)


def prefix(shell, loc, slug, title, description, *, canonical=True):
    pre = shell.split('<main id="main">', 1)[0]
    pre = re.sub(r"<title>.*?</title>", lambda _: f"<title>{e(title)} | CarboEvera</title>", pre, count=1, flags=re.S)
    pre = re.sub(r'<(?:link rel="(?:canonical|alternate)"|meta name="(?:description|robots)") [^>]*>', "", pre)
    for lang in ("en", "vi", "fr"):
        old = f'href="/{lang}/wiki/good-luck/" data-ce-lang='
        # There is no French reading edition; return to the verified French home instead.
        new = f'href="{route(lang, slug) if lang != "fr" else "/fr/"}" data-ce-lang='
        pre = pre.replace(old, new)
    alts = "".join(f'<link rel="alternate" hreflang="{lang}" href="{HOST}{route("en" if lang=="x-default" else lang, slug)}">' for lang in ("en", "vi", "x-default"))
    head = f'<meta name="description" content="{e(description)}"><link rel="canonical" href="{HOST}{route(loc, slug)}">{alts}'
    if not canonical:
        head += '<meta name="robots" content="noindex,follow">'
    if not slug:
        head += f'<link rel="stylesheet" href="{ASSETS}library.v1.css"><script defer src="{ASSETS}library.v1.js"></script>'
    pre = pre.replace("</head>", head + "</head>")
    # Static-content verifier opts in canonical pages only.
    schema = ' data-content-schema="1"' if canonical else ""
    extra_class = " ce-astro-library" if not slug else ""
    pre = pre.replace('<body class="knowledge-page"', f'<body class="knowledge-page{extra_class}"{schema}', 1)
    return re.sub(r'window.CE_CONTENT_ID=[^;]+', lambda _: "window.CE_CONTENT_ID=" + json.dumps(f"wiki/astronomy/{slug}".rstrip("/")), pre)


def breadcrumbs(loc, slug):
    t = lambda en, vi: pick(loc, en, vi)
    items = [anchor(f"/{loc}/wiki/", t("Encyclopedia", "Bách khoa tri thức"))]
    if slug:
        items += [anchor(route(loc), t("Astronomy Library", "Kho thiên văn"))]
    other = "en" if loc == "vi" else "vi"
    items.append(f'<a lang="{other}" hreflang="{other}" href="{language_path(loc, slug)}">{t("Tiếng Việt", "English")}</a>')
    return f'<p class="ce-astro-breadcrumbs">{" · ".join(items)}</p>'


def article_page(shell, loc, slug, article, sources, articles, catalog):
    t = lambda en, vi: pick(loc, en, vi)
    title = article["title"][loc]
    a, ex, how, proof = article["body"][loc]
    start, stop = '<article class="reader" id="scrollReader">', "</article>"
    main, content = shell.split(start, 1)
    tail = content.split(stop, 1)[1]
    # Keep the real reader, preferences, and feedback, but give each article its own IDs.
    tail = re.sub(r'data-title="[^"]*"', lambda _: f'data-title="{e(title)} · 1.0"', tail, count=1)
    tail = re.sub(r'data-path="[^"]*"', lambda _: f'data-path="{route(loc, slug)}"', tail, count=1)
    controls = main[main.index('<div class="resume-banner"'):]
    group_label = t(*SECTIONS[article["group"]])
    top = (f'<main id="main"><section class="block"><div class="wrap" style="max-width:1060px">{breadcrumbs(loc, slug)}'
           f'<p class="eyebrow knowledge-kicker">{e(group_label)} · {t("First edition", "Ấn bản đầu")} 1.0</p>'
           f'<h1 class="sec knowledge-title">{e(title)}</h1>')
    def layer(label, value, id_):
        return f'<p role="heading" aria-level="2" class="preface-sec" id="{id_}"><strong>{e(label)}</strong></p><p>{e(value)}</p>'
    body = (layer(t("Quick answer", "Hiểu nhanh"), a, "quick-answer")
            + layer(t("Try it", "Thử và quan sát"), ex, "try-it")
            + layer(t("How it works", "Cơ chế hình thành"), how, "mechanism")
            + layer(t("Evidence and limits", "Bằng chứng và giới hạn"), proof, "evidence"))
    body += f'<p role="heading" aria-level="2" class="preface-sec" id="sources"><strong>{t("Check the sources", "Đọc nguồn kiểm chứng")}</strong></p>'
    for key in article["refs"]:
        ref = sources[key]
        body += f'<p>{anchor(ref["url"], ref["publisher"] + ": " + ref[loc])}</p>'
    body += f'<p role="heading" aria-level="2" class="preface-sec"><strong>{t("Continue exploring", "Khám phá tiếp")}</strong></p>'
    for key in article["related"]:
        body += f'<p>{anchor(route(loc, key), articles[key]["title"][loc])}</p>'
    for key in article["records"]:
        body += f'<p>{anchor(route(loc) + "#" + key, t("Catalog record: ", "Hồ sơ trong kho: ") + catalog[key]["name"][loc])}</p>'
    if article["group"] == "solar-system":
        game = t("/adventure/games/solar-system-voyage/", "/vi/adventure/games/solar-system-voyage/")
        body += f'<p>{anchor(game, t("Try Solar System Voyage (simplified game model)", "Thử Du hành Hệ Mặt Trời (mô hình trò chơi)"))}</p>'
    return prefix(shell, loc, slug, title, a) + top + controls + start + body + stop + tail


def catalog_page(shell, original, loc, articles, canonical):
    t = lambda en, vi: pick(loc, en, vi)
    title = t("Astronomy Library", "Kho thiên văn")
    intro = t("Read 20 explainers with hands-on examples, or search all 300 catalog records by name, type, location, and evidence.",
              "Đọc 20 bài giải thích có ví dụ thực hành, hoặc tra cứu cả 300 hồ sơ theo tên, loại, phạm vi và mức bằng chứng.")
    # Keep the already-tested, static catalog markup and JS contract exactly.
    index = original.split('<main class="ce-astro-wrap" id="main">', 1)[1].split("</main>", 1)[0]
    index = index.split("</h1>", 1)[1]
    index = (f'<h2 id="object-index">{t("Browse the 300 catalog records", "Tra cứu 300 hồ sơ thiên văn")}</h2>' + index)
    sections = []
    for key, label in SECTIONS.items():
        links = "".join(f'<li>{anchor(route(loc, slug), entry["title"][loc])}</li>'
                        for slug, entry in articles.items() if entry["group"] == key)
        sections.append(f'<section><h3>{e(t(*label))}</h3><ol>{links}</ol></section>')
    lead = (f'<article class="ce-astro-editorial" aria-labelledby="reading-path"><h2 id="reading-path">{t("Read in three paths", "Đọc theo ba hành trình")}</h2>'
            '<div class="ce-astro-paths">' + "".join(sections) + '</div></article>')
    jump = f'<p>{anchor("#object-index", t("Skip to the searchable catalog", "Đến phần tra cứu và bộ lọc"))}</p>'
    footer = shell[shell.index('<footer class="site">'):]
    return (prefix(shell, loc, "", title, intro, canonical=canonical)
            + f'<main class="ce-astro-wrap" id="main">{breadcrumbs(loc, "")}<h1>{title}</h1><p>{e(intro)}</p>'
            + jump + lead + index + "</main>" + footer)


HUB_START = "<!-- ce-wiki-astronomy:start -->"
HUB_STOP = "<!-- ce-wiki-astronomy:end -->"


def publish(root=BASE):
    site = root / "site"
    sources, articles = read_content(root)
    catalog = json.loads((site / "adventure" / "astronomy-catalog.v1.json").read_text("utf-8"))["records"]
    for entry in articles.values():
        if not set(entry["records"]) <= catalog.keys():
            raise ValueError(f"Invalid catalog IDs: {entry['records']}")
    for loc in ("en", "vi"):
        t = lambda en, vi: pick(loc, en, vi)
        shell = path(site, f"/{loc}/wiki/good-luck/").read_text("utf-8")
        legacy, game_hub = PAGES[loc]
        legacy_path = path(site, legacy)
        original = legacy_path.read_text("utf-8")
        if '<main class="ce-astro-wrap" id="main">' not in original or 'class="ce-astro-editorial"' in original:
            raise ValueError("Generate the original Astronomy Library before its Wiki companion")
        target = path(site, route(loc))
        target.parent.mkdir(parents=True, exist_ok=True)
        catalog_html = catalog_page(shell, original, loc, articles, True)
        # CE-SCI-000002 Astronomy article owns this route (2026-12-17);
        # keep it and append the Astronomy Library below the article.
        if target.exists() and "CE-SCI-000002" in target.read_text("utf-8"):
            article = target.read_text("utf-8")
            if "ce-astro-editorial" not in article:
                library = catalog_html.split('<main class="ce-astro-wrap" id="main">', 1)[1].split("</main>", 1)[0]
                library = library.split("</p>", 2)[-1]
                if "library.v1.css" not in article:
                    article = article.replace("</head>", f'<link rel="stylesheet" href="{ASSETS}library.v1.css"><script defer src="{ASSETS}library.v1.js"></script></head>', 1)
                marker = '<div class="controls"><button type="button" onclick="window.print()">'
                article = article.replace(marker, '<section class="ce-astro-library-below"><h2>'
                    + t("Astronomy Library", "Kho thiên văn") + "</h2>" + library + "</section>" + marker, 1)
                target.write_text(article, "utf-8")
        else:
            target.write_text(catalog_html, "utf-8")
        legacy_path.write_text(catalog_page(shell, original, loc, articles, False), "utf-8")
        for slug, entry in articles.items():
            target = path(site, route(loc, slug))
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(article_page(shell, loc, slug, entry, sources, articles, catalog), "utf-8")
        may_know = path(site, f"/{loc}/wiki/")
        hub = may_know.read_text("utf-8")
        hub = re.sub(re.escape(HUB_START) + ".*?" + re.escape(HUB_STOP), "", hub, flags=re.S)
        hub_entry = (HUB_START + '<section class="ce-wiki-astronomy"><h2>'
                     + anchor(route(loc), t("Astronomy Library", "Kho thiên văn"))
                     + '</h2><p>' + t("20 explainers and a searchable index of 300 astronomy records.",
                                       "20 bài đọc và mục lục tra cứu 300 hồ sơ thiên văn.")
                     + '</p></section>' + HUB_STOP)
        target = '<label for="krSearch">'
        if hub.count(target) != 1:
            raise ValueError("Encyclopedia hub search anchor moved")
        may_know.write_text(hub.replace(target, hub_entry + target, 1), "utf-8")
        game = path(site, game_hub)
        game.write_text(game.read_text("utf-8").replace(f'href="{legacy}"', f'href="{route(loc)}"'), "utf-8")
    return len(articles)


if __name__ == "__main__":
    print(f"Published {publish()} bilingual astronomy Wiki articles")
