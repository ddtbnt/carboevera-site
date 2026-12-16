#!/usr/bin/env python3
"""CarboEvera Language Explorer: native/school language first (author 2026-12-16).

Each locale learns its own language: /vi/ Vietnamese, /en/ English, /fr/ French.
No cross-language comparison or support on hub/engine; cross learning (e.g. EN-VI)
comes later in deep lessons. Concept data stays in the registry, reserved.
Governance: publishing/language-explorer/*.md
"""
import html, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_little_explorers as lx
import vietnamese_curriculum as vc
E = html.escape
LANGS = ("vi", "en", "fr")

REGISTRY = {
 "version": "1.0",
 "languages": [
  {"language_id":"LANG.EN","code":"en","native_name":"English","writing_system":"Latin","direction":"ltr","status":"active","route":"english","color":"#2563EB","icon":"Aa",
   "domains":["Alphabet & Letter Recognition","Phonetics & Phonics","Pronunciation & Listening","Syllables & Spelling Patterns","Word Formation","Roots, Prefixes & Suffixes","Word Families","Parts of Speech","Grammar & Sentence Construction","Vocabulary & Semantic Relationships","Reading Comprehension","Writing & Communication"]},
  {"language_id":"LANG.FR","code":"fr","native_name":"Français","writing_system":"Latin","direction":"ltr","status":"active","route":"french","color":"#7C3AED","icon":"Éé",
   "domains":["Alphabet et reconnaissance des lettres","Phonétique","Relations graphème-phonème","Prononciation et écoute","Syllabification","Formation des mots","Racines, préfixes et suffixes","Genre et nombre","Conjugaison","Accord","Vocabulaire et sémantique","Lecture et écriture","Communication"]},
  {"language_id":"LANG.VI","code":"vi","native_name":"Tiếng Việt","writing_system":"Latin (chữ Quốc ngữ)","direction":"ltr","status":"active","route":"vietnamese","color":"#059669","icon":"Ăă",
   "domains":["Bảng chữ cái","Chữ hoa và chữ thường","Âm đầu và âm cuối","Nguyên âm và phụ âm","Âm đệm, âm chính, âm cuối","Thanh điệu","Ghép vần và cấu tạo âm tiết","Đọc và viết","Vốn từ và nghĩa của từ","Từ đơn và từ phức","Từ ghép và từ láy","Yếu tố Hán Việt","Từ đồng nghĩa, trái nghĩa, đa nghĩa","Từ loại và chức năng ngữ pháp","Câu và ngữ cảnh","Đọc hiểu và diễn đạt"]}],
 "vietnamese_curriculum": vc.registry(),
 "phase":"native-first","cross_language":"reserved-for-later-deep-lessons",
 "concepts": [
  {"concept_id":"CONCEPT.TREE","related":["CONCEPT.ROOT","CONCEPT.LEAF","CONCEPT.FOREST"],
   "expressions":{"en":[{"form":"tree","ipa":"/triː/","pos":"noun","context":"a tall plant with a trunk and branches"}],
                  "fr":[{"form":"arbre","ipa":"/aʁbʁ/","pos":"nom masculin","context":"plante ligneuse à tronc"}],
                  "vi":[{"form":"cây","ipa":"/kəj˧˧/","pos":"danh từ","context":"thực vật có thân, cành, lá"}]}},
  {"concept_id":"CONCEPT.WATER","related":["CONCEPT.RIVER","CONCEPT.RAIN"],
   "expressions":{"en":[{"form":"water","ipa":"/ˈwɔːtə/","pos":"noun","context":"the liquid in rivers and seas"}],
                  "fr":[{"form":"eau","ipa":"/o/","pos":"nom féminin","context":"liquide des rivières et des mers"}],
                  "vi":[{"form":"nước","ipa":"/nɯək̚˧˦/","pos":"danh từ","context":"chất lỏng ở sông, biển; cũng chỉ quốc gia trong 'đất nước'"}]}},
  {"concept_id":"CONCEPT.BOOK","related":["CONCEPT.READ","CONCEPT.STORY"],
   "expressions":{"en":[{"form":"book","ipa":"/bʊk/","pos":"noun","context":"pages bound together to read"}],
                  "fr":[{"form":"livre","ipa":"/livʁ/","pos":"nom masculin","context":"pages reliées à lire"}],
                  "vi":[{"form":"sách","ipa":"/ʂajk̚˧˦/","pos":"danh từ","context":"tập trang in đóng thành quyển để đọc"}]}},
  {"concept_id":"CONCEPT.SUN","related":["CONCEPT.LIGHT","CONCEPT.DAY"],
   "expressions":{"en":[{"form":"sun","ipa":"/sʌn/","pos":"noun","context":"the star Earth orbits"}],
                  "fr":[{"form":"soleil","ipa":"/sɔ.lɛj/","pos":"nom masculin","context":"l'étoile autour de laquelle tourne la Terre"}],
                  "vi":[{"form":"mặt trời","ipa":"/mat̚˨˩˨ ʈəj˨˩/","pos":"danh từ","context":"ngôi sao Trái Đất quay quanh"}]}}],
 "activities": [
  {"activity_id":"ACT.EN.WORDDNA.JECT","language":"en","type":"word-dna","objective":"Build words from the root JECT (Latin iacere, to throw) with prefixes"},
  {"activity_id":"ACT.FR.CONJ.ETRE","language":"fr","type":"conjugation","objective":"Conjugate être/avoir in the present and match gender agreement"},
  {"activity_id":"ACT.VI.SYLLABLE.TONES","language":"vi","type":"syllable-builder","objective":"Build Vietnamese syllables: initial + rhyme + tone"}],
}

