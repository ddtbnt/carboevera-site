"""Wiki reading nav standard (2026-12-17, Thọ): article = content only.
No sprawling related/library blocks inside an article; a compact fixed
bar gives Đầu / Mục lục (major sections) / Giữa / Cuối for easy reading.
Idempotent: re-running replaces the injected block."""
import re
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
ARTICLES = ["astronomy", "cosmology", "planetary-science"]
LABELS = {
    "vi": ("Đầu trang", "Mục lục", "Giữa bài", "Cuối bài"),
    "en": ("Top", "Contents", "Middle", "End"),
    "fr": ("Haut", "Sommaire", "Milieu", "Fin"),
}
# Small single link at article end instead of the whole library block.
LIBRARY_LINK = {
    ("vi", "astronomy"): ("/vi/adventure/kho-thien-van/", "Kho thiên văn (tra cứu riêng) →"),
    ("en", "astronomy"): ("/en/adventure/astronomy-library/", "Astronomy Library (separate index) →"),
}
START, STOP = "<!-- ce-wiki-nav:start -->", "<!-- ce-wiki-nav:end -->"

CSS = """<style id="ce-wiki-nav-css">
.ce-wiki-nav{position:fixed;left:50%;transform:translateX(-50%);bottom:14px;z-index:900;display:flex;gap:6px;align-items:center;background:var(--surface,#fff);border:1px solid var(--border,#d7e3f0);border-radius:999px;padding:6px 8px;box-shadow:0 8px 28px rgba(10,40,90,.18);font:600 14px Inter,system-ui,sans-serif}
.ce-wiki-nav a,.ce-wiki-nav summary{color:var(--text,#123);text-decoration:none;padding:6px 12px;border-radius:999px;cursor:pointer;list-style:none;white-space:nowrap}
.ce-wiki-nav a:hover,.ce-wiki-nav summary:hover{background:var(--surface-muted,#eaf3fc)}
.ce-wiki-nav details{position:relative}
.ce-wiki-nav details ul{position:absolute;bottom:calc(100% + 10px);left:50%;transform:translateX(-50%);width:min(88vw,420px);max-height:60vh;overflow:auto;background:var(--surface,#fff);border:1px solid var(--border,#d7e3f0);border-radius:16px;box-shadow:0 12px 36px rgba(10,40,90,.22);padding:10px 14px;margin:0;list-style:none}
.ce-wiki-nav details li{margin:2px 0}
.ce-wiki-nav details li a{display:block;padding:7px 10px;border-radius:10px;font-weight:500}
html{scroll-behavior:smooth}
.reader h2[id]{scroll-margin-top:90px}
@media(max-width:560px){.ce-wiki-nav{bottom:10px;padding:4px 6px;font-size:13px}.ce-wiki-nav a,.ce-wiki-nav summary{padding:5px 8px}}
@media print{.ce-wiki-nav{display:none}}
</style>"""


def strip_library(html):
    """Remove sprawling library/related block appended below an article."""
    return re.sub(r'<section class="ce-astro-library-below">.*?</section>'
                  r'(?=<div class="controls">)', "", html, flags=re.S)


def inject(html, loc, slug):
    html = strip_library(html)
    html = re.sub(re.escape(START) + ".*?" + re.escape(STOP), "", html, flags=re.S)
    html = re.sub(r'<style id="ce-wiki-nav-css">.*?</style>', "", html, flags=re.S)
    heads = re.findall(r'<h2 id="(sec-\d+)">([^<]+)</h2>', html)
    if not heads:
        return html
    top, toc, mid, end = LABELS[loc]
    items = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in heads)
    middle = heads[len(heads) // 2][0]
    nav = (START + CSS + '<nav class="ce-wiki-nav" aria-label="' + toc + '">'
           f'<a href="#scrollReader">↑ {top}</a>'
           f'<details><summary>☰ {toc}</summary><ul>{items}</ul></details>'
           f'<a href="#{middle}">{mid}</a>'
           f'<a href="#{heads[-1][0]}">↓ {end}</a></nav>' + STOP)
    link = LIBRARY_LINK.get((loc, slug))
    if link and link[0] not in html.split("</article>")[0][-2000:]:
        html = html.replace("</article>",
                            f'<p class="ce-wiki-lib-link"><a href="{link[0]}">{link[1]}</a></p></article>', 1)
    return html.replace("</body>", nav + "</body>", 1)


def main():
    changed = []
    for slug in ARTICLES:
        for loc in ("vi", "en", "fr"):
            p = BASE / "site" / loc / "wiki" / slug / "index.html"
            if not p.exists():
                continue
            old = p.read_text("utf-8")
            new = inject(old, loc, slug)
            if new != old:
                p.write_text(new, "utf-8")
                changed.append(str(p.relative_to(BASE)))
    print("nav injected:", len(changed), changed)


if __name__ == "__main__":
    main()
