"""Generate Observatory hub + story pages from observatory_registry records.
Hub cards: equal height per row, clamped title/question/summary (ellipsis),
meta + Read link anchored to card bottom (Tho, 2026-12-16).

MANDATORY RULE (Tho, 2026-12-15) for every Observatory story: Part I
Story / Part II concise Explanation split with labels, framed story,
end-of-story mark and clear divider; explanation concise (core ideas,
<=~1.5-2x story length excl. references); Print/Download story-only
PDF button + print stylesheet (Part I only). A story missing any of
these is not up to standard and must not publish. Pre-publish check:
boundary visible desktop/mobile/3 themes, explanation length measured,
links intact, test print/PDF story-only with correct diacritics.
Illustration rule (Tho, 2026-12-15): a story image sits INSIDE Part I
at the climax/turning point it depicts (marker [[OBS-IMAGE]] on its own
line in the story markdown), not only at the opening; the same image is
the hub card cover / og:image, and prints in place in the story PDF.
Reuses the site preface shell (header/mega menu/themes) like publish_stories.
"""
import html, json, re
from pathlib import Path
from observatory_registry import DOMAINS, CONCEPT_SLUG, CONCEPT_LABEL, shard_records, manifest

E = lambda s: html.escape(str(s), quote=True)
LEARN_LABEL = {"vi": "Học", "en": "Learn", "fr": "Apprendre"}
BASE = "https://carboevera.com"
THEMES = {
    "vi": {"accumulation": "Tích lũy", "adaptation": "Thích nghi", "change": "Thay đổi", "control": "Kiểm soát",
           "decision": "Quyết định", "development": "Phát triển", "environment": "Môi trường", "erosion": "Xói mòn",
           "evidence": "Bằng chứng", "generations": "Các thế hệ", "inheritance": "Kế thừa", "just-world": "Niềm tin vào thế giới công bằng",
           "kindness": "Lòng tốt", "luck": "May rủi", "moral-luck": "May rủi đạo đức", "outcome-bias": "Thiên kiến kết quả",
           "persistence": "Kiên trì", "perspective": "Góc nhìn", "planning": "Lập kế hoạch", "probability": "Xác suất",
           "risk": "Rủi ro", "shadow": "Bóng", "skill": "Kỹ năng", "stability": "Ổn định",
           "wind": "Gió"},
    "fr": {"accumulation": "Accumulation", "adaptation": "Adaptation", "change": "Changement", "control": "Contrôle",
           "decision": "Décision", "development": "Développement", "environment": "Environnement", "erosion": "Érosion",
           "evidence": "Preuves", "generations": "Générations", "inheritance": "Héritage", "just-world": "Croyance en un monde juste",
           "kindness": "Bonté", "luck": "Chance", "moral-luck": "Chance morale", "outcome-bias": "Biais de résultat",
           "persistence": "Persévérance", "perspective": "Point de vue", "planning": "Planification", "probability": "Probabilité",
           "risk": "Risque", "shadow": "Ombre", "skill": "Compétence", "stability": "Stabilité",
           "wind": "Vent"},
}
IMAGE_MARKER = "[[OBS-IMAGE]]"  # own line in story md: illustration anchor
L = {
 "vi": dict(name="Tản mạn", hero="Chuyện nhỏ quanh ta, muôn điều đáng ngẫm.",
   lead="Ngắn gọn, giàu chất văn, gần gũi với độc giả mọi lứa tuổi. Không giới hạn nội dung trong khoa học hay triết học.",
   search="Tìm truyện, câu hỏi, chủ đề…", all="Tất cả", featured="Nổi bật", newest="Mới nhất", title="Tiêu đề",
   more="Xem thêm", empty="Chưa có truyện khớp bộ lọc này.", stories="truyện", question="Câu hỏi trung tâm",
   story="Câu chuyện", deeper="Nhìn sâu hơn", ideas="Tư tưởng & bằng chứng", boundary="Giới hạn",
   explore="Khám phá tiếp", prev="Truyện trước", next="Truyện sau", related="Truyện liên quan",
   layers=("Quan sát — điều gì đã xảy ra?","Diễn giải — nhân vật hiểu sự việc thế nào?",
     "Giải thích — khái niệm, cơ chế, điều kiện nào giúp lý giải?","Giới hạn — điều gì chưa được chứng minh?"),
   boundary_text="Câu chuyện này mở ra một câu hỏi; nó không tự chứng minh một quy luật phổ quát. Kết luận cần bằng chứng và bối cảnh rộng hơn một tình huống.",
   planned="khái niệm dự kiến, chưa có bài Wiki", minutes="phút đọc", review="bản ngắn đang phản biện",
   fr_note="", domains="Sáu cửa sổ khám phá đời sống", eyebrow="Tản mạn CarboEvera", popular="Phổ biến:", search_h="Tìm kiếm & bộ lọc", f_domain="Lĩnh vực", f_theme="Chủ đề", f_concept="Khái niệm Wiki", f_type="Loại", f_status="Trạng thái", f_sort="Sắp xếp", reset="Xóa bộ lọc", sort_featured="Nổi bật trước", sort_recent="Mới cập nhật trước", sort_title="Tiêu đề A–Z", explore_lead="Duyệt theo lĩnh vực. Một truyện thuộc mọi lĩnh vực nó chạm tới, với một bản ghi chuẩn duy nhất.", discovery="Lộ trình khám phá", discovery_lead="Từ câu chuyện tới khái niệm Wiki rồi tới Learn — đi theo một chuỗi kết nối.", recent="Mới cập nhật", open="Đọc truyện", updated="Cập nhật", type_story="Truyện", status_published="Đã xuất bản", status_review="Bản ngắn đang phản biện", part1="Phần I · Câu chuyện", part2="Phần II · Giải thích & khám phá", end_story="— Hết truyện —", print_story="In / Tải PDF câu chuyện", print_note="Tản mạn CarboEvera", note="Câu chuyện mở ra câu hỏi, không chứng minh sẵn kết luận: Wiki định nghĩa khái niệm, Learn và phòng thí nghiệm kiểm chứng."),
 "en": dict(name="Observatory", hero="Small moments around us, so much to ponder.",
   lead="Short, richly written, and welcoming to readers of all ages. Not limited to science or philosophy.",
   search="Search stories, questions, themes…", all="All", featured="Featured", newest="Newest", title="Title",
   more="Show more", empty="No story matches this filter yet.", stories="stories", question="Central question",
   story="The Story", deeper="Look Deeper", ideas="Ideas & Evidence", boundary="The Boundary",
   explore="Explore Further", prev="Previous story", next="Next story", related="Related stories",
   layers=("Observation — what happened?","Interpretation — how do the characters read it?",
     "Explanation — which concepts, mechanisms and conditions help?","Boundary — what remains unproven?"),
   boundary_text="This story opens a question; it does not by itself prove a universal rule. Conclusions need evidence and a wider context than one situation.",
   planned="planned concept, no Wiki article yet", minutes="min read", review="short review edition",
   fr_note="", domains="Six windows onto everyday life", eyebrow="CarboEvera Observatory", popular="Popular:", search_h="Search & filters", f_domain="Domain", f_theme="Theme", f_concept="Wiki concept", f_type="Type", f_status="Status", f_sort="Sort", reset="Reset filters", sort_featured="Featured first", sort_recent="Recently updated", sort_title="Title A–Z", explore_lead="Browse by domain. A story belongs to every domain it touches, with one canonical record.", discovery="Discovery pathways", discovery_lead="From a story to a Wiki concept to Learn — follow a chain of connections.", recent="Recently updated", open="Read story", updated="Updated", type_story="Story", status_published="Published", status_review="Short review edition", part1="Part I · The Story", part2="Part II · Explanation & Exploration", end_story="— End of story —", print_story="Print / Download story PDF", print_note="CarboEvera Observatory", note="Stories open questions; they do not prove conclusions in advance: Wiki defines concepts, Learn and laboratories test them."),
 "fr": dict(name="Observatoire", hero="Petits moments du quotidien, tant de choses à méditer.",
   lead="Des récits courts, riches en écriture, accessibles à tous les âges. Sans se limiter à la science ou à la philosophie.",
   search="Rechercher une histoire, une question…", all="Tout", featured="À la une", newest="Récents", title="Titre",
   more="Afficher plus", empty="Aucune histoire ne correspond encore à ce filtre.", stories="histoires", question="Question centrale",
   story="L'histoire", deeper="Regarder de plus près", ideas="Idées & preuves", boundary="La limite",
   explore="Explorer plus loin", prev="Histoire précédente", next="Histoire suivante", related="Histoires liées",
   layers=("Observation — que s'est-il passé ?","Interprétation — comment les personnages le lisent-ils ?",
     "Explication — quels concepts, mécanismes et conditions aident ?","Limite — qu'est-ce qui reste à prouver ?"),
   boundary_text="Cette histoire ouvre une question ; elle ne prouve pas à elle seule une règle universelle.",
   planned="concept prévu, pas encore d'article Wiki", minutes="min de lecture", review="édition courte en relecture",
   fr_note="", domains="Six fenêtres sur la vie quotidienne", eyebrow="Observatoire CarboEvera", popular="Populaire :", search_h="Recherche et filtres", f_domain="Domaine", f_theme="Thème", f_concept="Concept Wiki", f_type="Type", f_status="Statut", f_sort="Tri", reset="Réinitialiser les filtres", sort_featured="À la une d'abord", sort_recent="Mises à jour récentes", sort_title="Titre A–Z", explore_lead="Parcourir par domaine. Une histoire appartient à chaque domaine qu'elle touche, avec un seul enregistrement canonique.", discovery="Parcours de découverte", discovery_lead="D'une histoire à un concept Wiki puis à Apprendre — suis une chaîne de liens.", recent="Mis à jour récemment", open="Lire l'histoire", updated="Mis à jour", type_story="Histoire", status_published="Publié", status_review="Édition courte en relecture", part1="Partie I · L'histoire", part2="Partie II · Explication et exploration", end_story="— Fin de l'histoire —", print_story="Imprimer / Télécharger l'histoire en PDF", print_note="Observatoire CarboEvera", note="Les histoires ouvrent des questions ; elles ne prouvent pas les conclusions d'avance : le Wiki définit, Apprendre et les laboratoires vérifient."),
}
CSS = """
.obs-wrap{width:var(--ce-content-width);margin:0 auto;font-family:var(--ce-body-font);font-size:var(--ce-body-size);line-height:var(--ce-body-lh)}
.obs-hero{padding:2.2rem 0 1rem}.obs-hero h1{font-size:2em;line-height:1.2;margin:.3em 0}
.obs-kicker{letter-spacing:.12em;text-transform:uppercase;font-size:.72em;opacity:.75}
.obs-domains{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:1rem;margin:1.5rem 0}
.obs-domain,.obs-card{border:1px solid var(--border,#8884);border-radius:16px;padding:1.1rem;background:var(--surface,transparent)}
.obs-domain button{all:unset;cursor:pointer;display:block;width:100%}
.obs-count{font-size:.8em;opacity:.75}.obs-toolbar{display:flex;flex-wrap:wrap;gap:.6rem;margin:1rem 0}
.obs-toolbar input,.obs-toolbar select{font:inherit;font-size:.85em;padding:.5em .8em;border-radius:999px;border:1px solid var(--border,#8888);background:transparent;color:inherit}
.obs-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:1rem}
.obs-card h3{margin:.4em 0}.obs-q{font-style:italic}.obs-meta{font-size:.75em;opacity:.8}
.obs-pill{display:inline-block;border:1px solid var(--border,#8888);border-radius:999px;padding:.05em .7em;margin:.15em;font-size:.72em}
.obs-article p{margin:0 0 1em;overflow-wrap:anywhere}.obs-article a,.obs-article li{overflow-wrap:anywhere}.obs-layer{border-left:4px solid var(--gold2,#c9a227);padding:.4rem 1rem;margin:1rem 0}
.obs-boundary{border:1px dashed var(--border,#8888);border-radius:16px;padding:1rem}
.obs-nav{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin:2rem 0}
.obs-fontbtn{font:inherit;border:1px solid var(--border,#8888);background:transparent;color:inherit;border-radius:999px;padding:.2em .9em;cursor:pointer}
.obs-part-label{display:inline-block;letter-spacing:.12em;text-transform:uppercase;font-size:.72em;font-weight:700;border:1px solid var(--gold2,#c9a227);color:var(--gold2,#c9a227);border-radius:999px;padding:.25em 1em;margin:1.2rem 0 .4rem}
.obs-story-part{border:1px solid var(--border,#8884);border-radius:20px;padding:1.2rem 1.4rem;background:var(--surface,transparent)}
.obs-end{text-align:center;letter-spacing:.2em;opacity:.75;margin:1.4rem 0 .2rem}
.obs-divider{border:0;border-top:3px double var(--gold2,#c9a227);margin:2.6rem 0 0}
.obs-cover{margin:1.2rem 0}.obs-cover img{width:100%;height:auto;display:block;border-radius:16px}
.obs-cover figcaption{font-size:.8em;opacity:.8;margin-top:.45rem;text-align:center}
.cehub-thumb{display:block}.cehub-thumb img{width:100%;aspect-ratio:4/3;object-fit:cover;display:block;border-radius:12px}
.obs-print-head{display:none}
@media print{
 @page{margin:18mm 16mm}
 body *{visibility:hidden}
 .obs-story-part,.obs-story-part *{visibility:visible}
 .obs-story-part{position:absolute;inset:0 auto auto 0;width:100%;border:0;border-radius:0;padding:0;background:#fff;color:#111;font-size:12pt;line-height:1.65}
 .obs-story-part a{color:#111;text-decoration:none}
 .obs-print-head{display:block;visibility:visible;margin-bottom:1.2rem}
 .obs-print-head h1{font-size:20pt;margin:.2em 0}
 .obs-print-head p{font-size:10pt;color:#444;margin:.2em 0}
 .obs-cover img{max-height:82mm;object-fit:cover;border-radius:0}
 .obs-cover figcaption{font-size:9pt;color:#444}
 .obs-no-print{display:none!important}
}
"""

