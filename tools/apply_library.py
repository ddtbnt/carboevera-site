#!/usr/bin/env python3
"""Reconcile published static CarboEvera pages with the approved Book/Saga manifest.

Deployment-only renderer: no manuscript publication, route or game changes.
"""
from __future__ import annotations
import html
import json
import re
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / "site"
MANIFEST = SITE / "library-canon.json"
CSS = SITE / "library-canon.css"
LANG = {
    "en": dict(book="Book", preface="Preface — read first", home="Library home", reading="Reading room", play="Play & Discover", journey="My Journey", about="About", overview="Explore this Book", summary="10 Books · 30 Sagas · From ancient stars to our future", stage="Explore this period through science, discovery and story.", close="Close menu"),
    "vi": dict(book="Tập", preface="Lời tựa — đọc trước", home="Thư viện", reading="Phòng đọc", play="Chơi & Khám phá", journey="Hành trình của tôi", about="Giới thiệu", overview="Khám phá tập này", summary="10 tập · 30 hồi · Từ những ngôi sao cổ xưa đến tương lai", stage="Khám phá thời đại này qua khoa học và câu chuyện.", close="Đóng menu"),
    "fr": dict(book="Livre", preface="Préface — à lire d’abord", home="Bibliothèque", reading="Salle de lecture", play="Jouer et découvrir", journey="Mon voyage", about="À propos", overview="Découvrir ce livre", summary="10 livres · 30 sagas · Des étoiles anciennes à notre avenir", stage="Découvrez cette période à travers la science et le récit.", close="Fermer le menu"),
}

SAGA = {"en": ("Saga", "Sagas"), "vi": ("hồi", "hồi"), "fr": ("saga", "sagas")}
SAGA_NAV = {"en": "Saga navigation", "vi": "Chuyển giữa các hồi", "fr": "Navigation entre les sagas"}
# Names and dates already published on the localized library home and Book pages.
BOOKS = {
    "vi": [("Trước Trái Đất", "Trước khi Trái Đất hình thành"), ("Hỏa Thành (Hadean)", "4,6–4,0 tỷ năm trước"),
           ("Thái Cổ (Archean)", "4,0–2,5 tỷ năm trước"), ("Nguyên Sinh (Proterozoic)", "2,5 tỷ–541 triệu năm trước"),
           ("Cổ Sinh (Paleozoic)", "541–252 triệu năm trước"), ("Trung Sinh (Mesozoic)", "252–66 triệu năm trước"),
           ("Kỷ Paleogen", "66–23 triệu năm trước"), ("Kỷ Neogen", "23–2,6 triệu năm trước"),
           ("Kỷ Đệ Tứ", "2,6 triệu năm trước–hôm nay"), ("Loài người và những chân trời xa", "Lịch sử loài người và những tương lai có thể")],
    "fr": [("Avant la Terre", "Avant la formation de la Terre"), ("Hadéen", "Il y a 4,6 à 4,0 milliards d’années"),
           ("Archéen", "Il y a 4,0 à 2,5 milliards d’années"), ("Protérozoïque", "Il y a 2,5 milliards à 541 millions d’années"),
           ("Paléozoïque", "Il y a 541 à 252 millions d’années"), ("Mésozoïque", "Il y a 252 à 66 millions d’années"),
           ("Paléogène", "Il y a 66 à 23 millions d’années"), ("Néogène", "Il y a 23 à 2,6 millions d’années"),
           ("Quaternaire", "Il y a 2,6 millions d’années à aujourd’hui"), ("L’humanité et au-delà", "Histoire humaine et futurs possibles")],
}
ERAS = {
    "vi": {"Cambrian": "Kỷ Cambri", "Ordovician": "Kỷ Ordovic", "Silurian": "Kỷ Silur", "Devonian": "Kỷ Devon",
           "Carboniferous": "Kỷ Carbon", "Permian": "Kỷ Permi", "Triassic": "Kỷ Trias", "Jurassic": "Kỷ Jura", "Cretaceous": "Kỷ Phấn Trắng"},
    "fr": {"Cambrian": "Cambrien", "Ordovician": "Ordovicien", "Silurian": "Silurien", "Devonian": "Dévonien",
           "Carboniferous": "Carbonifère", "Permian": "Permien", "Triassic": "Trias", "Jurassic": "Jurassique", "Cretaceous": "Crétacé",
           "Eoarchean": "Éoarchéen", "Paleoarchean": "Paléoarchéen", "Mesoarchean": "Mésoarchéen", "Neoarchean": "Néoarchéen",
           "Siderian": "Sidérien", "Rhyacian": "Rhyacien", "Orosirian": "Orosirien", "Statherian": "Stathérien",
           "Mesoproterozoic": "Mésoprotérozoïque", "Tonian": "Tonien", "Cryogenian": "Cryogénien", "Ediacaran": "Édiacarien"},
}

