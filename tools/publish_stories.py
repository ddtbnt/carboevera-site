"""Publish the approved short-story collection using the site's localized reader."""
from dataclasses import dataclass
from html import escape
import json
from pathlib import Path
import re

ROOT = Path("site")
BASE = "https://carboevera.com"
COLLECTION = Path("publishing/stories")
LOCALES = ("en", "vi", "fr")
LANGUAGES = ("English", "Tiếng Việt", "Français")
LABELS = {
    "en": ("Observatory", "Encyclopedia", "Print / Save PDF", "Good luck", "Bad luck"),
    "vi": ("Tản mạn", "Bách khoa tri thức", "In / Lưu PDF", "May mắn", "Xui xẻo"),
    "fr": ("Observatoire", "Encyclopédie", "Imprimer / Enregistrer en PDF", "La chance", "La malchance"),
}
CONCEPTS = ("good-luck", "bad-luck")


def load_stories():
    return {
        path.parent.name: json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(COLLECTION.glob("story-*/metadata.json"))
    }


def write(route, value):
    target = ROOT / route.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(value, encoding="utf-8")


def link(url, text):
    return f'<a href="{url}">{escape(text)}</a>'


def alternate_links(route):
    return "".join(
        f'<link rel="alternate" hreflang="{lang}" href="{BASE}/{lang}/{route}/">\n'
        for lang in LOCALES
    ) + f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/{route}/">\n'


def languages(route, current):
    links = []
    for lang, label in zip(LOCALES, LANGUAGES):
        active = ' aria-current="page"' if lang == current else ''
        links.append(f'<a href="/{lang}/{route}/" lang="{lang}" hreflang="{lang}"{active}>{label}</a>')
    return " · ".join(links)


def header_links(lang):
    obs, wiki, *_ = LABELS[lang]
    return " · ".join((link(f"/{lang}/observatory/", obs), link(f"/{lang}/wiki/", wiki)))


@dataclass
class Shell:
    prefix: str
    controls: str
    review: str
    footer: str

    @classmethod
    def load(cls, lang):
        source = (ROOT / lang / "preface/index.html").read_text(encoding="utf-8")
        main = source.index('<main id="main"')
        controls = source.index('<div class="resume-banner"', main)
        article = source.index('<article class="reader"', controls)
        review = source.index('<div class="rv-wrap"', article)
        bottom = source.index('<nav class="bottom-nav"', review)
        footer = source.index('<footer', bottom)
        review_markup, review_js = source[review:bottom].split("<script>", 1)
        reader_js = source[source.index("<script>", bottom) + len("<script>"):footer]
        runtime = review_js.split("</script>", 1)[0] + reader_js.split("</script>", 1)[0]
        # Reveal the static article before restoring its scroll anchor when leaving paged mode.
        transition = "gotoAnchor(a);saveReading();if(save&&_from!==m)"
        if transition not in runtime:
            raise ValueError(f"Reader mode transition changed in the {lang} preface")
        runtime = runtime.replace(
            transition,
            "if(mode==='continuous')render();if(save||mode!=='continuous')gotoAnchor(a);"
            "if(save)saveReading();if(save&&_from!==m)",
            1,
        )
        assets = ROOT / "shared"
        assets.mkdir(exist_ok=True)
        (assets / f"story-reader-{lang}.js").write_text(
            runtime + "\ndocument.getElementById('storyPrint').addEventListener('click', () => window.print());\n",
            encoding="utf-8",
        )
        prefix = re.sub(r"<!--.*?-->", "", source[:main], flags=re.S)
        prefix = re.sub(r"<title>.*?</title>|<link rel=\"(?:canonical|alternate)\"[^>]*>"
                        r'|<meta (?:name="(?:description|robots|twitter:[^"]+)"|property="og:[^"]+")[^>]*>',
                        "", prefix, flags=re.S)
        prefix = re.sub(r'<script type="application/ld\+json">.*?</script>', "", prefix, flags=re.S)
        prefix = re.sub(r'<button\b[^>]*data-(?:theme-opt|set-theme)="(?:paper|sepia|system)"[^>]*>.*?</button>',
                        "", prefix, flags=re.S)
        reader_controls = re.sub(r'<button\b[^>]*data-set-theme="(?:paper|sepia|system)"[^>]*>.*?</button>',
                                 "", source[controls:article], flags=re.S)
        return cls(prefix, reader_controls, review_markup, source[footer:])

    def start(self, lang, route, title, desc, article=False):
        url = f"/{lang}/{route}/"
        canonical = BASE + url
        schema = {
            "@context": "https://schema.org",
            "@type": "ShortStory",
            "name": title,
            "description": desc,
            "inLanguage": lang,
            "url": canonical,
            "isPartOf": {"@type": "CollectionPage", "url": f"{BASE}/{lang}/observatory/"},
        }
        metadata = (
            f'<title>{escape(title)} | CarboEvera</title>\n'
            f'<meta name="description" content="{escape(desc)}">\n'
            f'<link rel="canonical" href="{canonical}">\n'
            '<link rel="stylesheet" href="/knowledge-review.css">\n'
            + alternate_links(route)
        )
        if article:
            og = {"type": "article", "title": title, "description": desc, "url": canonical,
                  "site_name": "CarboEvera", "locale": {"en": "en_US", "vi": "vi_VN", "fr": "fr_FR"}[lang]}
            metadata += "".join(f'<meta property="og:{key}" content="{escape(value)}">\n'
                                for key, value in og.items())
            structured = json.dumps(schema, ensure_ascii=False).replace("<", "\\u003c")
            metadata += f'<script type="application/ld+json">{structured}</script>\n'
        else:
            metadata += '<meta name="robots" content="noindex,follow">\n'
        obs, wiki, *_ = LABELS[lang]
        prefix = self.prefix
        if 'data-knowledge-review' not in prefix:
            nav = (f'<a data-knowledge-review class="desk" href="/{lang}/wiki/">{wiki}</a>'
                   f'<a class="desk" href="/{lang}/observatory/">{obs}</a>')
            prefix = prefix.replace('<span class="theme-wrap">', nav + '<span class="theme-wrap">', 1)
        prefix = prefix.replace("</head>", metadata + "</head>")
        prefix = prefix.replace('<body ', '<body class="knowledge-page" ' +
                                ('data-content-schema="1" ' if article else ''), 1)
        prefix = re.sub(r'window.CE_ROUTE_TYPE="[^"]+"', 'window.CE_ROUTE_TYPE="knowledge_review"', prefix)
        prefix = re.sub(r'window.CE_CONTENT_ID=[^;]+',
                        lambda _: "window.CE_CONTENT_ID=" + json.dumps(route), prefix)
        for locale in LOCALES:
            prefix = prefix.replace(f'href="/{locale}/preface/" data-ce-lang=',
                                    f'href="/{locale}/{route}/" data-ce-lang=')
        return prefix


