"""Add the Learning Experience layer to the Learning Hub without replacing it.

Runs at deploy time after the private export has written site/. It edits only
site/{en,vi,fr}/learn/index.html, and only inside marked regions
(<!--lh:NAME--> ... <!--/lh:NAME-->), so a second run rebuilds the same page.

Kept as they are: title, meta, canonical, hreflang, the six subject cards and
routes, every laboratory card, the search and filter form and its script, the
curated resources and the source links.

Content comes from publishing/learning-hub.json (journeys, foundations, copy),
from the lesson pages themselves (titles), and from the public registries
(site/learn/labs-registry.json, math-registry.json, wiki-registry.*.json) for
cross-subject connections. Every link must resolve to a file under site/.
"""
from __future__ import annotations

import argparse
import json
import re
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "vi", "fr")
SUBJECTS = ("math", "physics", "chemistry", "astronomy", "biology", "geography")
H3 = '<h3 style="font-family:var(--font-display);color:var(--heading)">'
SUBJECT_NAMES = {
    "en": {"math": "Mathematics", "physics": "Physics", "chemistry": "Chemistry", "astronomy": "Astronomy", "biology": "Biology", "geography": "Geography", "computer-science": "Computer Science"},
    "vi": {"math": "Toán học", "physics": "Vật lý", "chemistry": "Hóa học", "astronomy": "Thiên văn học", "biology": "Sinh học", "geography": "Địa lý", "computer-science": "Tin học"},
    "fr": {"math": "Mathématiques", "physics": "Physique", "chemistry": "Chimie", "astronomy": "Astronomie", "biology": "Biologie", "geography": "Géographie", "computer-science": "Informatique"},
}
# Copy for the cross-subject block; kept here because it is computed, not curated.
LINK_COPY = {
    "en": {"title": "How the subjects connect", "lead": "Counted from the published laboratories and Wiki concepts: one shared model, listed under every subject it touches.", "labs": "Laboratories", "concepts": "Wiki concepts", "see": "See them",
           "cs_title": "Computer Science starts in Mathematics", "cs_lead": "Computer Science is planned. Its knowledge tree will reuse these Mathematics topics by their IDs instead of copying them, so every future simulation links back to the same concept.",
           "published": "Published", "framework": "Outline", "open_math": "Open the Mathematics tree"},
    "vi": {"title": "Các môn học liên kết với nhau thế nào", "lead": "Đếm từ các phòng thí nghiệm và khái niệm Wiki đã xuất bản: một mô hình dùng chung, có mặt ở mọi môn mà nó chạm tới.", "labs": "Phòng thí nghiệm", "concepts": "Khái niệm Wiki", "see": "Xem",
           "cs_title": "Tin học bắt đầu từ Toán học", "cs_lead": "Tin học đang được lên kế hoạch. Cây tri thức Tin học sẽ dùng lại các chủ đề Toán học này theo mã định danh thay vì sao chép, để mọi mô phỏng sau này đều nối về cùng một khái niệm.",
           "published": "Đã xuất bản", "framework": "Khung", "open_math": "Mở cây tri thức Toán học"},
    "fr": {"title": "Comment les matières se relient", "lead": "Compté à partir des laboratoires et des notions du Wiki publiés : un même modèle, présent dans chaque matière qu’il touche.", "labs": "Laboratoires", "concepts": "Notions du Wiki", "see": "Voir",
           "cs_title": "L’informatique commence par les mathématiques", "cs_lead": "L’informatique est prévue. Son arbre des savoirs réutilisera ces sujets de mathématiques par leurs identifiants au lieu de les copier, afin que chaque future simulation renvoie à la même notion.",
           "published": "Publié", "framework": "Plan", "open_math": "Ouvrir l’arbre des Mathématiques"},
}
# Mathematics topics that Computer Science builds on (math-registry codes).
CS_MATH_CODES = ("01.04", "02.03", "08.01", "08.05", "09.01", "09.02", "09.04", "09.05", "09.06", "09.07", "09.08", "09.09")


def region(page: str, name: str, body: str, original: str | None = None) -> str:
    """Replace a marked region, or the one exact match of `original` on first run."""
    block = f"<!--lh:{name}-->{body}<!--/lh:{name}-->"
    marked = re.compile(rf"<!--lh:{re.escape(name)}-->.*?<!--/lh:{re.escape(name)}-->", re.S)
    if marked.search(page):
        return marked.sub(lambda _m: block, page, count=1)
    assert original is not None, f"region {name} missing and no anchor given"
    hits = re.findall(original, page, flags=re.S)
    assert len(hits) == 1, f"region {name}: expected one anchor, found {len(hits)}"
    return re.sub(original, lambda _m: block, page, count=1, flags=re.S)


class Site:
    def __init__(self, site: Path):
        self.site = site

    def exists(self, lang: str, route: str) -> bool:
        path = route.split("#", 1)[0]
        return (self.site / lang / path / "index.html").is_file()

    def href(self, lang: str, route: str) -> str:
        assert self.exists(lang, route), f"unknown route /{lang}/{route}"
        return f"/{lang}/{route}"


def lesson_meta(site: Path, lang: str, slug: str) -> dict:
    s = (site / lang / "learn" / slug / "index.html").read_text(encoding="utf-8")
    eyebrow = re.search(r'<p class="eyebrow"[^>]*>(.*?)</p>', s, re.S).group(1).strip()
    icon, _, subject = eyebrow.partition(" ")
    title = re.search(r'<h2 class="sec">(.*?)</h2>', s, re.S).group(1).strip()
    return {"icon": icon, "subject": subject, "title": title, "route": f"learn/{slug}/"}


def link_label(cfg: dict, lessons: dict, lang: str, route: str) -> str:
    slug = route.removeprefix("learn/").rstrip("/")
    if slug in lessons:
        return lessons[slug]["title"]  # already HTML from the lesson page
    return E(cfg["strings"][lang]["route_labels"][route])


def connections(site: Path, lang: str) -> list[tuple[str, str, int, int]]:
    labs = json.loads((site / "learn" / "labs-registry.json").read_text(encoding="utf-8"))["labs"]
    wiki = json.loads((site / "learn" / f"wiki-registry.{lang}.json").read_text(encoding="utf-8"))["concepts"]
    pairs: dict[tuple[str, str], list[int]] = {}
    for lab in labs:
        subs = sorted({lab["primary_subject"], *lab.get("related_subjects", [])} & set(SUBJECTS), key=SUBJECTS.index)
        for i, a in enumerate(subs):
            for b in subs[i + 1:]:
                pairs.setdefault((a, b), [0, 0])[0] += 1
    for c in wiki:
        subs = sorted({"math" if d == "mathematics" else d for d in c.get("disciplines", [])} & set(SUBJECTS), key=SUBJECTS.index)
        for i, a in enumerate(subs):
            for b in subs[i + 1:]:
                pairs.setdefault((a, b), [0, 0])[1] += 1
    rows = [(a, b, n[0], n[1]) for (a, b), n in pairs.items()]
    return sorted(rows, key=lambda r: (-(r[2] + r[3]), SUBJECTS.index(r[0]), SUBJECTS.index(r[1])))


