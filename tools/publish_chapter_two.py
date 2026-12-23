"""Install the approved English CH-000-002 after generating the old review edition."""
from hashlib import sha256
from html import escape as e
import json
from pathlib import Path
import re
from publish_chapter_two_review import review_shell
from publish_stories import ROOT, write
from publish_reader_journey import controls_with_print, print_dialog, put_asset

DATA = Path("publishing/chapter-two")
ROUTE = "/en/read/the-girl-who-wandered/"
LEGACY = "/en/read/the-girl-who-wandered-review/"
TITLE = "The Girl Who Wandered"

def opt_notes(source):
    def links(value):
        return re.sub(r'\[([^\]]+)\]\((https://[^ )]+)\)', r'<a href="\2">\1</a>', e(value))
    return ''.join('<h3>'+e(p[4:])+'</h3>' if p.startswith('### ') else '<p>'+links(p)+'</p>'
                   for p in source.splitlines() if p.strip())

def replace_once(text, pattern, value, flags=0):
    result, count = re.subn(pattern, lambda _: value, text, flags=flags)
    assert count == 1, (pattern,count)
    return result

def main():
    meta = json.loads((DATA/'publication.json').read_text(encoding='utf-8'))
    raw = (DATA/'PUBLIC.en.md').read_bytes()
    digest = sha256(raw).hexdigest()
    assert meta['id']=='CH-000-002' and meta['language']=='en' and meta['source_sha256']==digest
    assert meta['approved'] is meta['science_review'] is meta['public'] is True
    assert not meta['translations']
    mapping = json.loads((DATA/'scene-map.json').read_text(encoding='utf-8'))
    assert mapping['manuscript_sha256']==digest
    chunks = re.split(r'\n\s*\n', raw.decode().strip())
    assert chunks.pop(0)=='# Chapter Two — '+TITLE
    assert chunks.count('* * *')==7
    paras=[p for p in chunks if p!='* * *']
    assert sum(len(p.split()) for p in paras)==meta['prose_words']
    html, index = [], 0
    for n, scene in enumerate(mapping['scenes'],1):
        assert scene['anchor']==f'scene-{n}' and scene['paragraph_start']==index
        for i in range(scene['paragraph_count']):
            a=f' id="scene-{n}"' if i==0 else ''
            pause='<span class="ce-stanza" role="separator" aria-label="Scene break">* * *</span>\n' if i==0 and scene['break_before'] else ''
            html.append(f'<p{a} data-scene="2.{n}">'+pause+re.sub(r'\*([^*]+)\*',r'<em>\1</em>',e(paras[index]))+'</p>')
            index+=1
    assert index==len(paras) and n==24

    shell=review_shell()
    pfx=shell.start('en', ROUTE.removeprefix('/en/').strip('/'), 'Chapter Two — '+TITLE, 'Hydra leaves the Bend in Chapter Two of The Star That Made Us.')
    pfx=re.sub(r'<link rel="alternate"[^>]*>\s*','',pfx)
    pfx=pfx.replace('<meta name="robots" content="noindex,follow">', '<meta name="robots" content="index,follow">', 1)
    for loc in ('en','vi','fr'):
        pfx=pfx.replace(f'href="/{loc}/'+ROUTE.removeprefix('/en/')+'" data-ce-lang=', f'href="/{loc}/read/" data-ce-lang=')
        pfx=pfx.replace(f'href="/{loc}/preface/" data-ce-lang=',f'href="/{loc}/read/" data-ce-lang=')
    pfx=pfx.replace('<body class="knowledge-page"','<body data-content-schema="1" data-ce-reader-print class="knowledge-page"', 1)
    css, printer=put_asset('reader.css'),put_asset('print.js')
    pfx=pfx.replace('</head>',f'<link rel="stylesheet" href="{css}"><style>.ce-stanza{{display:block;text-align:center;letter-spacing:.35em;margin:2em 0}}@media print{{#science-notes,.ce-ch2-nav{{display:none!important}}}}</style></head>')
    notes=opt_notes((DATA/'SCIENCE-NOTES.en.md').read_text(encoding='utf-8'))
    markup=pfx+f'''<main id="main"><section class="block"><div class="wrap" style="max-width:860px">
<nav class="ce-ch2-nav" aria-label="Reading path"><a href="/en/read/">Reading room</a> · <a href="/en/sagas/saga-001/">Saga I</a> · <a href="/en/read/before-the-light/">Chapter One</a></nav>
<p class="eyebrow">CarboEvera · Book I: Before Earth · Saga I: The Star That Made Us</p>
<h1 class="sec">Chapter Two — {TITLE}</h1>
<p class="ce-print-title">CarboEvera · Chapter Two — {TITLE}</p><div id="read-text"></div>
{controls_with_print(shell.controls,'en')}
<article class="reader" id="scrollReader" aria-label="{TITLE}" data-edition="{meta['edition']}" data-revision="{digest}">{''.join(html)}</article>
<details class="kr" id="science-notes"><summary>Science and story</summary><p>Hydra personifies hydrogen, not water.</p>{notes}</details>
<nav class="ce-ch2-nav" aria-label="Continue reading"><a href="/en/read/before-the-light/">← Chapter One: Before the Light</a> · <a href="/en/read/">Reading room</a></nav>
</div></section></main>{print_dialog('en')}'''+shell.footer
    runtime=(ROOT/'shared/chapter-reader-en.js').read_text(encoding='utf-8')
    cfg=mapping['bookmark_migration']
    old=cfg['from_sha256']
    maps={old:cfg['legacy_to_current'],**cfg['additional_sources']}
    migration='''(function(){try{
const c=CONFIG,key='carboevera.reading.v1',saved=JSON.parse(localStorage.getItem(key)||'{}');
const here=location.pathname,old=saved[c.legacy]; if(here!==c.route||saved[here]||!old)return;
const map=c.maps[old.revision||c.original]; if(!Array.isArray(map))return;
const pos=Math.max(0,Math.min(map.length-1,Math.floor(Number(old.anchor)||0)));
saved[here]=Object.assign({},old,{anchor:map[pos],revision:c.current});
localStorage.setItem(key,JSON.stringify(saved)); }catch(e){}})();
'''.replace('CONFIG',json.dumps(dict(legacy=LEGACY,route=ROUTE,original=old,maps=maps,current=digest),separators=(',',':')))
    runtime=migration+replace_once(runtime,r'bookmarked:bookmarked,ts:Date.now\(\)',f'bookmarked:bookmarked,revision:{json.dumps(digest)},ts:Date.now()')
    asset='chapter-two-official-reader.js'
    (ROOT/'shared'/asset).write_text(runtime,encoding='utf-8')
    markup=markup.replace('</body>',f'<script src="/shared/{asset}?v={sha256(runtime.encode()).hexdigest()[:12]}" defer></script><script src="{printer}" defer></script></body>',1)
    write(ROUTE,markup)
    assert f'<link rel="canonical" href="https://carboevera.com{ROUTE}">' in markup and 'noindex' not in markup and 'review-tools' not in markup
    assert all(f'id="scene-{n}"' in markup for n in range(1,25))
    card=f'<aside id="chapter-two-published" class="kr"><p><strong>Chapter Two · English</strong></p><p><a href="{ROUTE}">{TITLE} →</a></p></aside>'
    for path in ('en/read','en/ages/vol-000','en/sagas/saga-001'):
        f=ROOT/path/'index.html'
        f.write_text(replace_once(f.read_text(encoding='utf-8'),r'<aside id="chapter-two-public-review".*?</aside>',card,re.S),encoding='utf-8')
    f=ROOT/'en/ages/vol-000/index.html'
    f.write_text(replace_once(f.read_text(encoding='utf-8'),r'<span class="pill pill-live">Chapter 1 published</span>','<span class="pill pill-live">Chapters 1 and 2 published</span>'),encoding='utf-8')
    f=ROOT/'en/read/before-the-light/index.html'
    chapter=f.read_text(encoding='utf-8')
    chapter=replace_once(chapter,r'(<section class="ce-reading-end" id="reading-next"[^>]*>\s*<h2[^>]*>[^<]+</h2>\s*)<p><strong>[^<]+</strong></p>',
                         re.search(r'<section class="ce-reading-end" id="reading-next"[^>]*>\s*<h2[^>]*>[^<]+</h2>\s*',chapter)[0]+f'<p><a class="btn btn-gold" href="{ROUTE}">Read Chapter Two: {TITLE} →</a></p>')
    f.write_text(chapter,encoding='utf-8')
    for locale, label in [('vi','Đọc Chương 2 (bản tiếng Anh)'),('fr','Lire le chapitre 2 en anglais')]:
        f=ROOT/locale/'read/index.html'
        f.write_text(replace_once(f.read_text(encoding='utf-8'),r'<aside id="chapter-two-public-review".*?</aside>',
                                 f'<aside id="chapter-two-published" class="kr"><p><a href="{ROUTE}" lang="{locale}">{label}{': ' if locale == 'vi' else ' : '}<span lang="en">{TITLE}</span></a></p></aside>',re.S),encoding='utf-8')
    f=ROOT/LEGACY.strip('/')/'index.html'
    archive=f.read_text(encoding='utf-8').replace('Review this chapter</a>', 'Review this draft</a>',1)
    archive=archive.replace('Public review draft · English ·','Archived review draft · English ·',1).replace('<div class="review-introduction"><p>','<div class="review-introduction"><p><a href="'+ROUTE+'">Read the published English edition →</a></p><p>',1)
    archive=archive.replace('Revised for author review; independent scientific review and author acceptance remain pending.', 'This archived revision predates the official release.',1)
    f.write_text(archive,encoding='utf-8')
    # ID-based deep link used by the private publishing engine.
    write('/en/read/ch-000-002/',f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta http-equiv="refresh" content="0; url={ROUTE}"><meta name="robots" content="noindex,follow"><link rel="canonical" href="https://carboevera.com{ROUTE}"><title>{TITLE}</title></head><body><a href="{ROUTE}">Read {TITLE}</a></body></html>')
    print(f'CH-000-002 English {meta["edition"]}: {len(paras)} paragraphs, {digest}')

if __name__=='__main__':
    main()