def shell(out_site, lang):
    s = (out_site/lang/"preface/index.html").read_text(encoding="utf-8")
    main = s.index('<main id="main"'); footer = s.index('<footer', main)
    prefix = re.sub(r"<!--.*?-->", "", s[:main], flags=re.S)
    prefix = re.sub(r"<title>.*?</title>|<link rel=\"(?:canonical|alternate)\"[^>]*>"
                    r'|<meta (?:name="(?:description|robots|twitter:[^"]+)"|property="og:[^"]+")[^>]*>', "", prefix, flags=re.S)
    prefix = re.sub(r'<script type="application/ld\+json">.*?</script>', "", prefix, flags=re.S)
    return prefix, s[footer:]

def head(prefix, lang, route, title, desc, schema=None, langs=("vi","en","fr"), og_image=None):
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}/{l}/{route}/">' for l in langs)
    og = ""
    if og_image:
        og = (f'<meta property="og:type" content="article"><meta property="og:title" content="{E(title)}">'
              f'<meta property="og:description" content="{E(desc)}">'
              f'<meta property="og:url" content="{BASE}/{lang}/{route}/">'
              f'<meta property="og:image" content="{BASE}{og_image}">'
              f'<meta name="twitter:card" content="summary_large_image">'
              f'<meta name="twitter:image" content="{BASE}{og_image}">')
    meta = (f"<title>{E(title)} | CarboEvera</title><meta name=\"description\" content=\"{E(desc)}\">"
            f'<link rel="canonical" href="{BASE}/{lang}/{route}/">{alt}'
            f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/{route}/">{og}'
            f"<style>{CSS}</style>")
    if schema:
        meta += f'<script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>'
    p = prefix.replace("</head>", meta+"</head>")
    if 'data-knowledge-review' not in p:
        wiki = {"vi":"Bách khoa tri thức","en":"Encyclopedia","fr":"Encyclopédie"}[lang]
        nav = (f'<a data-knowledge-review class="desk" href="/{lang}/wiki/">{wiki}</a>'
               f'<a class="desk" href="/{lang}/observatory/">{L[lang]["name"]}</a>')
        p = p.replace('<span class="theme-wrap">', nav + '<span class="theme-wrap">', 1)
    for l in ("vi","en","fr"):
        if l in langs:
            p = p.replace(f'href="/{l}/preface/" data-ce-lang=', f'href="/{l}/{route}/" data-ce-lang=')
        else:  # untranslated: point language switcher at that language hub, no fake article link
            p = p.replace(f'href="/{l}/preface/" data-ce-lang=', f'href="/{l}/observatory/" data-ce-lang=')
    return p