def cs_math_topics(site: Path, lang: str) -> list[dict]:
    reg = json.loads((site / "learn" / f"math-registry.{lang}.json").read_text(encoding="utf-8"))
    by_code = {t["code"]: t for t in reg["topics"]}
    return [by_code[c] for c in CS_MATH_CODES]


SUBJECT_ICONS = {"math": "📐", "physics": "⚛️", "chemistry": "🧪", "astronomy": "🔭", "biology": "🌿", "geography": "🌍", "computer-science": "💻"}
STEP_ICONS = {"DISCOVER": "👀", "RECOGNIZE": "🔎", "UNDERSTAND": "💡", "CONNECT": "🔗", "EXPLORE": "🧪", "APPLY": "🛠️", "REFLECT": "🪞", "ADVANCE": "🚀"}
EVIDENCE_ICONS = {"ESTABLISHED_FACT": "✅", "SCIENTIFIC_MODEL": "🧩", "HYPOTHESIS": "❓", "OPEN_QUESTION": "🌌", "HISTORICAL_INTERPRETATION": "📜", "FICTIONAL_REPRESENTATION": "🎭"}
UI = {
    "en": {"dock": "On this page", "d_start": "Start", "d_journeys": "Journeys", "d_found": "Foundations", "d_subjects": "Subjects", "d_map": "Connections", "d_labs": "Labs", "d_res": "Resources", "d_int": "Integrity",
           "prev": "Previous", "next": "Next", "list": "Show as a list", "map_hint": "Point at or tap a subject to see what it shares.", "planned": "planned", "orbit": "Six subjects around one world", "steps_short": "Every lesson moves from what you see to what you can build."},
    "vi": {"dock": "Trên trang này", "d_start": "Bắt đầu", "d_journeys": "Hành trình", "d_found": "Nền tảng", "d_subjects": "Môn học", "d_map": "Liên kết", "d_labs": "Thí nghiệm", "d_res": "Tài nguyên", "d_int": "Liêm chính",
           "prev": "Trước", "next": "Tiếp", "list": "Xem dạng danh sách", "map_hint": "Trỏ hoặc chạm vào một môn để xem nó liên kết với môn nào.", "planned": "dự kiến", "orbit": "Sáu môn học quanh một thế giới", "steps_short": "Mỗi bài học đi từ điều bạn thấy tới điều bạn tự xây dựng được."},
    "fr": {"dock": "Sur cette page", "d_start": "Début", "d_journeys": "Parcours", "d_found": "Fondations", "d_subjects": "Matières", "d_map": "Liens", "d_labs": "Labos", "d_res": "Ressources", "d_int": "Intégrité",
           "prev": "Précédent", "next": "Suivant", "list": "Afficher en liste", "map_hint": "Survole ou touche une matière pour voir ce qu’elle partage.", "planned": "prévu", "orbit": "Six matières autour d’un même monde", "steps_short": "Chaque leçon va de ce que l’on voit à ce que l’on construit."},
}


def level_bar(cfg: dict, levels: list[str]) -> str:
    lo, hi = cfg["levels"].index(levels[0]), cfg["levels"].index(levels[-1])
    cells = "".join(f'<i class="{"on" if lo <= i <= hi else ""}"></i>' for i in range(len(cfg["levels"])))
    return f'<span class="lh-lvbar" aria-hidden="true">{cells}</span>'


