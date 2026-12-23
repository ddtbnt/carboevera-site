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
    "vi": {"math": "Toán học", "physics": "Vật lý", "chemistry": "Hóa học", "astronomy": "Thiên văn học", "biology": "Sinh học", "geography": "Địa lý", "computer-science": "Khoa học máy tính"},
    "fr": {"math": "Mathématiques", "physics": "Physique", "chemistry": "Chimie", "astronomy": "Astronomie", "biology": "Biologie", "geography": "Géographie", "computer-science": "Informatique"},
}
# Copy for the cross-subject block; kept here because it is computed, not curated.
LINK_COPY = {
    "en": {"title": "How the subjects connect", "lead": "Counted from the published laboratories and Wiki concepts: one shared model, listed under every subject it touches.", "labs": "Laboratories", "concepts": "Wiki concepts", "see": "See them",
           "cs_title": "Computer Science starts in Mathematics", "cs_lead": "Computer Science is planned. Its knowledge tree will reuse these Mathematics topics by their IDs instead of copying them, so every future simulation links back to the same concept.",
           "published": "Published", "framework": "Outline", "open_math": "Open the Mathematics tree"},
    "vi": {"title": "Các môn học liên kết với nhau thế nào", "lead": "Đếm từ các phòng thí nghiệm và khái niệm Wiki đã xuất bản: một mô hình dùng chung, có mặt ở mọi môn mà nó chạm tới.", "labs": "Phòng thí nghiệm", "concepts": "Khái niệm Wiki", "see": "Xem",
           "cs_title": "Khoa học máy tính bắt đầu từ Toán học", "cs_lead": "Khoa học máy tính đang được lên kế hoạch. Cây tri thức Khoa học máy tính sẽ dùng lại các chủ đề Toán học này theo mã định danh thay vì sao chép, để mọi mô phỏng sau này đều nối về cùng một khái niệm.",
           "published": "Đã xuất bản", "framework": "Khung", "open_math": "Mở cây tri thức Toán học"},
    "fr": {"title": "Comment les matières se relient", "lead": "Compté à partir des laboratoires et des notions du Wiki publiés : un même modèle, présent dans chaque matière qu’il touche.", "labs": "Laboratoires", "concepts": "Notions du Wiki", "see": "Voir",
           "cs_title": "L’informatique commence par les mathématiques", "cs_lead": "L’informatique est prévue. Son arbre des savoirs réutilisera ces sujets de mathématiques par leurs identifiants au lieu de les copier, afin que chaque future simulation renvoie à la même notion.",
           "published": "Publié", "framework": "Plan", "open_math": "Ouvrir l’arbre des Mathématiques"},
}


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


UI_NEW = {
    "en": {"entry_little": "For little ones", "d_little": "Little ones", "little_title": "For little ones, with a parent",
           "little_lead": "Start here before anything else: tap, listen and play. No reading needed.", "little_open": "Open Little Explorers",
           "go_roadmap": "Learning roadmaps L0 → L7", "go_roadmap_s": "Mathematics, Language and Computer Science, step by step", "go_explore_s": "8 worlds and 6 pathways across subjects",
           "explore_title": "Explore across subjects", "explore_lead": "Big worlds and big questions, each made of real pages from several subjects.", "back": "← Learning Hub",
           "entry_world": "Explore the world", "entry_subject": "Choose a subject", "entry_question": "Start from a question",
           "d_domains": "Worlds", "d_ladders": "Ladders", "d_paths": "Pathways", "d_questions": "Questions",
           "domains_title": "Eight worlds to explore", "pathways_title": "Exploration pathways", "pathways_lead": "Big questions, one step at a time, across subjects.",
           "ladders_title": "Learning ladders: from L0 to expert", "ladders_lead": "Small steps from first words to research. A lit rung links to a page that already exists; a dashed one is an outline for now.",
           "avail": "Has a page", "plan": "Outline", "what": "What you will do", "gap": "coming"},
    "vi": {"entry_little": "Cho bé bắt đầu", "d_little": "Cho bé", "little_title": "Cho bé bắt đầu, bố mẹ chơi cùng",
           "little_lead": "Bắt đầu từ đây: chạm, nghe và chơi. Bé chưa cần biết chữ.", "little_open": "Mở Bé khám phá",
           "go_roadmap": "Lộ trình học L0 → L7", "go_roadmap_s": "Toán, Ngôn ngữ và Khoa học máy tính, đi từng bước", "go_explore_s": "8 thế giới và 6 lộ trình qua nhiều môn",
           "explore_title": "Khám phá liên môn", "explore_lead": "Những thế giới lớn và câu hỏi lớn, mỗi cái ghép từ các trang thật của nhiều môn.", "back": "← Học tập",
           "entry_world": "Khám phá thế giới", "entry_subject": "Chọn môn học", "entry_question": "Bắt đầu từ câu hỏi",
           "d_domains": "Thế giới", "d_ladders": "Bậc thang", "d_paths": "Lộ trình", "d_questions": "Câu hỏi",
           "domains_title": "Tám thế giới để khám phá", "pathways_title": "Lộ trình khám phá", "pathways_lead": "Câu hỏi lớn, đi từng bước, qua nhiều môn.",
           "ladders_title": "Bậc thang học tập: từ L0 tới chuyên gia", "ladders_lead": "Từng bước nhỏ từ những từ đầu tiên tới nghiên cứu. Bậc sáng dẫn tới một trang đã có; bậc nét đứt hiện mới là khung.",
           "avail": "Có trang để học", "plan": "Mới có khung", "what": "Bạn sẽ làm gì", "gap": "sắp có"},
    "fr": {"entry_little": "Pour les petits", "d_little": "Petits", "little_title": "Pour les petits, avec un parent",
           "little_lead": "Commencez ici : toucher, écouter, jouer. Pas besoin de savoir lire.", "little_open": "Ouvrir Petits explorateurs",
           "go_roadmap": "Parcours d’apprentissage L0 → L7", "go_roadmap_s": "Mathématiques, langage et informatique, pas à pas", "go_explore_s": "8 mondes et 6 parcours à travers les matières",
           "explore_title": "Explorer entre les matières", "explore_lead": "De grands mondes et de grandes questions, faits de vraies pages de plusieurs matières.", "back": "← Apprendre",
           "entry_world": "Explorer le monde", "entry_subject": "Choisir une matière", "entry_question": "Partir d’une question",
           "d_domains": "Mondes", "d_ladders": "Échelles", "d_paths": "Parcours", "d_questions": "Questions",
           "domains_title": "Huit mondes à explorer", "pathways_title": "Parcours d’exploration", "pathways_lead": "De grandes questions, pas à pas, à travers les matières.",
           "ladders_title": "Échelles d’apprentissage : de L0 à l’expertise", "ladders_lead": "De petits pas, des premiers mots à la recherche. Un barreau allumé mène à une page qui existe déjà ; un barreau en pointillés n’est encore qu’un plan.",
           "avail": "Page disponible", "plan": "Plan", "what": "Ce que tu vas faire", "gap": "bientôt"},
}
UI_STAGE = {
 "en": {"d_themes":"Themes","d_parent":"Parents","themes_title":"Explore the Great Themes","themes_lead":"Themes come before lessons: one real-world theme, many disciplines. Journey → Theme → Lesson → Activity / Quiz / Project.","stages_in":"Stages","parent_title":"A Gentle Note for Parents","parent_lead":"The world is bigger than the screen. CarboEvera helps your child explore and ask questions — but the most important classroom is home, the garden, the park, the sky and the people they love.","parent_points":["Explore together whenever possible; keep activities short and purposeful.","Talk, point, observe and play beyond the screen; encourage outdoor movement.","Protect mealtimes and bedtime; stop when your child is tired or loses interest.","Technology-supported learning here starts at age 3; under 3, no screen-dependent path.","Ages 3–4: WHO guidance is no more than 1 hour of total recreational screen time a day — less is better, and the maximum is not a target. Our 5–10 minute sessions at ages 3–5 are a CarboEvera design choice, not a WHO medical limit.","No screen duration guarantees eye safety. Breaks, distance, lighting and outdoor time matter; persistent visual symptoms belong with an eye-care professional."],"parent_age":"Choose my child's age","parent_start":"Start exploring together","projects_title":"Projects & Contributions","projects_lead":"From guided observation to independent creation: observe and document → build a model → design an experiment → analyze evidence → develop a prototype → present findings → contribute a solution.","themes_of":"Learning themes","outcomes":"Expected outcomes","planned_disc":"Planned disciplines in the registry: Computer Science and Languages — added by data record when their content is ready, never as fake links."},
 "vi": {"d_themes":"Chủ đề","d_parent":"Phụ huynh","themes_title":"Khám phá các chủ đề lớn","themes_lead":"Chủ đề đi trước bài học: một chủ đề thế giới thật, nhiều môn học. Hành trình → Chủ đề → Bài học → Hoạt động / Quiz / Dự án.","stages_in":"Giai đoạn","parent_title":"Lời nhắn nhẹ nhàng cho bố mẹ","parent_lead":"Thế giới lớn hơn màn hình. CarboEvera giúp bé khám phá và đặt câu hỏi — nhưng lớp học quan trọng nhất vẫn là nhà, khu vườn, công viên, bầu trời và những người bé yêu thương.","parent_points":["Khám phá cùng bé khi có thể; giữ hoạt động ngắn và có mục đích.","Nói chuyện, chỉ, quan sát và chơi ngoài màn hình; khuyến khích vận động ngoài trời.","Bảo vệ bữa ăn và giờ ngủ; dừng khi bé mệt hoặc mất hứng thú.","Học có hỗ trợ công nghệ tại đây bắt đầu từ 3 tuổi; dưới 3 tuổi không có lộ trình phụ thuộc màn hình.","3–4 tuổi: hướng dẫn WHO là tối đa 1 giờ màn hình giải trí mỗi ngày tính tổng — ít hơn càng tốt, và mức tối đa không phải mục tiêu. Buổi 5–10 phút ở tuổi 3–5 là lựa chọn thiết kế của CarboEvera, không phải giới hạn y tế của WHO.","Không thời lượng màn hình nào bảo đảm an toàn cho mắt. Nghỉ, khoảng cách, ánh sáng và thời gian ngoài trời đều quan trọng; triệu chứng thị giác kéo dài cần gặp chuyên gia mắt."],"parent_age":"Chọn tuổi của bé","parent_start":"Bắt đầu khám phá cùng bé","projects_title":"Dự án & đóng góp","projects_lead":"Từ quan sát có hướng dẫn tới sáng tạo độc lập: quan sát và ghi lại → xây mô hình → thiết kế thí nghiệm → phân tích bằng chứng → phát triển nguyên mẫu → trình bày kết quả → đóng góp giải pháp.","themes_of":"Chủ đề học tập","outcomes":"Kết quả kỳ vọng","planned_disc":"Môn dự kiến trong registry: Khoa học máy tính và Ngôn ngữ — thêm bằng bản ghi dữ liệu khi nội dung sẵn sàng, không bao giờ là link giả."},
 "fr": {"d_themes":"Thèmes","d_parent":"Parents","themes_title":"Explorer les grands thèmes","themes_lead":"Les thèmes avant les leçons : un thème du monde réel, plusieurs disciplines. Parcours → Thème → Leçon → Activité / Quiz / Projet.","stages_in":"Étapes","parent_title":"Un mot doux pour les parents","parent_lead":"Le monde est plus grand que l’écran. CarboEvera aide votre enfant à explorer et questionner — mais la classe la plus importante reste la maison, le jardin, le parc, le ciel et les personnes aimées.","parent_points":["Explorez ensemble dès que possible ; gardez des activités courtes et ciblées.","Parlez, montrez, observez et jouez hors écran ; encouragez le mouvement dehors.","Protégez repas et coucher ; arrêtez quand l’enfant est fatigué ou perd l’intérêt.","L’apprentissage assisté par la technologie commence ici à 3 ans ; avant 3 ans, aucun parcours dépendant de l’écran.","3–4 ans : l’OMS recommande au plus 1 heure d’écran récréatif par jour au total — moins, c’est mieux, et le maximum n’est pas un objectif. Nos sessions de 5–10 minutes à 3–5 ans sont un choix de conception CarboEvera, pas une limite médicale de l’OMS.","Aucune durée d’écran ne garantit la sécurité des yeux. Pauses, distance, lumière et plein air comptent ; des symptômes visuels persistants relèvent d’un professionnel de la vue."],"parent_age":"Choisir l’âge de mon enfant","parent_start":"Commencer à explorer ensemble","projects_title":"Projets et contributions","projects_lead":"De l’observation guidée à la création autonome : observer et documenter → construire un modèle → concevoir une expérience → analyser les preuves → développer un prototype → présenter → contribuer une solution.","themes_of":"Thèmes d’apprentissage","outcomes":"Résultats attendus","planned_disc":"Disciplines prévues au registre : Informatique et Langues — ajoutées par enregistrement de données quand le contenu est prêt, jamais en faux liens."},
}
for _l in UI:
    UI[_l].update(UI_NEW[_l]); UI[_l].update(UI_STAGE[_l])

