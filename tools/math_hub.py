# -*- coding: utf-8 -*-
"""Mathematics knowledge-tree hub V2.5 (2026-12-15).

Layout follows the shared hub shell: hero -> popular -> search & filters
on top -> chapter panels (tree) -> pathways. Topic rows open a detail
panel: published topics link to their real article; framework topics show
the honest status and the standard article structure that will be filled
in topic by topic. Featured sample lessons from the V2.5 file keep their
origin/formula/example/quiz; Pythagoras keeps its interactive a/b lab.
"""
import html as _h
import json as _json

from hub_shell import CSS as _HUB_CSS, NORM_JS as _NORM_JS, CHAPTER_CSS as _CHAP_CSS, chapter_card_html as _chapter_card

UI = {
 "vi": {"eyebrow": "Cây Tri Thức Toán Học · V2.5 — Liên ngành & Thực hành",
  "h1": "Toán học",
  "lead": "Toán học là ngôn ngữ định lượng và công cụ mô hình hóa xuyên suốt mọi khoa học. Mười ba nhánh chuyên đề từ lịch sử và bản chất của toán học tới biên giới những điều chưa biết — mỗi chủ đề sẽ được đi vào chi tiết dần: nguyên nhân ra đời, kiến thức, ví dụ và quiz thực hành.",
  "popular": "Bắt đầu từ", "search": "Tìm chủ đề", "ph": "Ví dụ: Pythagoras, xác suất, 05.09…",
  "chapter": "Chương", "all_ch": "Tất cả chương", "status": "Trạng thái",
  "all_st": "Mọi trạng thái", "published": "Đã có bài", "framework": "Khung chờ viết chi tiết",
  "featured": "Bài mẫu + Quiz", "reset": "Đặt lại", "topics": "chủ đề", "chapters": "chương",
  "expand": "Mở tất cả", "collapse": "Thu gọn",
  "detail_h": "Chi tiết chủ đề", "open_article": "Mở bài viết", "related": "Liên ngành",
  "frame_note": "Chủ đề này đang ở dạng khung trong cây V2.5. Bài chi tiết sẽ được bổ sung theo chuẩn: I. Nguyên nhân ra đời · II. Kiến thức chi tiết · III. Ví dụ giải từng bước · IV. Quiz thực hành — cập nhật một record registry, không sửa cây.",
  "origin": "I. Nguyên nhân ra đời", "core": "II. Kiến thức cốt lõi", "example": "III. Ví dụ mẫu",
  "quiz": "IV. Quiz thực hành", "check": "Kiểm tra đáp án", "next_q": "Câu tiếp theo",
  "lab": "Khám phá thông số: đổi hai cạnh góc vuông a, b",
  "paths_h": "Toán học đi vào các môn khác",
  "empty": "Không tìm thấy chủ đề phù hợp.",
  "count_note": "Số đếm thật từ registry: chương/chủ đề/bài đã viết. Chủ đề khung được ghi rõ, không giả vờ đã có bài sâu."},
 "en": {"eyebrow": "Mathematics Knowledge Tree · V2.5 — Interdisciplinary & Hands-on",
  "h1": "Mathematics",
  "lead": "Mathematics is the quantitative language and modelling tool running through every science. Thirteen branches from the history and nature of mathematics to the frontier of the unknown — each topic will be filled in step by step: why it arose, the knowledge, a worked example and a practice quiz.",
  "popular": "Start with", "search": "Search topics", "ph": "E.g. Pythagoras, probability, 05.09…",
  "chapter": "Chapter", "all_ch": "All chapters", "status": "Status",
  "all_st": "All statuses", "published": "Article published", "framework": "Framework, detail to come",
  "featured": "Sample lesson + Quiz", "reset": "Reset", "topics": "topics", "chapters": "chapters",
  "expand": "Expand all", "collapse": "Collapse",
  "detail_h": "Topic detail", "open_article": "Open article", "related": "Interdisciplinary",
  "frame_note": "This topic is a framework node in the V2.5 tree. Its detailed article will follow the standard: I. Why it arose · II. Core knowledge · III. Worked example · IV. Practice quiz — one registry record updated, the tree unchanged.",
  "origin": "I. Why it arose", "core": "II. Core knowledge", "example": "III. Worked example",
  "quiz": "IV. Practice quiz", "check": "Check answer", "next_q": "Next question",
  "lab": "Explore the parameters: change the two legs a, b",
  "paths_h": "Mathematics into other subjects",
  "empty": "No matching topic found.",
  "count_note": "Counts of chapters, topics, and published articles. Topics that only have an outline are labeled as such."},
 "fr": {"eyebrow": "Arbre de connaissances mathématiques · V2.5 — Interdisciplinaire et pratique",
  "h1": "Mathématiques",
  "lead": "Les mathématiques sont le langage quantitatif et l'outil de modélisation qui traversent toutes les sciences. Treize branches, de l'histoire et de la nature des mathématiques à la frontière de l'inconnu — chaque sujet sera détaillé pas à pas : origine, connaissances, exemple résolu et quiz pratique.",
  "popular": "Commencer par", "search": "Rechercher un sujet", "ph": "Ex. Pythagore, probabilité, 05.09…",
  "chapter": "Chapitre", "all_ch": "Tous les chapitres", "status": "État",
  "all_st": "Tous les états", "published": "Article publié", "framework": "Cadre, détail à venir",
  "featured": "Leçon modèle + Quiz", "reset": "Réinitialiser", "topics": "sujets", "chapters": "chapitres",
  "expand": "Tout ouvrir", "collapse": "Réduire",
  "detail_h": "Détail du sujet", "open_article": "Ouvrir l'article", "related": "Interdisciplinaire",
  "frame_note": "Ce sujet est un nœud-cadre de l'arbre V2.5. Son article détaillé suivra le standard : I. Origine · II. Connaissances · III. Exemple résolu · IV. Quiz pratique — un enregistrement du registre mis à jour, l'arbre inchangé.",
  "origin": "I. Origine", "core": "II. Connaissances essentielles", "example": "III. Exemple résolu",
  "quiz": "IV. Quiz pratique", "check": "Vérifier", "next_q": "Question suivante",
  "lab": "Explorer les paramètres : change les deux côtés a, b",
  "paths_h": "Les mathématiques vers les autres matières",
  "empty": "Aucun sujet correspondant.",
  "count_note": "Comptes réels du registre : chapitres/sujets/articles publiés. Les sujets-cadres sont étiquetés honnêtement."},
}

