#!/usr/bin/env python3
"""CarboEvera Language Explorer: registry-driven EN/FR/VI learning ecosystem.

Entry /{ui}/learn/languages/ + engines /{ui}/learn/languages/{english,french,vietnamese}/
UI locale (route) is independent of learning language and support language (localStorage).
Governance: publishing/language-explorer/*.md
"""
import html, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))
import publish_little_explorers as lx
E = html.escape
LANGS = ("vi", "en", "fr")

REGISTRY = {
 "version": "1.0",
 "languages": [
  {"language_id":"LANG.EN","code":"en","native_name":"English","writing_system":"Latin","direction":"ltr","status":"active","route":"english","color":"#2563EB","icon":"Aa",
   "domains":["Alphabet & Letter Recognition","Phonetics & Phonics","Pronunciation & Listening","Syllables & Spelling Patterns","Word Formation","Roots, Prefixes & Suffixes","Word Families","Parts of Speech","Grammar & Sentence Construction","Vocabulary & Semantic Relationships","Reading Comprehension","Writing & Communication"]},
  {"language_id":"LANG.FR","code":"fr","native_name":"Français","writing_system":"Latin","direction":"ltr","status":"active","route":"french","color":"#7C3AED","icon":"Éé",
   "domains":["Alphabet & Letter Recognition","Phonétique","Graphème-Phonème Relationships","Pronunciation & Listening","Syllabification","Word Formation","Racines, Préfixes & Suffixes","Genre & Nombre","Conjugaison","Accord","Vocabulary & Semantics","Reading & Writing","Communication"]},
  {"language_id":"LANG.VI","code":"vi","native_name":"Tiếng Việt","writing_system":"Latin (chữ Quốc ngữ)","direction":"ltr","status":"active","route":"vietnamese","color":"#059669","icon":"Ăă",
   "domains":["Bảng chữ cái","Chữ hoa và chữ thường","Âm đầu và âm cuối","Nguyên âm và phụ âm","Âm đệm, âm chính, âm cuối","Thanh điệu","Ghép vần và cấu tạo âm tiết","Đọc và viết","Vốn từ và nghĩa của từ","Từ đơn và từ phức","Từ ghép và từ láy","Yếu tố Hán Việt","Từ đồng nghĩa, trái nghĩa, đa nghĩa","Từ loại và chức năng ngữ pháp","Câu và ngữ cảnh","Đọc hiểu và diễn đạt"]}],
 "modes": ["immersion","bilingual","assisted","comparative"],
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
 "vi": {"title":"Khám phá Ngôn ngữ","desc":"Học tiếng Anh, tiếng Pháp và tiếng Việt theo đúng bản chất từng ngôn ngữ: cấu trúc từ, âm thanh, ngữ pháp, ý nghĩa và so sánh liên ngôn ngữ.",
  "lead":"Không học mọi ngôn ngữ theo cùng một cách. Mỗi ngôn ngữ có cấu trúc riêng — một hệ sinh thái chung để khám phá và kết nối chúng.",
  "config":"Cấu hình học","ui":"Ngôn ngữ giao diện","learning":"Ngôn ngữ đang học","support":"Ngôn ngữ hỗ trợ","mode":"Chế độ học","age":"Độ tuổi",
  "ages":["3–5 tuổi","6–8 tuổi","9–11 tuổi","12–14 tuổi","15–18 tuổi","18+"],
  "modes":{"immersion":"Nhập vai (chỉ ngôn ngữ học)","bilingual":"Song ngữ","assisted":"Có hỗ trợ","comparative":"So sánh ngôn ngữ"},
  "mode_note":{"immersion":"Chỉ dùng ngôn ngữ đang học để hiểu trực tiếp.","bilingual":"Ngôn ngữ học và hỗ trợ đặt cạnh nhau.","assisted":"Ngôn ngữ học là chính, hỗ trợ chỉ giải thích chỗ khó.","comparative":"So sánh 2–3 ngôn ngữ: từ, âm, ngữ pháp, ý nghĩa."},
  "dashboard":"Bảng điều khiển","progress":"Tiến độ","next":"Hoạt động tiếp theo","domains":"Lĩnh vực học","concepts":"Khái niệm liên ngôn ngữ",
  "listen":"Nghe","done":"Đánh dấu hoàn thành","completed":"Đã hoàn thành","open":"Mở lộ trình","related":"Khái niệm liên quan","context":"Ngữ cảnh",
  "engine":{"en":"Tiếng Anh — Word DNA: gốc từ, tiền tố, hậu tố, họ từ","fr":"Tiếng Pháp — âm vị, giống, chia động từ, hợp giống số","vi":"Tiếng Việt — âm tiết, thanh điệu, ghép vần, cấu tạo từ"}},
 "en": {"title":"Language Explorer","desc":"Learn English, French and Vietnamese according to each language's own nature: word structure, sounds, grammar, meaning and cross-language comparison.",
  "lead":"Do not learn every language the same way. Each language has its own structure — one shared ecosystem to explore and connect them.",
  "config":"Learning configuration","ui":"Interface language","learning":"Learning language","support":"Support language","mode":"Learning mode","age":"Age path",
  "ages":["Ages 3–5","Ages 6–8","Ages 9–11","Ages 12–14","Ages 15–18","18+"],
  "modes":{"immersion":"Immersion","bilingual":"Bilingual","assisted":"Assisted learning","comparative":"Comparative linguistics"},
  "mode_note":{"immersion":"Only the learning language, for direct comprehension.","bilingual":"Learning and support languages side by side.","assisted":"Learning language first; support only explains difficulty.","comparative":"Compare 2–3 languages: words, sounds, grammar, meaning."},
  "dashboard":"Dashboard","progress":"Progress","next":"Recommended next activity","domains":"Learning domains","concepts":"Cross-language concepts",
  "listen":"Listen","done":"Mark complete","completed":"Completed","open":"Open pathway","related":"Related concepts","context":"Context",
  "engine":{"en":"English — Word DNA: roots, prefixes, suffixes, word families","fr":"French — phonetics, gender, conjugation, agreement","vi":"Vietnamese — syllables, tones, rhyme building, word formation"}},
 "fr": {"title":"Explorateur des Langues","desc":"Apprendre l'anglais, le français et le vietnamien selon la nature de chaque langue : structure des mots, sons, grammaire, sens et comparaison.",
  "lead":"On n'apprend pas toutes les langues de la même façon. Chaque langue a sa structure — un écosystème commun pour les explorer et les relier.",
  "config":"Configuration d'apprentissage","ui":"Langue d'interface","learning":"Langue apprise","support":"Langue de soutien","mode":"Mode d'apprentissage","age":"Parcours par âge",
  "ages":["3–5 ans","6–8 ans","9–11 ans","12–14 ans","15–18 ans","18+"],
  "modes":{"immersion":"Immersion","bilingual":"Bilingue","assisted":"Apprentissage assisté","comparative":"Linguistique comparative"},
  "mode_note":{"immersion":"Uniquement la langue apprise, pour comprendre directement.","bilingual":"Langue apprise et langue de soutien côte à côte.","assisted":"La langue apprise d'abord ; le soutien explique les difficultés.","comparative":"Comparer 2–3 langues : mots, sons, grammaire, sens."},
  "dashboard":"Tableau de bord","progress":"Progression","next":"Activité suivante recommandée","domains":"Domaines d'apprentissage","concepts":"Concepts entre les langues",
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
var s=Object.assign({learning:'en',mode:'assisted',done:{}},load());
s.support=ui; /* support language follows the user's site language choice, no config table */
var pageLearning=document.querySelector('[data-lx-learning]');if(pageLearning)s.learning=pageLearning.dataset.lxLearning;
else if(!s.learning||s.learning===ui)s.learning=(ui==='en'?'fr':'en');
function apply(){document.querySelectorAll('[data-lx-mode-btn]').forEach(function(b){
  var on=b.dataset.lxModeBtn===s.mode;b.setAttribute('aria-pressed',on);b.classList.toggle('lx-on',on);});
 document.querySelectorAll('[data-lx-learning-chip]').forEach(function(b){
  b.classList.toggle('lx-on',b.dataset.lxLearningChip===s.learning);});
 document.querySelectorAll('[data-lx-mode-note]').forEach(function(el){el.style.display=el.dataset.lxModeNote===s.mode?'':'none';});
 document.querySelectorAll('[data-lx-expr]').forEach(function(el){var c=el.dataset.lxExpr;
  el.style.display=(s.mode==='comparative'||c===s.learning||(s.mode!=='immersion'&&c===s.support))?'':'none';});
 var total=document.querySelectorAll('[data-lx-complete]').length,done=0;
 document.querySelectorAll('[data-lx-complete]').forEach(function(b){var on=!!s.done[b.dataset.lxComplete];if(on)done++;
  b.textContent=on?b.dataset.doneLabel:b.dataset.todoLabel;b.setAttribute('aria-pressed',on);});
 var bar=document.getElementById('lx-progress');if(bar){bar.max=Math.max(total,1);bar.value=done;}
 var txt=document.getElementById('lx-progress-text');if(txt)txt.textContent=done+' / '+total;}
document.querySelectorAll('[data-lx-mode-btn]').forEach(function(b){b.addEventListener('click',function(){
 s.mode=b.dataset.lxModeBtn;save(s);apply();});});
document.querySelectorAll('[data-lx-learning-chip]').forEach(function(b){b.addEventListener('click',function(){
 s.learning=b.dataset.lxLearningChip;save(s);});});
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

def dashboard_html(ui, learning=None):
    """Compact dashboard only: no configuration table. Interface + support
    language follow the user's site language (route locale) automatically;
    learning language is chosen by opening a language card/engine."""
    u = UI[ui]
    chips = "".join(
        f'<a class="lx-chip" data-lx-learning-chip="{c}" href="/{ui}/learn/languages/{r}/">{NAMES[c]}</a>'
        for c, r in (("en", "english"), ("fr", "french"), ("vi", "vietnamese")))
    modes = "".join(
        f'<button type="button" class="lx-chip" data-lx-mode-btn="{m}" aria-pressed="false">{E(u["modes"][m])}</button>'
        for m in REGISTRY["modes"])
    attr = f' data-lx-learning="{learning}"' if learning else ""
    return f"""<section class="lx-card lx-dash" aria-label="{E(u['dashboard'])}"{attr}>
<p class="lx-dash-row"><strong>{E(u['learning'])}:</strong> {chips}</p>
<p class="lx-dash-row"><strong>{E(u['mode'])}:</strong> {modes}</p>
{''.join(f'<p data-lx-mode-note="{m}">{E(u["mode_note"][m])}</p>' for m in REGISTRY['modes'])}
<p class="lx-dash-row"><strong>{E(u['progress'])}:</strong> <span id="lx-progress-text">0 / 0</span></p>
<progress id="lx-progress" value="0" max="1"></progress></section>"""

def concepts_html(ui):
    u = UI[ui]; out = [f"<h2>{E(u['concepts'])}</h2>"]
    for c in REGISTRY["concepts"]:
        out.append(f'<section class="lx-card"><h3>{c["concept_id"]}</h3><div class="lx-grid">')
        for code, exprs in c["expressions"].items():
            for x in exprs:
                out.append(f"""<div data-lx-expr="{code}"><span class="lx-big">{E(x['form'])}</span>
 <span>{E(x['ipa'])}</span> <em>{E(x['pos'])}</em><p>{E(u['context'])}: {E(x['context'])}</p>
 <button data-lx-speak="{E(x['form'])}" data-lx-lang="{code}">🔊 {E(u['listen'])} {NAMES[code]}</button></div>""")
        out.append(f"</div><p>{E(u['related'])}: {', '.join(c['related'])}</p></section>")
    return "".join(out)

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
    u = UI[ui]; cards = []
    for lang in REGISTRY["languages"]:
        cards.append(f"""<article class="lx-card"><div class="lx-icon" style="color:{lang['color']}">{lang['icon']}</div>
<h3>{lang['native_name']}</h3><p>{E(u['engine'][lang['code']])}</p>
<p>{len(lang['domains'])} {E(u['domains'])}</p>
<a href="/{ui}/learn/languages/{lang['route']}/">{E(u['open'])} →</a></article>""")
    return f"""<main class="lx">{CSS}<h1>{E(u['title'])}</h1><p>{E(u['lead'])}</p>
{dashboard_html(ui)}<h2>{E(u['learning'])}</h2><div class="lx-grid">{''.join(cards)}</div>
{concepts_html(ui)}<h2>{E(u['next'])}</h2><div class="lx-grid">
{''.join(ACTIVITY[c].format(btn=complete_btn(ui, ACT_ID[c])) for c in ('en','fr','vi'))}</div>{JS}</main>"""

def engine_main(ui, lang):
    u = UI[ui]; code = lang["code"]
    domains = "".join(f'<span class="lx-chip">{i+1}. {E(d)}</span>' for i, d in enumerate(lang["domains"]))
    return f"""<main class="lx">{CSS}<p><a href="/{ui}/learn/languages/">← {E(u['title'])}</a></p>
<h1><span style="color:{lang['color']}">{lang['icon']}</span> {lang['native_name']}</h1>
<p>{E(u['engine'][code])}</p>{dashboard_html(ui, code)}
<h2>{E(u['domains'])}</h2><p>{domains}</p>
<h2>{E(u['next'])}</h2>{ACTIVITY[code].format(btn=complete_btn(ui, ACT_ID[code]))}
{concepts_html(ui)}{JS}</main>"""

def build(site: Path):
    out = []
    reg = site / "learn" / "language-explorer-registry.json"
    reg.parent.mkdir(parents=True, exist_ok=True)
    reg.write_text(json.dumps(REGISTRY, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for ui in LANGS:
        u = UI[ui]
        pages = [("languages", u["title"], u["desc"], entry_main(ui))]
        for lang in REGISTRY["languages"]:
            pages.append((f"languages/{lang['route']}", f"{lang['native_name']} · {u['title']}",
                          u["engine"][lang["code"]], engine_main(ui, lang)))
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