STEP_COLORS = ["#38BDF8","#2E9BE6","#2563EB","#4F46E5","#7C3AED","#9333EA"]
KIND_ICON = {"activity": "🧸", "lesson": "▶", "lab": "🧪", "concept": "📖", "math_topic": "📐", "chapter": "📚", "topic": "📄", "foundation": "🧱"}
_GRAPH = {}


def graph(site: Path):
    """The unified Learn graph (tools/learn_graph.py), built once per run."""
    if "g" not in _GRAPH:
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import learn_graph
        learn_graph.SITE = site
        g, arch, prog = learn_graph.build()
        assert not g.errors, g.errors[:5]
        _GRAPH.update(g=g, arch=arch, prog=prog)
    return _GRAPH["g"], _GRAPH["arch"], _GRAPH["prog"]


_STAGES = json.loads((ROOT / "publishing" / "learn" / "stages.v1.json").read_text(encoding="utf-8"))
STAGE_BY_JOURNEY = {x["journey_id"]: x for x in _STAGES["stages"]}


def render_themes_parent(st: Site, lang: str) -> str:
    U, N = UI[lang], SUBJECT_NAMES[lang]
    cards = []
    for th in _STAGES["themes"]:
        title, desc = th["copy"][lang]
        discs = " · ".join(N.get(d, d) for d in th["disciplines"])
        stages = ", ".join(x.replace("STAGE_", "") for x in th["stages"])
        cards.append(f'<article class="lh-dom" id="theme-{th["theme_id"].lower().replace("_","-")}"><h3><span class="lh-big" aria-hidden="true">{th["icon"]}</span>{E(title)}</h3>'
                     f'<p class="lh-small">{E(desc)}</p><p class="lh-small">{E(discs)}<br>{E(U["stages_in"])}: {stages}</p>'
                     f'<a class="lh-btn" href="{st.href(lang, th["entry_route"])}">▶ {E(title)}</a></article>')
    points = "".join(f"<li>{E(x)}</li>" for x in U["parent_points"])
    return (f'<section class="lh-sec" id="themes" aria-labelledby="lh-themes-h"><h2 class="lh-h2" id="lh-themes-h">3. 🌐 {E(U["themes_title"])}</h2>'
            f'<p class="lh-small">{E(U["themes_lead"])}</p><div class="lh-doms">{"".join(cards)}</div>'
            f'<p class="lh-note">{E(U["planned_disc"])}</p></section>'
            f'<section class="lh-sec lh-little" id="parents" aria-labelledby="lh-parents-h"><h2 class="lh-h2" id="lh-parents-h">💛 {E(U["parent_title"])}</h2>'
            f'<p class="lh-small">{E(U["parent_lead"])}</p><ul class="lh-obj">{points}</ul>'
            f'<div class="lh-ctas"><a class="lh-btn" href="#journeys">{E(U["parent_age"])}</a>'
            f'<a class="lh-btn lh-btn-main" href="{st.href(lang, "learn/little/")}">{E(U["parent_start"])}</a></div></section>'
            f'<section class="lh-sec" id="projects" aria-labelledby="lh-projects-h"><h2 class="lh-h2" id="lh-projects-h">🛠️ {E(U["projects_title"])}</h2>'
            f'<p class="lh-small">{E(U["projects_lead"])}</p><div class="lh-ctas">'
            f'<a class="lh-btn" href="{st.href(lang, "learn/explore/")}">{E(U["explore_title"])}</a>'
            f'<a class="lh-btn" href="#labs">{E(U["d_labs"])}</a>'
            f'<a class="lh-btn" href="{st.href(lang, "learn/roadmap/")}">{E(U["go_roadmap"])}</a></div></section></div>')


def ref_link(g, nid: str, lang: str):
    """(href, label, icon) for a graph node that has a page in this language, else None."""
    n = g.nodes[nid]
    if n["kind"] == "math_topic" and n.get("status") != "published":
        return None
    url = (n.get("url") or {}).get(lang)
    if not url:
        return None
    lab = (n.get("label") or {}).get(lang) or nid
    return url, lab, KIND_ICON.get(n["kind"], "•")


def targets(g, src: str) -> list[str]:
    return [e["to"] for e in g.edges if e["from"] == src and e["rel"] in ("CONTAINS", "USES")]


def render_top(cfg: dict, lessons: dict, st: Site, lang: str) -> str:
    T, U, N = cfg["strings"][lang], UI[lang], SUBJECT_NAMES[lang]
    g, arch, prog = graph(st.site)
    J = cfg["journeys"]
    orbit = "".join(
        f'<a class="lh-planet p{i}" href="{st.href(lang, "learn/" + s + "/")}" aria-label="{E(N[s])}" title="{E(N[s])}"><span>{SUBJECT_ICONS[s]}</span></a>'
        for i, s in enumerate(SUBJECTS))
    dock_items = [("journeys", "🛤️", U["d_journeys"]), ("subjects", "📚", U["d_subjects"]),
                  ("themes", "🌐", U["d_themes"]), ("labs", "🧪", U["d_labs"]), ("parents", "💛", U["d_parent"])]
    dock = "".join(f'<li><a href="#{a}" data-lh-dock="{a}"><span aria-hidden="true">{ic}</span><b>{E(t)}</b></a></li>' for a, ic, t in dock_items)
    hero = (
        f'<nav class="lh-dock" aria-label="{E(U["dock"])}"><ul>{dock}</ul></nav>'
        f'<header class="lh-hero" id="start"><div class="lh-hero-text"><p class="eyebrow lh-eyebrow">{E(T["eyebrow"])}</p>'
        f'<h1 class="lh-h1">{E(T["headline"])}</h1><p class="lh-lead">{E(T["lead"])}</p>'
        f'<p class="lh-k">{E(T["question"])}</p><div class="lh-ctas">'
        f'<a class="lh-btn lh-btn-main" href="#journeys">🛤️ {E(U["d_journeys"])}</a>'
        f'<a class="lh-btn" href="#subjects">📚 {E(U["entry_subject"])}</a>'
        f'<a class="lh-btn" href="#labs">🧪 {E(U["d_labs"])}</a></div></div>'
        f'<div class="lh-hero-mark" aria-hidden="true">🌏</div></header>')
    cont = (
        f'<section class="lh-continue" id="continue" hidden aria-labelledby="lh-continue-h">'
        f'<h2 class="lh-h2" id="lh-continue-h">⏯️ {E(T["continue_title"])}</h2><ul class="lh-recent" id="lhRecent"></ul>'
        f'<p class="lh-small">{E(T["continue_note"])} <a href="{st.href(lang, "dashboard/")}">{E(T["continue_journey"])}</a> · '
        f'<button type="button" class="lh-link" id="lhForget">{E(T["continue_clear"])}</button></p></section>')
    steps = "".join(f'<li><span aria-hidden="true">{STEP_ICONS[s]}</span><b>{E(T["step_names"][s])}</b></li>' for s in cfg["steps"])
    # 1. The climb: six age-appropriate stages down one line that fills as you scroll.
    rungs = []
    for k, j in enumerate(J):
        t = T["journey"][j["id"]]
        lv = "–".join(j["levels"])
        more = "".join(f'<a class="lh-pill" href="{st.href(lang, r)}">{link_label(cfg, lessons, lang, r)}</a>' for r in j["more"])
        rungs.append(
            f'<li class="lh-rungrow" style="--step:{STEP_COLORS[k]}"><article class="lh-journey" id="journey-{j["slug"]}" data-journey="{j["id"]}">'
            f'<span class="lh-stone" aria-hidden="true">{j["icon"]}</span><div class="lh-jbody">'
            f'<p class="lh-meta"><span class="lh-stepbadge">STEP 0{k + 1}</span><span class="lh-num">{k + 1}</span>{E(t["stage"])} · {lv} {level_bar(cfg, j["levels"])}</p>'
            f'<h3>{E(t["title"])}</h3><p class="lh-small">{E(t["desc"])}</p>'
            f'<details class="lh-jmore"><summary>{E(U["themes_of"])} · {E(U["outcomes"])}</summary>'
            f'<ul class="lh-branches">{"".join(f"<li>{E(x)}</li>" for x in STAGE_BY_JOURNEY[j["id"]]["themes"][lang])}</ul>'
            f'<ul class="lh-obj">{"".join(f"<li>{E(x)}</li>" for x in STAGE_BY_JOURNEY[j["id"]]["outcomes"][lang])}</ul></details>'
            f'<a class="lh-btn lh-btn-main lh-start" href="{st.href(lang, j["start"])}">▶ {link_label(cfg, lessons, lang, j["start"])}</a>'
            f'<div class="lh-more lh-jnext"><span class="lh-k">{E(T["then_try"])}</span>{more}</div></div></article></li>')
    journeys = (
        f'<section class="lh-sec" id="journeys" aria-labelledby="lh-journeys-h"><h2 class="lh-h2" id="lh-journeys-h">1. 🛤️ {E(T["journeys_title"])}</h2>'
        f'<ol class="lh-climb" id="lhClimb">{"".join(rungs)}</ol>'
        f'<div class="lh-steps"><h3 class="lh-h3">{E(T["steps_title"])}</h3><ol>{steps}</ol></div>'
        f'<p class="lh-note">{E(T["age_note"])}</p></section>')
    return STYLE + hero + cont + journeys


