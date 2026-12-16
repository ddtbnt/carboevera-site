"""Checks for tools/apply_learning_hub.py on a scratch copy of site/.

- the generator runs twice with the same result (idempotent);
- title, meta description, canonical and hreflang are unchanged;
- every subject card, laboratory card, resource, filter control and source
  link that existed before is still there;
- every internal link in <main> resolves to a file under site/;
- one h1, unique ids, and EN/VI/FR all carry the six age-appropriate journeys;
- the landing stays short: no ladders, worlds or pathways, no collapsed lists;
- the roadmap page carries the five foundations and three full ladders, the
  explore page the 8 worlds and 6 pathways, the Mathematics page its ladder,
  all with every item visible (no <details>) and every link resolving.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import apply_learning_hub as hub  # noqa: E402

HEAD_PATTERNS = (r"<title>.*?</title>", r'<meta name="description"[^>]*>', r'<link rel="canonical"[^>]*>', r'<link rel="alternate"[^>]*>')
KEEP_IDS = ("hubQ", "hubSubject", "hubType", "hubLevel", "hubSort", "hubReset", "hubCount", "hubLabs", "hubNone")


def main_html(page: str) -> str:
    return page[page.index("<main"):page.index("</main>")]


def hrefs(html: str) -> list[str]:
    return re.findall(r'href="([^"]+)"', html)


def check_lang(site: Path, before: str, after: str, lang: str) -> None:
    for pat in HEAD_PATTERNS:
        assert re.findall(pat, before, re.S) == re.findall(pat, after, re.S), f"{lang}: head changed: {pat}"
    old_links, new_links = set(hrefs(main_html(before))), set(hrefs(main_html(after)))
    missing = old_links - new_links - {"#little"} - {f"/{lang}/learn/little/#{a}" for a in ("animals", "body", "bigsmall", "more")}
    assert not missing, f"{lang}: links lost: {sorted(missing)}"
    for i in KEEP_IDS:
        assert after.count(f'id="{i}"') == 1, f"{lang}: filter control {i} missing"
    assert after.count("data-hub-card") == before.count("data-hub-card"), f"{lang}: card count changed"
    m = main_html(after)
    assert m.count("<h1") == 1, f"{lang}: expected one h1"
    ids = re.findall(r'\sid="([^"]+)"', after)
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"{lang}: duplicate ids {dup}"
    assert len(re.findall(r'class="lh-journey"', m)) == 6, lang
    assert m.count('id="themes"') == 1 and m.count('id="parents"') == 1 and m.count('id="projects"') == 1, lang
    assert 'id="little"' not in m and "lh-little-h" not in m, f"{lang}: little section should be removed"
    assert m.index('id="journeys"') < m.index('id="subjects"') < m.index('id="themes"'), f"{lang}: journeys then subjects order"
    assert not re.search(r"<li[^>]*>\s*</li>", m), f"{lang}: empty list item"
    for gone in ('class="lh-track"', 'class="lh-pw"', 'class="lh-found"', 'data-prog='):
        assert gone not in m, f"{lang}: {gone} should not be on the landing page"
    assert " · 0 " not in "".join(re.findall(r'<p class="meta">[^<]*</p>', m)), f"{lang}: zero counter left"
    for h in new_links:
        if h.startswith("#"):
            assert f'id="{h[1:]}"' in after, f"{lang}: anchor {h} has no target"
            continue
        if not h.startswith("/") or h.startswith("//"):
            continue
        path = h.split("#", 1)[0].split("?", 1)[0]
        target = site / path.lstrip("/")
        assert (target / "index.html").is_file() or target.is_file(), f"{lang}: broken link {h}"
    for lang_other in hub.LANGS:
        if lang_other != lang:
            assert f'href="/{lang_other}/' not in m, f"{lang}: links into /{lang_other}/"


def check_page(site: Path, page: str, lang: str, need: dict) -> None:
    m = main_html(page)
    assert m.count("<h1") == 1, f"{lang}: expected one h1"
    assert "<details" not in m, f"{lang}: collapsed content on a roadmap page"
    for pat, n in need.items():
        got = len(re.findall(pat, m))
        assert got == n, f"{lang}: {pat} found {got}, want {n}"
    ids = re.findall(r'\sid="([^"]+)"', page)
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"{lang}: duplicate ids {dup}"
    assert not re.search(r"<li[^>]*>\s*</li>", m), f"{lang}: empty list item"
    for h in hrefs(m):
        if h.startswith("#"):
            assert f'id="{h[1:]}"' in page, f"{lang}: anchor {h} has no target"
            continue
        if not h.startswith("/"):
            continue
        path = h.split("#", 1)[0].split("?", 1)[0]
        target = site / path.lstrip("/")
        assert (target / "index.html").is_file() or target.is_file(), f"{lang}: broken link {h}"
        assert not re.match(r"^/(en|vi|fr)/", h) or h.startswith(f"/{lang}/"), f"{lang}: cross-language link {h}"


def check_script(page: str) -> None:
    js = re.search(r"<!--lh:script-->\s*<script>(.*?)</script>", page, re.S).group(1)
    with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
        f.write(js)
    if shutil.which("node"):
        subprocess.run(["node", "--check", f.name], check=True)


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        site = Path(tmp) / "site"
        shutil.copytree(ROOT / "site", site)
        before = {l: (site / l / "learn" / "index.html").read_text(encoding="utf-8") for l in hub.LANGS}
        cfg = ROOT / "publishing" / "learning-hub.json"
        hub.apply(site, cfg)
        once = {l: (site / l / "learn" / "index.html").read_text(encoding="utf-8") for l in hub.LANGS}
        extra = {l: {p: (site / l / "learn" / p / "index.html").read_text(encoding="utf-8") for p in ("roadmap", "explore", "math")} for l in hub.LANGS}
        hub.apply(site, cfg)
        for l in hub.LANGS:
            for p, html_ in extra[l].items():
                assert (site / l / "learn" / p / "index.html").read_text(encoding="utf-8") == html_, f"{l}: second run changed {p}"
            check_page(site, extra[l]["roadmap"], l, {r'<article class="lh-found"': 5, r'class="lh-sec lh-track"': 3, r'data-prog=': 88})
            check_page(site, extra[l]["explore"], l, {r'<article class="lh-dom"': 8, r'<article class="lh-pw"': 6})
            mm = main_html(extra[l]["math"])
            assert mm.count("<!--lh:mathladder-->") == 1 and mm.count('id="ladder-mathematics"') == 1, f"{l}: math ladder"
            twice = (site / l / "learn" / "index.html").read_text(encoding="utf-8")
            assert twice == once[l], f"{l}: second run changed the page"
            check_lang(site, before[l], once[l], l)
            check_script(once[l])
    print("learning hub: EN/VI/FR ok")


if __name__ == "__main__":
    main()