def render_top(cfg: dict, lessons: dict, st: Site, lang: str) -> str:
    T, U, N = cfg["strings"][lang], UI[lang], SUBJECT_NAMES[lang]
    J = cfg["journeys"]
    orbit = "".join(
        f'<a class="lh-planet p{i}" href="{st.href(lang, "learn/" + s + "/")}" aria-label="{E(N[s])}" title="{E(N[s])}"><span>{SUBJECT_ICONS[s]}</span></a>'
        for i, s in enumerate(SUBJECTS))
    dock_items = [("start", "🧭", U["d_start"]), ("journeys", "🛤️", U["d_journeys"]), ("foundations", "🧱", U["d_found"]), ("subjects", "📚", U["d_subjects"]),
                  ("connections", "🕸️", U["d_map"]), ("labs", "🧪", U["d_labs"]), ("resources", "📖", U["d_res"]), ("integrity", "✅", U["d_int"])]
    dock = "".join(f'<li><a href="#{a}" data-lh-dock="{a}"><span aria-hidden="true">{ic}</span><b>{E(t)}</b></a></li>' for a, ic, t in dock_items)
    tiles = "".join(
        f'<li><a class="lh-tile" href="#journey-{j["slug"]}" data-lh-pick="{j["slug"]}"><span class="lh-big" aria-hidden="true">{j["icon"]}</span>'
        f'<b>{E(T["journey"][j["id"]]["title"])}</b><small>{E(T["journey"][j["id"]]["stage"])}</small></a></li>' for j in J)
    hero = (
        f'<nav class="lh-dock" aria-label="{E(U["dock"])}"><ul>{dock}</ul></nav>'
        f'<header class="lh-hero" id="start"><div class="lh-hero-text"><p class="eyebrow lh-eyebrow">{E(T["eyebrow"])}</p>'
        f'<h1 class="lh-h1">{E(T["headline"])}</h1><p class="lh-lead">{E(T["lead"])}</p>'
        f'<div class="lh-ctas"><a class="lh-btn lh-btn-main" href="#journeys">🧭 {E(T["cta_path"])}</a>'
        f'<a class="lh-btn" href="#subjects">📚 {E(T["cta_subjects"])}</a></div></div>'
        f'<div class="lh-orbit" role="group" aria-label="{E(U["orbit"])}"><div class="lh-ring"></div><div class="lh-ring r2"></div>'
        f'<div class="lh-core" aria-hidden="true">🌏</div><div class="lh-spin">{orbit}</div></div></header>'
        f'<section class="lh-begin" aria-labelledby="lh-begin"><h2 class="lh-q" id="lh-begin">{E(T["question"])}</h2>'
        f'<ul class="lh-tiles">{tiles}</ul><p class="lh-note">{E(T["age_note"])}</p></section>')
    cont = (
        f'<section class="lh-continue" id="continue" hidden aria-labelledby="lh-continue-h">'
        f'<h2 class="lh-h2" id="lh-continue-h">⏯️ {E(T["continue_title"])}</h2><ul class="lh-recent" id="lhRecent"></ul>'
        f'<p class="lh-small">{E(T["continue_note"])} <a href="{st.href(lang, "dashboard/")}">{E(T["continue_journey"])}</a> · '
        f'<button type="button" class="lh-link" id="lhForget">{E(T["continue_clear"])}</button></p></section>')
    stops, panels = [], []
    for k, j in enumerate(J):
        t = T["journey"][j["id"]]
        lv = "–".join(j["levels"])
        stops.append(
            f'<li role="presentation"><button type="button" role="tab" id="lh-tab-{j["slug"]}" aria-controls="journey-{j["slug"]}" aria-selected="{"true" if k == 0 else "false"}" data-lh-tab="{j["slug"]}">'
            f'<span class="lh-stone" aria-hidden="true">{j["icon"]}</span><b>{E(t["title"])}</b><small>{E(t["stage"])}</small></button></li>')
        obj = "".join(f"<li>{E(o)}</li>" for o in t["objectives"])
        more = "".join(f'<a class="lh-pill" href="{st.href(lang, r)}">{link_label(cfg, lessons, lang, r)}</a>' for r in j["more"])
        panels.append(
            f'<article class="lh-journey" id="journey-{j["slug"]}" role="tabpanel" aria-labelledby="lh-tab-{j["slug"]}" data-journey="{j["id"]}">'
            f'<div class="lh-jhead"><span class="lh-huge" aria-hidden="true">{j["icon"]}</span><div><h3>{E(t["title"])}</h3>'
            f'<p class="lh-meta">{E(t["stage"])} · {E(T["level"])} {lv} {level_bar(cfg, j["levels"])}</p><p>{E(t["desc"])}</p></div></div>'
            f'<ul class="lh-obj">{obj}</ul>'
            f'<div class="lh-jfoot"><a class="lh-btn lh-btn-main lh-start" href="{st.href(lang, j["start"])}">▶ {link_label(cfg, lessons, lang, j["start"])}</a>'
            f'<div class="lh-more"><span class="lh-k">{E(T["then_try"])}</span>{more}</div></div></article>')
    levels = "".join(f'<div><dt>{lv} · {E(T["level_names"][lv][0])}</dt><dd>{E(T["level_names"][lv][1])}</dd></div>' for lv in cfg["levels"])
    qs = "".join(
        f'<li><a href="{st.href(lang, m["route"])}"><span class="lh-qicon" aria-hidden="true">{m["icon"]}</span>'
        f'<span class="lh-qt">{m["title"]}</span><small>{m["subject"]}</small></a></li>' for m in (lessons[s] for s in cfg["lessons"]))
    steps = "".join(f'<li><span aria-hidden="true">{STEP_ICONS[s]}</span><b>{E(T["step_names"][s])}</b></li>' for s in cfg["steps"])
    journeys = (
        f'<section class="lh-sec" id="journeys" aria-labelledby="lh-journeys-h"><h2 class="lh-h2" id="lh-journeys-h">🛤️ {E(T["journeys_title"])}</h2>'
        f'<ol class="lh-path" role="tablist" aria-labelledby="lh-journeys-h">{"".join(stops)}</ol>'
        f'<div class="lh-panels">{"".join(panels)}</div>'
        f'<details class="lh-levels"><summary>📶 {E(T["levels_summary"])}</summary><p class="lh-small">{E(T["levels_note"])}</p><dl>{levels}</dl></details>'
        f'<div class="lh-qhead"><h3 class="lh-h3" id="questions">❓ {E(T["questions_title"])}</h3>'
        f'<div class="lh-arrows"><button type="button" data-lh-scroll="-1" aria-label="{E(U["prev"])}">←</button><button type="button" data-lh-scroll="1" aria-label="{E(U["next"])}">→</button></div></div>'
        f'<ul class="lh-questions" id="lhQuestions" tabindex="0" aria-labelledby="questions">{qs}</ul>'
        f'<div class="lh-steps"><h3 class="lh-h3">{E(T["steps_title"])}</h3><p class="lh-small">{E(U["steps_short"])}</p><ol>{steps}</ol></div></section>')
    fcards = []
    for f in cfg["foundations"]:
        t = T["foundation"][f["id"]]
        br = "".join(f"<li>{E(b)}</li>" for b in t["branches"])
        rel = "".join(f'<a class="lh-pill" href="{st.href(lang, r)}">{link_label(cfg, lessons, lang, r)}</a>' for r in f["related"])
        extra = f'<p class="lh-small">{E(T["formal_math"])}</p>' if f["id"] == "FOUNDATION.MATHEMATICAL_THINKING" else ""
        fcards.append(
            f'<details class="lh-found" id="foundation-{f["slug"]}" data-foundation="{f["id"]}"><summary>'
            f'<span class="lh-big" aria-hidden="true">{f["icon"]}</span><b>{E(t["title"])}</b><small>{E(t["audience"])}</small></summary>'
            f'<div class="lh-fbody"><p>{E(t["desc"])}</p><ul class="lh-branches">{br}</ul>{extra}'
            f'<p class="lh-status">🚧 {E(T["in_development"])}</p><div class="lh-more"><span class="lh-k">{E(T["related"])}</span>{rel}</div></div></details>')
    found = (
        f'<section class="lh-sec" id="foundations" aria-labelledby="lh-found-h"><h2 class="lh-h2" id="lh-found-h">🧱 {E(T["foundations_title"])}</h2>'
        f'<p class="lh-small">{E(T["foundations_lead"])}</p><div class="lh-founds">{"".join(fcards)}</div></section>')
    return STYLE + hero + cont + journeys + found


# Seven nodes on one circle (Computer Science, planned, next to Mathematics), so no link crosses a node.
NODE_XY = {'math': (300, 60), 'computer-science': (449, 132), 'physics': (485, 292), 'astronomy': (382, 421), 'chemistry': (218, 421), 'biology': (115, 292), 'geography': (151, 132)}