UI = {
 "vi": {"title":"Tiếng Việt","desc":"Học tiếng Việt theo đúng bản chất tiếng Việt: âm tiết, thanh điệu, ghép vần, cấu tạo từ, câu và diễn đạt.",
  "lead":"Người Việt học tiếng Việt trước — ngôn ngữ bản ngữ và nhà trường, theo đúng cấu tạo âm tiết và thanh điệu của tiếng Việt. Học chéo sang ngôn ngữ khác sẽ đến sau, trong các bài chuyên sâu.",
  "config":"Cấu hình học","ui":"Ngôn ngữ giao diện","learning":"Ngôn ngữ đang học","support":"Ngôn ngữ hỗ trợ","age":"Độ tuổi",
  "ages":["3–5 tuổi","6–8 tuổi","9–11 tuổi","12–14 tuổi","15–18 tuổi","18+"],
  "dashboard":"Bảng điều khiển","later":"Học chéo sang ngôn ngữ khác sẽ mở sau, trong các bài học chuyên sâu.","own":"Về lộ trình tiếng Việt","progress":"Tiến độ","next":"Hoạt động tiếp theo","domains":"Lĩnh vực học","concepts":"Khái niệm liên ngôn ngữ",
  "listen":"Nghe","done":"Đánh dấu hoàn thành","completed":"Đã hoàn thành","open":"Mở lộ trình","related":"Khái niệm liên quan","context":"Ngữ cảnh",
  "engine":{"en":"Tiếng Anh — Word DNA: gốc từ, tiền tố, hậu tố, họ từ","fr":"Tiếng Pháp — âm vị, giống, chia động từ, hợp giống số","vi":"Tiếng Việt — âm tiết, thanh điệu, ghép vần, cấu tạo từ"}},
 "en": {"title":"English","desc":"Learn English according to its own nature: phonics, spelling patterns, roots, prefixes, suffixes, word families and sentences.",
  "lead":"English speakers learn English first — their native and school language, through its own sounds, spelling and word structure. Cross-language learning comes later, in deep lessons.",
  "config":"Learning configuration","ui":"Interface language","learning":"Learning language","support":"Support language","age":"Age path",
  "ages":["Ages 3–5","Ages 6–8","Ages 9–11","Ages 12–14","Ages 15–18","18+"],
  "dashboard":"Dashboard","later":"Cross-language learning opens later, in deep lessons.","own":"Back to the English pathway","progress":"Progress","next":"Recommended next activity","domains":"Learning domains","concepts":"Cross-language concepts",
  "listen":"Listen","done":"Mark complete","completed":"Completed","open":"Open pathway","related":"Related concepts","context":"Context",
  "engine":{"en":"English — Word DNA: roots, prefixes, suffixes, word families","fr":"French — phonetics, gender, conjugation, agreement","vi":"Vietnamese — syllables, tones, rhyme building, word formation"}},
 "fr": {"title":"Français","desc":"Apprendre le français selon sa propre nature : phonétique, graphèmes, syllabes, genre, conjugaison et accord.",
  "lead":"Les francophones apprennent d'abord le français — leur langue maternelle et scolaire, selon ses sons, son orthographe et sa grammaire. L'apprentissage croisé viendra plus tard, dans les leçons approfondies.",
  "config":"Configuration d'apprentissage","ui":"Langue d'interface","learning":"Langue apprise","support":"Langue de soutien","age":"Parcours par âge",
  "ages":["3–5 ans","6–8 ans","9–11 ans","12–14 ans","15–18 ans","18+"],
  "dashboard":"Tableau de bord","later":"L'apprentissage croisé ouvrira plus tard, dans les leçons approfondies.","own":"Retour au parcours de français","progress":"Progression","next":"Activité suivante recommandée","domains":"Domaines d'apprentissage","concepts":"Concepts entre les langues",
  "listen":"Écouter","done":"Marquer comme terminé","completed":"Terminé","open":"Ouvrir le parcours","related":"Concepts liés","context":"Contexte",
  "engine":{"en":"Anglais — Word DNA : racines, préfixes, suffixes, familles de mots","fr":"Français — phonétique, genre, conjugaison, accord","vi":"Vietnamien — syllabes, tons, rimes, formation des mots"}},
}
NAMES = {"en":"English","fr":"Français","vi":"Tiếng Việt"}