def book_name(lang, book):
    return BOOKS[lang][book["number"] - 1][0] if lang in BOOKS else book["title"]

def book_period(lang, book):
    return BOOKS[lang][book["number"] - 1][1] if lang in BOOKS else book["period"]

def era_name(lang, book, saga):
    era = ERAS.get(lang, {}).get(saga["era"], saga["era"])
    return book_name(lang, book) if era == book["title"] else era

def count(lang, book):
    n = len(book["sagas"])
    return f"{n} {SAGA[lang][n != 1]}"

def e(value):
    return html.escape(str(value), quote=True)

def load():
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    books = m["books"]
    if len(books) != 10 or [len(x["sagas"]) for x in books] != [2,3,4,8,6,3,1,1,1,1]:
        raise ValueError("Unexpected Book/Saga distribution")
    seen = []
    for i, book in enumerate(books):
        if book["id"] != f"VOL-{i:03d}" or book["number"] != i + 1:
            raise ValueError(f"Book identity mismatch {book}")
        for saga in book["sagas"]:
            seen.append(saga["id"])
            if saga["id"] != f'SAGA-{saga["number"]:03d}':
                raise ValueError(f"Saga identity mismatch {saga}")
    if seen != [f"SAGA-{i:03d}" for i in range(1,31)]:
        raise ValueError("Missing, duplicated or out-of-order Saga ID")
    if not CSS.is_file():
        raise FileNotFoundError(CSS)
    return books, {s["number"]: (b,s) for b in books for s in b["sagas"]}

def saga_link(lang, saga):
    return f'/{lang}/sagas/{saga["id"].lower()}/'

def book_link(lang, book):
    return f'/{lang}/ages/{book["id"].lower()}/'

def mega(lang, books):
    tr = LANG[lang]
    parts = ['<div class="mega-grid">',f'<a class="mega-preface" href="/{lang}/preface/">📖 {e(tr["preface"])}</a>']
    for b in books:
        parts.append(f'<div class="mega-vol" style="--era:{e(b["color"])}"><a href="{book_link(lang,b)}">'
                     f'<img class="vic" data-icon="{b["id"].lower()}" alt="" width="76" height="76"><span>'
                     f'<span class="vn">{tr["book"]} {b["number"]} · {e(book_name(lang,b))}</span>'
                     f'<span class="vw">{e(book_period(lang,b))} · {count(lang,b)}</span>'
                     f'<span class="ce-theme">{e(b["theme"][lang])}</span></span></a><ul>')
        for s in b["sagas"]:
            parts.append(f'<li><a href="{saga_link(lang,s)}"><b>{s["number"]}</b>{e(s["title"])}</a></li>')
        parts.append('</ul></div>')
    parts.append('</div>')
    return ''.join(parts)

def drawer(lang, books, active_id):
    tr = LANG[lang]
    parts = [f'<aside class="drawer" id="drawer" aria-label="{tr["home"]}">',
             f'<button class="menu-btn" id="drawerClose" style="float:right;font-size:1.3rem" aria-label="{tr["close"]}">✕</button>',
             '<p class="ce-chrome-title" style="margin-top:0;font-weight:700;font-size:1.17em">CarboEvera</p>',
             f'<a href="/{lang}/">{tr["home"]}</a><a href="/{lang}/preface/">📖 {tr["preface"]}</a>',
             f'<a href="/{lang}/read/">{tr["reading"]}</a><a href="/{lang}/adventure/">{tr["play"]}</a>',
             f'<a href="/{lang}/dashboard/">🌱 {tr["journey"]}</a><a href="/{lang}/about/">{tr["about"]}</a>',
             f'<p class="ce-drawer-count">{e(tr["summary"])}</p>']
    for b in books:
        opened = ' open' if b["id"] == active_id else ''
        parts.append(f'<details class="ce-drawer-book"{opened}><summary><img class="vol-icon" data-icon="{b["id"].lower()}" alt="" width="44" height="44">'
                     f'<span>{tr["book"]} {b["number"]} · {e(book_name(lang,b))}<small>{count(lang,b)} · {e(b["theme"][lang])}</small></span></summary>')
        parts.append(f'<a class="ce-drawer-book-link" href="{book_link(lang,b)}">{tr["overview"]}</a>')
        for s in b["sagas"]:
            parts.append(f'<a class="saga" href="{saga_link(lang,s)}">{s["number"]}. {e(s["title"])}</a>')
        parts.append('</details>')
    parts.append('</aside>')
    return ''.join(parts)

