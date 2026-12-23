"""Every game page must have a catalog entry; without one the engine draws nothing."""
import re
import unittest
from pathlib import Path

SITE = Path(__file__).resolve().parents[1] / 'site'
LANGS = ('', 'vi/', 'fr/')


class GameCatalogTest(unittest.TestCase):
    def setUp(self):
        data = (SITE / 'adventure/games-data.js').read_text(encoding='utf-8')
        catalog = data.split('window.CE_GAMES=[', 1)[1].split('window.CE_CHARS_INFO', 1)[0]
        self.ids = re.findall(r'^\{"?id"?:"([a-z0-9-]+)"', catalog, re.M)

    def test_pages_and_catalog_match(self):
        for lang in LANGS:
            pages = {p.parent.name for p in (SITE / lang / 'adventure/games').glob('*/index.html')}
            self.assertEqual(pages, set(self.ids), lang or 'en')

    def test_hub_states_the_number_of_games(self):
        for lang in LANGS:
            hub = (SITE / lang / 'adventure/index.html').read_text(encoding='utf-8')
            self.assertRegex(hub, rf'<p class="sub desc">{len(self.ids)} ', lang or 'en')


if __name__ == '__main__':
    unittest.main()
