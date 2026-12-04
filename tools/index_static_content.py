#!/usr/bin/env python3
"""Validate standalone published content without rebuilding existing pages."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit
import json
import re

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
    print(f"Validated {len(entries)} indexable standalone content pages")

if __name__ == "__main__": main()