def ladder_html(tr: dict, cfg: dict, st: Site, lang: str, heading: str = "h2") -> str:
    """One L0→L7 ladder, every stage visible (no collapsed content)."""
    T = cfg["strings"][lang]
    g, _, _ = graph(st.site)
    jicon = {j["id"]: j["icon"] for j in cfg["journeys"]}
    cols = []
    for sg in tr["stages"]:
        items = []
        for it in sg["items"]:
            link = next((x for x in (ref_link(g, n, lang) for n in targets(g, it["id"])) if x), None)
            name = E(it["title"][lang])
            body = f'<a href="{E(link[0])}">{name}</a>' if link else f'<span>{name}</span>'
            items.append(f'<li class="{"on" if link else "plan"}" data-prog="{it["id"]}"><span class="lh-lv">{it["level"]}</span>{body}</li>')
        cols.append(f'<div class="lh-stagecol"><p class="lh-stagehead"><span aria-hidden="true">{jicon[sg["journey"]]}</span>'
                    f'<b>{E(T["journey"][sg["journey"]]["title"])}</b><small>{"–".join(sg["levels"])}</small></p><ol class="lh-items">{"".join(items)}</ol></div>')
    return (f'<section class="lh-sec lh-track" id="ladder-{tr["id"]}" aria-labelledby="lh-lad-{tr["id"]}"><{heading} class="lh-h2" id="lh-lad-{tr["id"]}">'
            f'<span aria-hidden="true">{tr["icon"]}</span> {E(tr["title"][lang])}</{heading}><div class="lh-stages">{"".join(cols)}</div></section>')


def legend(lang: str) -> str:
    U = UI[lang]
    return f'<p class="lh-legend"><span class="on">{E(U["avail"])}</span><span class="plan">{E(U["plan"])}</span></p>'


def render_roadmap_main(cfg: dict, lessons: dict, st: Site, lang: str) -> str:
    T, U = cfg["strings"][lang], UI[lang]
    _, _, prog = graph(st.site)
    fcards = []
    for f in cfg["foundations"]:
        t = T["foundation"][f["id"]]
        rel = "".join(f'<a class="lh-pill" href="{st.href(lang, r)}">{link_label(cfg, lessons, lang, r)}</a>' for r in f["related"])
        fcards.append(f'<article class="lh-found" id="foundation-{f["slug"]}" data-foundation="{f["id"]}"><span class="lh-big" aria-hidden="true">{f["icon"]}</span>'
                      f'<b>{E(t["title"])}</b><small>{E(t["audience"])}</small><div class="lh-more">{rel}</div></article>')
    levels = "".join(f'<div><dt>{lv} · {E(T["level_names"][lv][0])}</dt><dd>{E(T["level_names"][lv][1])}</dd></div>' for lv in cfg["levels"])
    tracks = "".join(ladder_html(tr, cfg, st, lang) for tr in prog["tracks"])
    jump = "".join(f'<a class="lh-btn" href="#ladder-{tr["id"]}">{tr["icon"]} {E(tr["title"][lang].split(":")[0])}</a>' for tr in prog["tracks"])
    return (f'<main data-ce-kind="roadmap" class="lh-page">{STYLE}<section class="block"><div class="wrap">'
            f'<p><a href="{st.href(lang, "learn/")}">{E(U["back"])}</a></p>'
            f'<h1 class="lh-h1">🪜 {E(U["ladders_title"])}</h1><p class="lh-lead">{E(U["ladders_lead"])}</p><div class="lh-ctas">{jump}</div>'
            f'<section class="lh-sec" id="foundations" aria-labelledby="lh-found-h"><h2 class="lh-h2" id="lh-found-h">🧱 {E(T["foundations_title"])}</h2>'
            f'<div class="lh-founds">{"".join(fcards)}</div></section>{legend(lang)}{tracks}'
            f'<section class="lh-sec" id="levels" aria-labelledby="lh-lv-h"><h2 class="lh-h2" id="lh-lv-h">📶 {E(T["levels_summary"])}</h2>'
            f'<p class="lh-small">{E(T["levels_note"])}</p><dl class="lh-evidence">{levels}</dl></section></div></section></main>')


def render_explore_main(cfg: dict, st: Site, lang: str) -> str:
    U, N = UI[lang], SUBJECT_NAMES[lang]
    g, arch, _ = graph(st.site)
    doms = []
    for d in arch["domains"]:
        links = [x for x in (ref_link(g, n, lang) for n in targets(g, f'domain:{d["id"]}')) if x][:6]
        subj = "".join(f'<span title="{E(N[s])}" aria-label="{E(N[s])}">{SUBJECT_ICONS[s]}</span>' for s in d["subjects"])
        refs = "".join(f'<li><a href="{E(u)}"><span aria-hidden="true">{ic}</span>{E(lb)}</a></li>' for u, lb, ic in links)
        slug = d["id"].lower().replace("_", "-")
        doms.append(f'<article class="lh-dom" id="domain-{slug}" data-domain="{d["id"]}"><h3><span class="lh-big" aria-hidden="true">{d["icon"]}</span>{E(d["title"][lang])}</h3>'
                    f'<p class="lh-dq">{E(d["question"][lang])}</p><p class="lh-subj">{subj}</p><ul class="lh-reflist">{refs}</ul></article>')
    pws = []
    for p in arch["pathways"]:
        steps = []
        for k, s in enumerate(p["steps"], 1):
            link = next((x for x in (ref_link(g, n, lang) for n in targets(g, f'pathway:{p["id"]}.{k:02d}')) if x), None)
            inner = f'<span class="lh-dot">{k}</span><b>{E(s["title"][lang])}</b>'
            steps.append(f'<li><a href="{E(link[0])}" title="{E(link[1])}">{inner}</a></li>' if link else f'<li class="gap">{inner}<small>{E(U["gap"])}</small></li>')
        slug = p["id"].lower().replace("_", "-")
        pws.append(f'<article class="lh-pw" id="{slug}"><h3><span class="lh-big" aria-hidden="true">{p["icon"]}</span><span><b>{E(p["title"][lang])}</b>'
                   f'<small>{E(p["question"][lang])}</small></span></h3><ol class="lh-rail">{"".join(steps)}</ol></article>')
    return (f'<main data-ce-kind="explore" class="lh-page">{STYLE}<section class="block"><div class="wrap">'
            f'<p><a href="{st.href(lang, "learn/")}">{E(U["back"])}</a></p>'
            f'<h1 class="lh-h1">🌐 {E(U["explore_title"])}</h1><p class="lh-lead">{E(U["explore_lead"])}</p>'
            f'<div class="lh-ctas"><a class="lh-btn" href="#domains">🌐 {E(U["domains_title"])}</a><a class="lh-btn" href="#pathways">🗺️ {E(U["pathways_title"])}</a></div>'
            f'<section class="lh-sec" id="domains" aria-labelledby="lh-dom-h"><h2 class="lh-h2" id="lh-dom-h">🌐 {E(U["domains_title"])}</h2><div class="lh-doms">{"".join(doms)}</div></section>'
            f'<section class="lh-sec" id="pathways" aria-labelledby="lh-pw-h"><h2 class="lh-h2" id="lh-pw-h">🗺️ {E(U["pathways_title"])}</h2>'
            f'<p class="lh-small">{E(U["pathways_lead"])}</p><div class="lh-pws">{"".join(pws)}</div></section></div></section></main>')



SUBJECT_NODES = [  # slug, icon, color, route or None=planned anchor
    ("little", "🧸", "#F59E0B", "learn/little/"), ("math", "📐", "#2563EB", "learn/math/"),
    ("physics", "⚛️", "#7C3AED", "learn/physics/"), ("chemistry", "🧪", "#059669", "learn/chemistry/"),
    ("astronomy", "🔭", "#0EA5E9", "learn/astronomy/"), ("biology", "🌱", "#16A34A", "learn/biology/"),
    ("geography", "🌍", "#D97706", "learn/geography/"),
    ("computer-science", "💻", "#DB2777", "learn/computer-science/"),
    ("languages", "🗣️", "#0891B2", "learn/roadmap/#ladder-language")]
NODE_LABELS = {"en": {"little": "Little Explorers", "computer-science": "Computer Science", "languages": "Languages", "center": "Learn", "planned": "framework"},
 "vi": {"little": "Bé khám phá", "computer-science": "Khoa học máy tính", "languages": "Ngôn ngữ", "center": "Học tập", "planned": "khung"},
 "fr": {"little": "Petits explorateurs", "computer-science": "Informatique", "languages": "Langues", "center": "Apprendre", "planned": "cadre"}}


def render_subjects_info(st: Site, lang: str) -> str:
    N, L = SUBJECT_NAMES[lang], NODE_LABELS[lang]
    nodes = []
    for i, (slug, icon, color, route) in enumerate(SUBJECT_NODES):
        label = L.get(slug) or N.get(slug, slug)
        tag = f'<small>{E(L["planned"])}</small>' if slug in ("computer-science", "languages") else ""
        nodes.append(f'<a class="lh-snode n{i}" style="--c:{color}" href="{st.href(lang, route)}">'
                     f'<span class="lh-sico" aria-hidden="true">{icon}</span><b>{E(label)}</b>{tag}</a>')
    return (f'<div class="lh-info" role="group" aria-label="{E(L["center"])}">'
            f'<div class="lh-info-ring" aria-hidden="true"></div>'
            f'<div class="lh-info-center" aria-hidden="true"><span>🌏</span><b>{E(L["center"])}</b></div>'
            f'{"".join(nodes)}</div>')


