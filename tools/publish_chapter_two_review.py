"""Render only the frozen English Chapter Two public review edition."""
from pathlib import Path
from hashlib import sha256
from html import escape as e
import json
import re
import shutil

from publish_stories import ROOT, BASE, Shell, write
from publish_reader_journey import controls_with_print, print_dialog, put_asset

ROUTE = 'read/the-girl-who-wandered-review'
TITLE = 'The Girl Who Wandered'
DATA = Path('publishing/chapter-two-review')

def review_shell():
    # Chapter One's pipeline has already enhanced the preface and built its runtime.
    source = (ROOT / 'en/preface/index.html').read_text(encoding='utf-8')
    main = source.index('<main id="main"')
    controls = source.index('<div class="resume-banner"', main)
    article = source.index('<article class="reader"', controls)
    footer = source.index('<footer', article)
    prefix = re.sub(r'<!--.*?-->', '', source[:main], flags=re.S)
    prefix = re.sub(r'<title>.*?</title>|<link rel="(?:canonical|alternate)"[^>]*>|<meta (?:name="(?:description|robots|twitter:[^"]+)"|property="og:[^"]+")[^>]*>|<script type="application/ld\+json">.*?</script>', '', prefix, flags=re.S)
    control_html = re.sub(r'<button[^>]*id="printReader"[^>]*>.*?</button>', '', source[controls:article], flags=re.S)
    control_html = re.sub(r'<button\b[^>]*data-set-theme="(?:paper|sepia|system)"[^>]*>.*?</button>', '', control_html, flags=re.S)
    bottom = re.sub(r'<dialog\b[^>]*id="printReaderDialog".*?</dialog>', '', source[footer:], flags=re.S)
    bottom = re.sub(r'<script src="/shared/reader-journey-print[^>]*></script>', '', bottom)
    return Shell(prefix, control_html, '', bottom)

def load():
    raw = (DATA / 'manuscript.en.md').read_bytes()
    info = json.loads((DATA / 'manifest.json').read_text(encoding='utf-8'))
    assert sha256(raw).hexdigest() == info['manuscript_sha256'], 'Frozen manuscript mismatch'
    chunks = re.split(r'\n\s*\n',raw.decode('utf-8').strip())
    assert chunks.pop(0) == '# Chapter Two — ' + TITLE
    paragraphs=[p for p in chunks if p != '* * *']
    mapping=json.loads((DATA/'scene-map.json').read_text(encoding='utf-8'))
    assert mapping['manuscript_sha256']==info['manuscript_sha256']
    scenes=[(int(s['id'].split('.')[1]),s['internal_title'],'\n\n'.join(paragraphs[s['paragraph_start']:s['paragraph_start']+s['paragraph_count']])) for s in mapping['scenes']]
    assert [n for n,_,_ in scenes] == list(range(1,25)), 'Missing scene'
    assert sum(len(prose.split()) for _,_,prose in scenes) == info['prose_word_count']
    assert info['official_publication'] is False and info['author_acceptance'] is False
    return info, scenes

