"""Frozen-review integrity and publication-boundary regression checks."""
from pathlib import Path
from hashlib import sha256
from html.parser import HTMLParser
import json
import re
from publish_chapter_two_review import load, main, ROOT, ROUTE, DATA

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.hrefs=[]; self.h1=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'): self.ids.append(a['id'])
        if tag=='a': self.hrefs.append(a.get('href',''))
        if tag=='h1': self.h1+=1

def test():
    chapter=ROOT/'en/read/before-the-light/index.html'
    before=sha256(chapter.read_bytes()).hexdigest()
    main()
    assert sha256(chapter.read_bytes()).hexdigest()==before, 'Chapter One modified'
    info,scenes=load()
    page=ROOT/'en'/ROUTE/'index.html'
    text=page.read_text(encoding='utf-8')
    p=Page();p.feed(text)
    assert p.h1==1 and len(p.ids)==len(set(p.ids)), 'Duplicate IDs or title'
    assert all(f'scene-{n}' in p.ids for n in range(1,25))
    assert 'noindex,follow' in text and 'Public review draft' in text
    assert 'source_revision' in text and info['manuscript_sha256'] in text
    assert 'method="POST"' in text and 'formsubmit.co/' in text and 'name="_honey"' in text
    assert 'Wiki candidate' in text and 'not approved Wiki definitions' in text
    assert 'name="scene" required' in text and 'name="message" required' in text
    assert not re.search(r'/[vf][ir]/read/the-girl-who-wandered',text)
    assert 'hreflang=' not in re.sub(r'<a\b[^>]*>','',text), 'Fabricated alternate translation'
    for href in p.hrefs:
        if href.startswith('#'): assert href[1:] in p.ids, href
    download=ROOT/'reviews/the-girl-who-wandered/manuscript.en.md'
    assert sha256(download.read_bytes()).hexdigest()==info['manuscript_sha256']
    assert not (ROOT/'en/read/the-girl-who-wandered/index.html').exists()
    for lang in ('en','vi','fr'):
        room=(ROOT/lang/'read/index.html').read_text(encoding='utf-8')
        assert room.count('id="chapter-two-public-review"')==1
    assert len(json.loads((DATA/'candidates.json').read_text(encoding='utf-8')))==10
    print('PASS: 24 scenes, exact snapshot, review-only boundaries, moderated revision-bound form, no Chapter One mutation')

if __name__=='__main__': test()