def render_middle(cfg: dict, lessons: dict, st: Site, lang: str) -> str:
    """After the subject cards: the two deeper pages, then first questions."""
    T, U = cfg["strings"][lang], UI[lang]
    go = (f'<div class="lh-go"><a href="{st.href(lang, "learn/roadmap/")}"><span aria-hidden="true">🪜</span><b>{E(U["go_roadmap"])}</b><small>{E(U["go_roadmap_s"])}</small></a>'
          f'<a href="{st.href(lang, "learn/explore/")}"><span aria-hidden="true">🌐</span><b>{E(U["explore_title"])}</b><small>{E(U["go_explore_s"])}</small></a></div>')
    qs = "".join(
        f'<li><a href="{st.href(lang, m["route"])}"><span class="lh-qicon" aria-hidden="true">{m["icon"]}</span>'
        f'<span class="lh-qt">{m["title"]}</span><small>{m["subject"]}</small></a></li>' for m in (lessons[s] for s in cfg["lessons"]))
    questions = (
        f'<section class="lh-sec" id="questions" aria-labelledby="lh-q-h"><div class="lh-qhead"><h2 class="lh-h2" id="lh-q-h">❓ {E(T["questions_title"])}</h2>'
        f'<div class="lh-arrows"><button type="button" data-lh-scroll="-1" aria-label="{E(U["prev"])}">←</button><button type="button" data-lh-scroll="1" aria-label="{E(U["next"])}">→</button></div></div>'
        f'<ul class="lh-questions" id="lhQuestions" tabindex="0" aria-labelledby="lh-q-h">{qs}</ul></section>')
    return go + questions


def math_ladder(cfg: dict, st: Site, lang: str) -> str:
    _, _, prog = graph(st.site)
    tr = next(t for t in prog["tracks"] if t["id"] == "mathematics")
    U = UI[lang]
    return (STYLE + legend(lang) + ladder_html(tr, cfg, st, lang)
            + f'<p class="lh-small"><a href="{st.href(lang, "learn/roadmap/")}">🪜 {E(U["go_roadmap"])} →</a></p>\n')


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
        href = st.href(lang, "learn/roadmap/") + "#ladder-computer-science" if planned else st.href(lang, f"learn/{s}/")
        nodes.append(
            f'<a href="{href}" class="lh-node{" lh-planned" if planned else ""}" data-node="{s}" aria-label="{E(label)}">'
            f'<circle cx="{x}" cy="{y}" r="{38 if planned else 44}"/><text x="{x}" y="{y + 9}" class="lh-nico" text-anchor="middle">{SUBJECT_ICONS[s]}</text>'
            f'<text x="{x}" y="{y + (62 if not planned else 56)}" class="lh-nlab" text-anchor="middle">{E(N[s])}</text></a>')
    svg = (f'<svg class="lh-map" viewBox="0 0 600 520" role="group" aria-label="{E(C["title"])}">'
           f'<g class="lh-edges">{"".join(edges)}</g>{"".join(nodes)}</svg>')
    return (
        f'<section class="lh-sec lh-links" id="connections" aria-labelledby="lh-links-h"><h2 class="lh-h2" id="lh-links-h">🕸️ {E(C["title"])}</h2>'
        f'<div class="lh-mapwrap"><div>{svg}<p class="lh-mapinfo" id="lhMapInfo" aria-live="polite">{E(U["map_hint"])}</p>'
        f'<ul class="sr-only lh-srlist">{"".join(items)}</ul></div>'
        f'</div></section>')


def render_integrity(cfg: dict, lang: str, sources: str) -> str:
    T = cfg["strings"][lang]
    ev = "".join(f'<div data-evidence="{k}"><dt><span class="lh-eicon" aria-hidden="true">{EVIDENCE_ICONS[k]}</span>{E(T["evidence"][k][0])}</dt><dd>{E(T["evidence"][k][1])}</dd></div>' for k in cfg["evidence_types"])
    return (f'<section class="lh-sec lh-integrity" id="integrity" aria-labelledby="lh-int-h"><h2 class="lh-h2" id="lh-int-h">✅ {E(T["integrity_title"])}</h2>'
            f'<p class="lh-small">{E(T["integrity_lead"])}</p><dl class="lh-evidence">{ev}</dl>{sources}</section>')


