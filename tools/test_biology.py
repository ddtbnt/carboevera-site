#!/usr/bin/env python3
"""Validate Biology restructure: mapping, routes, data separation, links."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
chapters = json.loads((ROOT / "publishing/biology/chapters.json").read_text(encoding="utf-8"))
taxonomy = json.loads((ROOT / "publishing/biology/taxonomy.json").read_text(encoding="utf-8"))
phylogeny = json.loads((ROOT / "publishing/biology/phylogeny.json").read_text(encoding="utf-8"))

assert len(chapters["chapters"]) == 18, "must be exactly 18 chapters"
assert [c["code"] for c in chapters["chapters"]] == [f"BIO{i:02d}" for i in range(1, 19)]
prefixes = [p for c in chapters["chapters"] for p in c["legacy_prefixes"]]
assert sorted(prefixes) == [f"{i:02d}" for i in range(19)], "legacy 00-18 all mapped once"
assert {c["group"] for c in chapters["chapters"]} == {1, 2, 3, 4}
# taxonomy and phylogeny are separate structures
assert "taxa" in taxonomy and "nodes" in phylogeny
ids = [t["taxon_id"] for t in taxonomy["taxa"]]
assert len(ids) == len(set(ids)), "taxon_id must be unique"
for t in taxonomy["taxa"]:
    assert t["confidence_status"] in {"accepted", "candidate", "provisional", "unresolved", "incertae sedis", "disputed", "synonym"}
    assert "source_database" in t and "references" in t
for n in phylogeny["nodes"]:
    assert "placement_status" in n and "evidence_reference" in n

for lang in ("vi", "en", "fr"):
    base = SITE / lang / "learn" / "biology"
    topics = [p for p in base.iterdir() if p.is_dir() and re.match(r"\d\d-", p.name)]
    assert len(topics) == 347, f"{lang}: legacy topics {len(topics)} != 347"
    routes = ["", "learning/", "lessons/", "tree-of-life/",
              "tree-of-life/bacteria/", "tree-of-life/archaea/", "tree-of-life/eukaryota/"]
    routes += [f"lessons/bio{i:02d}/" for i in range(1, 19)]
    for route in routes:
        page = base / route / "index.html"
        assert page.exists(), f"missing {lang}/{route}"
        s = page.read_text(encoding="utf-8")
        assert s.count("<h1") == 1, f"{lang}/{route}: h1 count {s.count('<h1')}"
        assert "<header" in s and "<footer" in s, f"{lang}/{route}: shell lost"
        assert f'rel="canonical" href="https://carboevera.com/{lang}/learn/biology/{route}"' in s
    # every taxon page exists; internal biology links resolve
    tree_pages = list((base / "tree-of-life").rglob("index.html"))
    assert len(tree_pages) == 1 + 3 + len(taxonomy["taxa"]), f"{lang}: tree pages {len(tree_pages)}"
    for page in list(base.rglob("index.html")):
        if re.match(r"\d\d-", page.parent.name):
            continue  # legacy topic pages untouched
        s = page.read_text(encoding="utf-8")
        for href in re.findall(r'href="(/[^"#]*)"', s):
            if "/learn/biology/" not in href:
                continue
            target = SITE / href.lstrip("/")
            ok = (target / "index.html").exists() if href.endswith("/") else target.exists()
            assert ok, f"{lang}: broken link {href} in {page.relative_to(SITE)}"
print("biology tests PASS: 18 chapters, 347 legacy topics x3, tree/taxon routes, links")
