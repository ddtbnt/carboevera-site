#!/usr/bin/env python3
"""Little Explorers: the L0 playroom for young children with a parent.

Writes site/{en,vi,fr}/learn/little/index.html from
publishing/learn/little-explorers.v1.json, reusing the site shell (head,
header, footer) of an existing Learn page so themes, language switch and
analytics behave exactly like the rest of /learn/. Static HTML carries every
word (names, numbers, tips); JavaScript only adds sound and the small games.
Idempotent: the page is rebuilt from the config on every run.
"""
from __future__ import annotations

import json
import re
import sys
from html import escape as E
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("en", "vi", "fr")
TEMPLATE = "learn/day-night"          # any Learn page: only its shell is reused
SPEECH = {"en": "en-US", "vi": "vi-VN", "fr": "fr-FR"}


def load(path: Path) -> dict:
    cfg = json.loads(path.read_text(encoding="utf-8"))
    ids = [a["id"] for a in cfg["activities"]]
    assert len(ids) == len(set(ids)), "duplicate activity id"
    stages = {s["id"] for s in cfg["stages"]}
    for a in cfg["activities"]:
        assert a["stage"] in stages, a["id"]
        for k in ("title", "ask", "tip"):
            assert set(a[k]) == set(LANGS) and all(a[k].values()), (a["id"], k)
        for it in a.get("items", []):
            assert set(it["name"]) == set(LANGS) and all(it["name"].values()), (a["id"], it["id"])
    for lang in LANGS:
        assert set(cfg["strings"][lang]) == set(cfg["strings"]["en"]), lang
    return cfg


def item_button(a: dict, it: dict, lang: str) -> str:
    name = it["name"][lang]
    if "hex" in it:
        face = f'<span class="lx-sw" style="background:{it["hex"]}"></span>'
    elif "svg" in it:
        face = f'<svg class="lx-shape" viewBox="0 0 100 100" aria-hidden="true">{it["svg"]}</svg>'
    elif a["kind"] == "where":
        face = f'<span class="lx-scene lx-{it["id"]}" aria-hidden="true"><i>📦</i><b>🐱</b></span>'
    else:
        face = f'<span class="lx-emo" aria-hidden="true">{it["icon"]}</span>'
    return f'<li><button type="button" class="lx-item" data-id="{it["id"]}" data-say="{E(name)}">{face}<b>{E(name)}</b></button></li>'


def static_body(a: dict, lang: str) -> str:
    k = a["kind"]
    if a.get("items"):
        return f'<ul class="lx-grid" data-for="{a["id"]}">' + "".join(item_button(a, it, lang) for it in a["items"]) + "</ul>"
    if k == "count":
        w = a["words"][lang]
        return '<ol class="lx-numbers">' + "".join(
            f'<li><button type="button" class="lx-item" data-say="{E(w[i])}"><span class="lx-num">{i + 1}</span>'
            f'<span class="lx-dots" aria-hidden="true">{a["things"][0] * (i + 1)}</span><b>{E(w[i])}</b></button></li>' for i in range(10)) + "</ol>"
    if k in ("compare", "more"):
        words = a["words"]
        return '<p class="lx-words">' + " · ".join(f'<button type="button" class="lx-chip" data-say="{E(v[lang])}">{E(v[lang])}</button>' for v in words.values()) + "</p>"
    return ""


