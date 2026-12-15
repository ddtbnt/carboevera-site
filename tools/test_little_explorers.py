#!/usr/bin/env python3
"""Checks the Little Explorers playroom pages (en, vi, fr)."""
import collections, json, pathlib, re, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
sys.path.insert(0, str(ROOT / "tools"))
import publish_little_explorers as lx  # noqa: E402


def main():
    cfg = lx.load(ROOT / "publishing" / "learn" / "little-explorers.v1.json")
    first = {p: p.read_text(encoding="utf-8") for p in lx.build(SITE, ROOT / "publishing" / "learn" / "little-explorers.v1.json")}
    again = {p: p.read_text(encoding="utf-8") for p in lx.build(SITE, ROOT / "publishing" / "learn" / "little-explorers.v1.json")}
    assert first == again, "second build changed a page"
    for lang in lx.LANGS:
        page = (SITE / lang / "learn" / cfg["slug"] / "index.html").read_text(encoding="utf-8")
        main_ = page[page.find("<main"):page.find("</main>")]
        assert main_.count("<h1") == 1, f"{lang}: expected one h1"
        ids = re.findall(r'\sid="([^"]+)"', page)
        dup = [k for k, v in collections.Counter(ids).items() if v > 1]
        assert not dup, f"{lang}: duplicate ids {dup}"
        for a in cfg["activities"]:
            assert f'id="{a["id"]}"' in main_, f"{lang}: activity {a['id']} missing"
            for it in a.get("items", []):
                assert E(it["name"][lang]) in main_, f"{lang}: {a['id']}/{it['id']} name not in static HTML"
        assert f'<link rel="canonical" href="https://carboevera.com/{lang}/learn/little/">' in page, f"{lang}: canonical"
        for l2 in lx.LANGS:
            assert f'href="/{l2}/learn/little/" data-ce-lang="{l2}"' in page, f"{lang}: language switch to {l2}"
        assert "day-night/\" data-ce-lang" not in page and "lessonCanvas" not in page, f"{lang}: template leftovers"
        for h in re.findall(r'\shref="(/[^"#?]*)', main_):
            t = SITE / h.lstrip("/")
            assert (t / "index.html").is_file() or t.is_file(), f"{lang}: broken link {h}"
            assert re.match(rf"^/({lang})/", h) or not re.match(r"^/(en|vi|fr)/", h), f"{lang}: cross-language link {h}"
        data = json.loads(re.search(r'<script type="application/json" id="lxData">(.*?)</script>', page, re.S).group(1))
        assert set(data["acts"]) == {a["id"] for a in cfg["activities"]}
        js = re.search(r"</main>\n<script>(.*?)</script>", page, re.S).group(1)
        with tempfile.NamedTemporaryFile("w", suffix=".js", delete=False) as f:
            f.write(js)
        subprocess.run(["node", "--check", f.name], check=True)
    print(f"little explorers: EN/VI/FR ok · {len(cfg['activities'])} activities")


def E(s):
    from html import escape
    return escape(s)


if __name__ == "__main__":
    main()
