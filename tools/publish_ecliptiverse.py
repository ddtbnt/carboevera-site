#!/usr/bin/env python3
"""Publish the project page of the game CarboEvera: Ecliptiverse at /en/ecliptiverse/.

English only: on 2026-12-24 the author decided not to promote the game in Vietnam.
Runs after apply_apps.py, because it borrows the finished header and footer of the
About page and the look of the Apps pages. The words are in publishing/ecliptiverse/.
"""
from pathlib import Path
import re
import shutil

BASE = Path(__file__).resolve().parents[1]
SITE = BASE / "site"
SOURCE = BASE / "publishing/ecliptiverse"
URL = "https://carboevera.com/en/ecliptiverse/"
TITLE = "Ecliptiverse, a space strategy game in development | CarboEvera"
DESCRIPTION = ("A multiplayer space strategy game for the browser, with seasons of 98 days. "
               "Read what is built, what is missing, and the conditions for each step of the roadmap.")
STYLE = """<style>
.ecl-picture{margin:0 0 1.5rem}.ecl-picture img{display:block;width:100%;height:auto;border:1px solid var(--border);border-radius:14px}
.ecl-picture figcaption{margin-top:.5rem;color:var(--text-muted);font-size:.9rem}
.ecl-pair{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,20rem),1fr));gap:1.25rem;margin-top:1.75rem}
.ecl-road{padding-left:1.25rem}.ecl-road li{margin-bottom:1.25rem}.ecl-road h3{margin:0 0 .35rem;color:var(--heading);font-size:1.08rem;line-height:1.4}.ecl-road p{margin:.35rem 0}
.apps-main .apps-guide a{color:var(--link)}
</style>"""
OWN_HEAD = re.compile(r'<title>.*?</title>|<meta (?:name="(?:description|robots|twitter:[^"]*)"|property="og:[^"]*")[^>]*>'
                      r'|<link rel="(?:canonical|alternate)"[^>]*>|<script type="application/ld\+json">.*?</script>', re.S)
ANCHOR = "<p>Free to read. All rights reserved by the author."
POINTER = '<p>CarboEvera is also preparing an online strategy game: <a href="/en/ecliptiverse/">read about CarboEvera: Ecliptiverse</a>.</p>\n'


def main():
    about = SITE / "en/about/index.html"
    shell = about.read_text("utf-8")
    prefix, _, rest = shell.partition('<main id="main">')
    assert rest and "</main>" in rest, "The About page no longer has the expected main region"
    prefix = OWN_HEAD.sub("", prefix)
    head = (f'<title>{TITLE}</title>\n<meta name="description" content="{DESCRIPTION}">\n<link rel="canonical" href="{URL}">\n'
            f'<link rel="stylesheet" href="/app-directory.css">\n{STYLE}\n</head>')
    prefix = prefix.replace("</head>", head, 1)
    body = (SOURCE / "page.en.html").read_text("utf-8")
    target = SITE / "en/ecliptiverse/index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(f'{prefix}<main id="main" class="apps-main"><div class="wrap">{body}</div></main>{rest.split("</main>", 1)[1]}', "utf-8")
    shutil.copytree(SOURCE / "pictures", SITE / "ecliptiverse", dirs_exist_ok=True)
    if POINTER not in shell:
        assert shell.count(ANCHOR) == 1, "The About page has no single place for the link to the game"
        about.write_text(shell.replace(ANCHOR, POINTER + ANCHOR), "utf-8")
    print("Published /en/ecliptiverse/")


if __name__ == "__main__":
    main()