def render_main(cfg: dict, lang: str, href) -> str:
    S = cfg["strings"][lang]
    nav, groups = [], []
    for st in cfg["stages"]:
        acts = [a for a in cfg["activities"] if a["stage"] == st["id"]]
        nav.append(f'<li class="lx-navg"><span>{st["icon"]} {E(st["title"][lang])}</span><ul>' + "".join(
            f'<li><a href="#{a["id"]}" aria-label="{E(a["title"][lang])}"><span aria-hidden="true">{a["icon"]}</span><b>{E(a["title"][lang])}</b></a></li>' for a in acts) + "</ul></li>")
        body = []
        for a in acts:
            ask = a["ask"][lang]
            body.append(
                f'<section class="lx-act" id="{a["id"]}" data-kind="{a["kind"]}" data-ask="{E(ask)}" aria-labelledby="lx-{a["id"]}-h">'
                f'<h3 id="lx-{a["id"]}-h"><span class="lx-big" aria-hidden="true">{a["icon"]}</span>{E(a["title"][lang])}</h3>'
                f'<div class="lx-play" aria-live="polite"></div>{static_body(a, lang)}'
                f'<details class="lx-tip"><summary>👪 {E(S["parents"])}</summary><p>{E(a["tip"][lang])}</p></details></section>')
        groups.append(
            f'<section class="lx-stage" id="stage-{st["id"].lower()}" aria-labelledby="lx-{st["id"]}-h">'
            f'<h2 id="lx-{st["id"]}-h"><span aria-hidden="true">{st["icon"]}</span> {E(st["title"][lang])} <small>{"–".join(st["levels"])}</small></h2>'
            f'<div class="lx-acts">{"".join(body)}</div></section>')
    nxt = "".join(f'<li><a href="{href(lang, r)}">{E(t)}</a></li>' for r, t in cfg["_next_labels"][lang])
    data = {a["id"]: {k: a[k] for k in ("kind",) } | ({"words": a["words"][lang]} if a["kind"] == "count" else {})
            | ({"words": {k: v[lang] for k, v in a["words"].items()}} if a["kind"] in ("compare", "more") else {})
            | ({"things": a["things"]} if "things" in a else {})
            | ({"items": [{"id": it["id"], "name": it["name"][lang], "icon": it.get("icon", "")} for it in a["items"]]} if a.get("items") else {})
            for a in cfg["activities"]}
    js_cfg = json.dumps({"lang": SPEECH[lang], "yes": S["yes"], "try": S["try"], "again": S["again"], "on": S["sound_on"], "off": S["sound_off"], "acts": data},
                        ensure_ascii=False).replace("</", "<\\/")
    return (
        f'<main data-ce-depth="{" ".join(cfg["levels"])}" data-ce-kind="playroom" class="lx">{STYLE}<section class="block"><div class="wrap">'
        f'<p><a href="{href(lang, "learn/")}">{E(S["back"])}</a></p>'
        f'<header class="lx-hero"><p class="eyebrow lx-eyebrow">{E(S["eyebrow"])}</p><h1 class="lx-h1">🧸 {E(S["title"])}</h1>'
        f'<p class="lx-lead">{E(S["lead"])}</p><button type="button" class="lx-sound" id="lxSound" aria-pressed="true" hidden>🔊 {E(S["sound_on"])}</button>'
        f'<details class="lx-tip"><summary>👪 {E(S["parents"])}</summary><p>{E(S["parent_note"])}</p></details></header>'
        f'<nav class="lx-nav" aria-label="{E(S["title"])}"><ul>{"".join(nav)}</ul></nav>'
        f'{"".join(groups)}'
        f'<section class="lx-next" aria-labelledby="lx-next-h"><h2 id="lx-next-h">🚀 {E(S["next"])}</h2><ul>{nxt}</ul></section>'
        f'</div></section><script type="application/json" id="lxData">{js_cfg}</script></main>\n<script>{SCRIPT}</script>')