CSS = """<style>
.lx{max-width:min(1180px,92vw);margin:0 auto;padding:24px 0 64px;font-size:var(--ce-body-size,1.05rem);line-height:1.65}
.lx h1{font-size:2.2em;line-height:1.15}.lx h2{margin-top:1.6em}
.lx-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px}
.lx-card{border:1px solid var(--border,#334155);border-radius:18px;padding:20px;background:var(--surface,transparent)}
.lx-icon{font-size:2em;font-weight:800}.lx select{width:100%;padding:10px;border-radius:10px;margin:4px 0 12px;font:inherit}
.lx-chip{display:inline-block;text-decoration:none;color:inherit;background:transparent;cursor:pointer;font:inherit}border:1px solid var(--border,#334155);border-radius:999px;padding:4px 12px;margin:3px}
.lx .lx-on{outline:2px solid currentColor;font-weight:700}.lx-dash p{margin:.35em 0}.lx button{font:inherit;border-radius:12px;padding:8px 16px;cursor:pointer}
.lx .lx-big{font-size:1.6em;font-weight:800}.lx progress{width:100%;height:18px}
.lx table{border-collapse:collapse;width:100%}.lx td,.lx th{border:1px solid var(--border,#334155);padding:8px;text-align:left}
@media(max-width:640px){.lx h1{font-size:1.7em}}
</style>"""