def transform(page: str, cfg: dict, lessons: dict, st: Site, lang: str) -> str:
    T = cfg["strings"][lang]
    # A. Hero, B. Continue, C. Journeys, D. Foundations replace the old title block.
    # The old intro sentence about shared laboratories moves to the labs section.
    # The old intro sentence repeated the labs subtitle; it is dropped as redundant.
    page = region(page, "top", render_top(cfg, lessons, st, lang),
                  r'<p class="eyebrow" style="color:var\(--gold2\)">[^<]*</p>\n<h2 class="sec">[^<]*</h2><p class="sub">.*?</p>\n')
    # E. Subjects: proper heading, a lead, no "0 laboratories" counters.
    m = re.search(re.escape(H3) + r'([^<]*)</h3>\n(?=<div class="hub-subjects">)', page)
    subj_title = (m.group(1) if m else re.search(r'<h2 class="lh-h2" id="subjects">([^<]*)</h2>', page).group(1)).removeprefix("2. ")
    page = region(page, "subjects", f'<h2 class="lh-h2" id="subjects">2. {subj_title}</h2><p class="lh-small">{E(T["subjects_lead"])}</p>' + render_subjects_info(st, lang) + '\n',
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
    page = region(page, "labs", render_themes_parent(st, lang) + render_middle(cfg, lessons, st, lang) + render_links(cfg, st, lang)
                  + f'<h2 class="lh-h2" id="labs">{labs_title}</h2>\n',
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
.lh-big{font-size:2.6rem;line-height:1}
.lh-found summary small{color:var(--text-muted);font-size:.8rem;border:1px solid var(--border);border-radius:999px;padding:1px 10px}
.lh-note,.lh-small{font-size:.88rem;color:var(--text-muted);margin:8px 0}
.lh-h2{font-family:var(--font-display);color:var(--heading);font-size:clamp(1.4rem,3vw,2rem);margin:40px 0 12px;scroll-margin-top:130px}
.lh-h3{font-family:var(--font-display);color:var(--heading);font-size:1.15rem;margin:22px 0 8px}
.lh-continue{border:1px dashed var(--border);border-radius:18px;padding:10px 18px;margin:16px 0 0}
.lh-continue .lh-h2{margin:4px 0;font-size:1.1rem}
.lh-recent{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:6px 0}
.lh-recent a,.lh-pill{display:inline-flex;min-height:36px;align-items:center;padding:0 14px;border-radius:999px;border:1px solid var(--border);color:var(--text);text-decoration:none;font-size:.88rem;background:var(--surface-raised)}
.lh-link{background:none;border:0;padding:0;color:var(--link,var(--gold2));font:inherit;text-decoration:underline;cursor:pointer}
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
.lh-mapwrap{max-width:640px;margin:0 auto}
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
.lh-evidence div{text-align:left}
.lh-js .lh-reveal{transform:translateY(18px);transition:transform .6s ease}
.lh-js .lh-reveal.is-in{transform:none}
.hub-lab p{font-size:.95rem;line-height:1.45}.hub-lab h3{font-size:1.05rem!important}.hub-lab{transition:transform .18s ease,border-color .18s ease}.hub-lab:hover{transform:translateY(-3px);border-color:var(--gold2)}
.hub-subj{transition:transform .18s ease,border-color .18s ease}
.hub-subj:hover{transform:translateY(-4px);border-color:var(--gold2)}
.hub-subj>div[aria-hidden]{font-size:2.6rem!important}
.hub-subj>p:not(.meta){display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.lh-hero-text .lh-k{display:block;margin:0 0 10px}
.lh-sec{min-width:0;max-width:100%}.lh-questions,.lh-rail{max-width:100%;min-width:0}
.lh-little{background:linear-gradient(135deg,color-mix(in srgb,var(--gold2) 14%,var(--surface)),var(--surface));border:1px solid var(--border);border-radius:28px;padding:clamp(14px,3vw,28px)}
.lh-little .lh-h2{margin-top:0}
.lh-ltiles{list-style:none;padding:0;margin:6px 0 14px;display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:10px}
.lh-ltiles a{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;padding:14px 6px;border-radius:22px;background:var(--surface);border:2px solid var(--border);color:var(--text);text-decoration:none;transition:transform .18s ease,border-color .18s ease}
.lh-ltiles a:hover,.lh-ltiles a:focus-visible{transform:translateY(-4px) rotate(-2deg);border-color:var(--gold2)}
.lh-ltiles span{font-size:2.6rem;line-height:1}.lh-ltiles b{font-size:.88rem;color:var(--heading)}
.lh-page .lh-h1{margin-top:.4em}
.lh-go{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:22px 0 0}
.lh-go a{display:grid;grid-template-columns:auto 1fr;grid-template-rows:auto auto;column-gap:14px;align-items:center;padding:16px 18px;border-radius:22px;background:var(--surface);border:1px solid var(--border);color:var(--text);text-decoration:none;transition:transform .18s ease,border-color .18s ease}
.lh-go a:hover,.lh-go a:focus-visible{transform:translateY(-3px);border-color:var(--gold2)}
.lh-go span{grid-row:1/3;font-size:2.4rem}.lh-go b{color:var(--heading);font-size:1.1rem}.lh-go small{color:var(--text-muted)}
.lh-stages{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(300px,100%),1fr));gap:12px;align-items:start}
.lh-stagecol{background:var(--surface);border:1px solid var(--border);border-radius:20px;padding:12px 12px 4px;min-width:0}
.lh-stagehead{display:flex;flex-wrap:wrap;align-items:center;gap:6px;margin:0 0 8px;font-size:.92rem}.lh-stagehead b{color:var(--heading)}.lh-stagehead small{color:var(--text-muted)}
article.lh-found{display:flex;flex-direction:column;align-items:center;gap:6px;text-align:center;padding:16px 10px}
article.lh-found small{color:var(--text-muted);font-size:.8rem}article.lh-found b{color:var(--heading)}
article.lh-dom{padding:14px 16px}article.lh-dom h3,article.lh-pw h3{display:flex;align-items:center;gap:12px;margin:0 0 6px;font-family:var(--font-display);color:var(--heading);font-size:1.15rem}
article.lh-pw h3{padding:14px 18px 0}article.lh-pw h3 b{display:block}article.lh-pw h3 small{display:block;font-family:inherit;font-weight:400;font-size:.88rem;color:var(--text-muted)}
.lh-page .lh-doms{grid-template-columns:repeat(auto-fill,minmax(min(320px,100%),1fr))}
.lh-climb{list-style:none;padding:0;margin:18px 0 6px;position:relative;--p:0}
.lh-climb::before,.lh-climb::after{content:"";position:absolute;left:50%;top:0;width:6px;margin-left:-3px;border-radius:6px}
.lh-climb::before{bottom:0;background:var(--border)}
.lh-climb::after{height:calc(var(--p) * 100%);background:linear-gradient(var(--gold2),#3DA5D9);transition:height .15s linear}
.lh-rungrow{display:grid;grid-template-columns:1fr 96px 1fr;align-items:center;margin:0 0 clamp(26px,6vw,64px);position:relative;z-index:1}
.lh-journey{display:contents}
.lh-journey .lh-stone{grid-column:2;justify-self:center;display:grid;place-items:center;width:92px;height:92px;border-radius:50%;font-size:2.6rem;background:var(--surface);border:3px solid var(--border);transition:transform .4s ease,border-color .4s ease,box-shadow .4s ease}
.lh-rungrow.is-in .lh-stone{border-color:var(--gold2);transform:scale(1.08);box-shadow:0 0 0 8px color-mix(in srgb,var(--gold2) 20%,transparent)}
.lh-jbody{grid-column:3;grid-row:1;background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:16px 18px;scroll-margin-top:140px}
.lh-rungrow:nth-child(even) .lh-jbody{grid-column:1}
.lh-jbody h3{margin:2px 0 12px;font-family:var(--font-display);color:var(--heading);font-size:1.3rem}
.lh-num{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:50%;background:var(--action-bg);color:var(--action-text);font-size:.8rem;margin-right:6px}
.lh-srlist{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}.lh-jnext{margin-top:12px}
.lh-jmore{margin-top:10px}.lh-jmore summary{cursor:pointer;color:var(--text-muted);font-weight:700;min-height:36px;display:flex;align-items:center}
.lh-jmore p{margin:4px 0;color:var(--text-muted)}
.lh-doms{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));min-width:0;gap:12px;align-items:start}
.lh-dom,.lh-pw,.lh-track{background:var(--surface);border:1px solid var(--border);border-radius:22px}
.lh-dom summary{list-style:none;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:8px;text-align:center;padding:20px 10px;border-radius:22px;transition:transform .18s ease}
.lh-dom summary:hover{transform:translateY(-3px)}
.lh-dom summary::-webkit-details-marker,.lh-pw summary::-webkit-details-marker,.lh-rung summary::-webkit-details-marker{display:none}
.lh-dom summary b{color:var(--heading)}
.lh-dom[open]{grid-column:1/-1}.lh-dom[open] summary{flex-direction:row;justify-content:flex-start;text-align:left;gap:12px;padding-bottom:4px}
.lh-dq{font-weight:700;color:var(--heading)!important}
.lh-subj{display:flex;flex-wrap:wrap;gap:8px;font-size:1.5rem;margin:8px 0}
.lh-reflist{list-style:none;padding:0;margin:8px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(min(220px,100%),1fr));gap:8px}
.lh-reflist a{display:flex;gap:8px;align-items:center;min-height:44px;padding:6px 12px;border-radius:14px;background:var(--surface-raised);color:var(--text);text-decoration:none;font-size:.9rem}
.lh-reflist a:hover{outline:1px solid var(--gold2)}
.lh-ladders{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;align-items:start}
.lh-track{padding:6px 14px 12px}.lh-track .lh-h3{margin:10px 0 6px}
.lh-rung{border-top:1px solid var(--border)}
.lh-rung summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:8px;min-height:46px;font-size:.95rem}
.lh-rung summary b{color:var(--heading);flex:1}.lh-rung summary small{color:var(--text-muted);font-variant-numeric:tabular-nums}
.lh-items{list-style:none;margin:0 0 10px;padding:0 0 0 14px;border-left:3px solid var(--border)}
.lh-items li{position:relative;display:flex;gap:8px;align-items:baseline;padding:5px 0;font-size:.9rem;color:var(--text)}
.lh-items li::before{content:"";position:absolute;left:-21px;top:11px;width:11px;height:11px;border-radius:50%;background:var(--surface);border:2px dashed var(--border)}
.lh-items li.on::before{background:var(--gold2);border:2px solid var(--gold2)}
.lh-items li.plan{color:var(--text-muted)}
.lh-items a{color:var(--text);font-weight:700}
.lh-lv{flex:0 0 auto;font-size:.72rem;font-weight:800;border-radius:6px;padding:1px 6px;background:var(--surface-raised);color:var(--text-muted);font-variant-numeric:tabular-nums}
.lh-legend{display:flex;gap:16px;font-size:.85rem;color:var(--text-muted)}
.lh-legend span::before{content:"";display:inline-block;width:11px;height:11px;border-radius:50%;margin-right:6px;vertical-align:-1px;border:2px dashed var(--border)}
.lh-legend .on::before{background:var(--gold2);border:2px solid var(--gold2)}
.lh-pws{display:grid;grid-template-columns:minmax(0,1fr);gap:12px}.lh-pw,.lh-dom,.lh-track{min-width:0}
.lh-pw summary{list-style:none;cursor:pointer;display:flex;align-items:center;gap:14px;padding:14px 18px}
.lh-pw summary b{display:block;color:var(--heading);font-size:1.1rem}.lh-pw summary small{display:block;color:var(--text-muted);font-size:.88rem}
.lh-rail{list-style:none;margin:0;padding:6px 18px 18px;display:grid;grid-auto-flow:column;grid-auto-columns:minmax(120px,1fr);gap:8px;overflow-x:auto;position:relative}
.lh-rail li{position:relative;text-align:center}
.lh-rail li::before{content:"";position:absolute;top:22px;left:-50%;width:100%;height:3px;background:var(--border);z-index:0}
.lh-rail li:first-child::before{display:none}
.lh-rail a,.lh-rail li.gap{position:relative;z-index:1;display:flex;flex-direction:column;align-items:center;gap:6px;color:var(--text);text-decoration:none;font-size:.86rem;padding:0 4px}
.lh-dot{display:grid;place-items:center;width:44px;height:44px;border-radius:50%;background:var(--surface);border:3px solid var(--gold2);font-weight:800;color:var(--heading);transition:transform .2s ease}
.lh-rail a:hover .lh-dot{transform:scale(1.12)}
.lh-rail li.gap .lh-dot{border-style:dashed;border-color:var(--border)}.lh-rail li.gap small{color:var(--text-muted)}
.lh-js .lh-pw[open] .lh-rail li{animation:lh-pop .5s ease both}
.lh-js .lh-pw[open] .lh-rail li:nth-child(2){animation-delay:.08s}.lh-js .lh-pw[open] .lh-rail li:nth-child(3){animation-delay:.16s}.lh-js .lh-pw[open] .lh-rail li:nth-child(4){animation-delay:.24s}.lh-js .lh-pw[open] .lh-rail li:nth-child(5){animation-delay:.32s}.lh-js .lh-pw[open] .lh-rail li:nth-child(6){animation-delay:.4s}.lh-js .lh-pw[open] .lh-rail li:nth-child(7){animation-delay:.48s}.lh-js .lh-pw[open] .lh-rail li:nth-child(8){animation-delay:.56s}
@keyframes lh-pop{from{transform:translateY(10px) scale(.9)}to{transform:none}}
.lh-hero a:focus-visible,.lh-sec a:focus-visible,.lh-dock a:focus-visible,.lh-continue a:focus-visible,.lh-link:focus-visible,.lh-sec summary:focus-visible,.lh-sec button:focus-visible,.lh-questions:focus-visible{outline:2px solid var(--gold2);outline-offset:3px}
html[data-theme="white"] .lh-btn-main,html[data-theme="white"] .lh-dock a.is-on{background:#0369A1}
html[data-theme="white"] .lh-eyebrow,html[data-theme="white"] .lh-status{color:#8A5A12}
@media(max-width:1000px){.lh-founds{grid-template-columns:repeat(3,minmax(0,1fr))}.lh-doms{grid-template-columns:repeat(4,minmax(0,1fr))}.lh-ladders{grid-template-columns:1fr}.lh-mapwrap{grid-template-columns:1fr}.lh-steps ol{grid-template-columns:repeat(4,minmax(0,1fr));row-gap:14px}.lh-steps ol::before{display:none}}
@media(max-width:700px){.lh-stages,.lh-go{grid-template-columns:1fr}.lh-ltiles{grid-template-columns:repeat(3,minmax(0,1fr))}.lh-hero{grid-template-columns:1fr}.lh-orbit{width:min(80%,300px);order:-1}.lh-ctas .lh-btn{flex:1 1 100%;justify-content:center}
 .lh-founds,.lh-doms{grid-template-columns:repeat(2,minmax(0,1fr))}
 .lh-climb::before,.lh-climb::after{left:34px}
 .lh-rungrow{grid-template-columns:68px 1fr;gap:10px}.lh-journey .lh-stone{grid-column:1;width:64px;height:64px;font-size:1.9rem;align-self:start}
 .lh-jbody,.lh-rungrow:nth-child(even) .lh-jbody{grid-column:2}.lh-jbody .lh-btn{width:100%;justify-content:center}
 .lh-nlab{font-size:24px}.lh-nico{font-size:40px}
 .hub-subjects{grid-template-columns:repeat(2,minmax(0,1fr))!important;gap:10px!important}.hub-subj{padding:14px!important}.hub-subj>p:not(.meta){display:none}.hub-subj h3{font-size:1.05rem}.hub-subj .meta{font-size:.78rem}}

.lh-stepbadge{display:inline-block;background:var(--step,#2563EB);color:#fff;font-weight:800;font-size:.72rem;letter-spacing:.08em;border-radius:4px 14px 14px 4px;padding:4px 12px 4px 8px;clip-path:polygon(0 0,100% 0,92% 50%,100% 100%,0 100%)}
.lh-jbody{border-top:6px solid var(--step,#2563EB);background:linear-gradient(135deg,color-mix(in srgb,var(--step,#2563EB) 12%,var(--surface)),var(--surface))}
.lh-rungrow .lh-stone{border-color:var(--step,#2563EB)}
.lh-info{position:relative;width:min(100%,640px);aspect-ratio:1;margin:18px auto 8px}
.lh-info-ring{position:absolute;inset:11%;border-radius:50%;border:3px dashed var(--border)}
.lh-info-center{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:27%;aspect-ratio:1;border-radius:50%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;background:radial-gradient(circle at 35% 30%,var(--surface-raised),var(--surface));border:3px solid var(--gold2);box-shadow:0 10px 34px rgba(0,0,0,.2);text-align:center}
.lh-info-center span{font-size:clamp(2rem,7vw,3.4rem);line-height:1}.lh-info-center b{color:var(--heading)}
.lh-snode{position:absolute;left:50%;top:50%;width:23%;aspect-ratio:1;transform:translate(-50%,-50%) rotate(var(--a)) translateY(-162%) rotate(calc(-1*var(--a)));display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;text-align:center;border-radius:50%;background:color-mix(in srgb,var(--c) 16%,var(--surface));border:3px solid var(--c);color:var(--text);text-decoration:none;padding:4px;box-sizing:border-box;transition:transform .18s ease}
.lh-snode:hover,.lh-snode:focus-visible{outline:2px solid var(--c);outline-offset:3px}
.lh-sico{font-size:clamp(1.3rem,4.5vw,2.2rem);line-height:1}.lh-snode b{font-size:clamp(.62rem,1.9vw,.92rem);color:var(--heading);line-height:1.15}.lh-snode small{font-size:.62rem;color:var(--text-muted)}
.n0{--a:0deg}.n1{--a:40deg}.n2{--a:80deg}.n3{--a:120deg}.n4{--a:160deg}.n5{--a:200deg}.n6{--a:240deg}.n7{--a:280deg}.n8{--a:320deg}
.lh-csgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(320px,100%),1fr));gap:14px;align-items:start}
.lh-cscard{background:var(--surface);border:1px solid var(--border);border-radius:22px;padding:16px}
.lh-cstopics{list-style:none;padding:0;margin:10px 0 0;display:grid;gap:6px}
.lh-cstopics li{display:flex;justify-content:space-between;gap:10px;align-items:baseline;background:var(--surface-raised);border-radius:12px;padding:8px 12px;font-size:.9rem;color:var(--text)}
.lh-cstopics code{color:var(--text-muted);font-size:.75rem;white-space:nowrap}
@media(max-width:560px){.lh-info{width:100%}.lh-snode{width:26%}.lh-snode b{font-size:.58rem}.lh-info-center b{font-size:.8rem}}

/* Final hub hierarchy: two primary blocks, compact supporting sections */
.lh-dock{border:1px solid var(--border);border-radius:999px;padding:0 10px;margin-bottom:18px}
.lh-dock ul{justify-content:center}.lh-dock a{border-color:transparent;background:transparent}
.lh-hero{grid-template-columns:minmax(0,1fr) auto;border:1px solid var(--border);border-radius:28px;padding:clamp(20px,4vw,38px);background:linear-gradient(135deg,color-mix(in srgb,var(--gold2) 13%,var(--surface)),var(--surface) 58%)}
.lh-h1{font-size:clamp(2rem,4.6vw,3.25rem)}.lh-hero-text .lh-k{text-transform:none;letter-spacing:0;font-size:.92rem;font-weight:500;line-height:1.55}.lh-lead{margin-bottom:8px}.lh-hero-mark{font-size:clamp(4rem,10vw,7rem);line-height:1;filter:drop-shadow(0 14px 24px rgba(0,0,0,.18))}
.lh-sec{border:1px solid var(--border);border-radius:28px;background:var(--surface);padding:clamp(16px,3vw,30px);margin:18px 0}
.lh-sec .lh-h2{margin-top:0}.lh-continue{margin-top:18px}
#journeys,#subjects{box-shadow:0 18px 50px rgba(0,0,0,.10)}
.lh-doms{grid-template-columns:repeat(auto-fit,minmax(min(230px,100%),1fr))}
article.lh-dom{display:flex;flex-direction:column;gap:4px;padding:18px}article.lh-dom .lh-btn{margin-top:auto;justify-content:center;min-height:42px}
.lh-duo{display:grid;grid-template-columns:1.15fr .85fr;gap:18px}.lh-duo .lh-sec{margin:0}
.lh-duo .lh-obj{grid-template-columns:1fr}.lh-go{margin:18px 0}
.hub-filters{display:grid!important;grid-template-columns:minmax(220px,2fr) repeat(3,minmax(130px,1fr)) auto;gap:10px;align-items:end;padding:16px;border:1px solid var(--border);border-radius:22px;background:var(--surface-raised)}
.hub-filters label{display:grid;gap:6px;font-weight:700;color:var(--heading);font-size:.88rem}
.hub-filters input,.hub-filters select{min-height:46px;border:1px solid var(--border);border-radius:14px;padding:0 14px;background:var(--surface);color:var(--text);font:inherit}
.hub-reset{min-height:46px;border-radius:999px;padding:0 18px}
.hub-labs,.hub-res{display:grid!important;grid-template-columns:repeat(auto-fit,minmax(min(280px,100%),1fr));gap:14px}
.hub-lab{border:1px solid var(--border);border-radius:22px;padding:18px;background:var(--surface)}
.lh-evidence{grid-template-columns:repeat(auto-fit,minmax(min(210px,100%),1fr))}
@media(max-width:900px){.hub-filters{grid-template-columns:1fr 1fr}.lh-duo{grid-template-columns:1fr}}
@media(max-width:640px){.lh-hero{grid-template-columns:1fr}.lh-hero-mark{order:-1;font-size:4rem}.lh-dock{border-radius:22px}.lh-dock ul{justify-content:flex-start}.hub-filters{grid-template-columns:1fr}.lh-sec{border-radius:22px;padding:16px}}
@media(prefers-reduced-motion:reduce){.lh-spin,.lh-planet span{animation:none}.lh-js .lh-reveal{transform:none;transition:none}.lh-btn,.lh-ltiles a,.lh-questions a,.hub-subj,.lh-stone,.lh-steps li span,.lh-dom summary,.lh-climb::after{transition:none}.lh-js .lh-pw[open] .lh-rail li{animation:none}.lh-questions{scroll-behavior:auto}}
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
/* Deep links: #journey-x, #domain-x, #foundation-x and pathways open their card */
function fromHash(){var id=decodeURIComponent(location.hash.slice(1));if(!id)return;var el=D.getElementById(id);if(!el)return;
  var d=el.tagName==='DETAILS'?el:el.querySelector('details');if(d)d.open=true;}
fromHash();window.addEventListener('hashchange',fromHash);
/* The climb: the line fills as you scroll and each stage lights up when reached */
var climb=D.getElementById('lhClimb');
if(climb){var rows=[].slice.call(climb.children),tick=false;
  function paint(){tick=false;var r=climb.getBoundingClientRect(),vh=window.innerHeight||1,p=(vh*0.6-r.top)/Math.max(r.height,1);p=Math.max(0,Math.min(1,p));
    climb.style.setProperty('--p',p.toFixed(3));rows.forEach(function(li){var b=li.getBoundingClientRect();li.classList.toggle('is-in',b.top+b.height/2<vh*0.6);});}
  if(reduce){climb.style.setProperty('--p','1');rows.forEach(function(li){li.classList.add('is-in');});}
  else{window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(paint);}},{passive:true});window.addEventListener('resize',paint);paint();}}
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
  var rv=[].slice.call(D.querySelectorAll('.lh-sec,.hub-subjects,.lh-steps'));
  if(!reduce){rv.forEach(function(el){el.classList.add('lh-reveal');});}
  var io2=new IntersectionObserver(function(es){es.forEach(function(en){if(!en.isIntersecting)return;en.target.classList.add('is-in');io2.unobserve(en.target);
    if(en.target.classList.contains('lh-steps')){[].slice.call(en.target.querySelectorAll('li')).forEach(function(li,i){setTimeout(function(){li.classList.add('is-lit');},reduce?0:i*180);});}});},{threshold:0.12});
  rv.forEach(function(el){io2.observe(el);});
}else{D.querySelectorAll('.lh-steps li').forEach(function(li){li.classList.add('is-lit');});}
})();
</script>"""




CS_COPY = {"en": ("Computer Science", "From machines that follow instructions to AI and space robots — a framework of chapters and topics, detailed lessons coming next.", "chapters", "topics", "framework — detailed content coming"),
 "vi": ("Khoa học máy tính", "Từ máy làm theo chỉ dẫn tới AI và robot khám phá vũ trụ — khung chương và chủ đề, nội dung chi tiết sẽ bổ sung sau.", "chương", "chủ đề", "khung — nội dung chi tiết sắp tới"),
 "fr": ("Informatique", "Des machines qui suivent des instructions à l’IA et aux robots spatiaux — un cadre de chapitres et de sujets, le contenu détaillé arrive ensuite.", "chapitres", "sujets", "cadre — contenu détaillé à venir")}


def cs_registry() -> dict:
    prog = json.loads((ROOT / "publishing" / "learn" / "progressions.v1.json").read_text(encoding="utf-8"))
    tr = next(t for t in prog["tracks"] if t["id"] == "computer-science")
    chapters, n = [], 0
    for ci, sg in enumerate(tr["stages"]):
        topics = []
        for it in sg["items"]:
            n += 1
            topics.append({"id": f"CE-CS-{n:06d}", "code": f"{ci:02d}.{len(topics)+1:02d}",
                           "title": it["title"], "level": it["level"], "status": "planned"})
        chapters.append({"chapter": ci, "journey": sg["journey"], "levels": sg["levels"], "topics": topics})
    return {"discipline_id": "COMPUTER_SCIENCE", "slug": "computer-science", "status": "framework",
            "chapters": chapters, "topic_count": n}


def render_cs_main(cfg: dict, st: Site, lang: str) -> str:
    title, lead, chw, tow, planned = CS_COPY[lang]
    reg, T = cs_registry(), cfg["strings"][lang]
    cards = []
    for ch in reg["chapters"]:
        pills = "".join(f'<li><span>{E(t["title"][lang])}</span><code>{t["code"]} · {t["level"]}</code></li>' for t in ch["topics"])
        cards.append(f'<article class="lh-cscard"><p class="lh-meta"><span class="lh-stepbadge">{ch["chapter"]:02d}</span>'
                     f'{E(T["journey"][ch["journey"]]["title"])} · {"–".join(ch["levels"])}</p><ul class="lh-cstopics">{pills}</ul></article>')
    return (f'<main data-ce-kind="subject" class="lh-page">{STYLE}<section class="block"><div class="wrap">'
            f'<p><a href="{st.href(lang, "learn/")}#explore-subjects">← {E(UI[lang]["d_subjects"])}</a></p>'
            f'<h1 class="lh-h1">💻 {E(title)}</h1><p class="lh-lead">{E(lead)}</p>'
            f'<p class="lh-small">{len(reg["chapters"])} {chw} · {reg["topic_count"]} {tow} · {E(planned)}</p>'
            f'<div class="lh-csgrid">{"".join(cards)}</div></div></section></main>')



# --- Standalone Learning Hub (supplied 2026-12-16) replaces Learn body ---
STANDALONE_I18N = {
 "vi": {
  "Learning Journeys (Lộ trình phát triển)":"Hành trình học tập","Explore Subjects (Khám phá môn học)":"Khám phá môn học",
  "01 · Developmental Harmony (Chiều giai đoạn phát triển)":"01 · Giai đoạn phát triển","02 · Independent Knowledge Worlds (Khám phá theo môn học)":"02 · Thế giới tri thức theo môn",
  "Select any stage in the stepped journey or the 6-step table below to inspect its developmental purpose, recommended subjects, and cross-highlight matching disciplines in":"Chọn một giai đoạn trong hành trình hoặc bảng 6 bước để xem mục đích, môn học gợi ý và làm nổi bật các môn tương ứng trong",
  "Age is guidance, never a lock · L0–L7 depth remains independent":"Tuổi là gợi ý, không phải giới hạn · Độ sâu L0–L7 độc lập",
  "Stepped Developmental Flow (Click any step)":"Hành trình từng bước (chạm để chọn)","Selected:":"Đã chọn:",
  "Stage-by-Stage Subject Harmony Table (STEP 01 – STEP 06)":"Bảng môn học theo giai đoạn (BƯỚC 01 – 06)","Click a row or subject chip to inspect":"Chạm hàng hoặc thẻ môn để xem",
  "Step &amp; Age":"Bước & tuổi","Stage &amp; Code":"Giai đoạn & mã","Educational Purpose &amp; Entry Approach":"Mục đích & cách bắt đầu","Recommended Subjects":"Môn gợi ý",
  "Each circle in the hub-and-spoke tree represents an independent learning world—including":"Mỗi vòng tròn là một thế giới học tập độc lập, trong đó có",
  "Hover or tap a circle for an introduction; double-click it to open its learning pathway.":"Di chuột hoặc chạm vào vòng tròn để xem giới thiệu; kích đúp để mở lộ trình môn học.",
  "Show All Subjects Equally":"Hiện mọi môn như nhau","Interactive Subject Tree (9 Nodes)":"Cây môn học tương tác (9 nút)","Highlighting:":"Đang nổi bật:",
  "Quick Jump to Any Subject Circle":"Chuyển nhanh tới môn học","Discover the World":"Khám phá thế giới","Build Thinking":"Hình thành tư duy",
  "Understand the World":"Hiểu thế giới","Explore Science":"Khám phá khoa học","Design & Innovate":"Thiết kế & sáng tạo","Research & Contribute":"Nghiên cứu & đóng góp",
  "Observe, recognize and name":"Quan sát, nhận biết và gọi tên","Recognize patterns, relationships and sequences":"Nhận ra quy luật, quan hệ và trình tự",
  "Build connected concepts and explanatory models":"Xây khái niệm liên kết và mô hình giải thích","Understand disciplines, scientific methods and evidence":"Hiểu ngành học, phương pháp khoa học và bằng chứng",
  "Apply knowledge, build models and develop projects":"Ứng dụng tri thức, xây mô hình và làm dự án","Develop expertise, conduct research and contribute":"Phát triển chuyên môn, nghiên cứu và đóng góp",
  "Languages & Concepts":"Ngôn ngữ & khái niệm","Mathematics":"Toán học","Biology":"Sinh học","Geography":"Địa lý","Astronomy":"Thiên văn học","Physics":"Vật lý","Chemistry":"Hóa học","Computer Science":"Khoa học máy tính","All Disciplines":"Mọi môn học",
  "Showing all 9 subject circles equally":"Đang hiện cả 9 môn như nhau","Exploring":"Đang khám phá","Open":"Mở","STEP":"BƯỚC",
  "Tap, listen and play with a parent—no reading needed. Start from concrete objects, colours, shapes, animals, and counting 1–10.":"Chạm, nghe và chơi cùng bố mẹ, chưa cần biết đọc. Bắt đầu từ đồ vật quen thuộc, màu sắc, hình dạng, con vật và đếm từ 1 đến 10.",
  "Guided play, visual pattern spotting, spatial comparisons, and short parent-supported or early-reader explorations.":"Chơi có hướng dẫn, tìm quy luật bằng hình ảnh, so sánh vị trí và kích thước, đọc những bài khám phá ngắn cùng bố mẹ hoặc tự đọc.",
  "Start from a 'Why / How' question, visual explanation, or interactive simulation, then connect concepts across subjects.":"Bắt đầu từ một câu hỏi ‘Vì sao / Như thế nào’, một hình minh họa hoặc một mô phỏng tương tác, rồi nối các khái niệm giữa các môn.",
  "Enter through a discipline knowledge tree or laboratory—test hypotheses, vary parameters, and inspect evidence.":"Bắt đầu từ cây kiến thức của môn học hoặc phòng thí nghiệm: kiểm tra giả thuyết, thay đổi thông số và xem xét bằng chứng.",
  "Combine concepts across disciplines into computational simulations, prototypes, structured problem sets, and projects.":"Kết hợp khái niệm của nhiều môn trong mô phỏng máy tính, mẫu thử, bài tập có hệ thống và dự án.",
  "Enter advanced knowledge nodes directly, examine formal models, open scientific questions, and contribute original work.":"Vào thẳng các chủ đề nâng cao, xem xét mô hình lý thuyết và câu hỏi khoa học còn bỏ ngỏ, rồi đóng góp công trình của mình.",
  '"LANGUAGES"':'"NGÔN NGỮ"','"& Concepts"':'"& khái niệm"',
  '"MATHEMATICS"':'"TOÁN HỌC"','"Numbers & Logic"':'"Số & logic"',
  '"BIOLOGY"':'"SINH HỌC"','"Living Systems"':'"Thế giới sống"',
  '"GEOGRAPHY"':'"ĐỊA LÝ"','"Earth & Space"':'"Trái Đất"',
  '"ASTRONOMY"':'"THIÊN VĂN"','"Cosmos & Orbits"':'"Vũ trụ & quỹ đạo"',
  '"PHYSICS"':'"VẬT LÝ"','"Motion & Energy"':'"Lực & năng lượng"',
  '"CHEMISTRY"':'"HÓA HỌC"','"Matter & Atoms"':'"Chất & nguyên tử"',
  '"COMPUTER SCI"':'"TIN HỌC"','"Logic & Systems"':'"Logic & hệ thống"',
  ">LEARN</text>":">HỌC</text>",">SUBJECTS</text>":">CÁC MÔN</text>",
 },
 "fr": {
  "Learning Journeys (Lộ trình phát triển)":"Parcours d’apprentissage","Explore Subjects (Khám phá môn học)":"Explorer les matières",
  "01 · Developmental Harmony (Chiều giai đoạn phát triển)":"01 · Étapes de développement","02 · Independent Knowledge Worlds (Khám phá theo môn học)":"02 · Mondes de savoir par matière",
  "Select any stage in the stepped journey or the 6-step table below to inspect its developmental purpose, recommended subjects, and cross-highlight matching disciplines in":"Choisissez une étape du parcours ou du tableau en 6 étapes pour voir son objectif, les matières conseillées et les mettre en évidence dans",
  "Age is guidance, never a lock · L0–L7 depth remains independent":"L’âge guide, il ne limite pas · La profondeur L0–L7 reste indépendante",
  "Stepped Developmental Flow (Click any step)":"Parcours en étapes (touchez pour choisir)","Selected:":"Choisi :",
  "Stage-by-Stage Subject Harmony Table (STEP 01 – STEP 06)":"Tableau des matières par étape (ÉTAPES 01–06)","Click a row or subject chip to inspect":"Touchez une ligne ou une matière",
  "Step &amp; Age":"Étape et âge","Stage &amp; Code":"Étape et code","Educational Purpose &amp; Entry Approach":"Objectif et entrée","Recommended Subjects":"Matières conseillées",
  "Each circle in the hub-and-spoke tree represents an independent learning world—including":"Chaque cercle est un monde d’apprentissage indépendant, y compris",
  "Hover or tap a circle for an introduction; double-click it to open its learning pathway.":"Survolez ou touchez un cercle pour sa présentation ; double-cliquez pour ouvrir son parcours.",
  "Show All Subjects Equally":"Afficher toutes les matières","Interactive Subject Tree (9 Nodes)":"Arbre interactif des matières (9 nœuds)","Highlighting:":"En évidence :",
  "Quick Jump to Any Subject Circle":"Accès rapide aux matières","Discover the World":"Découvrir le monde","Build Thinking":"Construire la pensée",
  "Understand the World":"Comprendre le monde","Explore Science":"Explorer les sciences","Design & Innovate":"Concevoir et innover","Research & Contribute":"Rechercher et contribuer",
  "Observe, recognize and name":"Observer, reconnaître et nommer","Recognize patterns, relationships and sequences":"Reconnaître motifs, relations et suites",
  "Build connected concepts and explanatory models":"Relier les concepts et les modèles","Understand disciplines, scientific methods and evidence":"Comprendre disciplines, méthodes et preuves",
  "Apply knowledge, build models and develop projects":"Appliquer, modéliser et réaliser des projets","Develop expertise, conduct research and contribute":"Développer l’expertise, chercher et contribuer",
  "Languages & Concepts":"Langues et concepts","Mathematics":"Mathématiques","Biology":"Biologie","Geography":"Géographie","Astronomy":"Astronomie","Physics":"Physique","Chemistry":"Chimie","Computer Science":"Informatique","All Disciplines":"Toutes les matières",
  "Showing all 9 subject circles equally":"Les 9 matières sont affichées également","Exploring":"Exploration :","Open":"Ouvrir","STEP":"ÉTAPE",
  "Tap, listen and play with a parent—no reading needed. Start from concrete objects, colours, shapes, animals, and counting 1–10.":"Toucher, écouter et jouer avec un parent, sans savoir lire. Partir d’objets concrets, des couleurs, des formes, des animaux et du comptage de 1 à 10.",
  "Guided play, visual pattern spotting, spatial comparisons, and short parent-supported or early-reader explorations.":"Jeux guidés, repérage de motifs, comparaisons dans l’espace et courtes explorations à lire seul ou avec un parent.",
  "Start from a 'Why / How' question, visual explanation, or interactive simulation, then connect concepts across subjects.":"Partir d’une question « Pourquoi / Comment », d’une explication en images ou d’une simulation interactive, puis relier les notions entre les matières.",
  "Enter through a discipline knowledge tree or laboratory—test hypotheses, vary parameters, and inspect evidence.":"Commencer par l’arbre des connaissances d’une matière ou par un laboratoire : tester des hypothèses, faire varier des paramètres et examiner les preuves.",
  "Combine concepts across disciplines into computational simulations, prototypes, structured problem sets, and projects.":"Combiner les notions de plusieurs matières dans des simulations, des prototypes, des séries d’exercices et des projets.",
  "Enter advanced knowledge nodes directly, examine formal models, open scientific questions, and contribute original work.":"Accéder directement aux notions avancées, examiner des modèles formels et des questions scientifiques ouvertes, et apporter une contribution originale.",
  '"LANGUAGES"':'"LANGUES"','"& Concepts"':'"et concepts"',
  '"MATHEMATICS"':'"MATHS"','"Numbers & Logic"':'"Nombres et logique"',
  '"BIOLOGY"':'"BIOLOGIE"','"Living Systems"':'"Le vivant"',
  '"GEOGRAPHY"':'"GÉOGRAPHIE"','"Earth & Space"':'"La Terre"',
  '"ASTRONOMY"':'"ASTRONOMIE"','"Cosmos & Orbits"':'"Cosmos et orbites"',
  '"PHYSICS"':'"PHYSIQUE"','"Motion & Energy"':'"Forces et énergie"',
  '"CHEMISTRY"':'"CHIMIE"','"Matter & Atoms"':'"Matière et atomes"',
  '"COMPUTER SCI"':'"INFORMATIQUE"','"Logic & Systems"':'"Logique et systèmes"',
  ">LEARN</text>":">APPRENDRE</text>",">SUBJECTS</text>":">LES MATIÈRES</text>",
 },
}

def render_standalone_main(lang: str) -> str:
    src = (ROOT / "publishing" / "learn-hub-standalone.html").read_text(encoding="utf-8")
    style = re.search(r"<style>.*?</style>", src, re.S).group(0)
    main = re.search(r"<main\b.*?</main>", src, re.S).group(0)
    script = re.search(r"<script>\s*/\*\*.*?</script>", src, re.S).group(0)
    little = (
      '      {\n'
      '        id: "little", shortTitle: "LITTLE ONES", subTitle: "With a Parent",\n'
      '        fullName: "Little Ones + Parent", route: "/en/learn/little/", color: "#db2777",\n'
      '        badgeIcon: "🧸", angleDeg: -90,\n'
      '        summary: "Tap, listen and play with a parent: colours, shapes, animals, body, counting and first thinking games. No reading needed.",\n'
      '        bestEntry: "Start together with any of the 10 touch-and-listen games.",\n'
      '        stageGuidance: ["STAGE_01 (3–5)", "STAGE_02 (6–8)"], depthMeta: "L0–L2 · With a parent",\n'
      '        treeBranches: ["Recognize: colours, shapes, animals, body", "Count 1–10 and compare", "Think: more–less, position, what next"]\n'
      '      },\n')
    script = script.replace("    const RADIAL_SUBJECTS = [\n", "    const RADIAL_SUBJECTS = [\n" + little, 1)
    script = script.replace('subjectIds: ["languages", "math"]', 'subjectIds: ["little", "languages", "math"]', 1)
    script = re.sub(r"    // Download standalone HTML file.*?    // Redraw zigzag", "    // Redraw zigzag", script, flags=re.S)
    body = style + main + script
    # The supplied text showed readers a raw page address here.
    body = re.sub(r" structured systematically like <span[^>]*>/en/learn/math/</span>\.", ".", body)
    body = body.replace("/en/learn/", f"/{lang}/learn/").replace('href="/en/"', f'href="/{lang}/"')
    for a, b in sorted(STANDALONE_I18N.get(lang, {}).items(), key=lambda x: -len(x[0])):
        body = body.replace(a, b)
    if lang == "vi":
        body = body.replace("Little Ones + Parent", "Bé khám phá + bố mẹ").replace("LITTLE ONES", "BÉ KHÁM PHÁ").replace("With a Parent", "Cùng bố mẹ")
    if lang == "fr":
        body = body.replace("Little Ones + Parent", "Petits explorateurs + parent").replace("LITTLE ONES", "PETITS").replace("With a Parent", "Avec un parent")
    if lang == "en":
        body = body.replace("colours", "colors")  # scripts are skipped by the American spelling step
    theme_css = """<style>
    html[data-theme="dark"] .bg-white,html[data-theme="blue"] .bg-white{background:var(--surface)!important}
    html[data-theme="dark"] .bg-slate-50,html[data-theme="blue"] .bg-slate-50{background:var(--surface-raised)!important}
    html[data-theme="dark"] .text-slate-900,html[data-theme="blue"] .text-slate-900{color:var(--heading)!important}
    html[data-theme="dark"] .text-slate-600,html[data-theme="blue"] .text-slate-600,html[data-theme="dark"] .text-slate-500,html[data-theme="blue"] .text-slate-500{color:var(--text-muted)!important}
    html[data-theme="dark"] .text-slate-800,html[data-theme="blue"] .text-slate-800,html[data-theme="dark"] .text-slate-700,html[data-theme="blue"] .text-slate-700{color:var(--text)!important}
    html[data-theme="dark"] .bg-slate-100,html[data-theme="blue"] .bg-slate-100,html[data-theme="dark"] .bg-slate-100\\/90,html[data-theme="blue"] .bg-slate-100\\/90,html[data-theme="dark"] .bg-slate-50\\/60,html[data-theme="blue"] .bg-slate-50\\/60,html[data-theme="dark"] .bg-slate-50\\/70,html[data-theme="blue"] .bg-slate-50\\/70,html[data-theme="dark"] .bg-blue-50\\/80,html[data-theme="blue"] .bg-blue-50\\/80{background:var(--surface-raised)!important}
    html[data-theme="dark"] .border-slate-200,html[data-theme="blue"] .border-slate-200,html[data-theme="dark"] .border-slate-100,html[data-theme="blue"] .border-slate-100{border-color:var(--border)!important}
    </style>"""
    return '<main data-ce-kind="learn-hub-standalone">' + theme_css + body + "</main>"

LANG_COPY = {"en": ("Languages & Concepts", "Naming, meaning, symbols and clear concepts — a framework of chapters and topics, detailed lessons coming next.", "chapters", "topics", "framework — detailed content coming"),
 "vi": ("Ngôn ngữ & khái niệm", "Gọi tên, ý nghĩa, ký hiệu và khái niệm rõ ràng — khung chương và chủ đề, nội dung chi tiết sẽ bổ sung sau.", "chương", "chủ đề", "khung — nội dung chi tiết sắp tới"),
 "fr": ("Langues et concepts", "Nommer, signifier, symboliser et clarifier les concepts — un cadre de chapitres et de sujets, le contenu détaillé arrive ensuite.", "chapitres", "sujets", "cadre — contenu détaillé à venir")}

def track_registry(track_id: str, prefix: str, slug: str) -> dict:
    prog = json.loads((ROOT / "publishing" / "learn" / "progressions.v1.json").read_text(encoding="utf-8"))
    tr = next(t for t in prog["tracks"] if t["id"] == track_id)
    chapters, n = [], 0
    for ci, sg in enumerate(tr["stages"]):
        topics = []
        for it in sg["items"]:
            n += 1
            topics.append({"id": f"{prefix}-{n:06d}", "code": f"{ci:02d}.{len(topics)+1:02d}",
                           "title": it["title"], "level": it["level"], "status": "planned"})
        chapters.append({"chapter": ci, "journey": sg["journey"], "levels": sg["levels"], "topics": topics})
    return {"discipline_id": slug.upper().replace("-", "_"), "slug": slug, "status": "framework",
            "chapters": chapters, "topic_count": n}

def render_track_main(cfg: dict, st: Site, lang: str, slug: str, copy: tuple, reg: dict, icon: str) -> str:
    title, lead, chw, tow, planned = copy
    T = cfg["strings"][lang]
    cards = []
    for ch in reg["chapters"]:
        pills = "".join(f'<li><span>{E(t["title"][lang])}</span><code>{t["code"]} · {t["level"]}</code></li>' for t in ch["topics"])
        cards.append(f'<article class="lh-cscard"><p class="lh-meta"><span class="lh-stepbadge">{ch["chapter"]:02d}</span>'
                     f'{E(T["journey"][ch["journey"]]["title"])} · {"–".join(ch["levels"])}</p><ul class="lh-cstopics">{pills}</ul></article>')
    return (f'<main data-ce-kind="subject" class="lh-page">{STYLE}<section class="block"><div class="wrap">'
            f'<p><a href="{st.href(lang, "learn/")}#explore-subjects">← {E(UI[lang]["d_subjects"])}</a></p>'
            f'<h1 class="lh-h1">{icon} {E(title)}</h1><p class="lh-lead">{E(lead)}</p>'
            f'<p class="lh-small">{len(reg["chapters"])} {chw} · {reg["topic_count"]} {tow} · {E(planned)}</p>'
            f'<div class="lh-csgrid">{"".join(cards)}</div></div></section></main>')


def load_config(path: Path) -> dict:
    cfg = json.loads(path.read_text(encoding="utf-8"))
    assert cfg["schema_version"] == 1
    ids = [j["id"] for j in cfg["journeys"]] + [f["id"] for f in cfg["foundations"]]
    assert len(ids) == len(set(ids)), "duplicate journey or foundation id"
    assert len(cfg["journeys"]) == 6 and len(cfg["foundations"]) == 5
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
    arch_out = site / "learn" / "learning-architecture.v1.json"
    arch_out.parent.mkdir(parents=True, exist_ok=True)
    arch_out.write_text(json.dumps(_STAGES, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (site / "learn" / "computer-science-registry.json").write_text(
        json.dumps(cs_registry(), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    (site / "learn" / "languages-registry.json").write_text(
        json.dumps(track_registry("language", "CE-LANG", "languages"), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import publish_little_explorers as lx
    for lang in LANGS:
        lessons = {s: lesson_meta(site, lang, s) for s in cfg["lessons"]}
        U = UI[lang]
        for slug, title, desc, main in (
                ("roadmap", U["go_roadmap"], U["ladders_lead"], lambda: render_roadmap_main(cfg, lessons, st, lang)),
                ("explore", U["explore_title"], U["explore_lead"], lambda: render_explore_main(cfg, st, lang))):
            out = site / lang / "learn" / slug / "index.html"
            out.parent.mkdir(parents=True, exist_ok=True)
            html_ = lx.shell(site, lang, slug, title, desc, main())
            if not out.exists() or out.read_text(encoding="utf-8") != html_:
                out.write_text(html_, encoding="utf-8")
            done.append(out)
        cs_out = site / lang / "learn" / "computer-science" / "index.html"
        cs_out.parent.mkdir(parents=True, exist_ok=True)
        cs_html = lx.shell(site, lang, "computer-science", CS_COPY[lang][0], CS_COPY[lang][1], render_cs_main(cfg, st, lang))
        if not cs_out.exists() or cs_out.read_text(encoding="utf-8") != cs_html:
            cs_out.write_text(cs_html, encoding="utf-8")
        done.append(cs_out)
        lang_out = site / lang / "learn" / "languages" / "index.html"
        lang_out.parent.mkdir(parents=True, exist_ok=True)
        lang_html = lx.shell(site, lang, "languages", LANG_COPY[lang][0], LANG_COPY[lang][1],
                             render_track_main(cfg, st, lang, "languages", LANG_COPY[lang],
                                               track_registry("language", "CE-LANG", "languages"), "💬"))
        if not lang_out.exists() or lang_out.read_text(encoding="utf-8") != lang_html:
            lang_out.write_text(lang_html, encoding="utf-8")
        done.append(lang_out)
        mp = site / lang / "learn" / "math" / "index.html"
        mpage = mp.read_text(encoding="utf-8")
        mnew = region(mpage, "mathladder", math_ladder(cfg, st, lang), r'(?=<div class="cehub-filters math-filters")')
        if mnew != mpage:
            mp.write_text(mnew, encoding="utf-8")
        path = site / lang / "learn" / "index.html"
        page = path.read_text(encoding="utf-8")
        tw = site / "learn" / "tailwind-3.4.17.js"
        tw.write_bytes((ROOT / "publishing" / "learn" / "tailwind-3.4.17.js").read_bytes())
        if "tailwind-3.4.17.js" not in page:
            page = page.replace("</head>", '<script src="/learn/tailwind-3.4.17.js"></script></head>', 1)
        new = re.sub(r"<main\b.*</main>", lambda _m: render_standalone_main(lang), page, count=1, flags=re.S)
        new = re.sub(r"<script>(?:(?!</script>).)*hubQ(?:(?!</script>).)*</script>", "", new, flags=re.S)
        assert 'id="learning-journeys"' in new and 'id="explore-subjects"' in new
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