STYLE = """<style>
.lx .wrap{max-width:1100px}
.lx-hero{text-align:center;padding:12px 0 6px}
.lx-eyebrow{color:var(--gold2);letter-spacing:.12em;text-transform:uppercase;font-size:.78rem;font-weight:700;margin:0}
.lx-h1{font-family:var(--font-display);color:var(--heading);font-size:clamp(2.2rem,7vw,4rem);margin:.15em 0}
.lx-lead{font-size:clamp(1.1rem,2.6vw,1.5rem);color:var(--text);margin:0 0 14px}
.lx-sound{min-height:52px;padding:0 24px;border-radius:999px;border:0;background:var(--action-bg);color:var(--action-text);font:inherit;font-weight:800;font-size:1.05rem;cursor:pointer}
.lx-sound[aria-pressed=false]{background:var(--surface-raised);color:var(--text);border:1px solid var(--border)}
.lx-tip{margin:12px auto 0;max-width:640px;text-align:left}.lx-tip summary{cursor:pointer;font-weight:700;color:var(--text-muted);min-height:40px;display:flex;align-items:center}
.lx-tip p{margin:4px 0;color:var(--text-muted)}
.lx-nav ul{list-style:none;margin:0;padding:0}
.lx-nav>ul{display:grid;gap:14px;margin:22px 0}
.lx-navg>span{display:block;font-weight:800;color:var(--heading);margin:0 0 8px}
.lx-navg ul{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));gap:10px}
.lx-navg a{display:flex;flex-direction:column;align-items:center;gap:6px;padding:14px 6px;border-radius:24px;background:var(--surface);border:2px solid var(--border);text-decoration:none;color:var(--text);text-align:center;transition:transform .18s ease}
.lx-navg a:hover,.lx-navg a:focus-visible{transform:translateY(-4px) rotate(-2deg);border-color:var(--gold2)}
.lx-navg a span{font-size:2.6rem;line-height:1}.lx-navg a b{font-size:.88rem}
.lx-stage h2{font-family:var(--font-display);color:var(--heading);font-size:clamp(1.4rem,3.4vw,2rem);margin:36px 0 12px}
.lx-stage h2 small{font-size:.55em;color:var(--text-muted);border:1px solid var(--border);border-radius:999px;padding:2px 10px;vertical-align:middle}
.lx-acts{display:grid;gap:18px}
.lx-act{background:var(--surface);border:1px solid var(--border);border-radius:28px;padding:clamp(14px,3vw,26px);scroll-margin-top:90px}
.lx-act h3{display:flex;align-items:center;gap:12px;margin:0 0 10px;font-family:var(--font-display);color:var(--heading);font-size:1.5rem}
.lx-big{font-size:2.4rem;line-height:1}
.lx-play{min-height:0}
.lx-play:not(:empty){margin:4px 0 14px;padding:14px;border-radius:22px;background:var(--surface-raised);text-align:center}
.lx-ask{display:flex;justify-content:center;align-items:center;gap:10px;flex-wrap:wrap;font-size:clamp(1.2rem,3vw,1.6rem);font-weight:800;color:var(--heading);margin:0 0 10px}
.lx-ask button,.lx-chip{min-width:48px;min-height:48px;border-radius:999px;border:1px solid var(--border);background:var(--surface);color:var(--text);font:inherit;font-weight:700;cursor:pointer;padding:0 14px}
.lx-grid,.lx-numbers,.lx-opts{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:12px}
.lx-item,.lx-opts button,.lx-row button{width:100%;min-height:110px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:8px;padding:10px;border-radius:24px;border:3px solid var(--border);background:var(--surface);color:var(--text);font:inherit;cursor:pointer;transition:transform .15s ease,border-color .15s ease}
.lx-item:hover,.lx-item:focus-visible,.lx-opts button:hover,.lx-row button:hover{transform:scale(1.05);border-color:var(--gold2)}
.lx-item b{font-size:1.05rem}
.lx-sw{width:64px;height:64px;border-radius:50%;border:3px solid rgba(0,0,0,.25)}
.lx-shape{width:68px;height:68px;fill:#F4B400;stroke:rgba(0,0,0,.35);stroke-width:3}
.lx-emo{font-size:3.2rem;line-height:1}
.lx-num{font-size:2.2rem;font-weight:800;color:var(--heading);line-height:1}
.lx-dots{font-size:.9rem;letter-spacing:-.1em;word-break:break-all;max-width:100%}
.lx-scene{position:relative;width:84px;height:76px;display:block}
.lx-scene i,.lx-scene b{position:absolute;font-style:normal;line-height:1}
.lx-scene i{font-size:44px;left:20px;top:22px}.lx-scene b{font-size:26px}
.lx-in b{left:30px;top:34px}.lx-on b{left:30px;top:0}.lx-under b{left:30px;top:56px;font-size:20px}.lx-beside b{left:62px;top:36px}
.lx-under i{top:10px}
.lx-show{display:flex;justify-content:center;align-items:flex-end;gap:18px;flex-wrap:wrap;margin:6px 0 12px}
.lx-show button{border:3px solid var(--border);background:var(--surface);border-radius:24px;padding:12px 16px;cursor:pointer;line-height:1;min-width:96px;min-height:96px;transition:transform .15s ease}
.lx-show button:hover{transform:scale(1.05);border-color:var(--gold2)}
.lx-group{display:flex;flex-wrap:wrap;justify-content:center;gap:4px;max-width:180px;font-size:2rem}
.lx-tap{font-size:2.6rem;border:0!important;background:none!important;min-width:0!important;min-height:0!important;padding:4px!important}
.lx-tap.done{opacity:.35;transform:scale(.9)}
.lx-seq{display:flex;justify-content:center;gap:10px;font-size:2.6rem;flex-wrap:wrap;margin:0 0 12px}
.lx-seq .q{display:inline-grid;place-items:center;width:58px;height:58px;border-radius:16px;border:3px dashed var(--gold2);font-size:1.8rem;color:var(--heading)}
.lx-opts{grid-template-columns:repeat(auto-fit,minmax(90px,120px));justify-content:center}
.lx-opts button{min-height:90px;font-size:2.4rem}
.lx-row{display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin:0 0 10px;min-height:60px}
.lx-row button{width:auto;min-width:96px;min-height:96px;font-size:2.4rem}
.lx-row.made span{font-size:2.4rem}
.lx-yay{display:block;font-size:2.4rem;animation:lx-pop .6s ease}
.lx-no{animation:lx-shake .4s ease}
@keyframes lx-pop{0%{transform:scale(.3)}60%{transform:scale(1.25)}100%{transform:none}}
@keyframes lx-shake{25%{transform:translateX(-8px)}75%{transform:translateX(8px)}}
.lx-again{min-height:48px;padding:0 20px;border-radius:999px;border:0;background:var(--action-bg);color:var(--action-text);font:inherit;font-weight:800;cursor:pointer;margin-top:10px}
.lx-next ul{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:10px}
.lx-next a{display:inline-flex;align-items:center;min-height:48px;padding:0 18px;border-radius:999px;border:1px solid var(--border);background:var(--surface);color:var(--text);text-decoration:none;font-weight:700}
.lx-next h2{font-family:var(--font-display);color:var(--heading);margin:36px 0 10px}
.lx a:focus-visible,.lx button:focus-visible,.lx summary:focus-visible{outline:3px solid var(--gold2);outline-offset:3px}
html[data-theme="white"] .lx-eyebrow{color:#8A5A12}html[data-theme="white"] .lx-sound,html[data-theme="white"] .lx-again{background:#0369A1}
@media(max-width:520px){.lx-grid,.lx-numbers{grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}.lx-item{min-height:92px;padding:8px 4px;border-radius:20px}.lx-sw{width:48px;height:48px}.lx-shape{width:52px;height:52px}.lx-emo{font-size:2.6rem}.lx-item b{font-size:.92rem}.lx-navg ul{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(prefers-reduced-motion:reduce){.lx *{animation:none!important;transition:none!important}}
</style>"""