def main():
    info, scenes = load()
    digest = info['manuscript_sha256']
    shell = review_shell()
    version=info['version']
    mapping=json.loads((DATA/'scene-map.json').read_text(encoding='utf-8'))
    prefix = shell.start('en', ROUTE, TITLE + ' — Public review draft', f'Chapter Two of Saga I. English public review draft v{version}.')
    # There are no approved translations of this draft. Locale navigation goes to reading rooms.
    prefix = re.sub(r'<link rel="alternate"[^>]+>\s*', '', prefix)
    for locale in ('en','vi','fr'):
        prefix = prefix.replace(f'href="/{locale}/{ROUTE}/" data-ce-lang=', f'href="/{locale}/read/" data-ce-lang=')
        prefix = prefix.replace(f'href="/{locale}/preface/" data-ce-lang=', f'href="/{locale}/read/" data-ce-lang=')
    prefix = prefix.replace('<body class="knowledge-page" ', '<body class="knowledge-page" data-content-schema="1" ', 1)
    css, printer = put_asset('reader.css'), put_asset('print.js')
    prefix = prefix.replace('</head>', f'<link rel="stylesheet" href="{css}"></head>')
    feedback = (ROOT / 'en/feedback/index.html').read_text(encoding='utf-8')
    action = re.search(r'<form action="(https://formsubmit\.co/[^\"]+)" method="POST">', feedback)
    assert action, 'Existing moderated feedback endpoint missing'
    blocks = []
    for n,title,prose in scenes:
        # The existing reader paginates paragraphs. Anchors stay on real prose nodes.
        for i, paragraph in enumerate(re.split(r'\n\s*\n', prose)):
            text = e(paragraph)
            text = re.sub(r'\*([^*]+)\*', r'<em>\1</em>', text)
            anchor = f' id="scene-{n}"' if i == 0 else ''
            pause = '<span class="scene-break" aria-hidden="true">* * *</span>' if i==0 and mapping['scenes'][n-1]['break_before'] else ''
            blocks.append(f'<p{anchor} data-scene="2.{n}">{pause}{text}</p>')
    links = ''.join(f'<li><a data-reader-scene="{n}" href="#scene-{n}">2.{n} — {e(t)}</a></li>' for n,t,_ in scenes)
    candidates = json.loads((DATA / 'candidates.json').read_text(encoding='utf-8'))
    proposals = ''.join(f'<li><strong>{e(c["term"])}</strong> · {e(c["kind"])} · <a href="#scene-{c["scene"]}">Scene 2.{c["scene"]}</a><p>{e(c["question"])} {e(c["caution"])}</p>' + (f'<a href="{e(c["source"],quote=True)}">Scientific source</a>' if c.get('source') else '') + '</li>' for c in candidates)
    form = f'''<section class="kr review-extras" id="chapter-review"><h2>Review this draft / nominate a Wiki term</h2>
<p>Quote a short passage, give its scene, and explain what works or needs revision. Add a source for scientific corrections. Readers and AI reviewers are welcome. Suggestions go through the existing moderated feedback workflow; they do not enter Wiki automatically. Please leave out personal information.</p>
<form action="{e(action[1],quote=True)}" method="POST">
<input type="hidden" name="_subject" value="CarboEvera Chapter Two review v{version}">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="{BASE}/en/feedback/thanks/">
<input type="hidden" name="page" value="{BASE}/en/{ROUTE}/">
<input type="hidden" name="chapter_working_slug" value="the-girl-who-wandered">
<input type="hidden" name="source_revision" value="en-{digest}">
<input type="hidden" name="language" value="en">
<input type="text" name="_honey" hidden tabindex="-1" autocomplete="off">
<label for="reviewer-type">Reviewer</label><select id="reviewer-type" name="reviewer_type"><option>Reader</option><option>AI reviewer</option></select>
<label for="reviewer-model">AI model (optional)</label><input id="reviewer-model" name="ai_model" maxlength="100">
<label for="review-category">Category</label><select id="review-category" name="category"><option>Literary review</option><option>Scientific correction</option><option>Wiki candidate</option></select>
<label for="review-scene">Scene (2.1–2.24)</label><input id="review-scene" name="scene" required maxlength="40" placeholder="For example, 2.16">
<label for="review-excerpt">Short quotation / proposed term (optional)</label><textarea id="review-excerpt" name="excerpt" rows="3" maxlength="300"></textarea>
<label for="review-message">Your review, proposed meaning, or source links</label><textarea id="review-message" name="message" required rows="8" maxlength="5000"></textarea>
<button class="btn btn-gold" type="submit">Send for editorial review</button></form></section>'''
    download = '/reviews/the-girl-who-wandered/'
    output = prefix + f'''<style>
.scene-break{{display:block;text-align:center;letter-spacing:.4em;margin:2em 0}}
.review-extras label{{display:block;margin-top:1rem}}.review-extras input:not([hidden]),.review-extras textarea,.review-extras select{{max-width:100%;box-sizing:border-box;font:inherit}}.review-extras textarea{{width:100%}}
@media print{{.review-extras,.review-introduction,.ce-reading-tools{{display:none!important}}}}
</style><main id="main"><section class="block"><div class="wrap" style="max-width:860px">
<nav aria-label="Reading path"><a href="/en/read/">Reading room</a> · <a href="/en/sagas/saga-001/">Saga I</a> · <a href="/en/read/before-the-light/">Chapter One</a></nav>
<p class="eyebrow">CarboEvera · Book I: Before Earth · Saga I: The Star That Made Us</p>
<h1 class="sec">Chapter Two — {TITLE}</h1><div class="review-introduction"><p><strong>Public review draft · English · v{version}</strong> · <a href="#chapter-review">Review this chapter</a> · <a href="#edition-notes">Edition notes</a></p></div>
<p class="ce-print-title">CarboEvera · Chapter Two — {TITLE} · Public review draft v{version}</p><div id="read-text"></div>
{controls_with_print(shell.controls,'en')}
<details class="ce-reading-tools review-extras" id="review-tools" hidden><summary>Internal scene navigation (review mode)</summary><ol>{links}</ol></details>
<article class="reader" id="scrollReader" aria-label="{TITLE}">{''.join(blocks)}</article>
<details class="kr review-extras" id="edition-notes"><summary>About this review edition</summary><p>{info['prose_word_count']:,} prose words. Revised for author review; independent scientific review and author acceptance remain pending. This is not an official chapter release or approved Canon. Venn and Siv are provisional fictional companions. No translation of this draft has been approved. No length has been added to meet a page target.</p><p>Revision <code>{digest}</code> · v{version}. <a href="{download}manuscript.en.md">Download the frozen manuscript</a> · <a href="{download}review-prompt.md">Independent review brief</a> · <a href="{download}scene-map.json">Internal reference map</a> · <a href="{download}history/84455b2202e8/manuscript.en.md">Earlier v0.2 manuscript</a>.</p><p><a href="?review=1#review-tools">Open editorial review mode</a>. Existing scene links remain stable. Saved positions in deleted passages move to a nearby passage in the same scene; the original local record is retained.</p></details>
<details class="kr review-extras" id="science-notes"><summary>Science and story — optional notes</summary><p>Hydra personifies hydrogen, not water. Voices, intentions and remembered journeys are fiction. Pressure ripples in gas are distinct from the imagined conversations; the story does not describe human voices traveling through a vacuum. The action precedes stellar ignition. Expansion on cosmic scales can coexist with local gravitational gathering.</p><p>In the standard cosmological model, dark matter helps form gravitational wells into which gas can fall. Its composition remains unknown; Hydra's encounters cannot identify it. Molecular hydrogen can help gas cool when energy transferred in collisions escapes as radiation. Formation of H2 is not fusion, and cooling does not guarantee a star. Local outward motions and changes in pressure are not a universal cycle of collapse and rebound.</p><p>Sources: <a href="https://science.nasa.gov/asset/webb/first-stars-timeline-of-the-universe/">NASA timeline</a>; <a href="https://arxiv.org/abs/astro-ph/0112088">Abel, Bryan &amp; Norman (2002), abstract</a>; <a href="https://arxiv.org/abs/0807.4928">Yoshida, Omukai &amp; Hernquist (2008), abstract</a>; <a href="https://lweb.cfa.harvard.edu/~loeb/Photos/book.pdf">Loeb &amp; Furlanetto, The First Galaxies, chapter 5</a>; <a href="https://space.physics.uiowa.edu/space-audio/">University of Iowa, Sound in Space?</a>. Models and mechanisms inform this invented region; none documents its journeys. The earlier simulation's single-star outcome is not a universal claim. Philosophical questions arise from fictional choices, not moral laws of gravity.</p></details>
<details class="kr review-extras" id="wiki-candidates"><summary>10 terms and ideas proposed for Wiki review</summary><p>These are questions for review, not approved Wiki definitions. Select a term, cite its scene, and use the feedback form to propose a meaning and sources.</p><ol>{proposals}</ol></details>
{form}<p class="review-extras"><a href="/en/read/">Return to the Reading Room</a></p>
</div></section></main>{print_dialog('en')}''' + shell.footer
    runtime_path = ROOT / 'shared/chapter-reader-en.js'
    assert runtime_path.is_file(), 'Generate Chapter One reader assets first'
    runtime = runtime_path.read_text(encoding='utf-8')
    migration=mapping['bookmark_migration']
    config=json.dumps(migration,separators=(',',':'))
    migrate='''(function(){try{var cfg=CONFIG,key='carboevera.reading.v1',all=JSON.parse(localStorage.getItem(key)||'{}'),p=location.pathname,s=all[p];if(s&&s.revision!==cfg.to_sha256&&(!s.revision||s.revision===cfg.from_sha256)){var backups=JSON.parse(localStorage.getItem('carboevera.reading.revision-backups.v1')||'{}');backups[p+'@'+cfg.from_sha256]=s;localStorage.setItem('carboevera.reading.revision-backups.v1',JSON.stringify(backups));var old=Math.max(0,Math.min(cfg.legacy_to_current.length-1,Number(s.anchor)||0));all[p]=Object.assign({},s,{anchor:cfg.legacy_to_current[old],revision:cfg.to_sha256});localStorage.setItem(key,JSON.stringify(all));}}catch(e){}})();\n'''.replace('CONFIG',config)
    assert 'bookmarked:bookmarked,ts:Date.now()' in runtime
    runtime=runtime.replace('bookmarked:bookmarked,ts:Date.now()',f'bookmarked:bookmarked,revision:{json.dumps(digest)},ts:Date.now()',1)
    runtime=migrate+runtime+'''\n(function(){var review=new URLSearchParams(location.search).get('review')==='1';var tools=document.getElementById('review-tools');tools.hidden=!review;if(review)tools.open=true;document.querySelectorAll('a[href^="#"]').forEach(function(a){a.addEventListener('click',function(){var d=document.getElementById(a.hash.slice(1));if(d&&d.tagName==='DETAILS')d.open=true;});});})();\n'''
    own_runtime=ROOT/'shared/chapter-two-reader.js'
    own_runtime.write_text(runtime,encoding='utf-8')
    output = output.replace('<body class="knowledge-page"', '<body data-ce-reader-print class="knowledge-page"', 1)
    output = output.replace('</body>', f'<script src="/shared/chapter-two-reader.js?v={sha256(runtime.encode()).hexdigest()[:12]}" defer></script><script src="{printer}" defer></script></body>',1)
    write('/en/' + ROUTE, output)
    destination = ROOT / download.strip('/')
    destination.mkdir(parents=True, exist_ok=True)
    for name in ('manuscript.en.md','manifest.json','candidates.json','review-prompt.md','scene-map.json'):
        shutil.copyfile(DATA / name, destination / name)
    shutil.copytree(DATA/'history',destination/'history',dirs_exist_ok=True)
    notice = f'<aside id="chapter-two-public-review" class="kr"><p><strong>Chapter Two · Public review draft (English)</strong></p><p><a href="/en/{ROUTE}/">{TITLE} — read and review →</a></p><p>Official publication and approved translations remain pending.</p></aside>'
    for page in ('en/read','vi/read','fr/read','en/ages/vol-000','en/sagas/saga-001'):
        path = ROOT / page / 'index.html'
        text = path.read_text(encoding='utf-8')
        text = re.sub(r'<aside id="chapter-two-public-review".*?</aside>', '', text, flags=re.S)
        assert '</h1>' in text
        text = text.replace('</h1>', '</h1>' + notice, 1)
        path.write_text(text, encoding='utf-8')
    print(f'Chapter Two review: {info["prose_word_count"]} prose words; SHA-256 {digest}')

if __name__ == '__main__':
    main()