# Featured sample lessons from the V2.5 file, VI original + EN/FR equivalents.
FEATURED = {
 "00.01": {
  "vi": {"origin": "Toán học ra đời từ những nhu cầu sống còn: đếm số lượng vật phẩm, chia đều tài nguyên, đo đạc ruộng đất sau mùa lũ, canh lịch nông nghiệp và tính toán trao đổi.",
   "formula": "Nhu cầu thực tiễn → Quan sát & Đo lường → Khái niệm trừu tượng → Mô hình hóa",
   "example": "Thửa ruộng chữ nhật dài 18 m, rộng 12 m: diện tích S = 18 × 12 = 216 m² giúp tính lượng giống và phân bón cần dùng.",
   "quiz": [{"q": "Nhu cầu thực tiễn nào là một trong những nguyên nhân sớm nhất thúc đẩy toán học ra đời?",
     "options": ["Đo đạc ruộng đất, phân chia sản phẩm và tính lịch thời vụ", "Thiết kế mạng nơ-ron sâu cho xe tự lái", "Giải mã hệ gen người hiện đại", "Mô phỏng va chạm hố đen"],
     "correct": 0, "explain": "Đo đạc ruộng đất, đếm và chia sản phẩm, cùng lịch mùa vụ là động lực nền tảng của toán học sơ khai."},
    {"q": "Vì sao từ phép đếm cụ thể con người phát triển lên khái niệm trừu tượng?",
     "options": ["Để tách quy luật số lượng khỏi từng vật cụ thể và áp dụng cho nhiều tình huống", "Vì vật thể thực tế biến mất khi ta đếm", "Để làm phép tính phức tạp hơn không cần lý do", "Vì số lượng luôn bằng nhau ở mọi vật"],
     "correct": 0, "explain": "Trừu tượng hóa giúp nhận ra cùng một quy luật (2 + 3 = 5) đúng cho mọi đối tượng."}]},
  "en": {"origin": "Mathematics arose from vital needs: counting goods, sharing resources fairly, measuring fields after floods, keeping the farming calendar and reckoning exchange.",
   "formula": "Practical need → Observation & measurement → Abstract concept → Modelling",
   "example": "A rectangular field 18 m by 12 m: area S = 18 × 12 = 216 m² tells how much seed and fertiliser is needed.",
   "quiz": [{"q": "Which practical need was among the earliest drivers of mathematics?",
     "options": ["Measuring land, dividing produce and keeping the seasonal calendar", "Designing deep neural networks for self-driving cars", "Sequencing the modern human genome", "Simulating black-hole collisions"],
     "correct": 0, "explain": "Land measurement, counting and sharing produce, and the seasonal calendar were the founding drivers."},
    {"q": "Why did concrete counting grow into abstract concepts?",
     "options": ["To separate the law of quantity from each concrete object and apply it widely", "Because real objects vanish when counted", "To make calculation needlessly complicated", "Because quantities are always equal"],
     "correct": 0, "explain": "Abstraction reveals one law (2 + 3 = 5) holding for every kind of object."}]},
  "fr": {"origin": "Les mathématiques sont nées de besoins vitaux : compter les biens, partager les ressources, mesurer les champs après les crues, tenir le calendrier agricole et calculer les échanges.",
   "formula": "Besoin pratique → Observation et mesure → Concept abstrait → Modélisation",
   "example": "Un champ rectangulaire de 18 m sur 12 m : aire S = 18 × 12 = 216 m², pour doser semences et engrais.",
   "quiz": [{"q": "Quel besoin pratique fut l'un des premiers moteurs des mathématiques ?",
     "options": ["Mesurer les terres, partager les récoltes et tenir le calendrier des saisons", "Concevoir des réseaux de neurones pour voitures autonomes", "Séquencer le génome humain moderne", "Simuler des collisions de trous noirs"],
     "correct": 0, "explain": "Mesure des terres, comptage, partage et calendrier saisonnier furent les moteurs fondateurs."},
    {"q": "Pourquoi le comptage concret est-il devenu concept abstrait ?",
     "options": ["Pour séparer la loi des quantités de chaque objet concret et l'appliquer partout", "Parce que les objets disparaissent quand on les compte", "Pour compliquer le calcul sans raison", "Parce que les quantités sont toujours égales"],
     "correct": 0, "explain": "L'abstraction révèle une même loi (2 + 3 = 5) valable pour tous les objets."}]}},
 "05.09": {
  "vi": {"origin": "Trong xây dựng và đo đạc cổ đại, con người cần dựng góc vuông chính xác. Bộ ba cạnh như (3, 4, 5) cho phép tạo góc vuông chỉ bằng sợi dây chia đoạn.",
   "formula": "a² + b² = c²  (c là cạnh huyền; a, b là hai cạnh góc vuông)",
   "example": "Tam giác vuông a = 3 cm, b = 4 cm thì c² = 3² + 4² = 25 ⇒ c = 5 cm.",
   "quiz": [{"q": "Tam giác vuông có hai cạnh góc vuông 9 cm và 12 cm, cạnh huyền dài bao nhiêu?",
     "options": ["15 cm", "21 cm", "13 cm", "14 cm"], "correct": 0,
     "explain": "√(9² + 12²) = √(81 + 144) = √225 = 15 cm."},
    {"q": "Định lý Pythagoras áp dụng trực tiếp cho loại tam giác nào?",
     "options": ["Tam giác vuông", "Mọi tam giác bất kỳ", "Tam giác tù 120°", "Chỉ tam giác đều"], "correct": 0,
     "explain": "Định lý phát biểu cho tam giác vuông: bình phương cạnh huyền bằng tổng bình phương hai cạnh góc vuông."}]},
  "en": {"origin": "Ancient builders and surveyors needed exact right angles. A side triple such as (3, 4, 5) makes a right angle with nothing but a knotted rope.",
   "formula": "a² + b² = c²  (c the hypotenuse; a, b the legs)",
   "example": "Right triangle a = 3 cm, b = 4 cm: c² = 3² + 4² = 25 ⇒ c = 5 cm.",
   "quiz": [{"q": "A right triangle has legs 9 cm and 12 cm. How long is the hypotenuse?",
     "options": ["15 cm", "21 cm", "13 cm", "14 cm"], "correct": 0,
     "explain": "√(9² + 12²) = √(81 + 144) = √225 = 15 cm."},
    {"q": "The Pythagorean theorem applies directly to which triangle?",
     "options": ["Right triangle", "Any triangle", "Obtuse 120° triangle", "Only equilateral"], "correct": 0,
     "explain": "It states for a right triangle: the square on the hypotenuse equals the sum of squares on the legs."}]},
  "fr": {"origin": "Les bâtisseurs et arpenteurs anciens devaient tracer des angles droits exacts. Un triplet comme (3, 4, 5) donne un angle droit avec une simple corde à nœuds.",
   "formula": "a² + b² = c²  (c l'hypoténuse ; a, b les côtés de l'angle droit)",
   "example": "Triangle rectangle a = 3 cm, b = 4 cm : c² = 3² + 4² = 25 ⇒ c = 5 cm.",
   "quiz": [{"q": "Un triangle rectangle a pour côtés 9 cm et 12 cm. Quelle est l'hypoténuse ?",
     "options": ["15 cm", "21 cm", "13 cm", "14 cm"], "correct": 0,
     "explain": "√(9² + 12²) = √(81 + 144) = √225 = 15 cm."},
    {"q": "Le théorème de Pythagore s'applique directement à quel triangle ?",
     "options": ["Triangle rectangle", "Tout triangle", "Triangle obtus de 120°", "Seulement équilatéral"], "correct": 0,
     "explain": "Pour un triangle rectangle : le carré de l'hypoténuse égale la somme des carrés des deux autres côtés."}]}},
}