SCRIPT = r"""
(function(){
var D=document,cfg=JSON.parse(D.getElementById('lxData').textContent),sound=true,btn=D.getElementById('lxSound');
var canSpeak='speechSynthesis' in window&&typeof SpeechSynthesisUtterance!=='undefined';
try{sound=localStorage.getItem('ce-little-sound')!=='off';}catch(e){}
function say(t){if(!sound||!canSpeak||!t)return;try{speechSynthesis.cancel();var u=new SpeechSynthesisUtterance(t);u.lang=cfg.lang;u.rate=.85;speechSynthesis.speak(u);}catch(e){}}
function paintBtn(){if(!btn)return;btn.setAttribute('aria-pressed',sound?'true':'false');btn.textContent=(sound?'🔊 ':'🔇 ')+(sound?cfg.on:cfg.off);}
if(btn&&canSpeak){btn.hidden=false;paintBtn();btn.addEventListener('click',function(){sound=!sound;try{localStorage.setItem('ce-little-sound',sound?'on':'off');}catch(e){}paintBtn();if(sound)say(cfg.on);});}
function el(tag,cls,txt){var e=D.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e;}
function rnd(n){return Math.floor(Math.random()*n);}
function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=rnd(i+1),t=a[i];a[i]=a[j];a[j]=t;}return a;}
function fill(t,x){t=t.indexOf('{x}')<0?t:t.replace('{x}',x);return t.charAt(0).toUpperCase()+t.slice(1);}
function yay(play,again){var y=el('span','lx-yay','🎉 '+cfg.yes);play.appendChild(y);say(cfg.yes);var b=el('button','lx-again','🔁 '+cfg.again);b.type='button';b.addEventListener('click',again);play.appendChild(b);}
function no(node){node.classList.remove('lx-no');void node.offsetWidth;node.classList.add('lx-no');say(cfg.try);}
function ask(play,text){var p=el('p','lx-ask');p.appendChild(el('span',null,text));var r=el('button',null,'🔊');r.type='button';r.setAttribute('aria-label',text);r.addEventListener('click',function(){say(text);});p.appendChild(r);play.appendChild(p);say(text);}
/* every static word can be heard */
D.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-say]');if(b)say(b.getAttribute('data-say'));});
var games={
 find:function(sec,A,play){var grid=sec.querySelector('.lx-grid'),target=null;
   function round(){play.textContent='';target=A.items[rnd(A.items.length)];ask(play,fill(sec.dataset.ask,target.name));}
   grid.addEventListener('click',function(e){var b=e.target.closest('.lx-item');if(!b||!target)return;
     if(b.dataset.id===target.id){target=null;setTimeout(function(){play.textContent='';yay(play,round);},450);}else{no(b);}});
   round();},
 count:function(sec,A,play){function round(){play.textContent='';var n=1+rnd(10),th=A.things[rnd(A.things.length)],k=0;ask(play,sec.dataset.ask);
     var row=el('div','lx-show');for(var i=0;i<n;i++){var t=el('button','lx-tap',th);t.type='button';t.addEventListener('click',function(){if(this.classList.contains('done'))return;this.classList.add('done');say(A.words[k]);k++;});row.appendChild(t);}play.appendChild(row);
     var opts=el('ul','lx-opts'),c=shuffle([n,((n+rnd(3))%10)+1,((n+4+rnd(4))%10)+1]).filter(function(v,i,a){return a.indexOf(v)===i;});
     c.forEach(function(v){var li=el('li'),b=el('button',null,String(v));b.type='button';b.addEventListener('click',function(){if(v===n){play.textContent='';yay(play,round);}else no(b);});li.appendChild(b);opts.appendChild(li);});play.appendChild(opts);}
   round();},
 compare:function(sec,A,play){function round(){play.textContent='';var th=A.things[rnd(A.things.length)],want=rnd(2)?'big':'small';ask(play,fill(sec.dataset.ask,A.words[want]));
     var row=el('div','lx-show'),sizes=shuffle([[3.6,'big'],[1.6,'small']]);sizes.forEach(function(s){var b=el('button',null,th);b.type='button';b.style.fontSize=s[0]+'rem';b.addEventListener('click',function(){if(s[1]===want){play.textContent='';yay(play,round);}else no(b);});row.appendChild(b);});play.appendChild(row);}
   round();},
 more:function(sec,A,play){function round(){play.textContent='';var th=A.things[rnd(A.things.length)],want=rnd(2)?'more':'fewer',a=1+rnd(5),b=a+1+rnd(3);ask(play,fill(sec.dataset.ask,A.words[want]));
     var row=el('div','lx-show');shuffle([a,b]).forEach(function(n){var g=el('button','lx-group');g.type='button';g.textContent=new Array(n+1).join(th);g.setAttribute('aria-label',String(n));
       g.addEventListener('click',function(){var ok=want==='more'?n===b:n===a;if(ok){play.textContent='';yay(play,round);}else no(g);});row.appendChild(g);});play.appendChild(row);}
   round();},
 where:function(sec,A,play){var grid=sec.querySelector('.lx-grid'),target=null;
   function round(){play.textContent='';target=A.items[rnd(A.items.length)];ask(play,sec.dataset.ask);var s=el('span','lx-scene lx-'+target.id);s.style.margin='0 auto';s.style.transform='scale(1.6)';s.style.height='110px';
     s.appendChild(el('i',null,'📦'));s.appendChild(el('b',null,'🐱'));play.appendChild(s);}
   grid.addEventListener('click',function(e){var b=e.target.closest('.lx-item');if(!b||!target)return;if(b.dataset.id===target.id){target=null;setTimeout(function(){play.textContent='';yay(play,round);},450);}else no(b);});
   round();},
 pattern:function(sec,A,play){function round(){play.textContent='';var pool=shuffle(A.things),kinds=[[0,1],[0,0,1],[0,1,2]][rnd(3)],len=kinds.length===2?5:6,seq=[];
     for(var i=0;i<len+1;i++)seq.push(pool[kinds[i%kinds.length]]);var ans=seq.pop();ask(play,sec.dataset.ask);
     var line=el('div','lx-seq');seq.forEach(function(x){line.appendChild(el('span',null,x));});line.appendChild(el('span','q','?'));play.appendChild(line);
     var opts=el('ul','lx-opts');shuffle([ans,pool[3],pool[kinds.length===3?0:2]].filter(function(v,i,a){return a.indexOf(v)===i;})).forEach(function(v){var li=el('li'),b=el('button',null,v);b.type='button';
       b.addEventListener('click',function(){if(v===ans){play.textContent='';yay(play,round);}else no(b);});li.appendChild(b);opts.appendChild(li);});play.appendChild(opts);}
   round();},
 order:function(sec,A,play){function round(){play.textContent='';ask(play,sec.dataset.ask);var made=el('div','lx-row made'),row=el('div','lx-row'),k=0;
     shuffle(A.items).forEach(function(it){var b=el('button',null,it.icon);b.type='button';b.setAttribute('aria-label',it.name);
       b.addEventListener('click',function(){if(it.id===A.items[k].id){say(it.name);k++;made.appendChild(el('span',null,it.icon));b.remove();if(k===A.items.length)setTimeout(function(){play.textContent='';yay(play,round);},500);}else no(b);});row.appendChild(b);});
     play.appendChild(made);play.appendChild(row);}
   round();}
};
D.querySelectorAll('.lx-act').forEach(function(sec){var A=cfg.acts[sec.id],play=sec.querySelector('.lx-play'),g=A&&games[A.kind];if(g&&play)g(sec,A,play);});
})();
"""