def render_links(cfg: dict, st: Site, lang: str) -> str:
    T, C, N, U = cfg["strings"][lang], LINK_COPY[lang], SUBJECT_NAMES[lang], UI[lang]
    rows = connections(st.site, lang)
    top = max((r[2] + r[3] for r in rows), default=1)
    edges, items = [], []
    for a, b, n_lab, n_con in rows:
        (x1, y1), (x2, y2) = NODE_XY[a], NODE_XY[b]
        w = 1.5 + 9 * (n_lab + n_con) / top
        info = f'{N[a]} ↔ {N[b]}: {C["labs"]} {n_lab} · {C["concepts"]} {n_con}'
        edges.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke-width="{w:.1f}" data-a="{a}" data-b="{b}" data-info="{E(info)}"/>')
        items.append(f"<li>{E(info)}" + (f' <a href="{st.href(lang, "learn/")}?subject={b}#labs">{E(C["see"])} →</a>' if n_lab else "") + "</li>")
    mx, my = NODE_XY["math"]
    cx, cy = NODE_XY["computer-science"]
    edges.append(f'<line class="lh-planned" x1="{mx}" y1="{my}" x2="{cx}" y2="{cy}" data-a="math" data-b="computer-science" data-info="{E(N["math"])} ↔ {E(N["computer-science"])} ({E(U["planned"])})"/>')
    nodes = []
    for s, (x, y) in NODE_XY.items():
        planned = s == "computer-science"
        label = f'{N[s]} ({U["planned"]})' if planned else N[s]
        href = "#computer-science" if planned else st.href(lang, f"learn/{s}/")
        nodes.append(
            f'<a href="{href}" class="lh-node{" lh-planned" if planned else ""}" data-node="{s}" aria-label="{E(label)}">'
            f'<circle cx="{x}" cy="{y}" r="{38 if planned else 44}"/><text x="{x}" y="{y + 9}" class="lh-nico" text-anchor="middle">{SUBJECT_ICONS[s]}</text>'
            f'<text x="{x}" y="{y + (62 if not planned else 56)}" class="lh-nlab" text-anchor="middle">{E(N[s])}</text></a>')
    topics = "".join(
        f'<li class="{"pub" if t["status"] == "published" else ""}"><span class="lh-code">{E(t["code"])}</span> '
        + (f'<a href="{E(t["article_url"])}">{E(t["title"])}</a>' if t.get("article_url") else E(t["title"]))
        + f' <small>{E(C["published"] if t["status"] == "published" else C["framework"])}</small></li>'
        for t in cs_math_topics(st.site, lang))
    svg = (f'<svg class="lh-map" viewBox="0 0 600 520" role="group" aria-label="{E(C["title"])}">'
           f'<g class="lh-edges">{"".join(edges)}</g>{"".join(nodes)}</svg>')
    return (
        f'<p class="lh-small">💻 {E(T["cs_note"])}</p>'
        f'<section class="lh-sec lh-links" id="connections" aria-labelledby="lh-links-h"><h2 class="lh-h2" id="lh-links-h">🕸️ {E(C["title"])}</h2>'
        f'<div class="lh-mapwrap"><div>{svg}<p class="lh-mapinfo" id="lhMapInfo" aria-live="polite">{E(U["map_hint"])}</p>'
        f'<details class="lh-list"><summary>{E(U["list"])}</summary><p class="lh-small">{E(C["lead"])}</p><ul>{"".join(items)}</ul></details></div>'
        f'<div class="lh-cs" id="computer-science"><h3 class="lh-h3">💻 {E(C["cs_title"])}</h3><p class="lh-small">{E(C["cs_lead"])}</p>'
        f'<ul class="lh-topics">{topics}</ul><a class="lh-btn" href="{st.href(lang, "learn/math/")}">📐 {E(C["open_math"])}</a></div></div></section>')


def render_integrity(cfg: dict, lang: str, sources: str) -> str:
    T = cfg["strings"][lang]
    ev = "".join(f'<div data-evidence="{k}"><dt><span class="lh-eicon" aria-hidden="true">{EVIDENCE_ICONS[k]}</span>{E(T["evidence"][k][0])}</dt><dd>{E(T["evidence"][k][1])}</dd></div>' for k in cfg["evidence_types"])
    return (f'<section class="lh-sec lh-integrity" id="integrity" aria-labelledby="lh-int-h"><h2 class="lh-h2" id="lh-int-h">✅ {E(T["integrity_title"])}</h2>'
            f'<p class="lh-small">{E(T["integrity_lead"])}</p><dl class="lh-evidence">{ev}</dl>{sources}</section>')


def transform(page: str, cfg: dict, lessons: dict, st: Site, lang: str) -> str:
    T = cfg["strings"][lang]
    # A. Hero, B. Continue, C. Journeys, D. Foundations replace the old title block.
    # The old intro sentence about shared laboratories moves to the labs section.
    old = re.search(r'<p class="eyebrow" style="color:var\(--gold2\)">[^<]*</p>\n<h2 class="sec">[^<]*</h2><p class="sub">(.*?)</p>\n', page, re.S)
    if old:
        labs_intro = old.group(1)
    else:
        labs_intro = re.search(r'<p class="(?:sub|lh-small)" data-lh-orig>(.*?)</p>', page, re.S).group(1)
    page = region(page, "top", render_top(cfg, lessons, st, lang),
                  r'<p class="eyebrow" style="color:var\(--gold2\)">[^<]*</p>\n<h2 class="sec">[^<]*</h2><p class="sub">.*?</p>\n')
    # E. Subjects: proper heading, a lead, no "0 laboratories" counters.
    m = re.search(re.escape(H3) + r'([^<]*)</h3>\n(?=<div class="hub-subjects">)', page)
    subj_title = m.group(1) if m else re.search(r'<h2 class="lh-h2" id="subjects">([^<]*)</h2>', page).group(1)
    page = region(page, "subjects", f'<h2 class="lh-h2" id="subjects">{subj_title}</h2><p class="lh-small">{E(T["subjects_lead"])}</p>\n',
                  re.escape(H3) + r'[^<]*</h3>\n(?=<div class="hub-subjects">)')
    page = re.sub(r'(<p class="meta">[^<]*?) · 0 [^<·]*</p>', r"\1</p>", page)
    # Cross-subject links and the Computer Science bridge, then the labs heading
    # in place of the separate "Search & filters" heading (the form keeps its label).
    m = re.search(re.escape(H3) + r'([^<]*)</h3>\n(<p class="sub">[^<]*</p>\n<div class="hub-labs")', page)
    if m:
        labs_title = m.group(1)
        page = page.replace(m.group(0), "<!--lh:labsold--><!--/lh:labsold-->" + m.group(2), 1)
    else:
        labs_title = re.search(r'<h2 class="lh-h2" id="labs">([^<]*)</h2>', page).group(1)
    page = region(page, "labs", render_links(cfg, st, lang)
                  + f'<h2 class="lh-h2" id="labs">{labs_title}</h2><p class="lh-small" data-lh-orig>{labs_intro}</p>\n',
                  re.escape(H3) + r'[^<]*</h3>\n(?=<form class="hub-filters")')
    # G. Resources: heading level, and buttons that say what they open.
    page = region(page, "resources", lambda_heading(page, "resources"),
                  re.escape(H3) + r'[^<]*</h3>\n(?=<p class="sub">[^<]*</p>\n<div class="hub-res">)')
    res = re.search(r'<div class="hub-res">.*?</div>\n', page, re.S)
    fixed = re.sub(r'(<article class="hub-lab" data-hub-card data-type="(article|collection)".*?<a class="go" href="[^"]*">)[^<]*(</a></article>)',
                   lambda x: x.group(1) + E(T["read_article"] if x.group(2) == "article" else T["open_collection"]) + x.group(3), res.group(0), flags=re.S)
    page = page.replace(res.group(0), fixed, 1)
    # H. Scientific integrity around the original source paragraph, kept verbatim.
    m = re.search(r'<p style="margin-top:26px;font-size:13px;color:var\(--text-muted\)">.*?</p>\n', page, re.S)
    sources = m.group(0) if m else re.search(r'<p data-lh-sources[^>]*>.*?</p>\n', page, re.S).group(0)
    if not sources.startswith("<p data-lh-sources"):
        sources = sources.replace("<p ", "<p data-lh-sources ", 1)
    page = region(page, "integrity", render_integrity(cfg, lang, sources),
                  r'<p style="margin-top:26px;font-size:13px;color:var\(--text-muted\)">.*?</p>\n')
    page = region(page, "script", SCRIPT.replace("__LANG__", lang), r"(?<=</main>)\n")
    return page


