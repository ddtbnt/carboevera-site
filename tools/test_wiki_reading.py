"""The Wiki reading layer may restyle and re-space an article, never change its words."""
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
import unittest

from apply_wiki_reading import ARTICLE, BASE, LOCALES, Blocks, plain, rebuild, split_paragraph

SAMPLE = ('<p>Fields: Physics</p><p><strong>Epistemic status: proposed.</strong></p>'
          '<p role="heading" aria-level="2" class="preface-sec"><strong>1. Definition</strong></p>'
          '<p id="definition">An <a href="/x/">orbit</a> is a path.</p><hr>'
          '<h2 id="sec-9">2. More &amp; more</h2><h3>2.1</h3><ul><li>a</li></ul>')


class Ids(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.ids, self.h1 = [], 0
        self.feed(source)

    def handle_starttag(self, tag, attrs):
        self.h1 += tag == "h1"
        self.ids += [v for k, v in attrs if k == "id"]


def squash(html):
    return re.sub(r"\s+", "", plain(html))


class Unit(unittest.TestCase):
    def test_blocks_are_lossless(self):
        self.assertEqual("".join(Blocks(SAMPLE).nodes()), SAMPLE)

    def test_sections_and_hooks(self):
        html, sections, _ = rebuild(SAMPLE, "en")
        self.assertEqual([s[0] for s in sections], ["sec-1", "sec-9"])
        self.assertIn('<h2 id="sec-1">1. Definition</h2>', html)
        for hook in ('class="wr-meta"', 'class="wr-status"', 'class="wr-definition"'):
            self.assertEqual(html.count(hook), 1)
        self.assertEqual(squash(html), squash(SAMPLE))

    def test_split_respects_markup_and_abbreviations(self):
        text = "<p>" + "One two three four five six seven eight nine Dr. Smith came home. " * 9 + "<b>A b. C d.</b> End.</p>"
        pieces = split_paragraph(text, "en")
        self.assertGreater(len(pieces), 1)
        self.assertEqual(squash("".join(pieces)), squash(text))
        self.assertFalse(any(p.startswith("<p>Smith") for p in pieces))
        for p in pieces:
            self.assertEqual(p.count("<b>"), p.count("</b>"))


class Site(unittest.TestCase):
    def test_generated_pages(self):
        pages = [p for loc in LOCALES for p in (BASE / "site" / loc / "wiki").rglob("index.html")
                 if ARTICLE.search(p.read_text("utf-8"))]
        self.assertGreater(len(pages), 95)
        for page in pages:
            with self.subTest(page=str(page.relative_to(BASE))):
                html = page.read_text("utf-8")
                found = Ids(html)
                self.assertEqual(html.count('id="wrToc"'), 1)
                self.assertEqual(html.count('id="wrToggle"'), 1)
                self.assertEqual(found.h1, 1)
                self.assertEqual(len(found.ids), len(set(found.ids)))
                nav = html[html.index('id="wrToc"'):html.index('id="scrollReader"')]
                targets = re.findall(r'href="#([^"]+)"', nav)
                self.assertTrue(targets)
                self.assertLessEqual(set(targets), set(found.ids))
                self.assertFalse("ce-wiki-nav:start" in html, "old section bar left behind")
                self.assertFalse('CE_ROUTE_TYPE="preface"' in html, "analytics id of another page")
                slug = page.parent.relative_to(BASE / "site").as_posix().split("/", 1)[1]
                for link in re.findall(r'href="([^"]*)" data-ce-lang="', html):
                    self.assertTrue(link.endswith(f"/{slug}/") or slug.startswith("wiki/astronomy/"), link)


if __name__ == "__main__":
    unittest.main(argv=sys.argv)