def _inline(s):
    s = E(s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+|/[^)\s]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", s)
    return s

def prose_html(text):
    out = []
    for para in re.split(r"\n\s*\n", text.strip()):
        para = para.strip()
        if para.startswith("### "):
            out.append(f"<h3>{_inline(para[4:])}</h3>")
        elif para.startswith("## "):
            out.append(f"<h2>{_inline(para[3:])}</h2>")
        elif all(line.startswith("- ") for line in para.splitlines()):
            items = "".join(f"<li>{_inline(line[2:])}</li>" for line in para.splitlines())
            out.append(f"<ul>{items}</ul>")
        else:
            out.append(f"<p>{_inline(para)}</p>")
    return "\n".join(out)

def _hub_card(lang, r):
    """Server-rendered card, same markup/classes as the Wiki hub card."""
    t = L[lang]; x = r["i18n"][lang]
    badges = (f'<span class="cehub-badge feat">★</span>' if r["featured"] else "")
    badges += f'<span class="cehub-badge">{E(DOMAINS[r["primary_domain"]][lang][0])}</span>'
    badges += "".join(f'<span class="cehub-badge">{E(DOMAINS[d][lang][0])}</span>'
                      for d in r["related_domains"])
    badges += f'<span class="cehub-badge">{E(t["status_"+r["status"]])}</span>'
    thumb = ""
    if r.get("image"):
        img = r["image"]
        thumb = (f'<a class="cehub-thumb" href="{x["url"]}" aria-hidden="true" tabindex="-1">'
                 f'<img src="{img["thumb"]}" alt="{E(img["alt"][lang])}" '
                 f'width="{img["width"]}" height="{img["height"]}" loading="lazy"></a>')
    return (f'<article class="cehub-card">{thumb}<div class="cehub-badges">{badges}</div>'
            f'<h3 class="obs-card-title" title="{E(x["title"])}">{E(x["title"])}</h3>'
            f'<p class="obs-card-q" title="{E(x["question"])}"><em>“{E(x["question"])}”</em></p>'
            f'<p class="obs-card-summary" title="{E(x["summary"])}">{E(x["summary"])}</p>'
            f'<p class="cehub-badge obs-card-meta" style="align-self:flex-start">{r["id"]} · '
            f'{r["reading_minutes"]} {E(t["minutes"])} · {E(t["updated"])} {r["updated"]}</p>'
            f'<a class="go" href="{x["url"]}">{E(t["open"])} →</a></article>')