def lambda_heading(page: str, ident: str) -> str:
    m = re.search(re.escape(H3) + r'([^<]*)</h3>\n(?=<p class="sub">[^<]*</p>\n<div class="hub-res">)', page)
    title = m.group(1) if m else re.search(rf'<h2 class="lh-h2" id="{ident}">([^<]*)</h2>', page).group(1)
    return f'<h2 class="lh-h2" id="{ident}">{title}</h2>\n'


STYLE = """<style>
.lh-dock{position:sticky;top:var(--lh-top,64px);z-index:40;margin:0 0 14px;background:color-mix(in srgb,var(--canvas,var(--surface)) 88%,transparent);backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px);border-bottom:1px solid var(--border)}
.lh-dock ul{list-style:none;margin:0 auto;padding:8px 0;display:flex;gap:6px;overflow-x:auto;scrollbar-width:none}
.lh-dock ul::-webkit-scrollbar{display:none}
.lh-dock a{display:inline-flex;align-items:center;gap:6px;min-height:40px;padding:0 14px;border-radius:999px;border:1px solid var(--border);color:var(--text);text-decoration:none;white-space:nowrap;font-size:.9rem;background:var(--surface)}
.lh-dock a.is-on{background:var(--action-bg);color:var(--action-text);border-color:transparent}
.lh-hero{display:grid;grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);gap:clamp(16px,4vw,48px);align-items:center;padding:clamp(18px,4vw,48px) 0 8px}
.lh-eyebrow{color:var(--gold2);letter-spacing:.14em;text-transform:uppercase;font-size:.78rem;font-weight:700;margin:0}
.lh-h1{font-family:var(--font-display);color:var(--heading);font-size:clamp(2rem,5.4vw,3.6rem);line-height:1.05;margin:.2em 0 .3em;letter-spacing:-.01em}
.lh-lead{color:var(--text-muted);font-size:clamp(1rem,1.6vw,1.2rem);max-width:46ch;margin:0 0 22px}
.lh-ctas{display:flex;flex-wrap:wrap;gap:10px}
.lh-btn{display:inline-flex;align-items:center;gap:8px;min-height:48px;padding:0 22px;border-radius:999px;border:1px solid var(--border);color:var(--text);text-decoration:none;font-weight:700;background:var(--surface-raised);transition:transform .15s ease}
.lh-btn:hover{transform:translateY(-2px)}
.lh-btn-main{background:var(--action-bg);color:var(--action-text);border-color:transparent}
.lh-orbit{position:relative;aspect-ratio:1;width:min(100%,420px);margin:0 auto}
.lh-ring{position:absolute;inset:6%;border-radius:50%;border:1.5px dashed var(--border)}
.lh-ring.r2{inset:26%;border-style:solid;opacity:.6}
.lh-core{position:absolute;inset:34%;display:grid;place-items:center;font-size:clamp(3rem,9vw,5.5rem);border-radius:50%;background:radial-gradient(circle,var(--surface-raised),transparent 70%)}
.lh-spin{position:absolute;inset:0;animation:lh-rot 60s linear infinite}
.lh-orbit:hover .lh-spin,.lh-orbit:focus-within .lh-spin{animation-play-state:paused}
.lh-planet{position:absolute;left:50%;top:50%;width:19%;aspect-ratio:1;margin:-9.5% 0 0 -9.5%;display:grid;place-items:center;border-radius:50%;background:var(--surface);border:1px solid var(--border);text-decoration:none;font-size:clamp(1.4rem,3.6vw,2.2rem);box-shadow:0 6px 24px rgba(0,0,0,.18)}
.lh-planet span{display:block;animation:lh-rot 60s linear infinite reverse}
.lh-orbit:hover .lh-planet span,.lh-orbit:focus-within .lh-planet span{animation-play-state:paused}
.lh-planet:hover,.lh-planet:focus-visible{border-color:var(--gold2);transform:scale(1.12)}
.p0{transform:rotate(0deg) translate(0,-210%) rotate(0deg)}
.p1{transform:rotate(60deg) translate(0,-210%) rotate(-60deg)}
.p2{transform:rotate(120deg) translate(0,-210%) rotate(-120deg)}
.p3{transform:rotate(180deg) translate(0,-210%) rotate(-180deg)}
.p4{transform:rotate(240deg) translate(0,-210%) rotate(-240deg)}
.p5{transform:rotate(300deg) translate(0,-210%) rotate(-300deg)}
@keyframes lh-rot{to{transform:rotate(360deg)}}
.lh-begin{margin:8px 0 6px}
.lh-q{font-family:var(--font-display);color:var(--heading);font-size:clamp(1.2rem,2.4vw,1.6rem);margin:0 0 12px}
.lh-tiles{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px}
.lh-tile{display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;height:100%;box-sizing:border-box;padding:18px 10px;border-radius:22px;background:var(--surface);border:1px solid var(--border);color:var(--text);text-decoration:none;transition:transform .18s ease,border-color .18s ease}
.lh-tile:hover,.lh-tile:focus-visible{transform:translateY(-4px);border-color:var(--gold2)}
.lh-big{font-size:2.6rem;line-height:1}
.lh-tile b{color:var(--heading);font-size:1rem}
.lh-tile small,.lh-found summary small{color:var(--text-muted);font-size:.8rem;border:1px solid var(--border);border-radius:999px;padding:1px 10px}
.lh-note,.lh-small{font-size:.88rem;color:var(--text-muted);margin:8px 0}
.lh-h2{font-family:var(--font-display);color:var(--heading);font-size:clamp(1.4rem,3vw,2rem);margin:40px 0 12px;scroll-margin-top:130px}
.lh-h3{font-family:var(--font-display);color:var(--heading);font-size:1.15rem;margin:22px 0 8px}
.lh-continue{border:1px dashed var(--border);border-radius:18px;padding:10px 18px;margin:16px 0 0}
.lh-continue .lh-h2{margin:4px 0;font-size:1.1rem}
.lh-recent{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:6px 0}
.lh-recent a,.lh-pill{display:inline-flex;min-height:36px;align-items:center;padding:0 14px;border-radius:999px;border:1px solid var(--border);color:var(--text);text-decoration:none;font-size:.88rem;background:var(--surface-raised)}
.lh-link{background:none;border:0;padding:0;color:var(--link,var(--gold2));font:inherit;text-decoration:underline;cursor:pointer}
.lh-path{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:8px;position:relative}
.lh-path::before{content:"";position:absolute;left:10%;right:10%;top:38px;height:4px;border-radius:4px;background:linear-gradient(90deg,var(--border),var(--gold2),var(--border))}
.lh-path button{position:relative;width:100%;display:flex;flex-direction:column;align-items:center;gap:4px;background:none;border:0;color:var(--text);font:inherit;cursor:pointer;padding:0 4px 8px;border-radius:16px}
.lh-stone{display:grid;place-items:center;width:76px;height:76px;border-radius:50%;font-size:2.2rem;background:var(--surface);border:2px solid var(--border);transition:transform .2s ease}
.lh-path button b{font-size:.92rem;color:var(--heading);text-align:center}
.lh-path button small{font-size:.78rem;color:var(--text-muted);text-align:center}
.lh-path button[aria-selected=true] .lh-stone{border-color:var(--gold2);transform:scale(1.12);box-shadow:0 0 0 6px color-mix(in srgb,var(--gold2) 22%,transparent)}
.lh-path button:hover .lh-stone{transform:scale(1.08)}
.lh-panels{margin:14px 0}
.lh-journey{background:var(--surface);border:1px solid var(--border);border-radius:24px;padding:clamp(16px,3vw,28px);margin:0 0 12px;scroll-margin-top:130px}
.lh-js .lh-journey[hidden]{display:none}
.lh-jhead{display:flex;gap:18px;align-items:center}
.lh-huge{font-size:clamp(3rem,7vw,4.5rem);line-height:1}
.lh-journey h3{margin:0;font-family:var(--font-display);color:var(--heading);font-size:1.4rem}
.lh-journey p,.lh-fbody p{margin:4px 0 0;color:var(--text-muted)}
.lh-meta{font-size:.85rem;font-weight:700;display:flex;align-items:center;gap:8px;flex-wrap:wrap}
.lh-lvbar{display:inline-flex;gap:3px}.lh-lvbar i{width:14px;height:8px;border-radius:3px;background:var(--border)}.lh-lvbar i.on{background:var(--gold2)}
.lh-obj{list-style:none;padding:0;margin:16px 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px}
.lh-obj li{background:var(--surface-raised);border-radius:14px;padding:10px 12px 10px 36px;position:relative;font-size:.92rem;color:var(--text)}
.lh-obj li::before{content:"✓";position:absolute;left:12px;top:9px;color:var(--gold2);font-weight:800}
.lh-jfoot{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between}
.lh-more{display:flex;flex-wrap:wrap;gap:6px;align-items:center}
.lh-k{font-size:.75rem;font-weight:700;color:var(--text-muted);text-transform:uppercase;letter-spacing:.06em;margin-right:4px}
.lh-levels{margin:6px 0}.lh-levels summary,.lh-list summary{cursor:pointer;font-weight:700;color:var(--text);min-height:36px;display:flex;align-items:center}
.lh-levels dl,.lh-evidence{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:8px;margin:8px 0}
.lh-levels dl div,.lh-evidence div{border:1px solid var(--border);border-radius:14px;padding:10px 12px;background:var(--surface)}
.lh-levels dt,.lh-evidence dt{font-weight:700;color:var(--heading)}.lh-levels dd,.lh-evidence dd{margin:2px 0 0;color:var(--text-muted);font-size:.85rem}
.lh-eicon{font-size:1.5rem;margin-right:8px;vertical-align:-4px}
.lh-qhead{display:flex;align-items:center;justify-content:space-between;gap:10px}
.lh-arrows{display:flex;gap:6px}.lh-arrows button{width:44px;height:44px;border-radius:50%;border:1px solid var(--border);background:var(--surface);color:var(--text);font-size:1.1rem;cursor:pointer}
.lh-questions{list-style:none;padding:4px 2px 14px;margin:0;display:grid;grid-auto-flow:column;grid-auto-columns:minmax(200px,230px);gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-behavior:smooth;scrollbar-width:thin}
.lh-questions li{scroll-snap-align:start}
.lh-questions a{display:flex;flex-direction:column;gap:8px;height:100%;box-sizing:border-box;padding:18px;border-radius:22px;background:var(--surface);border:1px solid var(--border);color:var(--text);text-decoration:none;transition:transform .18s ease,border-color .18s ease}
.lh-questions a:hover,.lh-questions a:focus-visible{transform:translateY(-4px);border-color:var(--gold2)}
.lh-qicon{font-size:2.8rem;line-height:1}.lh-qt{font-weight:700;color:var(--heading);line-height:1.3}.lh-questions small{color:var(--text-muted);margin-top:auto}
.lh-steps ol{list-style:none;padding:0;margin:10px 0;display:grid;grid-template-columns:repeat(8,minmax(0,1fr));gap:6px;position:relative}
.lh-steps ol::before{content:"";position:absolute;left:6%;right:6%;top:28px;height:3px;background:var(--border)}
.lh-steps li{position:relative;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;font-size:.82rem;color:var(--text)}
.lh-steps li span{display:grid;place-items:center;width:56px;height:56px;border-radius:50%;background:var(--surface);border:2px solid var(--border);font-size:1.6rem;transition:border-color .3s ease,transform .3s ease}
.lh-steps li.is-lit span{border-color:var(--gold2);transform:scale(1.08)}
.lh-founds{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px;align-items:start}
.lh-found{background:var(--surface);border:1px solid var(--border);border-radius:22px;scroll-margin-top:130px}
.lh-found summary{list-style:none;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;padding:18px 10px;border-radius:22px}
.lh-found summary::-webkit-details-marker{display:none}
.lh-found summary b{color:var(--heading)}
.lh-found[open]{grid-column:1/-1}
.lh-found[open] summary{flex-direction:row;justify-content:flex-start;text-align:left;gap:12px;padding-bottom:4px}
.lh-fbody{padding:0 18px 18px}
.lh-branches{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:10px 0}
.lh-branches li{font-size:.85rem;border-radius:999px;padding:4px 12px;background:var(--surface-raised);color:var(--text)}
.lh-status{font-weight:700;color:var(--gold2);font-size:.88rem}
.lh-mapwrap{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:20px;align-items:start}
.lh-map{width:100%;height:auto;display:block}
.lh-edges line{stroke:var(--text-muted);stroke-opacity:.35;stroke-linecap:round;transition:stroke .2s ease,opacity .2s ease}
.lh-edges line.lh-planned{stroke-dasharray:6 8;stroke-width:3}
.lh-map.is-focus .lh-edges line{opacity:.15}.lh-map.is-focus .lh-edges line.is-on{opacity:1;stroke:var(--gold2);stroke-opacity:1}
.lh-node circle{fill:var(--surface);stroke:var(--border);stroke-width:2;transition:stroke .2s ease}
.lh-node.lh-planned circle{stroke-dasharray:5 5}
.lh-node:hover circle,.lh-node:focus-visible circle,.lh-node.is-on circle{stroke:var(--gold2);stroke-width:3}
.lh-node:focus{outline:none}.lh-node:focus-visible circle{stroke-width:4}
.lh-nico{font-size:34px}.lh-nlab{font-size:17px;font-weight:700;fill:var(--text)}
.lh-mapinfo{min-height:1.5em;font-weight:700;color:var(--heading);text-align:center;margin:4px 0}
.lh-list ul{margin:6px 0;padding-left:1.1em;font-size:.88rem}
.lh-cs{background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:18px}
.lh-cs .lh-h3{margin-top:0}
.lh-topics{list-style:none;padding:0;margin:10px 0 14px;display:flex;flex-wrap:wrap;gap:6px}
.lh-topics li{font-size:.85rem;border:1px dashed var(--border);border-radius:12px;padding:6px 10px;color:var(--text)}
.lh-topics li.pub{border-style:solid;border-color:var(--gold2)}
.lh-topics small{color:var(--text-muted)}
.lh-code{font-variant-numeric:tabular-nums;color:var(--text-muted);font-size:.78rem}
.lh-evidence div{text-align:left}
.lh-js .lh-reveal{transform:translateY(18px);transition:transform .6s ease}
.lh-js .lh-reveal.is-in{transform:none}
.hub-lab p{font-size:.95rem;line-height:1.45}.hub-lab h3{font-size:1.05rem!important}.hub-lab{transition:transform .18s ease,border-color .18s ease}.hub-lab:hover{transform:translateY(-3px);border-color:var(--gold2)}
.hub-subj{transition:transform .18s ease,border-color .18s ease}
.hub-subj:hover{transform:translateY(-4px);border-color:var(--gold2)}
.hub-subj>div[aria-hidden]{font-size:2.6rem!important}
.hub-subj>p:not(.meta){display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.lh-hero a:focus-visible,.lh-sec a:focus-visible,.lh-dock a:focus-visible,.lh-begin a:focus-visible,.lh-continue a:focus-visible,.lh-link:focus-visible,.lh-sec summary:focus-visible,.lh-sec button:focus-visible,.lh-questions:focus-visible{outline:2px solid var(--gold2);outline-offset:3px}
html[data-theme="white"] .lh-btn-main,html[data-theme="white"] .lh-dock a.is-on{background:#0369A1}
html[data-theme="white"] .lh-eyebrow,html[data-theme="white"] .lh-status{color:#8A5A12}
@media(max-width:1000px){.lh-tiles,.lh-founds{grid-template-columns:repeat(3,minmax(0,1fr))}.lh-mapwrap{grid-template-columns:1fr}.lh-steps ol{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:14px}.lh-steps ol::before{display:none}}
@media(max-width:700px){.lh-hero{grid-template-columns:1fr}.lh-orbit{width:min(80%,300px);order:-1}
 .lh-tiles{grid-template-columns:repeat(2,minmax(0,1fr))}.lh-founds{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lh-path{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px}.lh-path li{flex:0 0 32%;scroll-snap-align:start}.lh-path::before{left:0;right:0}
 .lh-stone{width:64px;height:64px;font-size:1.9rem}.lh-path::before{top:32px}
 .lh-nlab{font-size:24px}.lh-nico{font-size:40px}
 .hub-subjects{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px!important}.hub-subj{padding:14px!important}.hub-subj>p:not(.meta){display:none}.hub-subj h3{font-size:1.05rem}.hub-subj .meta{font-size:.78rem}
 .lh-jhead{flex-direction:column;align-items:flex-start;gap:8px}.lh-jfoot .lh-btn{width:100%;justify-content:center}}
@media(prefers-reduced-motion:reduce){.lh-spin,.lh-planet span{animation:none}.lh-js .lh-reveal{transform:none;transition:none}.lh-btn,.lh-tile,.lh-questions a,.hub-subj,.lh-stone,.lh-steps li span{transition:none}.lh-questions{scroll-behavior:auto}}
</style>
"""