def replace_nested_div(source, class_name, replacement):
    m = re.search(r'<div class="'+re.escape(class_name)+r'"[^>]*>',source)
    if not m:
        return source,False
    depth,end = 0,None
    for tag in re.finditer(r'</?div\b[^>]*>',source[m.start():],flags=re.I):
        depth += -1 if tag.group().startswith('</') else 1
        if depth == 0:
            end = m.start() + tag.end()
            break
    if end is None:
        raise ValueError("Unclosed "+class_name)
    return source[:m.start()]+replacement+source[end:],True

def saga_summary(lang, book, saga):
    if saga["number"] == 1:
        return dict(en="An ancient star changes, and a family faces the cost of discovering truth too late.",vi="Một ngôi sao cổ xưa biến đổi và một gia đình đối mặt với cái giá của sự thật đến quá muộn.",fr="Une étoile ancienne change et une famille découvre trop tard le prix de la vérité.")[lang]
    if saga["number"] == 2:
        return dict(en="A family searches for belonging as a new planetary system takes shape.",vi="Một gia đình đi tìm mái nhà khi một hệ hành tinh mới dần hình thành.",fr="Une famille cherche un foyer tandis qu’un nouveau système planétaire prend forme.")[lang]
    return f'{era_name(lang,book,saga)} · {book["theme"][lang]}. {LANG[lang]["stage"]}'