def head_for(page: str, lang: str, title: str, desc: str) -> str:
    head = page[:page.find("<body")]
    head = head.replace(f"/{TEMPLATE}/", "/learn/little/")
    head = re.sub(r"<title>[^<]*</title>", f"<title>{E(title)} | CarboEvera</title>", head, count=1)
    for pat in (r'(<meta name="description" content=")[^"]*', r'(<meta property="og:description" content=")[^"]*', r'(<meta name="twitter:description" content=")[^"]*'):
        head = re.sub(pat, lambda m: m.group(1) + E(desc, quote=True), head, count=1)
    for pat in (r'(<meta property="og:title" content=")[^"]*', r'(<meta name="twitter:title" content=")[^"]*'):
        head = re.sub(pat, lambda m: m.group(1) + E(title, quote=True), head, count=1)
    return head


def shell(site: Path, lang: str, slug: str, title: str, desc: str, main_html: str) -> str:
    """A full page at /{lang}/learn/<slug>/ around main_html, in the shell of a Learn page."""
    tpl = (site / lang / TEMPLATE / "index.html").read_text(encoding="utf-8")
    a, b = tpl.find("<main"), tpl.find("</main>")
    body_open = re.sub(rf'href="/(en|vi|fr)/{TEMPLATE}/" data-ce-lang=', rf'href="/\1/learn/{slug}/" data-ce-lang=', tpl[tpl.find("<body"):a])
    assert f"/{TEMPLATE}/" not in body_open, "template route left in header"
    after = tpl[b + len("</main>"):]
    # drop the template lesson's own inline script, keep site scripts and footer
    after = re.sub(r"^\n<script>\n\(function\(\)\{var c=document\.getElementById\('lessonCanvas'\).*?</script>", "", after, count=1, flags=re.S)
    assert "lessonCanvas" not in after, "template script not removed"
    head = head_for(tpl, lang, title, desc).replace("/learn/little/", f"/learn/{slug}/")
    return head + body_open + main_html + after


def build(site: Path, cfg_path: Path) -> list[Path]:
    cfg = load(cfg_path)
    out = []
    for lang in LANGS:
        def href(l, route):
            assert (site / l / route.split("#")[0] / "index.html").is_file(), f"unknown route /{l}/{route}"
            return f"/{l}/{route}"
        cfg["_next_labels"] = {l: [] for l in LANGS}
        for r in cfg["next"]:
            src = (site / lang / r / "index.html").read_text(encoding="utf-8")
            t = re.search(r'<h2 class="sec">(.*?)</h2>', src, re.S).group(1).strip()
            cfg["_next_labels"][lang].append((r, re.sub(r"<[^>]+>", "", t)))
        S = cfg["strings"][lang]
        page = shell(site, lang, cfg["slug"], S["title"], S["desc"], render_main(cfg, lang, href))
        path = site / lang / "learn" / cfg["slug"] / "index.html"
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists() or path.read_text(encoding="utf-8") != page:
            path.write_text(page, encoding="utf-8")
        out.append(path)
    return out


def main(argv: list[str]) -> int:
    site = ROOT / "site"
    for p in build(site, ROOT / "publishing" / "learn" / "little-explorers.v1.json"):
        print("little explorers:", p.relative_to(site))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
