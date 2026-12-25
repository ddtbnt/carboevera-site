"""The project page must keep its warnings, and must not say what the author has not decided."""
from pathlib import Path
import re
import unittest

SITE = Path(__file__).resolve().parents[1] / "site"
PAGE = (SITE / "en/ecliptiverse/index.html").read_text("utf-8")
TEXT = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.search(r"<main.*?</main>", PAGE, re.S)[0]))


class Ecliptiverse(unittest.TestCase):
    def test_warnings_stay(self):
        for words in ("not an offer to sell shares, coins or any other investment", "does not accept money through it",
                      "No coin exists and none is on sale", "no outside players and no revenue yet", "will not open in Vietnam for now"):
            self.assertIn(words, TEXT)

    def test_no_sum_or_promise(self):
        self.assertNotRegex(TEXT, r"US\$|\$\s?\d|\bUSD\b|\d+% (?:equity|return)|guaranteed")

    def test_pictures_and_link(self):
        for src in re.findall(r'<img src="(/ecliptiverse/[^"]+)"', PAGE):
            self.assertTrue((SITE / src.lstrip("/")).is_file(), src)
        self.assertIn('href="/en/ecliptiverse/"', (SITE / "en/about/index.html").read_text("utf-8"))

    def test_english_only(self):
        for lang in ("vi", "fr"):
            self.assertFalse((SITE / lang / "ecliptiverse").exists())


if __name__ == "__main__":
    unittest.main()
