"""Frozen-review integrity and publication-boundary regression checks."""
from pathlib import Path
from hashlib import sha256
from html.parser import HTMLParser
import json
import re
from publish_chapter_two_review import load, main, ROOT, ROUTE, DATA

class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.hrefs=[]; self.h1=0;self.in_article=False;self.prose=[];self.article_headings=0
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get('id'): self.ids.append(a['id'])
        if tag=='a': self.hrefs.append(a.get('href',''))
        if tag=='h1': self.h1+=1
        if tag=='article':self.in_article=True
        if self.in_article and tag in ('h1','h2','h3','h4','h5','h6'):self.article_headings+=1
    def handle_endtag(self,tag):
        if tag=='article':self.in_article=False
    def handle_data(self,data):
        if self.in_article:self.prose.append(data)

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
    assert p.article_headings==0 and not re.search(r'\b2\.\d+\s*[—-]', ''.join(p.prose))
    assert 'review-scene-label' not in text
    assert 'id="review-tools" hidden' in text, 'Default reader exposes internal navigation'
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
    mapping=json.loads((DATA/'scene-map.json').read_text(encoding='utf-8'))
    assert [s['id'] for s in mapping['scenes']]==[f'2.{n}' for n in range(1,25)]
    migrated=mapping['bookmark_migration']['legacy_to_current']
    assert len(migrated)==905
    for s in mapping['scenes']:
        old=s['legacy_paragraph_start'];count=s['legacy_paragraph_count']
        assert all(s['paragraph_start']<=n<s['paragraph_start']+s['paragraph_count'] for n in migrated[old:old+count])
        assert s['observatory_refs']==[], 'Unexpected invented Observatory ID'
    runtime=(ROOT/'shared/chapter-two-reader.js').read_text(encoding='utf-8')
    assert 'revision-backups.v1' in runtime and 'revision:' in runtime
    history=ROOT/'reviews/the-girl-who-wandered/history/84455b2202e8/manuscript.en.md'
    assert sha256(history.read_bytes()).hexdigest()==info['supersedes_sha256']
    for c in json.loads((DATA/'candidates.json').read_text(encoding='utf-8')):
        assert f'scene-{c["scene"]}' in p.ids
    assert '* * *' in text and 'scene-break' in text
    print('PASS: prose-only chapter, 24 stable references, 905 legacy positions mapped within scene, exact current/historical hashes, review boundaries, no Chapter One mutation')

if __name__=='__main__': test()
