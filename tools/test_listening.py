"""Regression checks for publication boundaries and listening-page accessibility."""
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import tempfile
import unittest

from publish_listening import catalogue, build


class Tags(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.audio = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        if tag == 'audio':
            self.audio.append(attrs)


class Listening(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        (self.root / 'publishing').mkdir()
        self.audio = self.root / 'site/audio/before-the-light'
        self.audio.mkdir(parents=True)
        self.text = '# Before the Light\n\nPublished text.\n'
        self.revision = sha256(self.text.encode()).hexdigest()[:12]
        reader = self.root / 'site/en/read/before-the-light/index.html'
        reader.parent.mkdir(parents=True)
        reader.write_text(f'<input name="text_hash" value="{self.revision}">', encoding='utf-8')
        (self.root / 'publishing/chapter.en.md').write_text(self.text, encoding='utf-8')
        books = [dict(id='VOL-000', number=1, title='Before Earth', sagas=[dict(id='SAGA-001', number=1, title='The Star That Made Us')]), dict(id='VOL-001', number=2, title='Hadean', sagas=[])]
        chapters = [dict(slug='before-the-light', language='en', number=1, title='Before the Light', book='VOL-000', saga='SAGA-001', manuscript='publishing/chapter.en.md')]
        (self.root / 'publishing/library-canon.json').write_text(json.dumps(dict(books=books)), encoding='utf-8')
        (self.root / 'publishing/audio-chapters.json').write_text(json.dumps(chapters), encoding='utf-8')
        for ext in ('css', 'js'):
            (self.root / f'site/listening-room.{ext}').write_text('fixture', encoding='utf-8')

    def full(self):
        (self.audio / f'en-{self.revision}.mp3').write_bytes(b'publication-boundary fixture')

    def test_sample_and_stale_audio_never_appear_as_complete_chapters(self):
        (self.audio / f'en-{self.revision}-sample.mp3').write_bytes(b'sample')
        (self.audio / 'en-000000000000.mp3').write_bytes(b'old revision')
        self.assertEqual(catalogue(self.root)['tracks'], [])

    def test_only_current_revision_enters_catalogue(self):
        self.full()
        data = catalogue(self.root)
        self.assertEqual(data['tracks'][0]['src'], f'/audio/before-the-light/en-{self.revision}.mp3')
        self.assertEqual(len(data['books']), 2)
        (self.root / 'publishing/chapter.en.md').write_text(self.text + '\nRevision.\n', encoding='utf-8')
        self.assertEqual(catalogue(self.root)['tracks'], [])

    def test_player_is_one_lazy_audio_with_native_fallback_and_unique_ids(self):
        self.full(); build(self.root)
        source = (self.root / 'site/en/listen/before-the-light/index.html').read_text(encoding='utf-8')
        tags = Tags(); tags.feed(source)
        self.assertEqual(len(tags.audio), 1)
        self.assertEqual(tags.audio[0]['preload'], 'none')
        self.assertIn('controls', tags.audio[0])
        self.assertNotIn('autoplay', tags.audio[0])
        self.assertEqual(len(tags.ids), len(set(tags.ids)))
        self.assertIn('href="https://carboevera.com/en/listen/before-the-light/"', source)
        self.assertIn('type="application/json"', source)
        self.assertIn('<noscript>', source)

    def test_empty_catalogue_has_no_fake_player(self):
        build(self.root)
        tags = Tags(); tags.feed((self.root / 'site/en/listen/index.html').read_text(encoding='utf-8'))
        self.assertEqual(tags.audio, [])

    def test_unpublished_source_cannot_enter_audio_library(self):
        self.full()
        (self.root / 'site/en/read/before-the-light/index.html').unlink()
        self.assertEqual(catalogue(self.root)['tracks'], [])

    def test_duration_is_shown_only_for_the_matching_manuscript_revision(self):
        self.full()
        path = self.root / 'publishing/audio-chapters.json'
        records = json.loads(path.read_text(encoding='utf-8'))
        records[0].update(audio_revision=self.revision, duration_seconds=2634.174667)
        path.write_text(json.dumps(records), encoding='utf-8')
        self.assertEqual(catalogue(self.root)['tracks'][0]['duration'], 2634.174667)
        records[0]['audio_revision'] = '000000000000'
        path.write_text(json.dumps(records), encoding='utf-8')
        self.assertIsNone(catalogue(self.root)['tracks'][0]['duration'])


if __name__ == '__main__':
    unittest.main()
