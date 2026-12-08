"""Build listening pages only for complete audio matching published manuscripts."""
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re

BASE = 'https://carboevera.com'


def catalogue(root):
    books = json.loads((root / 'publishing/library-canon.json').read_text(encoding='utf-8'))['books']
    records = json.loads((root / 'publishing/audio-chapters.json').read_text(encoding='utf-8'))
    by_book = {book['id']: book for book in books}
    tracks = []
    seen = set()
    for chapter in records:
        slug, lang = chapter['slug'], chapter['language']
        if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug) or lang != 'en':
            raise ValueError('Expected a registered English chapter slug')
        identity = (lang, slug)
        if identity in seen:
            raise ValueError('Duplicate audio chapter')
        seen.add(identity)
        book = by_book[chapter['book']]
        saga = next(s for s in book['sagas'] if s['id'] == chapter['saga'])
        manuscript = Path(chapter['manuscript'])
        if manuscript.parent != Path('publishing') or manuscript.suffix != '.md':
            raise ValueError('Only public publishing manuscripts are allowed')
        text = (root / manuscript).read_text(encoding='utf-8')
        if text.splitlines()[0] != '# ' + chapter['title']:
            raise ValueError('Audio title does not match the published manuscript')
        revision = sha256(text.encode('utf-8')).hexdigest()[:12]
        reader = root / f'site/{lang}/read/{slug}/index.html'
        if not reader.is_file() or f'name="text_hash" value="{revision}"' not in reader.read_text(encoding='utf-8'):
            continue
        source = f'/audio/{slug}/{lang}-{revision}.mp3'
        audio = root / 'site' / source.lstrip('/')
        if not audio.is_file() or not audio.stat().st_size:
            continue
        duration = chapter.get('duration_seconds') if chapter.get('audio_revision') == revision else None
        if not isinstance(duration, (int, float)) or duration <= 0:
            duration = None
        tracks.append(dict(slug=slug, language=lang, title=chapter['title'], number=chapter['number'],
            revision=revision, src=source, listen=f'/{lang}/listen/{slug}/', read=f'/{lang}/read/{slug}/',
            book=book['id'], book_number=book['number'], book_title=book['title'],
            saga=saga['id'], saga_number=saga['number'], saga_title=saga['title'], duration=duration))
    tracks.sort(key=lambda t: (t['book_number'], t['saga_number'], t['number']))
    return dict(books=[dict(id=b['id'], number=b['number'], title=b['title'],
        sagas=[dict(id=s['id'], number=s['number'], title=s['title']) for s in b['sagas']]) for b in books], tracks=tracks)