# Chapter one-line descriptions, Physics-hub style (chap-meta).
CHAPTER_META = {
 "00": {"vi": "Từ nhu cầu đếm, đo tới khái niệm trừu tượng", "en": "From counting and measuring to abstract concepts", "fr": "Du comptage et de la mesure aux concepts abstraits"},
 "01": {"vi": "Quan sát, logic, chứng minh và mô hình hóa", "en": "Observation, logic, proof and modelling", "fr": "Observation, logique, preuve et modélisation"},
 "02": {"vi": "Đếm, phân số, số thực và số phức", "en": "Counting, fractions, real and complex numbers", "fr": "Comptage, fractions, nombres réels et complexes"},
 "03": {"vi": "Cộng trừ nhân chia và các quan hệ", "en": "Arithmetic operations and relations", "fr": "Opérations arithmétiques et relations"},
 "04": {"vi": "Biến, phương trình, hàm số và cấu trúc", "en": "Variables, equations, functions and structures", "fr": "Variables, équations, fonctions et structures"},
 "05": {"vi": "Hình, góc, không gian và đối xứng", "en": "Shapes, angles, space and symmetry", "fr": "Formes, angles, espace et symétrie"},
 "06": {"vi": "Đơn vị, sai số và định lượng", "en": "Units, error and quantification", "fr": "Unités, erreurs et quantification"},
 "07": {"vi": "Giới hạn, đạo hàm, tích phân và biến thiên", "en": "Limits, derivatives, integrals and change", "fr": "Limites, dérivées, intégrales et variation"},
 "08": {"vi": "Ngẫu nhiên, dữ liệu và bằng chứng", "en": "Chance, data and evidence", "fr": "Hasard, données et preuves"},
 "09": {"vi": "Đồ thị, thuật toán và tính toán", "en": "Graphs, algorithms and computation", "fr": "Graphes, algorithmes et calcul"},
 "10": {"vi": "Lý thuyết sâu và nền tảng toán học", "en": "Deep theories and mathematical foundations", "fr": "Théories profondes et fondements"},
 "11": {"vi": "Toán trong khoa học, kỹ thuật và đời sống", "en": "Mathematics in science, engineering and life", "fr": "Les mathématiques dans les sciences et la vie"},
 "12": {"vi": "Bài toán mở và điều chưa biết", "en": "Open problems and the unknown", "fr": "Problèmes ouverts et inconnues"},
}

