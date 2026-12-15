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


def render_top(cfg: dict, lessons: dict, st: Site, lang: str) -> str:
    T = cfg["strings"][lang]
    J = cfg["journeys"]
    chips = "".join(
        f'<li><a class="lh-chip" href="#journey-{j["slug"]}"><span class="lh-ico" aria-hidden="true">{j["icon"]}</span>'
        f'<span class="lh-chip-t">{E(T["journey"][j["id"]]["title"])}</span>'
        f'<span class="lh-chip-s">{E(T["journey"][j["id"]]["stage"])}</span></a></li>' for j in J)
    hero = (
        f'<header class="lh-hero" id="start"><p class="eyebrow lh-eyebrow">{E(T["eyebrow"])}</p>'
        f'<h1 class="lh-h1">{E(T["headline"])}</h1><p class="lh-lead">{E(T["lead"])}</p>'
        f'<h2 class="lh-q" id="lh-begin">{E(T["question"])}</h2>'
        f'<nav aria-labelledby="lh-begin"><ul class="lh-chips">{chips}</ul></nav>'
        f'<div class="lh-ctas"><a class="lh-btn lh-btn-main" href="#subjects">{E(T["cta_subjects"])}</a>'
        f'<a class="lh-btn" href="#journeys">{E(T["cta_path"])}</a></div>'
        f'<p class="lh-note">{E(T["age_note"])} <em>{E(T["motto"])}</em></p></header>')
    cont = (
        f'<section class="lh-continue" id="continue" hidden aria-labelledby="lh-continue-h">'
        f'<h2 class="lh-h2" id="lh-continue-h">{E(T["continue_title"])}</h2><ul class="lh-recent" id="lhRecent"></ul>'
        f'<p class="lh-small">{E(T["continue_note"])} <a href="{st.href(lang, "dashboard/")}">{E(T["continue_journey"])}</a> · '
        f'<button type="button" class="lh-link" id="lhForget">{E(T["continue_clear"])}</button></p></section>')
    cards = []
    for j in J:
        t = T["journey"][j["id"]]
        lv = "–".join(j["levels"])
        obj = "".join(f"<li>{E(o)}</li>" for o in t["objectives"])
        more = " · ".join(f'<a href="{st.href(lang, r)}">{link_label(cfg, lessons, lang, r)}</a>' for r in j["more"])
        cards.append(
            f'<article class="lh-journey" id="journey-{j["slug"]}" data-journey="{j["id"]}">'
            f'<p class="lh-meta"><span aria-hidden="true">{j["icon"]}</span> {E(T["stage"])}: {E(t["stage"])} · {E(T["level"])} {lv}</p>'
            f'<h3>{E(t["title"])}</h3><p>{E(t["desc"])}</p>'
            f'<p class="lh-k">{E(T["objectives"])}</p><ul class="lh-obj">{obj}</ul>'
            f'<a class="lh-start" href="{st.href(lang, j["start"])}">{E(T["start_here"])}: {link_label(cfg, lessons, lang, j["start"])} →</a>'
            f'<p class="lh-more"><span class="lh-k">{E(T["then_try"])}:</span> {more}</p></article>')
    levels = "".join(f'<div><dt>{lv} · {E(T["level_names"][lv][0])}</dt><dd>{E(T["level_names"][lv][1])}</dd></div>' for lv in cfg["levels"])
    qs = "".join(
        f'<li><a href="{st.href(lang, m["route"])}"><span class="lh-ico" aria-hidden="true">{m["icon"]}</span>'
        f'<span>{m["title"]}</span><small>{m["subject"]}</small></a></li>' for m in (lessons[s] for s in cfg["lessons"]))
    steps = "".join(f"<li>{E(T['step_names'][s])}</li>" for s in cfg["steps"])
    journeys = (
        f'<section class="lh-sec" id="journeys" aria-labelledby="lh-journeys-h"><h2 class="lh-h2" id="lh-journeys-h">{E(T["journeys_title"])}</h2>'
        f'<p class="sub">{E(T["journeys_lead"])}</p><div class="lh-journeys">{"".join(cards)}</div>'
        f'<details class="lh-levels"><summary>{E(T["levels_summary"])}</summary><p class="lh-small">{E(T["levels_note"])}</p><dl>{levels}</dl></details>'
        f'<h3 class="lh-h3" id="questions">{E(T["questions_title"])}</h3><p class="lh-small">{E(T["questions_lead"])}</p>'
        f'<ul class="lh-questions">{qs}</ul>'
        f'<div class="lh-steps"><h3 class="lh-h3">{E(T["steps_title"])}</h3><ol>{steps}</ol><p class="lh-small">{E(T["steps_note"])}</p></div></section>')
    fcards = []
    for f in cfg["foundations"]:
        t = T["foundation"][f["id"]]
        br = "".join(f"<li>{E(b)}</li>" for b in t["branches"])
        rel = " · ".join(f'<a href="{st.href(lang, r)}">{link_label(cfg, lessons, lang, r)}</a>' for r in f["related"])
        extra = f'<p class="lh-small">{E(T["formal_math"])}</p>' if f["id"] == "FOUNDATION.MATHEMATICAL_THINKING" else ""
        fcards.append(
            f'<article class="lh-found" id="foundation-{f["slug"]}" data-foundation="{f["id"]}">'
            f'<h3><span aria-hidden="true">{f["icon"]}</span> {E(t["title"])}</h3>'
            f'<p class="lh-meta">{E(T["audience"])}: {E(t["audience"])} · <span class="lh-status">{E(T["in_development"])}</span></p>'
            f'<p>{E(t["desc"])}</p><ul class="lh-branches">{br}</ul>{extra}'
            f'<p class="lh-more"><span class="lh-k">{E(T["related"])}:</span> {rel}</p></article>')
    found = (
        f'<section class="lh-sec" id="foundations" aria-labelledby="lh-found-h"><h2 class="lh-h2" id="lh-found-h">{E(T["foundations_title"])}</h2>'
        f'<p class="sub">{E(T["foundations_lead"])}</p><div class="lh-founds">{"".join(fcards)}</div></section>')
    return STYLE + hero + cont + journeys + found


