"""Checks for tools/apply_learning_hub.py on a scratch copy of site/.

- the generator runs twice with the same result (idempotent);
- title, meta description, canonical and hreflang are unchanged;
- every subject card, laboratory card, resource, filter control and source
  link that existed before is still there;
- every internal link in <main> resolves to a file under site/;
- one h1, unique ids, and EN/VI/FR all carry the five journeys and foundations.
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
    missing = old_links - new_links
    assert not missing, f"{lang}: links lost: {sorted(missing)}"
    for i in KEEP_IDS:
        assert after.count(f'id="{i}"') == 1, f"{lang}: filter control {i} missing"
    assert after.count("data-hub-card") == before.count("data-hub-card"), f"{lang}: card count changed"
    m = main_html(after)
    assert m.count("<h1") == 1, f"{lang}: expected one h1"
    ids = re.findall(r'\sid="([^"]+)"', after)
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"{lang}: duplicate ids {dup}"
    assert len(re.findall(r'class="lh-journey"', m)) == 5 and len(re.findall(r'class="lh-found"', m)) == 5, lang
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
        hub.apply(site, cfg)
        for l in hub.LANGS:
            twice = (site / l / "learn" / "index.html").read_text(encoding="utf-8")
            assert twice == once[l], f"{l}: second run changed the page"
            check_lang(site, before[l], once[l], l)
            check_script(once[l])
    print("learning hub: EN/VI/FR ok")


if __name__ == "__main__":
    main()
