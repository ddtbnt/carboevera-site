#!/usr/bin/env python3
"""Verify the V3.0 design transform on the generated site/ tree.

Run after tools/apply_design_v3.py (the Pages workflow does). Checks are
structural: two themes only, grouped header on every header page, Academy
two frames (Learning Journeys tree + Explore Subjects) in three languages, homepage reconstruction, search index,
and that canonical/hreflang and progress keys survived untouched.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
LANGS = ("en", "vi", "fr")
GROUPS = ("Discover", "Read", "Learn", "Explore", "Play", "Community", "About")


def read(rel: str) -> str:
    return (SITE / rel).read_text(encoding="utf-8")


def main() -> None:
    css = read("design-v3/design-v3.css")
    js = read("design-v3/design-v3.js")
    assert 'html[data-theme="light"]' in css and 'html[data-theme="dark"]' in css
    for key in ("carboevera.reading.v1", "ce-learn-v1", "ce-activity-v1"):
        assert key not in js or "never touched" in js, key
    reader = read("reader.js")
    assert "THEMES=['light','dark']" in reader, "reader.js must offer exactly Light/Dark"
    assert "blue:'dark'" in reader and "white:'light'" in reader

    header_pages = 0
    for path in SITE.rglob("*.html"):
        rel = path.relative_to(SITE).as_posix()
        if not (rel.split("/")[0] in LANGS or rel.startswith("adventure/") or rel == "404.html"):
            continue
        page = path.read_text(encoding="utf-8", errors="ignore")
        if "<!--ce-v3:header-->" not in page:
            assert 'http-equiv="refresh"' in page or '<header class="site">' not in page, rel
            continue
        header_pages += 1
        assert page.count("ce-v3-group") >= 7, rel
        assert "/design-v3/design-v3.css" in page and "/design-v3/design-v3.js" in page, rel
        assert 'data-theme-opt="blue"' not in page and 'data-theme-opt="white"' not in page, rel
        assert 'data-set-theme="blue"' not in page and 'data-set-theme="white"' not in page, rel
        for href in re.findall(r'class="ce-v3-menu"[^>]*>(.*?)</div>', page, re.S):
            for route in re.findall(r'href="(/[^"#]+)(?:#[^"]*)?"', href):
                target = SITE / route.strip("/") / "index.html" if route.strip("/") else SITE / "index.html"
                assert target.is_file(), f"{rel}: broken V3 nav route {route}"
    assert header_pages > 3000, header_pages

    for lang in LANGS:
        home = read(f"{lang}/index.html")
        assert "<!--ce-v3:home-->" in home, lang
        assert len(re.findall(r"<h1\b", home)) == 1, f"{lang} home h1 count"
        assert f'rel="canonical" href="https://carboevera.com/{lang}/"' in home, lang
        academy = read(f"{lang}/learn/index.html")
        assert "<!--ce-v3:academy-->" in academy, lang
        assert len(re.findall(r"<h1\b", academy)) == 1, f"{lang} academy h1 count"
        for anchor in ("learning-journeys", "learning-paths", "explore-subjects",
                       "subject-directory"):
            assert f'id="{anchor}"' in academy, f"{lang} academy missing {anchor}"
        # Exactly two frames; no hero / method / start / legacy hub sections.
        assert academy.count("ce-v3-learn-frame") == 2, f"{lang} learn frames"
        for gone in ("how-learning-works", "start-journey", "explore-subjects-v3",
                     "ce-v3-legacy", "subjects-radial-svg", "stages-table-body"):
            assert gone not in academy, f"{lang} academy still has {gone}"
        assert academy.count("ce-v3-tree-node") == 6, f"{lang} journey tree nodes"
        assert academy.count("data-ce-stage-check") == 6, f"{lang} journey progress"
        assert academy.count("data-ce-subject data-status") == 8, f"{lang} subject directory"
        assert academy.count("data-ce-circle-node=") == 9, f"{lang} nine-subject circle"
        assert "data-ce-subject-circle" in academy and "ceCircleTitle" in academy, lang
        assert "design-v3.css?v=20261225-circle9" in academy, f"{lang} css cache bust"
        assert "design-v3.js?v=20261225-circle9" in academy, f"{lang} js cache bust"
        assert 'id="ceDirSearch"' in academy and 'id="ceDirStatus"' in academy, lang
        assert "L0" in academy and "L7" in academy, lang
        assert f'rel="canonical" href="https://carboevera.com/{lang}/learn/"' in academy, lang
        index = json.loads(read(f"design-v3/search-{lang}.json"))
        assert len(index) > 500, (lang, len(index))
        assert all(e["url"].startswith(f"/{lang}/") and e["title"] for e in index), lang
    print(f"design v3 ok: {header_pages} header pages, academy+home x3, search index x3")


if __name__ == "__main__":
    main()