def render_links(cfg: dict, st: Site, lang: str) -> str:
    T, C, N = cfg["strings"][lang], LINK_COPY[lang], SUBJECT_NAMES[lang]
    rows = "".join(
        f'<li><span class="lh-pair">{E(N[a])} ↔ {E(N[b])}</span>'
        f'<span class="lh-small">{E(C["labs"])}: {n_lab} · {E(C["concepts"])}: {n_con}</span>'
        + (f' <a href="{st.href(lang, "learn/")}?subject={b}#labs">{E(C["see"])} →</a>' if n_lab else "")
        + "</li>" for a, b, n_lab, n_con in connections(st.site, lang))
    topics = "".join(
        f'<li><span class="lh-code">{E(t["code"])}</span> '
        + (f'<a href="{E(t["article_url"])}">{E(t["title"])}</a>' if t.get("article_url") else E(t["title"]))
        + f' <small class="lh-status">{E(C["published"] if t["status"] == "published" else C["framework"])}</small></li>'
        for t in cs_math_topics(st.site, lang))
    return (
        f'<p class="lh-small">{E(T["cs_note"])}</p>'
        f'<div class="lh-links"><section aria-labelledby="lh-links-h"><h3 class="lh-h3" id="lh-links-h">{E(C["title"])}</h3>'
        f'<p class="lh-small">{E(C["lead"])}</p><ul class="lh-pairs">{rows}</ul></section>'
        f'<section id="computer-science" aria-labelledby="lh-cs-h"><h3 class="lh-h3" id="lh-cs-h">{E(C["cs_title"])}</h3>'
        f'<p class="lh-small">{E(C["cs_lead"])}</p><ul class="lh-topics">{topics}</ul>'
        f'<a class="lh-start" href="{st.href(lang, "learn/math/")}">{E(C["open_math"])} →</a></section></div>')


def render_integrity(cfg: dict, lang: str, sources: str) -> str:
    T = cfg["strings"][lang]
    ev = "".join(f'<div data-evidence="{k}"><dt>{E(T["evidence"][k][0])}</dt><dd>{E(T["evidence"][k][1])}</dd></div>' for k in cfg["evidence_types"])
    return (f'<section class="lh-sec lh-integrity" id="integrity" aria-labelledby="lh-int-h"><h2 class="lh-h2" id="lh-int-h">{E(T["integrity_title"])}</h2>'
            f'<p class="sub">{E(T["integrity_lead"])}</p><dl class="lh-evidence">{ev}</dl>{sources}</section>')


