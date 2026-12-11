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
    chunks = re.split(r'^# 2\.(\d+) — (.+)\n\n', raw.decode('utf-8'), flags=re.M)
    assert chunks[0].strip() == '# ' + TITLE
    scenes = [(int(chunks[i]), chunks[i+1], chunks[i+2].strip()) for i in range(1,len(chunks),3)]
    assert [n for n,_,_ in scenes] == list(range(1,25)), 'Missing scene'
    assert sum(len(prose.split()) for _,_,prose in scenes) == info['prose_word_count']
    assert info['official_publication'] is False and info['author_acceptance'] is False
    return info, scenes

def main():
    info, scenes = load()
    digest = info['manuscript_sha256']
    shell = review_shell()
    prefix = shell.start('en', ROUTE, TITLE + ' — Public review draft', 'Chapter Two of Saga I. English public review draft v0.2.')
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
            heading = f'<span class="review-scene-label">2.{n} — {e(title)}</span>' if i == 0 else ''
            blocks.append(f'<p{anchor}>{heading}{text}</p>')
    links = ''.join(f'<li><a data-reader-scene="{n}" href="#scene-{n}">2.{n} — {e(t)}</a></li>' for n,t,_ in scenes)
    candidates = json.loads((DATA / 'candidates.json').read_text(encoding='utf-8'))
    proposals = ''.join(f'<li><strong>{e(c["term"])}</strong> · {e(c["kind"])} · <a href="#scene-{c["scene"]}">Scene 2.{c["scene"]}</a><p>{e(c["question"])} {e(c["caution"])}</p>' + (f'<a href="{e(c["source"],quote=True)}">Scientific source</a>' if c.get('source') else '') + '</li>' for c in candidates)
    form = f'''<section class="kr review-extras" id="chapter-review"><h2>Review this draft / nominate a Wiki term</h2>
<p>Quote a short passage, give its scene, and explain what works or needs revision. Add a source for scientific corrections. Readers and AI reviewers are welcome. Suggestions go through the existing moderated feedback workflow; they do not enter Wiki automatically. Please leave out personal information.</p>
<form action="{e(action[1],quote=True)}" method="POST">
<input type="hidden" name="_subject" value="CarboEvera Chapter Two review v0.2">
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
.review-scene-label{{display:block;font-size:.75em;letter-spacing:.04em;margin:2em 0 1em;font-weight:600}}
.review-extras label{{display:block;margin-top:1rem}}.review-extras input:not([hidden]),.review-extras textarea,.review-extras select{{max-width:100%;box-sizing:border-box;font:inherit}}.review-extras textarea{{width:100%}}
@media print{{.review-extras,.review-introduction,.ce-reading-tools{{display:none!important}}}}
</style><main id="main"><section class="block"><div class="wrap" style="max-width:860px">
<nav aria-label="Reading path"><a href="/en/read/">Reading room</a> · <a href="/en/sagas/saga-001/">Saga I</a> · <a href="/en/read/before-the-light/">Chapter One</a></nav>
<p class="eyebrow">CarboEvera · Book I: Before Earth · Saga I: The Star That Made Us</p>
<h1 class="sec">{TITLE}</h1><div class="review-introduction"><p><strong>Public review draft · English · v0.2</strong></p>
<p>Chapter Two · {info['prose_word_count']:,} prose words · 24 scenes. This draft is below the 150-page planning estimate. Independent review and author acceptance remain pending. It is not an official chapter release or approved Canon. Venn and Siv are provisional fictional companions.</p>
<p><a href="#chapter-review">Give feedback / nominate a Wiki term</a> · <a href="{download}manuscript.en.md">Download the frozen manuscript</a> · <a href="{download}review-prompt.md">Independent review brief</a></p>
<p>Revision <code>{digest[:12]}</code>. Font size, line spacing, reading modes and printing are available below. No translation of this draft has been approved.</p></div>
<p class="ce-print-title">CarboEvera · {TITLE} · Public review draft v0.2</p><div id="read-text"></div>
{controls_with_print(shell.controls,'en')}
<details class="ce-reading-tools"><summary>Jump to a scene</summary><ol>{links}</ol></details>
<article class="reader" id="scrollReader" aria-label="{TITLE}">{''.join(blocks)}</article>
<section class="kr review-extras" id="science-notes"><h2>Science and story</h2><p>Hydra personifies hydrogen, not water. The voices and journeys are fiction. The story takes place before stellar ignition. Global expansion can coexist with local gravitational gathering. Dark matter is part of the standard cosmological model; its composition remains unknown. Molecular hydrogen can assist cooling when radiation escapes; this is not fusion and does not guarantee a star.</p><p>Sources: <a href="https://science.nasa.gov/asset/webb/first-stars-timeline-of-the-universe/">NASA timeline</a>; <a href="https://arxiv.org/abs/astro-ph/0112088">Abel, Bryan &amp; Norman (2002), abstract</a>; <a href="https://arxiv.org/abs/0807.4928">Yoshida, Omukai &amp; Hernquist (2008), abstract</a>. These studies model primordial formation; they do not document Hydra's invented region. The earlier study's single-star result is not adopted as a universal claim.</p></section>
<details class="kr review-extras" id="wiki-candidates"><summary>10 terms and ideas proposed for Wiki review</summary><p>These are questions for review, not approved Wiki definitions. Select a term, cite its scene, and use the feedback form to propose a meaning and sources.</p><ol>{proposals}</ol></details>
{form}<p class="review-extras"><a href="/en/read/">Return to the Reading Room</a></p>
</div></section></main>{print_dialog('en')}''' + shell.footer
    runtime_path = ROOT / 'shared/chapter-reader-en.js'
    assert runtime_path.is_file(), 'Generate Chapter One reader assets first'
    runtime = runtime_path.read_bytes()
    output = output.replace('<body class="knowledge-page"', '<body data-ce-reader-print class="knowledge-page"', 1)
    output = output.replace('</body>', f'<script src="/shared/chapter-reader-en.js?v={sha256(runtime).hexdigest()[:12]}" defer></script><script src="{printer}" defer></script></body>',1)
    write('/en/' + ROUTE, output)
    destination = ROOT / download.strip('/')
    destination.mkdir(parents=True, exist_ok=True)
    for name in ('manuscript.en.md','manifest.json','candidates.json','review-prompt.md'):
        shutil.copyfile(DATA / name, destination / name)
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