JS = """<script>
(function(){var K='ce-language-explorer.v1';
function load(){try{return JSON.parse(localStorage.getItem(K))||{}}catch(e){return{}}}
function save(s){try{localStorage.setItem(K,JSON.stringify(s))}catch(e){}}
var ui=document.documentElement.lang||'en';
var s=Object.assign({learning:'en',done:{}},load());delete s.mode;
s.learning=ui;delete s.support; /* native-first: locale learns its own language */
function apply(){
 var total=document.querySelectorAll('[data-lx-complete]').length,done=0;
 document.querySelectorAll('[data-lx-complete]').forEach(function(b){var on=!!s.done[b.dataset.lxComplete];if(on)done++;
  b.textContent=on?b.dataset.doneLabel:b.dataset.todoLabel;b.setAttribute('aria-pressed',on);});
}
document.querySelectorAll('[data-lx-complete]').forEach(function(b){b.addEventListener('click',function(){
 s.done[b.dataset.lxComplete]=!s.done[b.dataset.lxComplete];save(s);apply();});});
document.querySelectorAll('[data-lx-speak]').forEach(function(b){b.addEventListener('click',function(){
 if(!window.speechSynthesis)return;var u=new SpeechSynthesisUtterance(b.dataset.lxSpeak);
 u.lang={en:'en-US',fr:'fr-FR',vi:'vi-VN'}[b.dataset.lxLang]||'en-US';speechSynthesis.speak(u);});});
document.querySelectorAll('[data-lx-quiz]').forEach(function(q){q.querySelectorAll('button[data-answer]').forEach(function(b){
 b.addEventListener('click',function(){var ok=b.dataset.answer==='1';
  q.querySelector('[data-lx-feedback]').textContent=ok?q.dataset.ok:q.dataset.no;});});});
apply();})();
</script>"""

def complete_btn(ui, aid):
    u = UI[ui]
    return f'<button data-lx-complete="{aid}" data-todo-label="{E(u["done"])}" data-done-label="✓ {E(u["completed"])}" aria-pressed="false">{E(u["done"])}</button>'

ACTIVITY = {
 "en": """<section class="lx-card" data-lx-quiz data-ok="✓ Correct: re- (back) + JECT (throw) = throw back / refuse." data-no="Try again: think about the prefix meaning.">
<h3>Word DNA · JECT</h3><p>Latin <em>iacere</em> = to throw. <strong>re-</strong>ject, <strong>in-</strong>ject, <strong>e-</strong>ject, <strong>pro-</strong>ject.</p>
<p>Which word means “throw forward / present a plan”?</p>
<button data-answer="0">reject</button> <button data-answer="1">project</button> <button data-answer="0">eject</button>
<p data-lx-feedback aria-live="polite"></p>{btn}</section>""",
 "fr": """<section class="lx-card" data-lx-quiz data-ok="✓ Correct : nous sommes, vous êtes, ils sont." data-no="Réessaie : je suis, tu es, il est…">
<h3>Conjugaison · être</h3><p>je suis · tu es · il/elle est · nous sommes · vous êtes · ils/elles sont.
Genre : <em>un arbre</em> (masculin), <em>une eau</em> (féminin) ; accord : <em>une grande maison</em>.</p>
<p>« Nous ___ prêts. »</p>
<button data-answer="0">êtes</button> <button data-answer="1">sommes</button> <button data-answer="0">sont</button>
<p data-lx-feedback aria-live="polite"></p>{btn}</section>""",
 "vi": """<section class="lx-card" data-lx-quiz data-ok="✓ Đúng: m + a + thanh sắc = má. Thanh điệu đổi nghĩa hoàn toàn." data-no="Thử lại: ma, mà, má, mả, mã, mạ là sáu tiếng khác nhau.">
<h3>Ghép âm tiết · thanh điệu</h3><p>Âm đầu <strong>m</strong> + vần <strong>a</strong> + thanh: ma · mà · má · mả · mã · mạ.
Cấu tạo âm tiết: âm đầu + âm đệm + âm chính + âm cuối + thanh điệu.</p>
<p>Tiếng nào mang thanh sắc?</p>
<button data-answer="0">mà</button> <button data-answer="1">má</button> <button data-answer="0">mạ</button>
<p data-lx-feedback aria-live="polite"></p>{btn}</section>""",
}
ACT_ID = {"en":"ACT.EN.WORDDNA.JECT","fr":"ACT.FR.CONJ.ETRE","vi":"ACT.VI.SYLLABLE.TONES"}