def hub_page(out_site, lang, records):
    """Same shell/pattern as the Wiki hub (hub_shell.py): hero + popular ->
    search & filters on top -> card grid (progressive 12) -> explore by
    domain click-to-filter -> pathways -> recently updated. Cards render
    client-side from registry shards so the hub scales to tens of thousands;
    popular/suggestions/pathways/recent are server-rendered from records."""
    from hub_shell import CSS as HUB_CSS, NORM_JS
    t = L[lang]; prefix, footer = shell(out_site, lang)
    mine = [r for r in records if lang in r["i18n"]]
    li = ("vi","en","fr").index(lang)
    counts = {d: sum(1 for r in mine if r["primary_domain"]==d or d in r["related_domains"]) for d in DOMAINS}
    disc_cards = "".join(
        f'<button type="button" data-disc-btn="{d}"><h3>{E(DOMAINS[d][lang][0])}</h3>'
        f'<p>{E(DOMAINS[d][lang][1])}</p><span class="n">{counts[d]} {t["stories"]}</span></button>'
        for d in DOMAINS)
    concepts = sorted({c for r in mine for c in r["wiki_concepts"]})
    themes = sorted({x for r in mine for x in r["themes"]})
    types = sorted({r["content_type"] for r in mine})
    statuses = sorted({r["status"] for r in mine})
    opts = lambda vals, lab: "".join(f'<option value="{E(v)}">{E(lab(v))}</option>' for v in vals)
    suggestions = "".join(f'<option value="{E(r["i18n"][lang]["title"])}">' for r in mine)
    popular = " · ".join(f'<a href="{r["i18n"][lang]["url"]}">{E(r["i18n"][lang]["title"])}</a>'
                          for r in mine if r["featured"])
    noscript = "".join(f'<li><a href="{r["i18n"][lang]["url"]}">{E(r["i18n"][lang]["title"])}</a></li>' for r in mine)
    by_slug = {r["slug"]: r for r in mine}
    path_defs = [("story-001", ["CE-CON-000002","CE-CON-000005"]),
                 ("story-002", ["CE-CON-000001","CE-CON-000005"]),
                 ("an-unexpected-victory", ["CE-CON-000001","CE-CON-000005"])]
    path_html = ""
    for slug, cids in path_defs:
        if slug not in by_slug:
            continue
        r = by_slug[slug]
        chain = [f'<a href="{r["i18n"][lang]["url"]}">{E(r["i18n"][lang]["title"])}</a>']
        chain += [f'<a href="/{lang}/wiki/{CONCEPT_SLUG[c]}/">{E(CONCEPT_LABEL[c][li])}</a>'
                  for c in cids if c in r["wiki_concepts"]]
        chain.append(f'<a href="/{lang}/learn/">{LEARN_LABEL[lang]}</a>')
        path_html += (f'<div class="cehub-path"><h3>{E(DOMAINS[r["primary_domain"]][lang][0])}</h3>'
                      f'<p>{" → ".join(chain)}</p></div>')
    recent = sorted(mine, key=lambda r: (r["updated"], r["id"]), reverse=True)[:4]
    recent_html = "".join(_hub_card(lang, r) for r in recent)
    schema = {"@context":"https://schema.org","@type":"CollectionPage","name":t["name"],
              "url":f"{BASE}/{lang}/observatory/","inLanguage":lang}
    labels = {d: DOMAINS[d][lang][0] for d in DOMAINS}
    status_labels = {s: t["status_"+s] for s in statuses}
    body = f"""<style>{HUB_CSS}
.obs-wrap{{width:var(--ce-content-width);margin:0 auto;font-family:var(--ce-body-font);font-size:var(--ce-body-size);line-height:var(--ce-body-lh)}}
.cehub-thumb{{display:block}}.cehub-thumb img{{width:100%;height:auto;aspect-ratio:4/3;object-fit:cover;object-position:center;display:block;border-radius:12px}}
.obs-wrap .cehub-grid.obs-grid3{{grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;align-items:stretch}}
.obs-wrap .obs-grid3 .cehub-card{{height:100%;box-sizing:border-box}}
.obs-wrap .obs-grid3 .cehub-badges{{align-content:flex-start;min-height:3.4em;max-height:3.4em;overflow:hidden}}
.obs-wrap .obs-grid3 .cehub-card h3,.obs-wrap .obs-grid3 .cehub-card>p:nth-of-type(1),.obs-wrap .obs-grid3 .cehub-card>p:nth-of-type(2){{display:-webkit-box;-webkit-box-orient:vertical;overflow:hidden;text-overflow:ellipsis}}
.obs-wrap .obs-grid3 .cehub-card h3{{-webkit-line-clamp:2;line-clamp:2;line-height:1.3;min-height:2.6em}}
.obs-wrap .obs-grid3 .cehub-card>p:nth-of-type(1){{-webkit-line-clamp:3;line-clamp:3;min-height:4.95em}}
.obs-wrap .obs-grid3 .cehub-card>p:nth-of-type(2){{-webkit-line-clamp:4;line-clamp:4;min-height:6.6em}}
.obs-wrap .obs-grid3 .cehub-card>p.cehub-badge{{margin-top:auto}}
.obs-wrap .obs-grid3 .cehub-card .go{{margin-top:0}}
@media(max-width:1024px){{.obs-wrap .cehub-grid.obs-grid3{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}
@media(max-width:640px){{.obs-wrap .cehub-grid.obs-grid3{{grid-template-columns:1fr}}
.obs-wrap .obs-grid3 .cehub-badges{{min-height:0;max-height:none}}
.obs-wrap .obs-grid3 .cehub-card h3,.obs-wrap .obs-grid3 .cehub-card>p:nth-of-type(1),.obs-wrap .obs-grid3 .cehub-card>p:nth-of-type(2){{min-height:0}}}}
</style>
<main id="main" data-ce-kind="observatory-home"><section class="block"><div class="wrap obs-wrap">
<p class="eyebrow" style="color:var(--gold2)">{E(t['eyebrow'])}</p>
<h1 class="sec">{E(t['hero'])}</h1><p class="sub">{E(t['lead'])}</p>
<p>{E(t['popular'])} {popular}</p>
{('<p>'+E(t['fr_note'])+'</p>') if t['fr_note'] else ''}
<h2 class="sec" id="obsSearch">{E(t['search_h'])}</h2>
<div class="cehub-filters" role="search">
<label>{E(t['search_h'])}<input type="search" id="obsQ" list="obsSuggest" placeholder="{E(t['search'])}" autocomplete="off"></label>
<datalist id="obsSuggest">{suggestions}</datalist>
<label>{E(t['f_domain'])}<select id="obsDomain"><option value="">{E(t['all'])}</option>{opts(list(DOMAINS), lambda d: DOMAINS[d][lang][0]+f' ({counts[d]})')}</select></label>
<label>{E(t['f_theme'])}<select id="obsTheme"><option value="">{E(t['all'])}</option>{opts(themes, lambda x: THEMES.get(lang, {}).get(x, x.replace("-", " ").capitalize()))}</select></label>
<label>{E(t['f_concept'])}<select id="obsConcept"><option value="">{E(t['all'])}</option>{opts(concepts, lambda c: CONCEPT_LABEL[c][li])}</select></label>
<label>{E(t['f_type'])}<select id="obsType"><option value="">{E(t['all'])}</option>{opts(types, lambda x: t.get('type_'+x, x))}</select></label>
<label>{E(t['f_status'])}<select id="obsStatus"><option value="">{E(t['all'])}</option>{opts(statuses, lambda s: t['status_'+s])}</select></label>
<label>{E(t['f_sort'])}<select id="obsSort"><option value="featured">{E(t['sort_featured'])}</option><option value="recent">{E(t['sort_recent'])}</option><option value="title">{E(t['sort_title'])}</option></select></label>
<button type="button" class="cehub-reset" id="obsReset">{E(t['reset'])}</button>
<span class="cehub-count" id="obsCount" data-word="{E(t['stories'])}" role="status"></span>
</div>
<div class="cehub-grid obs-grid3" id="obsGrid"></div>
<p id="obsEmpty" hidden>{E(t['empty'])}</p>
<p><button type="button" class="cehub-more" id="obsMore" hidden>{E(t['more'])}</button></p>
<noscript><ul>{noscript}</ul></noscript>
<h2 class="sec">{E(t['domains'])}</h2><p class="sub">{E(t['explore_lead'])}</p>
<div class="cehub-disc">{disc_cards}</div>
<h2 class="sec">{E(t['discovery'])}</h2><p class="sub">{E(t['discovery_lead'])}</p>
<div class="cehub-paths">{path_html}</div>
<p><a href="/{lang}/wiki/">Wiki →</a> · <a href="/{lang}/learn/">{LEARN_LABEL[lang]} →</a></p>
<h2 class="sec">{E(t['recent'])}</h2>
<div class="cehub-grid obs-grid3">{recent_html}</div>
<p style="color:var(--text-muted)">{E(t['note'])}</p>
</div></section></main>
<script>
(function(){{
{NORM_JS}
var LANG={json.dumps(lang)},PAGE=12,ALL=[],limit=PAGE;
var DOMAIN_LABEL={json.dumps(labels,ensure_ascii=False)},STATUS_LABEL={json.dumps(status_labels,ensure_ascii=False)};
var $=function(id){{return document.getElementById(id);}};
var esc=function(s){{return String(s).replace(/[&<>"']/g,function(c){{return {{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c];}});}};
function card(x){{
  var badges=(x.featured?'<span class="cehub-badge feat">★</span>':'')
    +'<span class="cehub-badge">'+esc(DOMAIN_LABEL[x.primary_domain])+'</span>'
    +x.related_domains.map(function(d){{return '<span class="cehub-badge">'+esc(DOMAIN_LABEL[d])+'</span>';}}).join('')
    +'<span class="cehub-badge">'+esc(STATUS_LABEL[x.status]||x.status)+'</span>';
  var thumb=x.image?'<a class="cehub-thumb" href="'+x.url+'" aria-hidden="true" tabindex="-1"><img src="'+x.image.thumb+'" alt="'+esc(x.image.alt)+'" width="'+x.image.width+'" height="'+x.image.height+'" loading="lazy"></a>':'';
  return '<article class="cehub-card">'+thumb+'<div class="cehub-badges">'+badges+'</div>'
    +'<h3 class="obs-card-title" title="'+esc(x.title)+'">'+esc(x.title)+'</h3>'
    +'<p class="obs-card-q" title="'+esc(x.question)+'"><em>“'+esc(x.question)+'”</em></p>'
    +'<p class="obs-card-summary" title="'+esc(x.summary)+'">'+esc(x.summary)+'</p>'
    +'<p class="cehub-badge obs-card-meta" style="align-self:flex-start">'+x.id+' · '+x.reading_minutes+' '+{json.dumps(t['minutes'],ensure_ascii=False)}+' · '+{json.dumps(t['updated'],ensure_ascii=False)}+' '+x.updated+'</p>'
    +'<a class="go" href="'+x.url+'">'+{json.dumps(t['open'],ensure_ascii=False)}+' →</a></article>';
}}
function apply(push){{
  var q=ceNorm($('obsQ').value.trim()),d=$('obsDomain').value,th=$('obsTheme').value,
      c=$('obsConcept').value,ty=$('obsType').value,st=$('obsStatus').value;
  var matched=ALL.filter(function(x){{
    return (!q||x.search.indexOf(q)>-1)
      &&(!d||x.primary_domain===d||x.related_domains.indexOf(d)>-1)
      &&(!th||x.themes.indexOf(th)>-1)&&(!c||x.wiki_concepts.indexOf(c)>-1)
      &&(!ty||x.content_type===ty)&&(!st||x.status===st);}});
  var s=$('obsSort').value;
  matched.sort(function(a,b){{
    if(s==='recent')return b.updated.localeCompare(a.updated)||b.id.localeCompare(a.id);
    if(s==='title')return a.title.localeCompare(b.title);
    return (b.featured-a.featured)||a.id.localeCompare(b.id);}});
  $('obsGrid').innerHTML=matched.slice(0,limit).map(card).join('');
  $('obsCount').textContent=matched.length+' '+$('obsCount').getAttribute('data-word');
  $('obsEmpty').hidden=matched.length>0;
  $('obsMore').hidden=matched.length<=limit;
  if(push){{
    var p=new URLSearchParams();
    if($('obsQ').value.trim())p.set('q',$('obsQ').value.trim());
    if(d)p.set('domain',d); if(th)p.set('theme',th); if(c)p.set('concept',c);
    if(ty)p.set('type',ty); if(st)p.set('status',st);
    if(s!=='featured')p.set('sort',s);
    history.replaceState(null,'',p.toString()?('?'+p.toString()):location.pathname);
  }}
}}
['obsQ','obsDomain','obsTheme','obsConcept','obsType','obsStatus','obsSort'].forEach(function(id){{
  $(id).addEventListener('input',function(){{limit=PAGE;apply(true);}});}});
$('obsReset').addEventListener('click',function(){{
  $('obsQ').value='';$('obsDomain').value='';$('obsTheme').value='';$('obsConcept').value='';
  $('obsType').value='';$('obsStatus').value='';$('obsSort').value='featured';limit=PAGE;apply(true);}});
$('obsMore').addEventListener('click',function(){{limit+=PAGE;apply(false);}});
document.querySelectorAll('[data-disc-btn]').forEach(function(b){{
  b.addEventListener('click',function(){{$('obsDomain').value=b.getAttribute('data-disc-btn');
    limit=PAGE;apply(true);document.getElementById('obsSearch').scrollIntoView();}});}});
document.addEventListener('keydown',function(e){{
  if(e.key==='/'&&!/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)){{
    e.preventDefault();$('obsQ').focus();}}}});
fetch('/observatory/registry/manifest.json').then(function(r){{return r.json();}})
 .then(function(m){{return Promise.all(m.languages[LANG].shards.map(function(s){{
   return fetch(s.url).then(function(r){{return r.json();}});}}));}})
 .then(function(parts){{
   ALL=[].concat.apply([],parts);
   var p=new URLSearchParams(location.search);
   if(p.get('q'))$('obsQ').value=p.get('q');
   if(p.get('domain'))$('obsDomain').value=p.get('domain');
   if(p.get('theme'))$('obsTheme').value=p.get('theme');
   if(p.get('concept'))$('obsConcept').value=p.get('concept');
   if(p.get('type'))$('obsType').value=p.get('type');
   if(p.get('status'))$('obsStatus').value=p.get('status');
   if(p.get('sort'))$('obsSort').value=p.get('sort');
   apply(false);
 }});
}})();
</script>"""
    return head(prefix, lang, "observatory", t["name"], t["lead"], schema) + body + footer


