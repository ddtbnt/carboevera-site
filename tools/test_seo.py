"""Release gate for search metadata: a page that breaks a rule stops the deploy."""
from collections import defaultdict
import json
import re
import unittest
import xml.etree.ElementTree as ET

from apply_seo import BASE, HOST, LD, SITE, Page

SM = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
XHTML = "{http://www.w3.org/1999/xhtml}"
VIETNAMESE = re.compile(r"[ăđơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)
DRAFT_HOSTS = re.compile(r"github\.io|localhost|127\.0\.0\.1|ipapi\.co")


class Search(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = [Page(p) for p in sorted(SITE.rglob("index.html"))]
        cls.live = {p.url: p for p in cls.pages if p.indexable and p.url != "/"}
        cls.config = json.loads((BASE / "publishing/seo/config.json").read_text("utf-8"))

    def collect(self, rule):
        bad = [f"{p.url}: {why}" for p in self.live.values() if (why := rule(p))]
        self.assertFalse(bad, f"{len(bad)} pages\n" + "\n".join(bad[:15]))

    def test_there_is_a_site(self):
        self.assertGreater(len(self.live), 400)

    def test_one_h1(self):
        self.collect(lambda p: (n := len(re.findall(r"<h1\b", p.html))) != 1 and f"{n} h1")

    def test_titles_and_descriptions_are_present_and_unique(self):
        for field in ("title", "description"):
            seen = defaultdict(list)
            for p in self.live.values():
                seen[getattr(p, field)].append(p.url)
            self.assertNotIn("", seen, field)
            self.assertFalse({k: v for k, v in seen.items() if len(v) > 1}, field)

    def test_metadata_language(self):
        def rule(p):
            if p.lang in ("en", "fr") and "/learn/languages/" not in p.url and VIETNAMESE.search(p.title + p.description):
                return p.title + " | " + p.description
        self.collect(rule)

    def test_social_tags_match(self):
        def rule(p):
            m = p.metas
            if not (m.get("og:title") == m.get("twitter:title") == p.name and m.get("og:url") == HOST + p.url
                    and m.get("og:description") == m.get("twitter:description") == p.description):
                return "Open Graph / Twitter disagree with the page"
            image = m.get("og:image", "")
            if image.startswith(HOST) and not (SITE / image[len(HOST) + 1:]).is_file():
                return "missing image " + image
        self.collect(rule)

    def test_hreflang(self):
        def rule(p):
            if not p.alternates:
                return ""
            if p.alternates.get(p.lang) != p.url:
                return "no self reference"
            for lang, url in p.alternates.items():
                other = self.live.get(url)
                if not other:
                    return f"{lang} points to {url}, which is not indexable"
                if lang != "x-default" and (other.lang != lang or other.alternates.get(p.lang) != p.url):
                    return f"{url} does not link back"
        self.collect(rule)

    def test_structured_data(self):
        def rule(p):
            blocks = LD.findall(p.html)
            if len(blocks) != 1:
                return f"{len(blocks)} JSON-LD blocks"
            nodes = json.loads(blocks[0])["@graph"]
            ids = [n["@id"] for n in nodes]
            if len(ids) != len(set(ids)):
                return "duplicate @id"
            for n in nodes:
                if n["@type"] not in ("Organization", "WebSite") and n["@id"].split("#")[0] != HOST + p.url:
                    return "describes another page: " + n["@id"]
                if {"aggregateRating", "review"} & n.keys():
                    return "rating without evidence"
                for item in n.get("itemListElement", []) if n["@type"] == "BreadcrumbList" else []:
                    if item["item"][len(HOST):] not in self.live:
                        return "breadcrumb to " + item["item"]
        self.collect(rule)

    def test_sitemap_is_exactly_the_indexable_pages(self):
        listed = []
        for ref in ET.parse(SITE / "sitemap.xml").getroot().iter(SM + "loc"):
            tree = ET.parse(SITE / ref.text[len(HOST) + 1:]).getroot()
            for url in tree.iter(SM + "url"):
                address = url.find(SM + "loc").text[len(HOST):]
                listed.append(address)
                links = {x.get("hreflang"): x.get("href")[len(HOST):] for x in url.iter(XHTML + "link")}
                self.assertEqual(links, self.live[address].alternates, address)
        self.assertEqual(sorted(listed), sorted(self.live))

    def test_robots_and_llms(self):
        robots = (SITE / "robots.txt").read_text("utf-8")
        self.assertIn(f"Sitemap: {HOST}/sitemap.xml", robots)
        for agent in ("Googlebot", "Bingbot", "OAI-SearchBot", "Claude-SearchBot", "GPTBot", "ClaudeBot", "PerplexityBot"):
            self.assertIn(f"User-agent: {agent}\n", robots)
        for url in re.findall(rf"\]\({HOST}(/[^)]*)\)", (SITE / "llms.txt").read_text("utf-8")):
            self.assertTrue(url in self.live or url == "/sitemap.xml", url)

    def test_internal_links_resolve(self):
        missing = defaultdict(set)
        known = {}
        for p in self.live.values():
            for url in set(re.findall(r'(?:href|src)="(/[^"#?]*)', p.html)):
                if url not in known:
                    target = SITE / url.strip("/")
                    known[url] = target.is_file() or (target / "index.html").is_file()
                if not known[url]:
                    missing[url].add(p.url)
        self.assertFalse({k: sorted(v)[:3] for k, v in missing.items()})

    def test_every_page_is_linked_from_another(self):
        linked = set()
        for p in self.pages:
            linked |= {u for u in re.findall(r'<a\b[^>]*href="(?:https://carboevera\.com)?(/[^"#?]*)', p.html) if u != p.url}
        self.assertFalse(sorted(set(self.live) - linked)[:15])

    def test_no_test_hosts(self):
        bad = [p.url for p in self.pages if DRAFT_HOSTS.search(p.html)]
        self.assertFalse(bad[:10])


if __name__ == "__main__":
    unittest.main()
