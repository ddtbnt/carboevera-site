"""Run after publishing the chapter: python tools/test_reader_journey.py."""
import re
import unittest
from pathlib import Path

from publish_chapter_review import LOCALES, ROOT, chapter_blocks


class ReaderJourney(unittest.TestCase):
    def test_all_three_locales(self):
        for locale, words in LOCALES.items():
            with self.subTest(locale=locale):
                directory = ROOT / locale
                path = f"/{locale}/read/before-the-light/"
                home = (directory / "index.html").read_text(encoding="utf-8")
                preface = (directory / "preface/index.html").read_text(encoding="utf-8")
                room = (directory / "read/index.html").read_text(encoding="utf-8")
                chapter = (directory / "read/before-the-light/index.html").read_text(encoding="utf-8")
                archive = directory / "read/legacy-preview/index.html"
                self.assertIn(f'class="btn btn-gold" href="{path}"', home)
                self.assertIn(f'class="btn btn-gold" href="{path}"', preface)
                self.assertIn('id="ce-reading-hub"', room)
                self.assertIn(f'href="{path}?resume=1"', room)
                self.assertTrue(archive.is_file())
                self.assertIn('name="robots" content="noindex,follow"', archive.read_text(encoding="utf-8"))
                for page in (preface, chapter):
                    self.assertIn('data-ce-reader-print', page)
                    for mode in ("continuous", "page", "comic"):
                        self.assertEqual(page.count(f'data-mode="{mode}"'), 1)
                    self.assertEqual(page.count('id="printReader"'), 1)
                    self.assertEqual(page.count('id="printReaderDialog"'), 1)
                manuscript = Path(f"publishing/before-the-light-review.{locale}.md").read_text(encoding="utf-8")
                self.assertIn(chapter_blocks(manuscript, words[0]) + "</article>", chapter)
                self.assertEqual(re.findall(r'id="scene-(\d+)"', chapter), list(map(str, range(1, 11))))
                self.assertLess(chapter.index('id="reading-next"'), chapter.index('id="chapter-review"'))
                self.assertIn(f'href="/{locale}/ages/vol-000/"', chapter)


if __name__ == "__main__":
    unittest.main()
