"""Apply the reviewed VI, EN and FR wording to the generated pages.

Runs after the content generators and before the Wiki reading and search steps.
Only visible text is changed; scripts, styles, code and addresses are left alone.
See docs/standards/LINGUISTIC_QUALITY_RULES.md. Safe to run twice.
"""
from pathlib import Path
import json
import re

BASE = Path(__file__).resolve().parents[1]
SITE = BASE / "site"
LANGS = ("en", "vi", "fr")
SOURCE = BASE / "publishing/language/corrections.json"

CODE = re.compile(r"(<(script|style|svg|code|pre|textarea)\b.*?</\2>|<!--.*?-->|<option\b[^>]*>[^<]*)", re.S | re.I)
META = re.compile(r'(<meta (?:name="description"|property="og:(?:title|description)") content=")([^"]*)')
TAG = re.compile(r"(<[^>]*>)")
NESTED = re.compile(r'(\btitle="[^"<]*)<a\b[^>]*?(?: title="[^"<]*")?>([^<]*)</a>')
SLUG_LINK = re.compile(r'(<a href="(/(?:en|vi|fr)/learn/[^"#]*)(?:#[^"]*)?">)([a-z0-9 ]+)( →</a>)')
H1 = re.compile(r"<h1\b[^>]*>(.*?)</h1>", re.S)

# American spelling for the English pages. "analyses" is left alone: it is also the plural noun.
AMERICAN = [(re.compile(r"\b" + old, re.I), new) for old, new in (
    (r"((?:kilo|centi|milli|nano)?met)re(s?)\b", r"\1er\2"),
    (r"(cent|fib|lit|theat)re(s?)\b", r"\1er\2"),
    (r"(cent)red\b", r"\1ered"),
    (r"((?:(?:re)?organ|recogn|emphas|(?:over)?general|special|minim|maxim|summar|real|character|civil|priorit|absolut|cogn)i)s(e[sd]?|ing|ations?)\b", r"\1z\2"),
    (r"(analy)s(e|ed|ing)\b", r"\1z\2"),
    (r"((?:mis)?behavi|neighb|col|(?:un)?fav|hon|lab|harb|vap)our", r"\1or"),
    (r"(m)ould", r"\1old"),
    (r"(travel|model|label|signal|cancel)l(ed|ing|ers?)\b", r"\1\2"),
    (r"(judg)ement", r"\1ment"),
    (r"(program)me(s?)\b", r"\1\2"),
    (r"(catalog)ue(s?|d)\b(?! of Life)", lambda m: m.group(1) + ("ed" if m.group(2) == "d" else m.group(2))),
    (r"(art)efact", r"\1ifact"),
    (r"(toward)s\b", r"\1"),
    (r"(per) cent\b", r"\1cent"),
)]

NBSP, THIN = "\u00a0", "\u202f"


def outside_code(page, change):
    parts = CODE.split(page)
    # split() yields text, block, block name, text, ...
    for i in range(0, len(parts), 3):
        parts[i] = change(parts[i])
    return "".join(p or "" for i, p in enumerate(parts) if i % 3 != 2)


def french_text(text):
    text = re.sub(r"(?<=[^\W\d_])'(?=[^\W\d_])", "’", text)
    text = re.sub(r"(?<=[^\s:;!?]) ([;!?]+)(?=\s|$|[)»”])", THIN + r"\1", text)
    text = re.sub(r"(?<=[^\s:]) :(?=\s|$)", NBSP + ":", text)
    return re.sub(r"« ?(?=\S)", "«" + NBSP, re.sub(r"(?<=[^\s«]) ?»", NBSP + "»", text))


def french_typography(chunk):
    chunk = re.sub("&#x27;|&#39;|&rsquo;", "’", chunk)
    chunk = META.sub(lambda m: m.group(1) + french_text(m.group(2)), chunk)
    return "".join(p if i % 2 else french_text(p) for i, p in enumerate(TAG.split(chunk)))


def american_text(text):
    for old, new in AMERICAN:
        text = old.sub(new, text)
    return text


def american_spelling(chunk):
    chunk = META.sub(lambda m: m.group(1) + american_text(m.group(2)), chunk)
    return "".join(p if i % 2 else american_text(p) for i, p in enumerate(TAG.split(chunk)))


def plain(text):
    """Spaces and apostrophes vary between generators; a rule matches all of them."""
    return re.sub("&#x27;|&#39;|’", "'", re.sub("[\u00a0\u202f]", " ", text))


def matcher(rules):
    wanted = sorted(map(plain, rules), key=len, reverse=True)
    body = "|".join(re.escape(w).replace("\\ ", "[ \u00a0\u202f]").replace("'", "(?:'|’|&#x27;|&#39;)") for w in wanted)
    return re.compile(body)


def page_name(url, cache={}):
    if url not in cache:
        file = SITE / url.strip("/") / "index.html"
        found = H1.search(file.read_text("utf-8")) if file.is_file() else None
        title = " ".join(re.sub(r"<[^>]+>", "", found.group(1)).split()) if found else ""
        cache[url] = re.split(r" — | \(", re.sub(r"^\d+\. ", "", title))[0]
    return cache[url]


def link_names(chunk):
    """Links labelled with their address ("earth sun orbit") take the name of the page they open."""
    def name(m):
        slug = m.group(2).strip("/").split("/")[-1].replace("-", " ")
        return m.group(1) + (page_name(m.group(2)) or m.group(3)) + m.group(4) if slug == m.group(3) else m.group(0)
    return SLUG_LINK.sub(name, chunk)


def flatten_titles(chunk):
    """A link inside a title="..." attribute closes it early and spills text on the page."""
    while (fixed := NESTED.sub(r"\1\2", chunk)) != chunk:
        chunk = fixed
    return chunk


def main():
    rules = json.loads(SOURCE.read_text("utf-8"))
    changed = 0
    used = set()
    for lang in LANGS:
        wording = {plain(old): new for old, new in rules[lang].items()}
        pattern = matcher(rules[lang])

        def reword(m):
            used.add((lang, plain(m.group(0))))
            return wording[plain(m.group(0))]

        for file in sorted((SITE / lang).rglob("index.html")):
            page = file.read_text("utf-8")

            def fix(chunk):
                chunk = pattern.sub(reword, link_names(flatten_titles(chunk)))
                return {"fr": french_typography, "en": american_spelling}.get(lang, str)(chunk)

            new = outside_code(page, fix)
            if new != page:
                file.write_text(new, "utf-8")
                changed += 1
    print(f"Language: {changed} pages changed")
    for lang in LANGS:
        for old in rules[lang]:
            if (lang, plain(old)) not in used:
                print(f"  unused {lang} rule: {old[:90]}")


if __name__ == "__main__":
    main()
