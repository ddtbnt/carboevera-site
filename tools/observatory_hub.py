"""Generate Observatory hub + story pages from observatory_registry records.
Reuses the site preface shell (header/mega menu/themes) like publish_stories.
"""
import html, json, re
from pathlib import Path
from observatory_registry import DOMAINS, CONCEPT_SLUG, CONCEPT_LABEL, shard_records, manifest

E = lambda s: html.escape(str(s), quote=True)
BASE = "https://carboevera.com"
L = {
 "vi": dict(name="Tản mạn", hero="Những câu chuyện đời thường mở ra câu hỏi khoa học & biện chứng",
   lead="Tản mạn kết nối câu chuyện đời thường với tư duy khoa học — kể chuyện để mở câu hỏi, không để chứng minh sẵn một kết luận.",
   search="Tìm truyện, câu hỏi, chủ đề…", all="Tất cả", featured="Nổi bật", newest="Mới nhất", title="Tiêu đề",
   more="Xem thêm", empty="Chưa có truyện khớp bộ lọc này.", stories="truyện", question="Câu hỏi trung tâm",
   story="Câu chuyện", deeper="Nhìn sâu hơn", ideas="Tư tưởng & bằng chứng", boundary="Giới hạn",
   explore="Khám phá tiếp", prev="Truyện trước", next="Truyện sau", related="Truyện liên quan",
   layers=("Quan sát — điều gì đã xảy ra?","Diễn giải — nhân vật hiểu sự việc thế nào?",
     "Giải thích — khái niệm, cơ chế, điều kiện nào giúp lý giải?","Giới hạn — điều gì chưa được chứng minh?"),
   boundary_text="Câu chuyện này mở ra một câu hỏi; nó không tự chứng minh một quy luật phổ quát. Kết luận cần bằng chứng và bối cảnh rộng hơn một tình huống.",
   planned="khái niệm dự kiến, chưa có bài Wiki", minutes="phút đọc", review="bản ngắn đang phản biện",
   fr_note="", domains="Sáu cửa sổ khám phá đời sống"),
 "en": dict(name="Observatory", hero="Everyday stories that open scientific & dialectical questions",
   lead="The Observatory connects everyday stories with scientific thinking — stories open questions; they do not prove conclusions in advance.",
   search="Search stories, questions, themes…", all="All", featured="Featured", newest="Newest", title="Title",
   more="Show more", empty="No story matches this filter yet.", stories="stories", question="Central question",
   story="The Story", deeper="Look Deeper", ideas="Ideas & Evidence", boundary="The Boundary",
   explore="Explore Further", prev="Previous story", next="Next story", related="Related stories",
   layers=("Observation — what happened?","Interpretation — how do the characters read it?",
     "Explanation — which concepts, mechanisms and conditions help?","Boundary — what remains unproven?"),
   boundary_text="This story opens a question; it does not by itself prove a universal rule. Conclusions need evidence and a wider context than one situation.",
   planned="planned concept, no Wiki article yet", minutes="min read", review="short review edition",
   fr_note="", domains="Six windows onto everyday life"),
 "fr": dict(name="Observatoire", hero="Des histoires du quotidien qui ouvrent des questions scientifiques",
   lead="L'Observatoire relie les histoires du quotidien à la pensée scientifique — raconter pour ouvrir une question, non pour prouver une conclusion.",
   search="Rechercher une histoire, une question…", all="Tout", featured="À la une", newest="Récents", title="Titre",
   more="Afficher plus", empty="Aucune histoire ne correspond encore à ce filtre.", stories="histoires", question="Question centrale",
   story="L'histoire", deeper="Regarder de plus près", ideas="Idées & preuves", boundary="La limite",
   explore="Explorer plus loin", prev="Histoire précédente", next="Histoire suivante", related="Histoires liées",
   layers=("Observation — que s'est-il passé ?","Interprétation — comment les personnages le lisent-ils ?",
     "Explication — quels concepts, mécanismes et conditions aident ?","Limite — qu'est-ce qui reste à prouver ?"),
   boundary_text="Cette histoire ouvre une question ; elle ne prouve pas à elle seule une règle universelle.",
   planned="concept prévu, pas encore d'article Wiki", minutes="min de lecture", review="édition courte en relecture",
   fr_note="Les autres histoires sont en cours de traduction française.", domains="Six fenêtres sur la vie quotidienne"),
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
.obs-article p{margin:0 0 1em}.obs-layer{border-left:4px solid var(--gold2,#c9a227);padding:.4rem 1rem;margin:1rem 0}
.obs-boundary{border:1px dashed var(--border,#8888);border-radius:16px;padding:1rem}
.obs-nav{display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;margin:2rem 0}
.obs-fontbtn{font:inherit;border:1px solid var(--border,#8888);background:transparent;color:inherit;border-radius:999px;padding:.2em .9em;cursor:pointer}
"""

def shell(out_site, lang):
    s = (out_site/lang/"preface/index.html").read_text(encoding="utf-8")
    main = s.index('<main id="main"'); footer = s.index('<footer', main)
    prefix = re.sub(r"<!--.*?-->", "", s[:main], flags=re.S)
    prefix = re.sub(r"<title>.*?</title>|<link rel=\"(?:canonical|alternate)\"[^>]*>"
                    r'|<meta (?:name="(?:description|robots|twitter:[^"]+)"|property="og:[^"]+")[^>]*>', "", prefix, flags=re.S)
    prefix = re.sub(r'<script type="application/ld\+json">.*?</script>', "", prefix, flags=re.S)
    return prefix, s[footer:]

def head(prefix, lang, route, title, desc, schema=None, langs=("vi","en","fr")):
    alt = "".join(f'<link rel="alternate" hreflang="{l}" href="{BASE}/{l}/{route}/">' for l in langs)
    meta = (f"<title>{E(title)} | CarboEvera</title><meta name=\"description\" content=\"{E(desc)}\">"
            f'<link rel="canonical" href="{BASE}/{lang}/{route}/">{alt}'
            f'<link rel="alternate" hreflang="x-default" href="{BASE}/en/{route}/">'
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

def prose_html(text):
    out = []
    for para in re.split(r"\n\s*\n", text.strip()):
        para = E(para.strip())
        para = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", para)
        para = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", para)
        out.append(f"<p>{para}</p>")
    return "\n".join(out)

def hub_page(out_site, lang, records):
    t = L[lang]; prefix, footer = shell(out_site, lang)
    mine = [r for r in records if lang in r["i18n"]]
    counts = {d: sum(1 for r in mine if r["primary_domain"]==d or d in r["related_domains"]) for d in DOMAINS}
    domains = "".join(
        f'<div class="obs-domain"><button type="button" data-domain="{d}">'
        f"<strong>{E(DOMAINS[d][lang][0])}</strong><p>{E(DOMAINS[d][lang][1])}</p>"
        f'<span class="obs-count">{counts[d]} {t["stories"]}</span></button></div>' for d in DOMAINS)
    concepts = sorted({c for r in mine for c in r["wiki_concepts"]})
    themes = sorted({x for r in mine for x in r["themes"]})
    li = ("vi","en","fr").index(lang)
    opts_c = "".join(f'<option value="{c}">{E(CONCEPT_LABEL[c][li])}</option>' for c in concepts)
    opts_t = "".join(f'<option value="{E(x)}">{E(x)}</option>' for x in themes)
    noscript = "".join(f'<li><a href="{r["i18n"][lang]["url"]}">{E(r["i18n"][lang]["title"])}</a></li>' for r in mine)
    schema = {"@context":"https://schema.org","@type":"CollectionPage","name":t["name"],
              "url":f"{BASE}/{lang}/observatory/","inLanguage":lang}
    body = f"""<main id="main"><div class="obs-wrap">
<section class="obs-hero"><p class="obs-kicker">CarboEvera · {E(t['name'])}</p>
<h1>{E(t['hero'])}</h1><p>{E(t['lead'])}</p>
<p class="obs-count">{len(mine)} {t['stories']}</p>{('<p>'+E(t['fr_note'])+'</p>') if t['fr_note'] else ''}</section>
<h2>{E(t['domains'])}</h2><div class="obs-domains">{domains}</div>
<div class="obs-toolbar" role="search">
<input id="obsQ" type="search" placeholder="{E(t['search'])}" aria-label="{E(t['search'])}">
<select id="obsDomain"><option value="">{E(t['all'])}</option>{''.join(f'<option value="{d}">{E(DOMAINS[d][lang][0])}</option>' for d in DOMAINS)}</select>
<select id="obsTheme"><option value="">{E(t['all'])}</option>{opts_t}</select>
<select id="obsConcept"><option value="">{E(t['all'])}</option>{opts_c}</select>
<select id="obsSort"><option value="featured">{E(t['featured'])}</option><option value="newest">{E(t['newest'])}</option><option value="title">{E(t['title'])}</option></select>
</div><p id="obsCount" class="obs-count"></p>
<div id="obsGrid" class="obs-grid"></div><p id="obsEmpty" hidden>{E(t['empty'])}</p>
<button id="obsMore" class="obs-fontbtn" type="button">{E(t['more'])}</button>
<noscript><ul>{noscript}</ul></noscript></div></main>
<script>
const LANG={json.dumps(lang)},PAGE=12;let ALL=[],shown=PAGE;
const norm=s=>s.toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/đ/g,'d');
const $=id=>document.getElementById(id);
async function load(){{const m=await(await fetch('/observatory/registry/manifest.json')).json();
 const shards=m.languages[LANG].shards;
 const parts=await Promise.all(shards.map(s=>fetch(s.url).then(r=>r.json())));
 ALL=parts.flat();const p=new URLSearchParams(location.search);
 if(p.get('domain'))$('obsDomain').value=p.get('domain');if(p.get('q'))$('obsQ').value=p.get('q');
 if(p.get('theme'))$('obsTheme').value=p.get('theme');if(p.get('concept'))$('obsConcept').value=p.get('concept');
 render();}}
function filtered(){{const q=norm($('obsQ').value),d=$('obsDomain').value,th=$('obsTheme').value,c=$('obsConcept').value;
 let r=ALL.filter(x=>(!q||x.search.includes(q))&&(!d||x.primary_domain===d||x.related_domains.includes(d))
  &&(!th||x.themes.includes(th))&&(!c||x.wiki_concepts.includes(c)));
 const s=$('obsSort').value;
 r.sort((a,b)=>s==='title'?a.title.localeCompare(b.title):s==='newest'?b.published.localeCompare(a.published)||b.id.localeCompare(a.id)
  :(b.featured-a.featured)||a.id.localeCompare(b.id));return r;}}
function render(){{const r=filtered();
 $('obsCount').textContent=r.length+' / '+ALL.length;
 $('obsEmpty').hidden=r.length>0;$('obsMore').hidden=shown>=r.length;
 $('obsGrid').innerHTML=r.slice(0,shown).map(x=>`<article class="obs-card">
  <p class="obs-meta">${{x.id}} · ${{x.primary_domain}} · ${{x.reading_minutes}} {t['minutes']}</p>
  <h3><a href="${{x.url}}">${{x.title}}</a></h3><p class="obs-q">“${{x.question}}”</p><p>${{x.summary}}</p>
  <p>${{x.themes.map(y=>`<span class="obs-pill">${{y}}</span>`).join('')}}</p></article>`).join('');
 const p=new URLSearchParams();const d=$('obsDomain').value,q=$('obsQ').value;
 if(d)p.set('domain',d);if(q)p.set('q',q);if($('obsTheme').value)p.set('theme',$('obsTheme').value);
 if($('obsConcept').value)p.set('concept',$('obsConcept').value);
 history.replaceState(null,'',p.toString()?'?'+p:location.pathname);}}
for(const id of['obsQ','obsDomain','obsTheme','obsConcept','obsSort'])
 $(id).addEventListener('input',()=>{{shown=PAGE;render();}});
document.querySelectorAll('[data-domain]').forEach(b=>b.onclick=()=>{{$('obsDomain').value=b.dataset.domain;shown=PAGE;render();}});
$('obsMore').onclick=()=>{{shown+=PAGE;render();}};load();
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
    body = f"""<main id="main"><div class="obs-wrap obs-article" id="obsArticle">
<p class="obs-meta"><a href="/{lang}/observatory/">{E(t['name'])}</a> · {rec['id']} ·
{E(DOMAINS[rec['primary_domain']][lang][0])} · {rec['reading_minutes']} {E(t['minutes'])}
{(' · '+E(t['review'])) if rec['status']=='review' else ''}</p>
<h1>{E(x['title'])}</h1>
<p><button class="obs-fontbtn" type="button" onclick="obsFont(-1)">A−</button>
<button class="obs-fontbtn" type="button" onclick="obsFont(1)">A+</button></p>
<h2>01 · {E(t['story'])}</h2>{prose_html(story_text)}
<h2>02 · {E(t['question'])}</h2><p class="obs-q">“{E(x['question'])}”</p>
<h2>03 · {E(t['deeper'])}</h2>{layers}
<h2>04 · {E(t['ideas'])}</h2><p>{concepts}</p>{planned}
<h2>05 · {E(t['boundary'])}</h2><div class="obs-boundary"><p>{E(t['boundary_text'])}</p></div>
<h2>06 · {E(t['explore'])}</h2><p>{concepts} · <a href="/{lang}/learn/">Learn</a> · <a href="/{lang}/wiki/">Wiki</a></p>
<h3>{E(t['related'])}</h3><ul>{rel}</ul>
<nav class="obs-nav">{nav}</nav></div></main>
<script>let obsScale=parseFloat(localStorage.getItem('ce-obs-scale')||'1');
function obsFont(d){{obsScale=Math.min(1.6,Math.max(.8,obsScale+d*.1));
localStorage.setItem('ce-obs-scale',obsScale);applyObs();}}
function applyObs(){{document.getElementById('obsArticle').style.fontSize=
'calc(var(--ce-body-size) * '+obsScale+')';}}applyObs();</script>"""
    return head(prefix, lang, f"observatory/{rec['slug']}", x["title"], x["summary"], schema, langs=tuple(rec["i18n"])) + body + footer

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