def transform(page: str, cfg: dict, lessons: dict, st: Site, lang: str) -> str:
    T = cfg["strings"][lang]
    # A. Hero, B. Continue, C. Journeys, D. Foundations replace the old title block.
    # The old intro sentence about shared laboratories moves to the labs section.
    old = re.search(r'<p class="eyebrow" style="color:var\(--gold2\)">[^<]*</p>\n<h2 class="sec">[^<]*</h2><p class="sub">(.*?)</p>\n', page, re.S)
    if old:
        labs_intro = old.group(1)
    else:
        labs_intro = re.search(r'<p class="sub" data-lh-orig>(.*?)</p>', page, re.S).group(1)
    page = region(page, "top", render_top(cfg, lessons, st, lang),
                  r'<p class="eyebrow" style="color:var\(--gold2\)">[^<]*</p>\n<h2 class="sec">[^<]*</h2><p class="sub">.*?</p>\n')
    # E. Subjects: proper heading, a lead, no "0 laboratories" counters.
    m = re.search(re.escape(H3) + r'([^<]*)</h3>\n(?=<div class="hub-subjects">)', page)
    subj_title = m.group(1) if m else re.search(r'<h2 class="lh-h2" id="subjects">([^<]*)</h2>', page).group(1)
    page = region(page, "subjects", f'<h2 class="lh-h2" id="subjects">{subj_title}</h2><p class="sub">{E(T["subjects_lead"])}</p>\n',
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
                  + f'<h2 class="lh-h2" id="labs">{labs_title}</h2><p class="sub" data-lh-orig>{labs_intro}</p>\n',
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
.lh-hero{background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:clamp(18px,3vw,32px);margin:8px 0 18px}
.lh-eyebrow{color:var(--gold2);letter-spacing:.12em;text-transform:uppercase;font-size:.8rem;font-weight:700;margin:0}
.lh-h1{font-family:var(--font-display);color:var(--heading);font-size:clamp(1.7rem,4vw,2.5rem);line-height:1.15;margin:.25em 0 .3em}
.lh-lead{color:var(--text);font-size:1.08rem;max-width:62ch;margin:0 0 18px}
.lh-q{font-family:var(--font-display);color:var(--heading);font-size:1.15rem;margin:0 0 10px}
.lh-chips{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px}
.lh-chip{display:flex;flex-direction:column;gap:2px;min-height:44px;height:100%;box-sizing:border-box;padding:12px 14px;border:1px solid var(--border);border-radius:16px;background:var(--surface-raised);color:var(--text);text-decoration:none}
.lh-chip:hover{border-color:var(--gold2)}
.lh-chip .lh-ico{font-size:1.3rem}.lh-chip-t{font-weight:700;color:var(--heading)}.lh-chip-s{font-size:.85rem;color:var(--text-muted)}
.lh-ctas{display:flex;flex-wrap:wrap;gap:10px;margin:16px 0 8px}
.lh-btn{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;border:1px solid var(--border);color:var(--text);text-decoration:none;font-weight:700;background:var(--surface-raised)}
.lh-btn-main{background:var(--action-bg);color:var(--action-text);border-color:transparent}
.lh-note,.lh-small{font-size:.9rem;color:var(--text-muted);margin:6px 0}
.lh-h2{font-family:var(--font-display);color:var(--heading);margin:28px 0 6px;scroll-margin-top:80px}
.lh-h3{font-family:var(--font-display);color:var(--heading);font-size:1.08rem;margin:18px 0 4px}
.lh-sec{margin:8px 0 4px}
.lh-continue{border:1px dashed var(--border);border-radius:18px;padding:12px 18px;margin:0 0 8px}
.lh-continue .lh-h2{margin-top:4px;font-size:1.1rem}
.lh-recent{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:6px 0}
.lh-recent a{display:inline-flex;min-height:40px;align-items:center;padding:0 14px;border-radius:999px;border:1px solid var(--border);color:var(--text);text-decoration:none}
.lh-link{background:none;border:0;padding:0;color:var(--gold2);font:inherit;text-decoration:underline;cursor:pointer}
.lh-journeys{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:12px;margin:14px 0}
.lh-journey,.lh-found{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:16px;display:flex;flex-direction:column;gap:6px;scroll-margin-top:80px}
.lh-journey:target,.lh-found:target{outline:2px solid var(--gold2);outline-offset:2px}
.lh-journey h3,.lh-found h3{margin:0;font-family:var(--font-display);color:var(--heading);font-size:1.08rem}
.lh-journey p,.lh-found p{margin:0;color:var(--text-muted);font-size:.95rem;line-height:1.45}
.lh-meta{font-size:.82rem;font-weight:700}
.lh-k{font-size:.8rem;font-weight:700;color:var(--text-muted);text-transform:uppercase;letter-spacing:.04em}
.lh-obj{margin:0;padding-left:1.1em;color:var(--text)}.lh-obj li,.lh-topics li{font-size:.92rem;line-height:1.45}.lh-pairs a{font-size:.9rem}
.lh-start{margin-top:auto;font-size:.95rem;padding-top:6px;color:var(--gold2);font-weight:700;text-decoration:none}
.lh-more{font-size:.85rem}
.lh-levels{margin:4px 0 8px}.lh-levels summary{cursor:pointer;font-weight:700;color:var(--text);min-height:32px}
.lh-levels dl,.lh-evidence{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:8px;margin:8px 0}
.lh-levels dl div,.lh-evidence div{border:1px solid var(--border);border-radius:12px;padding:8px 12px;background:var(--surface)}
.lh-levels dt,.lh-evidence dt{font-weight:700;color:var(--heading)}.lh-levels dd,.lh-evidence dd{margin:0;color:var(--text-muted);font-size:.9rem}
.lh-questions{list-style:none;padding:0;margin:8px 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:8px}
.lh-questions a{display:grid;grid-template-columns:auto 1fr;column-gap:10px;align-items:center;min-height:44px;padding:8px 12px;border:1px solid var(--border);border-radius:14px;background:var(--surface);color:var(--text);text-decoration:none}
.lh-questions .lh-ico{grid-row:span 2;font-size:1.25rem}.lh-questions span:not(.lh-ico){font-size:.95rem;line-height:1.35}.lh-questions small{color:var(--text-muted);font-size:.82rem}
.lh-steps ol{display:flex;flex-wrap:wrap;gap:6px;list-style:none;counter-reset:s;padding:0;margin:6px 0}
.lh-steps li{counter-increment:s;border:1px solid var(--border);border-radius:999px;padding:4px 12px;font-size:.88rem;color:var(--text)}
.lh-steps li::before{content:counter(s) ". ";color:var(--gold2);font-weight:700}
.lh-founds{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:12px;margin:14px 0}
.lh-branches{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:4px 0}
.lh-branches li{font-size:.8rem;border:1px solid var(--border);border-radius:999px;padding:2px 10px;color:var(--text)}
.lh-status{font-weight:700;color:var(--gold2)}
.lh-links{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px;margin:8px 0 4px}
.lh-links>section{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:16px}
.lh-links .lh-h3{margin-top:0}
.lh-pairs,.lh-topics{list-style:none;padding:0;margin:8px 0;display:flex;flex-direction:column;gap:6px}
.lh-pairs li{display:flex;flex-wrap:wrap;gap:4px 10px;align-items:baseline;border-bottom:1px solid var(--border);padding-bottom:6px}
.lh-pair{font-weight:700;color:var(--heading)}
.lh-code{font-variant-numeric:tabular-nums;color:var(--text-muted);font-size:.85rem}
.lh-hero a:focus-visible,.lh-sec a:focus-visible,.lh-links a:focus-visible,.lh-continue a:focus-visible,.lh-link:focus-visible,.lh-levels summary:focus-visible{outline:2px solid var(--gold2);outline-offset:2px}
html[data-theme="white"] .lh-btn-main{background:#0369A1}
html[data-theme="white"] .lh-eyebrow,html[data-theme="white"] .lh-start,html[data-theme="white"] .lh-status,html[data-theme="white"] .lh-steps li::before{color:#8A5A12}
@media(max-width:900px){.lh-chips{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:640px){.lh-chips,.lh-journeys,.lh-questions{grid-template-columns:1fr}.lh-chip{flex-direction:row;align-items:center;gap:10px}.lh-chip-s{margin-left:auto}}
</style>
"""

SCRIPT = """
<script>
(function(){
var L='__LANG__',KEY='ce-learn-v1',MAX=6;
function load(){try{var r=localStorage.getItem(KEY);if(!r)return {};var v=JSON.parse(r);return v&&typeof v==='object'&&!Array.isArray(v)?v:null;}catch(e){return null;}}
function save(v){try{localStorage.setItem(KEY,JSON.stringify(v));}catch(e){}}
var box=document.getElementById('continue'),list=document.getElementById('lhRecent');
function render(){var v=load();var rec=v&&Array.isArray(v.recent)?v.recent.filter(function(x){return x&&typeof x.href==='string'&&x.href.indexOf('/'+L+'/')===0;}):[];
  if(!box||!list)return; list.textContent='';
  rec.slice(0,3).forEach(function(x){var li=document.createElement('li'),a=document.createElement('a');a.href=x.href;a.textContent=String(x.title||x.href).slice(0,90);li.appendChild(a);list.appendChild(li);});
  box.hidden=rec.length===0;}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('main a[href]');if(!a)return;var h=a.getAttribute('href');
  if(!/^\\/(en|vi|fr)\\/(learn|wiki)\\//.test(h)||/^\\/(en|vi|fr)\\/learn\\/(\\?|#|$)/.test(h))return;
  var v=load();if(v===null)return;var card=a.closest('article');var t=(card&&card.querySelector('h3')?card.querySelector('h3').textContent:a.textContent).replace(/\\s+/g,' ').replace(/[→]/g,'').trim();
  var rec=Array.isArray(v.recent)?v.recent.filter(function(x){return x&&x.href!==h;}):[];rec.unshift({href:h,title:t,ts:Date.now()});v.recent=rec.slice(0,MAX);save(v);},true);
var f=document.getElementById('lhForget');if(f)f.addEventListener('click',function(){var v=load();if(v){delete v.recent;save(v);}render();});
render();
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