def rewrite(source,path,books,index):
    lang = path.relative_to(SITE).parts[0]
    tr = LANG[lang]
    rel = path.relative_to(SITE/lang).as_posix()
    volume = re.fullmatch(r'ages/vol-(\d{3})/index.html',rel)
    saga_page = re.fullmatch(r'sagas/saga-(\d{3})/index.html',rel)
    book = books[int(volume.group(1))] if volume else index[int(saga_page.group(1))][0] if saga_page else None
    source,menu_found = replace_nested_div(source,"mega-grid",mega(lang,books))
    if menu_found:
        source = re.sub(r'(<span class="s">)[^<]*(</span>)',lambda m:m.group(1)+e(tr["summary"])+m.group(2),source,count=1)
        source = re.sub(r'<aside class="drawer" id="drawer" aria-label="Menu">.*?</aside>',lambda _:drawer(lang,books,book["id"] if book else None),source,count=1,flags=re.S)
        if "/library-canon.css" not in source:
            source = source.replace("</head>",'<link rel="stylesheet" href="/library-canon.css">\n</head>',1)
    if rel == "index.html":
        def change_cover(m):
            b = books[int(m.group(2))-1]
            return m.group(1)+f'<span class="ce-volume-count">{count(lang,b)} · {e(b["theme"][lang])}</span>'
        source = re.sub(r'(<span class="vol">(?:Book|Quyển|Tập|Livre) (\d+)</span>)',change_cover,source)
    if volume:
        items = ''.join(f'<a class="saga-item" href="{saga_link(lang,s)}"><span class="num">{s["number"]}</span><span><strong>{e(s["title"])}</strong><br><small class="ce-saga-setting">{e(era_name(lang,book,s))} · {e(book["theme"][lang])}</small></span></a>' for s in book["sagas"])
        source,n = re.subn(r'<div class="saga-list">.*?</div>',lambda _:f'<div class="saga-list">{items}</div>',source,count=1,flags=re.S)
        if n != 1:
            raise ValueError(f"Missing Book saga list: {path}")
        source = re.sub(r'(<div class="era-hero"[^>]*>.*?<h1>.*?</h1>)',lambda m:m.group(1)+f'<p class="ce-book-theme">{e(book["theme"][lang])} · {count(lang,book)}</p>',source,count=1,flags=re.S)
        if book["number"] == 1:
            source = re.sub(r'<p><a href="/'+lang+r'/preface/">.*?</p>',"",source,count=1,flags=re.S)
    if saga_page:
        book,saga = index[int(saga_page.group(1))]
        summary = saga_summary(lang,book,saga)
        one = SAGA[lang][0].capitalize()
        title = f'{one} {saga["number"]} — {saga["title"]}'
        source = re.sub(r'<title>.*?</title>',lambda _:f'<title>{e(title)} | CarboEvera</title>',source,count=1,flags=re.S)
        source = re.sub(r'<meta name="description" content="[^"]*">',lambda _:f'<meta name="description" content="{e(summary)}">',source,count=1)
        source = re.sub(r'<meta property="og:title" content="[^"]*">',lambda _:f'<meta property="og:title" content="{e(title)}">',source,count=1)
        source = re.sub(r'<meta property="og:description" content="[^"]*">',lambda _:f'<meta property="og:description" content="{e(summary)}">',source,count=1)
        hero = re.compile(r'(<div class="era-hero"[^>]*>\s*<p class="eyebrow">).*?(</p>\s*<h1>).*?(</h1>\s*<p style="max-width:42em;color:var\(--hero-muted\)">).*?(</p>)',re.S)
        source,n = hero.subn(lambda m:m.group(1)+f'{one} {saga["number"]} {dict(en="of", vi="trên", fr="sur")[lang]} 30 · {tr["book"]} {book["number"]} — {e(book_name(lang,book))}'+m.group(2)+e(saga["title"])+m.group(3)+e(summary)+m.group(4),source,count=1)
        if n != 1:
            raise ValueError(f"Missing Saga hero: {path}")
        source = re.sub(r'(class="rv-wrap" data-title=")[^"]+',lambda m:m.group(1)+e(title),source,count=1)
        previous,following = index.get(saga["number"]-1),index.get(saga["number"]+1)
        prev_link = f'<a href="{saga_link(lang,previous[1])}">← {one} {previous[1]["number"]}: {e(previous[1]["title"])}</a>' if previous else ""
        next_link = f'<a href="{saga_link(lang,following[1])}">{one} {following[1]["number"]}: {e(following[1]["title"])} →</a>' if following else ""
        nav = f'<nav class="ce-saga-nav" aria-label="{SAGA_NAV[lang]}"><span>{prev_link}</span><span><a href="{book_link(lang,book)}">{tr["book"]} {book["number"]} — {e(book_name(lang,book))}</a></span><span>{next_link}</span></nav>'
        matches = list(re.finditer(r'<p style="display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;margin-top:26px">.*?</p>',source,re.S))
        if not matches:
            raise ValueError(f"Missing Saga navigation: {path}")
        last = matches[-1]
        source = source[:last.start()]+nav+source[last.end():]
    return source,menu_found,bool(volume),bool(saga_page)

def main():
    books,index = load()
    stats = dict(menu=0,book=0,saga=0,changed=0)
    for lang in LANG:
        for file in (SITE/lang).rglob("index.html"):
            original = file.read_text(encoding="utf-8")
            text,menu,book,saga = rewrite(original,file,books,index)
            if menu:
                if text.count('class="mega-vol"') != 10:
                    raise ValueError(f"Expected 10 books: {file}")
                if len(re.findall(r'<li><a href="/'+lang+r'/sagas/saga-\d{3}/"',text)) != 30:
                    raise ValueError(f"Expected 30 Saga menu links: {file}")
                stats["menu"] += 1
            if text != original:
                file.write_text(text,encoding="utf-8")
                stats["changed"] += 1
            stats["book"] += book
            stats["saga"] += saga
    if stats["book"] != 30 or stats["saga"] != 90 or stats["menu"] < 120:
        raise ValueError(f"Incomplete Library reconciliation: {stats}")
    for lang in LANG:
        for b in books:
            assert (SITE/lang/"ages"/b["id"].lower()/"index.html").is_file()
            for s in b["sagas"]:
                assert (SITE/lang/"sagas"/s["id"].lower()/"index.html").is_file()
    print("CarboEvera Canon Library validated:",stats,"distribution:",[len(x["sagas"]) for x in books])

if __name__ == "__main__":
    main()