def page(data, current, route, versions):
    title = current['title'] if current else 'The listening room'
    description = 'Listen to complete CarboEvera chapters. Browse by Book and Saga, and pick up where you left off.'
    encoded = json.dumps(data, ensure_ascii=False).replace('<', '\\u003c')
    if current:
        context = f'Book {current["book_number"]} · {escape(current["book_title"])} / Saga {current["saga_number"]}'
        playback = f'''<audio id="chapter-narration" controls preload="none" src="{current['src']}">
<a href="{current['src']}">Listen to the complete chapter (MP3)</a></audio>'''
        read = current['read']
    else:
        context, playback, read = 'The Child of Stars', '<p>Complete chapter audio is not available yet.</p>', '/en/read/'
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0b1628"><title>{escape(title)} · Listen | CarboEvera</title>
<meta name="description" content="{description}"><link rel="canonical" href="{BASE}{route}">
<link rel="stylesheet" href="/listening-room.css?v={versions['css']}"><script src="/listening-room.js?v={versions['js']}" defer></script>
</head><body data-content-schema="1" class="listening-page">
<a class="skip" href="#main">Skip to player</a>
<header class="listen-header"><a class="brand" href="/en/">Carbo<span>Evera</span></a><nav aria-label="Listening room"><a id="browse-library" href="#library">Audio library</a><a id="read-link" href="{read}">Read this chapter ↗</a></nav></header>
<main id="main" class="listen-grid"><article class="listen-card" aria-labelledby="track-title">
<p class="eyebrow">THE CHILD OF STARS · LISTENING ROOM</p>
<nav id="track-context" class="context" aria-label="Chapter location">{context}</nav>
<div class="orbit" aria-hidden="true"><span>✦</span></div>
<p class="eyebrow" id="chapter-number">{('CHAPTER ' + str(current['number'])) if current else 'A QUIET PLACE FOR STORIES'}</p>
<h1 id="track-title">{escape(title)}</h1><p class="subline">One chapter. A little time to wonder.</p>
{playback}
<div id="enhanced-player" hidden>
<div class="timeline"><input id="seek" type="range" min="0" max="0" value="0" step="1" aria-label="Playback position" disabled><div class="times"><span id="elapsed">0:00</span><span id="duration">—:—</span></div></div>
<div class="transport"><button id="back" class="skip-button" type="button" aria-label="Back 15 seconds" disabled>↶ 15</button><button id="play" class="play-button" type="button">Play chapter</button><button id="forward" class="skip-button" type="button" aria-label="Forward 15 seconds" disabled>15 ↷</button></div>
<div class="preferences"><label>Speed<select id="speed"><option value="0.75">0.75×</option><option value="1" selected>1×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option></select></label><label>Sleep timer<select id="sleep"><option value="0">Off</option><option value="15">15 minutes</option><option value="30">30 minutes</option><option value="45">45 minutes</option><option value="60">60 minutes</option><option value="end">End of this chapter</option></select></label></div>
<div id="next-options" hidden><label class="continue"><input id="auto-next" type="checkbox"> Play the next chapter automatically</label><button id="next" type="button">Next chapter →</button></div>
<p id="listen-status" role="status">Press play when you are ready.</p>
</div><p class="privacy-note">Your listening place is saved on this device. Reading keeps its own place.</p>
<p class="credits">AI narration · <a href="https://huggingface.co/coqui/XTTS-v2/blob/main/LICENSE.txt">Coqui Public Model License</a></p>
</article><aside class="library-card" aria-label="Audio library"><details id="library"><summary>Browse Books &amp; Sagas</summary>
<p class="library-intro">Choose a chapter without interrupting the one you are listening to.</p>
<div id="library-controls" hidden><label>Book<select id="book"></select></label><label>Saga<select id="saga"></select></label><label>Find a chapter<input id="search" type="search" placeholder="Chapter title" maxlength="100"></label><p id="library-count" class="library-count"></p><ol id="chapters"></ol><button id="more" type="button" hidden>More chapters</button></div>
<noscript><p>Complete audio chapters:</p><ol>{''.join(f'<li><a href="{t["listen"]}">{escape(t["title"])}</a></li>' for t in data['tracks']) or '<li>No complete audio chapters yet.</li>'}</ol></noscript>
</details><p class="library-foot">Each chapter plays as one continuous recording.</p><p><a id="back-to-player" href="#main">Back to player ↑</a></p><a href="/en/#ages">Explore the full library ↗</a></aside></main>
<footer class="listen-footer">CarboEvera · Free stories for curious minds.</footer>
<script type="application/json" id="audio-catalogue">{encoded}</script></body></html>'''


def build(root):
    root = Path(root)
    data = catalogue(root)
    versions = {ext: sha256((root / f'site/listening-room.{ext}').read_bytes()).hexdigest()[:12] for ext in ('css', 'js')}
    routes = [('/en/listen/', data['tracks'][0] if data['tracks'] else None)]
    routes += [(track['listen'], track) for track in data['tracks']]
    for route, track in routes:
        path = root / 'site' / route.strip('/') / 'index.html'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(page(data, track, route, versions), encoding='utf-8')
    # Put listening beside the existing published chapter links, without changing navigation or canon.
    linked = set()
    for track in data['tracks']:
        for group, identity in (('ages', track['book']), ('sagas', track['saga'])):
            path = root / f'site/en/{group}/{identity.lower()}/index.html'
            if path in linked or not path.is_file():
                continue
            linked.add(path)
            source = path.read_text(encoding='utf-8')
            if 'id="published-audio"' in source:
                continue
            link = f'<p id="published-audio"><a class="btn btn-gold" href="{track["listen"]}">Listen to Chapter {track["number"]} — {escape(track["title"])}</a></p>'
            source, count = re.subn(r'(<p id="published-chapter-[^\"]+">.*?</p>)', lambda match: match[0] + '\n' + link, source, count=1, flags=re.S)
            if count:
                path.write_text(source, encoding='utf-8')
    print(f'Listening room: {len(data["tracks"])} complete, revision-matched chapters')


if __name__ == '__main__':
    build(Path.cwd())