def entry_main(ui):
    u = UI[ui]
    lang = next(l for l in REGISTRY["languages"] if l["code"] == ui)
    domains = "".join(f'<span class="lx-chip">{i+1}. {E(d)}</span>' for i, d in enumerate(lang["domains"]))
    return f"""<main class="lx">{CSS}<h1><span style="color:{lang['color']}">{lang['icon']}</span> {E(u['title'])}</h1><p>{E(u['lead'])}</p>
<p>{E(u['engine'][ui])}</p>
<h2>{E(u['domains'])}</h2><p>{domains}</p>
<h2>{E(u['next'])}</h2>{ACTIVITY[ui].format(btn=complete_btn(ui, ACT_ID[ui]))}{JS}</main>"""

def engine_main(ui, lang):
    u = UI[ui]; code = lang["code"]
    if code != ui:
        own = next(l for l in REGISTRY["languages"] if l["code"] == ui)
        return f"""<main class="lx">{CSS}<h1>{lang['native_name']}</h1><p>{E(u['later'])}</p>
<p><a href="/{ui}/learn/languages/{own['route']}/">{E(u['own'])} →</a></p>{JS}</main>"""
    domains = "".join(f'<span class="lx-chip">{i+1}. {E(d)}</span>' for i, d in enumerate(lang["domains"]))
    return f"""<main class="lx">{CSS}<p><a href="/{ui}/learn/languages/">← {E(u['title'])}</a></p>
<h1><span style="color:{lang['color']}">{lang['icon']}</span> {lang['native_name']}</h1>
<p>{E(u['engine'][code])}</p>
<h2>{E(u['domains'])}</h2><p>{domains}</p>
<h2>{E(u['next'])}</h2>{ACTIVITY[code].format(btn=complete_btn(ui, ACT_ID[code]))}{JS}</main>"""