def prose(path):
    text = path.read_text(encoding="utf-8").strip()
    if not text or re.search(r"^# |OBS-\d|Outside Canon", text, re.M):
        raise ValueError(f"Expected published story prose in {path}")
    text = text.replace("[[OBS-IMAGE]]", "")
    blocks = []
    for paragraph in re.split(r"\n\s*\n", text):
        if paragraph.startswith("## "):
            blocks.append(f"<h2>{escape(paragraph[3:].strip())}</h2>"); continue
        paragraph = escape(paragraph)
        paragraph = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", paragraph)
        paragraph = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", paragraph)
        blocks.append(f"<p>{paragraph}</p>")
    return "\n".join(blocks)


def story_page(shell, lang, slug, info):
    route = f"observatory/{slug}"
    title, desc = info[lang]
    rel = " · ".join(
        link(f"/{lang}/wiki/{concept}/", LABELS[lang][3 + CONCEPTS.index(concept)])
        for concept in info["concepts"]
    )
    review = re.sub(r'data-title="[^"]*"', lambda _: f'data-title="{escape(title)}"', shell.review, count=1)
    review = re.sub(r'data-path="[^"]*"', f'data-path="/{lang}/{route}/"', review, count=1)
    body = prose(COLLECTION / slug / f"{lang}.md")
    output = shell.start(lang, route, title, desc, article=True) + f"""
<main id="main"><section class="block"><div class="wrap" style="max-width:860px">
<nav>{header_links(lang)}</nav>
<h1 class="sec knowledge-title">{escape(title)}</h1>
<nav>{languages(route, lang)}</nav>
<noscript><style>.controls,.rv-wrap{{display:none!important}}</style></noscript>
{shell.controls}
<article class="reader" id="scrollReader" aria-label="{escape(title)}">
{body}
</article>
<nav>{rel}</nav>
<div class="controls"><button type="button" id="storyPrint">{LABELS[lang][2]}</button></div>
{review}
</div></section></main>
<script defer src="/shared/story-reader-{lang}.js"></script>
{shell.footer}"""
    write(f"/{lang}/{route}/", output)


def catalog(shell, lang, route, title, entries):
    cards = "".join(f"<li>{link(url, name)}<p>{escape(desc)}</p></li>" for url, name, desc in entries)
    body = (f'<ul class="knowledge-catalog">{cards}</ul>' if cards else "")
    return shell.start(lang, route, title, title) + f"""
<main id="main"><section class="block"><div class="wrap">
<nav>{header_links(lang)}</nav><h1 class="sec knowledge-title">{escape(title)}</h1>
<nav>{languages(route, lang)}</nav>{body}
</div></section></main>
{shell.footer}"""


def french_catalogs(shell, stories, subtitles):
    cards = [(f"/fr/observatory/{slug}/", *info["fr"]) for slug, info in stories.items()]
    write("/fr/observatory/", catalog(shell, "fr", "observatory", "Observatoire", cards))
    cards = [(f"/fr/wiki/{slug}/", LABELS["fr"][3 + i], subtitles[i]) for i, slug in enumerate(CONCEPTS)]
    write("/fr/wiki/", catalog(shell, "fr", "wiki", "Encyclopédie", cards))
    for i, slug in enumerate(CONCEPTS):
        route = f"wiki/{slug}"
        title = LABELS["fr"][3 + i]
        cards = [(f"/fr/observatory/{story}/", *info["fr"]) for story, info in stories.items()
                 if slug in info["concepts"]]
        output = catalog(shell, "fr", route, title, cards)
        output = output.replace(f'<nav>{languages(route, "fr")}</nav>',
                                f'<nav>{languages(route, "fr")}</nav><article><p>{escape(subtitles[i])}</p></article>', 1)
        write("/fr/" + route + "/", output)


def main(stories=None):
    if stories is None:
        stories = load_stories()
    for lang in LOCALES:
        shell = Shell.load(lang)
        for slug, info in stories.items():
            story_page(shell, lang, slug, info)
        if lang == "fr":
            french_catalogs(shell, stories, (
                "On parle de chance lorsqu’un événement dû en partie au hasard nous est favorable, compte tenu de nos besoins, de nos buts et des circonstances du moment.",
                "On parle de malchance lorsqu’un événement dû en partie au hasard nous est défavorable, compte tenu de nos besoins, de nos buts et des circonstances du moment.",
            ))
    print(f"Published {len(stories) * len(LOCALES)} localized standalone stories")


if __name__ == "__main__":
    main()
