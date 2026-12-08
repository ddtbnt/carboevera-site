#!/usr/bin/env python3
"""Verify two reader editions, sources, and each legacy index after generation."""
import json
import re
import unittest
from urllib.parse import urlsplit
from publish_astronomy_wiki import BASE, HOST, PAGES, path, read_content, route
from index_static_content import Page


class WikiRelease(unittest.TestCase):
    def setUp(self):
        self.site = BASE / "site"
        self.sources, self.articles = read_content(BASE)
        self.records = json.loads((self.site / "adventure/astronomy-catalog.v1.json").read_text("utf-8"))["records"]

    def test_bilingual_reader_routes(self):
        self.assertEqual(len(self.articles), 20)
        for loc in ("en", "vi"):
            for slug, item in self.articles.items():
                with self.subTest(locale=loc, slug=slug):
                    url = route(loc, slug)
                    content = path(self.site, url).read_text("utf-8")
                    article = content.split('id="scrollReader">', 1)[1].split("</article>", 1)[0]
                    page = Page()
                    page.feed(content)
                    self.assertEqual((page.lang, page.canonical, page.h1, page.noindex), (loc, HOST + url, 1, False))
                    self.assertFalse(page.duplicates)
                    self.assertTrue({"quick-answer", "try-it", "mechanism", "evidence", "sources", "focusBtn", "bookmarkBtn", "settingsBtn", "pagedWrap", "themeBtn"} <= page.ids)
                    self.assertIn(f'data-path="{url}"', content)
                    other = "vi" if loc == "en" else "en"
                    self.assertIn(f'hreflang="{other}" href="{HOST}{route(other, slug)}"', content)
                    refs = set(re.findall(r'href="(https://[^"]+)"', article))
                    self.assertEqual(refs, {self.sources[ref]["url"] for ref in item["refs"]})
                    for link in re.findall(r'href="(/[^"]+)"', article):
                        target = urlsplit(link)
                        self.assertTrue(path(self.site, target.path).is_file(), link)
                        if (key := target.fragment):
                            self.assertIn(key, self.records)

    def test_canonical_and_legacy_indexes(self):
        self.assertEqual(len(self.records), 300)
        for loc in ("en", "vi"):
            legacy, game = PAGES[loc]
            for url in (legacy, route(loc)):
                with self.subTest(locale=loc, path=url):
                    content = path(self.site, url).read_text("utf-8")
                    page = Page()
                    page.feed(content)
                    self.assertEqual(page.canonical, HOST + route(loc))
                    self.assertEqual(page.noindex, url == legacy)
                    self.assertEqual(page.h1, 1)
                    self.assertFalse(page.duplicates)
                    self.assertEqual(content.count(" data-astro-record\n"), 300)
                    self.assertTrue(self.records.keys() <= page.ids)
                    self.assertEqual(set(re.findall(r'data-astro-filter="([^"]+)"', content)), {"type", "system", "status"})
                    self.assertIn("themeBtn", page.ids)
                    self.assertEqual(sum(f'href="{route(loc, slug)}"' in content for slug in self.articles), 20)
            for index in (f"/{loc}/wiki/", game):
                self.assertIn(f'href="{route(loc)}"', path(self.site, index).read_text("utf-8"))


if __name__ == "__main__":
    unittest.main()