SCRIPT = """
<script>
(function(){
var L='__LANG__',KEY='ce-learn-v1',MAX=6,D=document,root=D.documentElement;
root.classList.add('lh-js');
var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function load(){try{var r=localStorage.getItem(KEY);if(!r)return {};var v=JSON.parse(r);return v&&typeof v==='object'&&!Array.isArray(v)?v:null;}catch(e){return null;}}
function save(v){try{localStorage.setItem(KEY,JSON.stringify(v));}catch(e){}}
/* Continue learning: real local history only */
var box=D.getElementById('continue'),list=D.getElementById('lhRecent');
function render(){var v=load();var rec=v&&Array.isArray(v.recent)?v.recent.filter(function(x){return x&&typeof x.href==='string'&&x.href.indexOf('/'+L+'/')===0;}):[];
  if(!box||!list)return;list.textContent='';
  rec.slice(0,3).forEach(function(x){var li=D.createElement('li'),a=D.createElement('a');a.href=x.href;a.textContent=String(x.title||x.href).slice(0,90);li.appendChild(a);list.appendChild(li);});
  box.hidden=rec.length===0;}
D.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('main a[href]');if(!a)return;var h=a.getAttribute('href');
  if(!/^\\/(en|vi|fr)\\/(learn|wiki)\\//.test(h)||/^\\/(en|vi|fr)\\/learn\\/(\\?|#|$)/.test(h))return;
  var v=load();if(v===null)return;var card=a.closest('article');var hd=card&&card.querySelector('h3');var t=(hd?hd.textContent:(a.getAttribute('aria-label')||a.textContent)).replace(/\\s+/g,' ').replace(/[→▶]/g,'').trim();
  var rec=Array.isArray(v.recent)?v.recent.filter(function(x){return x&&x.href!==h;}):[];rec.unshift({href:h,title:t,ts:Date.now()});v.recent=rec.slice(0,MAX);save(v);},true);
var f=D.getElementById('lhForget');if(f)f.addEventListener('click',function(){var v=load();if(v){delete v.recent;save(v);}render();});
render();
/* Journey path: tabs with one open panel */
var tabs=[].slice.call(D.querySelectorAll('[data-lh-tab]'));
function pick(slug,focus){var hit=false;tabs.forEach(function(b){var on=b.getAttribute('data-lh-tab')===slug;if(on)hit=true;b.setAttribute('aria-selected',on?'true':'false');b.tabIndex=on?0:-1;
  var p=D.getElementById(b.getAttribute('aria-controls'));if(p)p.hidden=!on;if(on&&focus)b.focus();});return hit;}
tabs.forEach(function(b,i){b.addEventListener('click',function(){pick(b.getAttribute('data-lh-tab'));});
  b.addEventListener('keydown',function(e){var k=e.key,n=null;if(k==='ArrowRight')n=(i+1)%tabs.length;if(k==='ArrowLeft')n=(i-1+tabs.length)%tabs.length;if(k==='Home')n=0;if(k==='End')n=tabs.length-1;
    if(n!==null){e.preventDefault();pick(tabs[n].getAttribute('data-lh-tab'),true);}});});
function fromHash(){var m=/^#journey-([a-z-]+)$/.exec(location.hash);if(m&&pick(m[1])){var s=D.getElementById('journeys');if(s)s.scrollIntoView({behavior:reduce?'auto':'smooth'});}}
if(tabs.length){if(!/^#journey-/.test(location.hash)||!fromHash())pick(tabs[0].getAttribute('data-lh-tab'));}
D.querySelectorAll('[data-lh-pick]').forEach(function(a){a.addEventListener('click',function(e){e.preventDefault();var s=a.getAttribute('data-lh-pick');history.replaceState(null,'','#journey-'+s);fromHash();});});
window.addEventListener('hashchange',fromHash);
/* Question carousel arrows */
var q=D.getElementById('lhQuestions');
D.querySelectorAll('[data-lh-scroll]').forEach(function(b){b.addEventListener('click',function(){if(q)q.scrollBy({left:(+b.getAttribute('data-lh-scroll'))*q.clientWidth*0.8,behavior:reduce?'auto':'smooth'});});});
/* Subject map: highlight shared links */
var map=D.querySelector('.lh-map'),info=D.getElementById('lhMapInfo');
if(map&&info){var hint=info.textContent,lines=[].slice.call(map.querySelectorAll('.lh-edges line'));
  function focusNode(s){if(!s){map.classList.remove('is-focus');lines.forEach(function(l){l.classList.remove('is-on');});info.textContent=hint;return;}
    map.classList.add('is-focus');var best=null;lines.forEach(function(l){var on=l.getAttribute('data-a')===s||l.getAttribute('data-b')===s;l.classList.toggle('is-on',on);
      if(on&&(!best||+l.getAttribute('stroke-width')>+best.getAttribute('stroke-width')))best=l;});info.textContent=best?best.getAttribute('data-info'):hint;}
  map.querySelectorAll('[data-node]').forEach(function(n){var s=n.getAttribute('data-node');
    ['mouseenter','focus'].forEach(function(ev){n.addEventListener(ev,function(){focusNode(s);});});
    ['mouseleave','blur'].forEach(function(ev){n.addEventListener(ev,function(){focusNode(null);});});});
  lines.forEach(function(l){l.addEventListener('mouseenter',function(){info.textContent=l.getAttribute('data-info');});});}
/* Dock: follow the section in view; keep it under the site header */
var hdr=D.querySelector('header.site');function top(){if(hdr)root.style.setProperty('--lh-top',hdr.getBoundingClientRect().height+'px');}top();window.addEventListener('resize',top);
var dock=[].slice.call(D.querySelectorAll('[data-lh-dock]'));
if('IntersectionObserver' in window){
  var secs=dock.map(function(a){return D.getElementById(a.getAttribute('data-lh-dock'));}).filter(Boolean);
  var io=new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){var id=en.target.id;dock.forEach(function(a){var on=a.getAttribute('data-lh-dock')===id;a.classList.toggle('is-on',on);if(on)a.setAttribute('aria-current','location');else a.removeAttribute('aria-current');});}});},{rootMargin:'-40% 0px -55% 0px'});
  secs.forEach(function(s){io.observe(s);});
  /* Gentle reveal and the eight steps lighting up in order */
  var rv=[].slice.call(D.querySelectorAll('.lh-begin,.lh-sec,.hub-subjects,.lh-steps'));
  if(!reduce){rv.forEach(function(el){el.classList.add('lh-reveal');});}
  var io2=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;en.target.classList.add('is-in');io2.unobserve(en.target);
    if(en.target.classList.contains('lh-steps')){[].slice.call(en.target.querySelectorAll('li')).forEach(function(li,i){setTimeout(function(){li.classList.add('is-lit');},reduce?0:i*180);});}});},{threshold:0.12});
  rv.forEach(function(el){io2.observe(el);});
}else{D.querySelectorAll('.lh-steps li').forEach(function(li){li.classList.add('is-lit');});}
})();
</script>"""