def _sentence_case(title):
    # Registry chapter titles are ALL-CAPS in the V2.5 source; the Physics
    # hub uses sentence case. Display only — registry data unchanged.
    t = title.strip()
    return t[:1].upper() + t[1:].lower() if t.isupper() else t

CSS = """
.math-filters{margin:0 0 18px}
.math-detail{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:22px;margin:0 0 18px}
.math-detail h2{margin-top:0;color:var(--heading);font-family:var(--font-display)}
.math-quiz label{display:block;padding:8px 12px;border:1px solid var(--border);border-radius:11px;margin:6px 0;cursor:pointer;background:var(--surface-raised)}
.math-legend{margin:0 0 14px}
@media(max-width:640px){.cehub-filters label,.cehub-filters select,.cehub-filters input{max-width:100%;min-width:0}}
"""

LEARN_NAME = {"vi": "Học", "en": "Learn", "fr": "Apprendre"}


def math_hub_body(lang, chapters, topics, subj_tabs_html, subject_names):
    """Physics-standard subject hub: subj-hero -> slim search/filter ->
    .bento grid of shared chapter cards. No collapsible panels, no status
    text inside rows: published rows link the article (code ->), framework
    rows are muted buttons opening the honest detail panel."""
    u = UI[lang]
    published = [t for t in topics if t["status"] == "published"]
    by_ch = {}
    for t in topics:
        by_ch.setdefault(t["chapter"], []).append(t)
    ch_options = "".join(
        f'<option value="{c["code"]}">{c["code"]} · {_h.escape(_sentence_case(c["title"][lang]))}</option>'
        for c in chapters)
    cards = ""
    for c in chapters:
        rows = ""
        for t in by_ch[c["code"]]:
            search = _h.escape(t["code"] + " " + t["title"][lang] + " " + c["title"][lang], quote=True)
            attrs = (f'data-topic="{t["code"]}" data-status="{t["status"]}" '
                     f'data-chapter="{c["code"]}" data-search="{search}"')
            name = f'<span class="topic-name">{_h.escape(t["title"][lang])}</span>'
            if t["status"] == "published" and t["article_url"]:
                rows += (f'<a class="topic-item" href="{t["article_url"][lang]}" {attrs}>'
                         f'{name}<span class="topic-code">{t["code"]} →</span></a>')
            else:
                rows += (f'<button type="button" class="topic-item is-framework" {attrs} '
                         f'title="{_h.escape(u["framework"], quote=True)}">'
                         f'{name}<span class="topic-code">{t["code"]}</span></button>')
        cards += _chapter_card(c["code"], _sentence_case(c["title"][lang]),
                               CHAPTER_META[c["code"]][lang], rows,
                               f'data-chapter-panel="{c["code"]}"')
    paths = ""
    for code, subj in (("11.01", "physics"), ("11.06", "astronomy"),
                       ("11.03", "biology"), ("11.07", "geography")):
        t = next(x for x in topics if x["code"] == code)
        paths += (f'<div class="cehub-path"><h3>{_h.escape(t["title"][lang])}</h3>'
                  f'<p><a href="/{lang}/learn/{subj}/">{_h.escape(subject_names[subj])} →</a></p></div>')
    data = {t["code"]: {"title": t["title"][lang], "status": t["status"],
                         "featured": t["featured"],
                         "article": (t["article_url"] or {}).get(lang),
                         "related": [{"kind": r["kind"], "url": r["url"][lang]}
                                     for r in t["related"]],
                         "lesson": FEATURED.get(t["code"], {}).get(lang)}
            for t in topics}
    return f"""
<style>{_HUB_CSS}{_CHAP_CSS}{CSS}</style>
<main><section class="block"><div class="wrap">
<p><a href="/{lang}/learn/">← {LEARN_NAME[lang]}</a></p>
{subj_tabs_html}
<div class="subj-hero"><div><span class="subj-kicker">📐 {u["h1"]}</span>
<div class="subj-title">{u["eyebrow"]}</div><p class="subj-desc">{u["lead"]}</p></div>
<div class="subj-stats"><div class="subj-stat"><strong>{len(chapters)}</strong><span>{u["chapters"]}</span></div>
<div class="subj-stat"><strong>{len(topics)}</strong><span>{u["topics"]}</span></div>
<div class="subj-stat"><strong>{len(published)}</strong><span>{u["published"]}</span></div></div></div>
<div class="cehub-filters math-filters" role="search">
<label>{u["search"]}<input type="search" id="mathQ" placeholder="{u["ph"]}" list="mathSuggest"></label>
<datalist id="mathSuggest">{''.join(f'<option value="{_h.escape(t["title"][lang], quote=True)}">' for t in topics)}</datalist>
<label>{u["chapter"]}<select id="mathChapter"><option value="">{u["all_ch"]}</option>{ch_options}</select></label>
<label>{u["status"]}<select id="mathStatus"><option value="">{u["all_st"]}</option>
<option value="published">{u["published"]}</option><option value="framework">{u["framework"]}</option></select></label>
<button type="button" class="cehub-reset" id="mathReset">{u["reset"]}</button>
<span class="cehub-count" id="mathCount"></span>
</div>
<p class="cehub-count math-legend">{u["count_note"]}</p>
<div class="math-detail" id="mathDetail" hidden></div>
<div class="bento" id="mathTree">{cards}</div>
<p class="cehub-count" id="mathEmpty" hidden>{u["empty"]}</p>
<h2 class="sec">{u["paths_h"]}</h2><div class="cehub-paths">{paths}</div>
</div></section></main>
<script>
(function(){{
{_NORM_JS}
var DATA={_json.dumps(data, ensure_ascii=False)};
var U={_json.dumps(u, ensure_ascii=False)};
var q=document.getElementById('mathQ'),ch=document.getElementById('mathChapter'),
    st=document.getElementById('mathStatus'),count=document.getElementById('mathCount'),
    empty=document.getElementById('mathEmpty'),detail=document.getElementById('mathDetail');
function apply(){{
  var query=ceNorm(q.value),shown=0;
  document.querySelectorAll('[data-topic]').forEach(function(el){{
    var ok=(!query||ceNorm(el.dataset.search).indexOf(query)>-1)
      &&(!ch.value||el.dataset.chapter===ch.value)
      &&(!st.value||el.dataset.status===st.value);
    el.hidden=!ok; if(ok)shown++;
  }});
  document.querySelectorAll('[data-chapter-panel]').forEach(function(p){{
    p.hidden=!p.querySelector('[data-topic]:not([hidden])');
  }});
  count.textContent=shown+' / {len(topics)} '+U.topics;
  empty.hidden=shown>0;
  var params=new URLSearchParams();
  if(q.value)params.set('q',q.value); if(ch.value)params.set('chapter',ch.value);
  if(st.value)params.set('status',st.value);
  history.replaceState(null,'',location.pathname+(params.toString()?'?'+params:''));
}}
[q,ch,st].forEach(function(el){{el.addEventListener('input',apply);el.addEventListener('change',apply);}});
document.getElementById('mathReset').addEventListener('click',function(){{q.value='';ch.value='';st.value='';apply();}});
var quizState={{}};
function renderQuiz(code){{
  var lesson=DATA[code].lesson; if(!lesson)return '';
  var s=quizState[code]||(quizState[code]={{i:0,score:0,answered:false}});
  if(s.i>=lesson.quiz.length)
    return '<h3>'+U.quiz+'</h3><p><strong>'+s.score+' / '+lesson.quiz.length+'</strong></p>';
  var item=lesson.quiz[s.i];
  var opts=item.options.map(function(o,i){{
    return '<label><input type="radio" name="mq" value="'+i+'"'+(s.answered?' disabled':'')+'> '+o+'</label>';
  }}).join('');
  return '<div class="math-quiz"><h3>'+U.quiz+' '+(s.i+1)+'/'+lesson.quiz.length+'</h3><p>'+item.q+'</p>'+opts
    +(s.answered?'<p>'+item.explain+'</p><button type="button" class="cehub-reset" data-quiz-next="'+code+'">'+U.next_q+'</button>'
                :'<button type="button" class="cehub-reset" data-quiz-check="'+code+'">'+U.check+'</button>')
    +'</div>';
}}
function openTopic(code){{
  var t=DATA[code]; if(!t)return;
  var html='<p class="cehub-count">'+U.detail_h+' · '+code+' · '
    +(t.status==='published'?U.published:U.framework)+(t.featured?' · '+U.featured:'')+'</p>'
    +'<h2>'+t.title+'</h2>';
  if(t.lesson){{
    html+='<h3>'+U.origin+'</h3><p>'+t.lesson.origin+'</p>'
      +'<h3>'+U.core+'</h3><p><strong>'+t.lesson.formula+'</strong></p>'
      +'<h3>'+U.example+'</h3><p>'+t.lesson.example+'</p>';
    if(code==='05.09'){{
      html+='<p>'+U.lab+': a=<input type="range" id="pyA" min="1" max="12" value="3"> '
        +'b=<input type="range" id="pyB" min="1" max="12" value="4"> '
        +'<strong id="pyOut"></strong></p>';
    }}
    html+=renderQuiz(code);
  }}else if(t.status!=='published'){{
    html+='<p>'+U.frame_note+'</p>';
  }}
  if(t.article)html+='<p><a class="btn btn-gold" href="'+t.article+'">'+U.open_article+' →</a></p>';
  if(t.related.length){{
    html+='<p><strong>'+U.related+':</strong> '+t.related.map(function(r){{
      return '<a href="'+r.url+'">'+r.kind+' →</a>';}}).join(' · ')+'</p>';
  }}
  detail.innerHTML=html; detail.hidden=false;
  var pa=document.getElementById('pyA'),pb=document.getElementById('pyB');
  if(pa&&pb){{
    var draw=function(){{var a=+pa.value,b=+pb.value;
      document.getElementById('pyOut').textContent=
        a+'² + '+b+'² = '+(a*a+b*b)+' ⇒ c = '+Math.sqrt(a*a+b*b).toFixed(2);}};
    pa.addEventListener('input',draw); pb.addEventListener('input',draw); draw();
  }}
  detail.scrollIntoView({{behavior:'smooth',block:'start'}});
}}
document.querySelectorAll('button[data-topic]').forEach(function(el){{
  el.addEventListener('click',function(){{openTopic(el.dataset.topic);}});
}});
detail.addEventListener('click',function(ev){{
  var check=ev.target.closest('[data-quiz-check]'),next=ev.target.closest('[data-quiz-next]');
  if(check){{
    var code=check.dataset.quizCheck,s=quizState[code];
    var sel=detail.querySelector('input[name="mq"]:checked');
    if(!sel)return;
    if(+sel.value===DATA[code].lesson.quiz[s.i].correct)s.score++;
    s.answered=true; openTopic(code);
  }}
  if(next){{
    var code2=next.dataset.quizNext,s2=quizState[code2];
    s2.i++; s2.answered=false; openTopic(code2);
  }}
}});
var params=new URLSearchParams(location.search);
if(params.get('q'))q.value=params.get('q');
if(params.get('chapter'))ch.value=params.get('chapter');
if(params.get('status'))st.value=params.get('status');
apply();
document.addEventListener('keydown',function(e){{
  if(e.key==='/'&&!/INPUT|TEXTAREA|SELECT/.test(document.activeElement.tagName)){{
    e.preventDefault(); q.focus();
  }}
}});
}})();
</script>
"""