def article_page(out_site, lang, rec, records, story_text):
    t = L[lang]; prefix, footer = shell(out_site, lang)
    x = rec["i18n"][lang]; li = ("vi","en","fr").index(lang)
    mine = [r for r in records if lang in r["i18n"]]
    idx = mine.index(rec)
    prev_r = mine[idx-1] if idx > 0 else None
    next_r = mine[idx+1] if idx+1 < len(mine) else None
    related = [r for r in mine if r is not rec and (r["primary_domain"]==rec["primary_domain"]
               or set(r["wiki_concepts"]) & set(rec["wiki_concepts"]))][:3]
    concepts = " · ".join(f'<a href="/{lang}/wiki/{CONCEPT_SLUG[c]}/">{E(CONCEPT_LABEL[c][li])}</a>'
                           for c in rec["wiki_concepts"])
    planned = "".join(f'<p class="obs-meta">{E(p)} — {E(t["planned"])}</p>' for p in rec["planned_concepts"])
    layers = "".join(f'<div class="obs-layer"><strong>{E(layer)}</strong></div>' for layer in t["layers"])
    nav = ""
    if prev_r: nav += f'<a href="{prev_r["i18n"][lang]["url"]}">← {E(t["prev"])}: {E(prev_r["i18n"][lang]["title"])}</a>'
    if next_r: nav += f'<a href="{next_r["i18n"][lang]["url"]}">{E(t["next"])}: {E(next_r["i18n"][lang]["title"])} →</a>'
    rel = "".join(f'<li><a href="{r["i18n"][lang]["url"]}">{E(r["i18n"][lang]["title"])}</a></li>' for r in related)
    schema = {"@context":"https://schema.org","@type":"Article","headline":x["title"],
      "description":x["summary"],"inLanguage":lang,"url":BASE+x["url"],
      "isPartOf":{"@type":"CollectionPage","url":f"{BASE}/{lang}/observatory/"}}
    cover = ""
    og_image = None
    if rec.get("image"):
        img = rec["image"]
        og_image = img.get("og") or img["src"]
        schema["image"] = BASE + og_image
        def _figure(priority):
            load = 'fetchpriority="high"' if priority else 'loading="lazy" decoding="async"'
            return (f'<figure class="obs-cover"><img src="{img["src"]}" '
                    f'srcset="{img["thumb"]} 640w, {img["src"]} {img["width"]}w" '
                    f'sizes="(max-width:700px) 92vw, 1088px" alt="{E(img["alt"][lang])}" '
                    f'width="{img["width"]}" height="{img["height"]}" {load}>'
                    f'<figcaption>{E(img["caption"][lang])}</figcaption></figure>')
        cover = _figure(True)

    def story_html(text):
        """Render Part I; [[OBS-IMAGE]] anchors the illustration mid-story
        at the turning point it depicts. No marker -> opening of Part I."""
        if IMAGE_MARKER in text:
            before, _, after = text.partition(IMAGE_MARKER)
            fig = _figure(False) if rec.get("image") else ""
            return prose_html(before) + fig + prose_html(after)
        return cover + prose_html(text)
    head_block = f"""<main id="main"><div class="obs-wrap obs-article" id="obsArticle">
<p class="obs-meta"><a href="/{lang}/observatory/">{E(t['name'])}</a> · {rec['id']} ·
{E(DOMAINS[rec['primary_domain']][lang][0])} · {rec['reading_minutes']} {E(t['minutes'])}
{(' · '+E(t['review'])) if rec['status']=='review' else ''}</p>
<h1>{E(x['title'])}</h1>
<p><button class="obs-fontbtn" type="button" onclick="obsFont(-1)">A−</button>
<button class="obs-fontbtn" type="button" onclick="obsFont(1)">A+</button></p>"""
    print_head = (f'<div class="obs-print-head"><p>{E(t["print_note"])} · {rec["id"]}</p>'
                  f'<h1>{E(x["title"])}</h1><p>{BASE}{x["url"]} · {rec["updated"]}</p></div>')
    part1_open = (f'<p><span class="obs-part-label">{E(t["part1"])}</span> '
                  f'<button class="obs-fontbtn obs-no-print" type="button" onclick="window.print()">'
                  f'⎙ {E(t["print_story"])}</button></p><section class="obs-story-part">{print_head}')
    divider = (f'<p class="obs-end">{E(t["end_story"])}</p></section>'
               f'<hr class="obs-divider"><p><span class="obs-part-label">{E(t["part2"])}</span></p>'
               f'<section class="obs-explain-part">')
    if rec.get("full"):
        story_md, sep, expl_md = story_text.partition("\n## 02")
        expl_html = prose_html("## 02" + expl_md) if sep else ""
        body = head_block + part1_open + story_html(story_md) + divider + expl_html + f"""
</section><h3>{E(t['related'])}</h3><ul>{rel}</ul>
<nav class="obs-nav">{nav}</nav></div></main>"""
        body += """<script>let obsScale=parseFloat(localStorage.getItem('ce-obs-scale')||'1');
function obsFont(d){obsScale=Math.min(1.6,Math.max(.8,obsScale+d*.1));
localStorage.setItem('ce-obs-scale',obsScale);applyObs();}
function applyObs(){document.getElementById('obsArticle').style.fontSize=
'calc(var(--ce-body-size) * '+obsScale+')';}applyObs();</script>"""
        return head(prefix, lang, f"observatory/{rec['slug']}", x["title"], x["summary"], schema, langs=tuple(rec["i18n"]), og_image=og_image) + body + footer
    body = head_block + part1_open + f"""
<h2>01 · {E(t['story'])}</h2>{story_html(story_text)}""" + divider + f"""
<h2>02 · {E(t['question'])}</h2><p class="obs-q">“{E(x['question'])}”</p>
<h2>03 · {E(t['deeper'])}</h2>{layers}
<h2>04 · {E(t['ideas'])}</h2><p>{concepts}</p>{planned}
<h2>05 · {E(t['boundary'])}</h2><div class="obs-boundary"><p>{E(t['boundary_text'])}</p></div>
<h2>06 · {E(t['explore'])}</h2><p>{concepts} · <a href="/{lang}/learn/">{LEARN_LABEL[lang]}</a> · <a href="/{lang}/wiki/">Wiki</a></p>
</section><h3>{E(t['related'])}</h3><ul>{rel}</ul>
<nav class="obs-nav">{nav}</nav></div></main>
<script>let obsScale=parseFloat(localStorage.getItem('ce-obs-scale')||'1');
function obsFont(d){{obsScale=Math.min(1.6,Math.max(.8,obsScale+d*.1));
localStorage.setItem('ce-obs-scale',obsScale);applyObs();}}
function applyObs(){{document.getElementById('obsArticle').style.fontSize=
'calc(var(--ce-body-size) * '+obsScale+')';}}applyObs();</script>"""
    return head(prefix, lang, f"observatory/{rec['slug']}", x["title"], x["summary"], schema, langs=tuple(rec["i18n"]), og_image=og_image) + body + footer

def generate(out_site, stage_site, records, story_texts):
    """story_texts: {(slug,lang): markdown text}"""
    for lang in ("vi","en","fr"):
        p = stage_site/lang/"observatory/index.html"; p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(hub_page(out_site, lang, records), encoding="utf-8")
        for rec in records:
            if lang not in rec["i18n"]:
                continue
            p = stage_site/lang/"observatory"/rec["slug"]/"index.html"
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(article_page(out_site, lang, rec, records, story_texts[(rec["slug"],lang)]), encoding="utf-8")
    reg = stage_site/"observatory/registry"; reg.mkdir(parents=True, exist_ok=True)
    (reg/"manifest.json").write_text(json.dumps(manifest(records), ensure_ascii=False, indent=1), encoding="utf-8")
    for lang in ("vi","en","fr"):
        for name, items in shard_records(records, lang).items():
            (reg/name).write_text(json.dumps(items, ensure_ascii=False), encoding="utf-8")