def load_config(path: Path) -> dict:
    cfg = json.loads(path.read_text(encoding="utf-8"))
    assert cfg["schema_version"] == 1
    ids = [j["id"] for j in cfg["journeys"]] + [f["id"] for f in cfg["foundations"]]
    assert len(ids) == len(set(ids)), "duplicate journey or foundation id"
    assert len(cfg["journeys"]) == 5 and len(cfg["foundations"]) == 5
    for j in cfg["journeys"]:
        assert set(j["levels"]) <= set(cfg["levels"]), j["id"]
    for lang in LANGS:
        T = cfg["strings"][lang]
        assert set(T["journey"]) == {j["id"] for j in cfg["journeys"]}, lang
        assert set(T["foundation"]) == {f["id"] for f in cfg["foundations"]}, lang
        assert set(T["level_names"]) == set(cfg["levels"]) and set(T["step_names"]) == set(cfg["steps"]), lang
        assert set(T["evidence"]) == set(cfg["evidence_types"]), lang
        assert set(T) == set(cfg["strings"]["en"]), f"{lang} copy keys differ from en"
    return cfg


def apply(site: Path, config: Path) -> list[Path]:
    cfg = load_config(config)
    st = Site(site)
    done = []
    for lang in LANGS:
        lessons = {s: lesson_meta(site, lang, s) for s in cfg["lessons"]}
        path = site / lang / "learn" / "index.html"
        page = path.read_text(encoding="utf-8")
        new = transform(page, cfg, lessons, st, lang)
        if new != page:
            path.write_text(new, encoding="utf-8")
        done.append(path)
    return done


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", type=Path, default=ROOT / "site")
    ap.add_argument("--config", type=Path, default=ROOT / "publishing" / "learning-hub.json")
    args = ap.parse_args()
    for p in apply(args.site, args.config):
        print("learning hub:", p.relative_to(args.site))


if __name__ == "__main__":
    main()