def vi_main():
    reg = vc.registry()
    def esc(x): return E(str(x))
    levels = ""
    for lv in reg["levels"]:
        mods = "".join(
          f'<li><code>{m["module_id"]}</code> {esc(m["title_vi"])} '
          + ('<strong class="lx-badge">bài mẫu sâu</strong>' if m["status"]=="sample-deep" else '<span class="lx-badge lx-frame">khung</span>')
          + "</li>" for m in lv["modules"])
        comps = "".join(f"<li>{esc(c)}</li>" for c in lv["competencies_vi"])
        levels += f"""<details class="lx-card lx-level"><summary><span class="lx-lv">{lv['level']}</span>
<strong>{esc(lv['name_vi'])}</strong> <span>· tham chiếu {esc(lv['reference_age'])} tuổi · {len(lv['modules'])} module</span>
<br>{esc(lv['outcome_vi'])}</summary>
<h4>Năng lực đạt được</h4><ul>{comps}</ul>
<h4>Đánh giá làm chủ</h4><p>{esc(lv['assessment_vi'])}</p>
<h4>Module</h4><ol class="lx-mods">{mods}</ol></details>"""
    princ = "".join(f'<span class="lx-chip">{esc(x)}</span>' for x in reg["principles_vi"])
    comp4 = "".join(f'<div class="lx-card"><h3>{esc(c["name_vi"])}</h3><p>{esc(c["progression_vi"])}</p></div>' for c in reg["core_competencies"])
    mastery = "".join(f'<div class="lx-card"><h3>{esc(m["state_vi"])}</h3><p>{esc(m["meaning_vi"])}</p></div>' for m in reg["mastery_states"])
    sources = "".join(f"<li><strong>{esc(x['tier_vi'])}:</strong> {esc(x['sources_vi'])}</li>" for x in reg["source_hierarchy"])
    stages = "".join(f'<span class="lx-chip">{esc(x["stage_vi"])} {esc(x["reference_age"])} — {esc(x["focus_vi"])}</span>' for x in reg["developmental_stages"])
    return f"""<main class="lx">{CSS}<style>
.lx-badge{{background:#059669;color:#fff;border-radius:999px;padding:1px 10px;font-size:.78em}}
.lx-frame{{background:transparent;color:inherit;border:1px solid var(--border,#64748b);opacity:.75}}
.lx-level{{margin:14px 0}}.lx-level summary{{cursor:pointer;font-size:1.05em}}
.lx-lv{{display:inline-block;background:#059669;color:#fff;font-weight:800;border-radius:10px;padding:2px 12px;margin-right:8px}}
.lx-mods{{columns:2;column-gap:32px}}@media(max-width:720px){{.lx-mods{{columns:1}}}}
.lx select{{width:auto;min-width:110px;display:inline-block}}
</style>
<h1><span style="color:#059669">Ăă</span> Tiếng Việt — Hành trình L0 đến L7</h1>
<p>Người Việt học tiếng Việt trước: từ chữ cái đầu tiên đến âm, âm tiết, từ, câu, truyện, ý tưởng,
lập luận và cuối cùng là tiếng nói độc lập. Tuổi chỉ là tham chiếu — tiến bộ theo <strong>năng lực đã chứng minh</strong>,
không theo số bài đã bấm mở.</p>
<p><strong>{reg['module_count']} module</strong> trong 8 cấp độ · {len(reg['sample_deep_modules'])} module đã có bài mẫu sâu tương tác ·
phần còn lại là <em>khung lộ trình</em> chờ viết chi tiết — ghi rõ trạng thái, không giả vờ hoàn thành.</p>
<h2>Nguyên tắc</h2><p>{princ}</p>
<h2>Giai đoạn phát triển (tham chiếu)</h2><p>{stages}</p>
<h2>Bốn năng lực cốt lõi</h2><div class="lx-grid">{comp4}</div>
<h2>Lộ trình 8 cấp độ</h2>{levels}
<h2>Bài mẫu sâu L0 · Khám phá thanh điệu (L0.05)</h2>
<section class="lx-card"><p>Nghe và so sánh: cùng âm đầu <strong>m</strong> + vần <strong>a</strong>,
chỉ đổi thanh là đổi nghĩa — <em>ma</em> (hồn ma), <em>mà</em> (từ nối), <em>má</em> (gò má / mẹ ở miền Nam),
<em>mả</em> (mộ), <em>mã</em> (mật mã), <em>mạ</em> (cây mạ non).</p>
<p>{''.join(f'<button data-lx-speak="{w}" data-lx-lang="vi">🔊 {w}</button> ' for w in ["ma","mà","má","mả","mã","mạ"])}</p>
<div data-lx-quiz data-ok="✓ Đúng: mạ là cây lúa non; thanh nặng dấu chấm dưới a." data-no="Thử lại: nghe từng tiếng, chú ý dấu thanh.">
<p>Tiếng nào chỉ cây lúa non?</p>
<button data-answer="0">má</button> <button data-answer="1">mạ</button> <button data-answer="0">mã</button>
<p data-lx-feedback aria-live="polite"></p></div></section>
<h2>Bài mẫu sâu L1 · Cấu tạo âm tiết và thanh điệu (L1.13–L1.14)</h2>
<section class="lx-card"><p>Âm tiết tiếng Việt = <strong>âm đầu + âm đệm + âm chính + âm cuối + thanh điệu</strong>.
Sáu thanh: ngang (không dấu), huyền, sắc, hỏi, ngã, nặng — ghi bằng năm dấu thanh.
Phân biệt: <em>tên chữ</em> khác <em>giá trị âm</em>; <em>âm tiết</em> khác <em>từ</em> (một từ có thể gồm nhiều âm tiết: <em>học sinh</em>).</p>
<p><label>Âm đầu <select id="lx-init"></select></label>
<label>Nguyên âm <select id="lx-vowel"></select></label>
<label>Thanh <select id="lx-tone"></select></label>
<button id="lx-build" type="button">Ghép âm tiết</button></p>
<p class="lx-big" id="lx-out" aria-live="polite">má</p>
<p><button id="lx-hear" type="button">🔊 Nghe âm tiết vừa ghép</button></p>
<p><small>Bộ ghép này chỉ dùng tổ hợp hợp lệ âm đầu + nguyên âm đơn + thanh để luyện nhận diện;
không phải tổ hợp nào cũng là tiếng Việt có nghĩa — nghĩa thật học qua từ và ngữ cảnh.</small></p>
{ACTIVITY["vi"].format(btn=complete_btn("vi", ACT_ID["vi"]))}</section>
<h2>Đánh giá theo năng lực</h2><div class="lx-grid">{mastery}</div>
<p>Bài viết văn học mở dùng rubric minh bạch, không ép một diễn giải duy nhất; nhiều góc nhìn hợp lý
được chấp nhận khi có dẫn chứng từ văn bản.</p>
<h2>Nguồn và kiểm chứng</h2><ul>{sources}</ul>
<p><small>Phân biệt rõ yêu cầu chương trình chính thức, nội dung bổ trợ và nội dung làm giàu riêng của CarboEvera.
Registry máy đọc: <a href="/learn/language-explorer-registry.json">language-explorer-registry.json</a>
(mục <code>vietnamese_curriculum</code>).</small></p>
<script>
(function(){{var INIT=["","b","c","ch","d","đ","g","h","k","kh","l","m","n","ng","nh","p","ph","qu","r","s","t","th","tr","v","x"];
var VOW={{"a":["a","à","á","ả","ã","ạ"],"e":["e","è","é","ẻ","ẽ","ẹ"],"i":["i","ì","í","ỉ","ĩ","ị"],
"o":["o","ò","ó","ỏ","õ","ọ"],"u":["u","ù","ú","ủ","ũ","ụ"],"y":["y","ỳ","ý","ỷ","ỹ","ỵ"]}};
var TONE=["ngang","huyền","sắc","hỏi","ngã","nặng"];
function fill(id,vals){{var el=document.getElementById(id);vals.forEach(function(v,i){{
var o=document.createElement("option");o.value=i;o.textContent=v||"(không)";el.appendChild(o);}});}}
fill("lx-init",INIT);fill("lx-vowel",Object.keys(VOW));fill("lx-tone",TONE);
document.getElementById("lx-init").value=INIT.indexOf("m");
document.getElementById("lx-tone").value=2;
function build(){{var i=INIT[+document.getElementById("lx-init").value];
var v=Object.keys(VOW)[+document.getElementById("lx-vowel").value];
var t=+document.getElementById("lx-tone").value;
document.getElementById("lx-out").textContent=i+VOW[v][t];}}
document.getElementById("lx-build").addEventListener("click",build);
["lx-init","lx-vowel","lx-tone"].forEach(function(id){{document.getElementById(id).addEventListener("change",build);}});
document.getElementById("lx-hear").addEventListener("click",function(){{
if(!window.speechSynthesis)return;var u=new SpeechSynthesisUtterance(document.getElementById("lx-out").textContent);
u.lang="vi-VN";speechSynthesis.speak(u);}});
build();}})();
</script>{JS}</main>"""


def build(site: Path):
    out = []
    reg = site / "learn" / "language-explorer-registry.json"
    reg.parent.mkdir(parents=True, exist_ok=True)
    reg.write_text(json.dumps(REGISTRY, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for ui in LANGS:
        u = UI[ui]
        pages = [("languages", u["title"], u["desc"], vi_main() if ui=="vi" else entry_main(ui))]
        for lang in REGISTRY["languages"]:
            pages.append((f"languages/{lang['route']}", f"{lang['native_name']} · {u['title']}",
                          u["engine"][lang["code"]], vi_main() if (ui=="vi" and lang["code"]=="vi") else engine_main(ui, lang)))
        for slug, title, desc, main in pages:
            # shell() builds /{ui}/learn/<slug>/ ; nested slug keeps canonical via replace in head
            page = lx.shell(site, ui, slug, title, desc, main)
            path = site / ui / "learn" / slug / "index.html"
            path.parent.mkdir(parents=True, exist_ok=True)
            if not path.exists() or path.read_text(encoding="utf-8") != page:
                path.write_text(page, encoding="utf-8")
            out.append(path)
    return out

if __name__ == "__main__":
    for p in build(ROOT / "site"):
        print("language-explorer:", p.relative_to(ROOT / "site"))
