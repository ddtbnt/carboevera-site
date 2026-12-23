import unittest

from ad_readiness import verdict, words


class AdReadiness(unittest.TestCase):
    def test_pages_that_never_carry_ads(self):
        for url in ("/vi/", "/vi/wiki/", "/en/adventure/games/stardust-flap/", "/fr/apps/carboevera/",
                    "/en/feedback/thanks/", "/vi/ages/vol-001/", "/ja/wiki/reality/"):
            self.assertTrue(verdict(url, True, 5000), url)

    def test_unindexed_and_short_pages_are_excluded(self):
        self.assertEqual(verdict("/en/wiki/reality/", False, 5000), "not indexed")
        self.assertEqual(verdict("/en/learn/why-fall/", True, 95), "too little text")

    def test_a_full_article_may_be_considered(self):
        self.assertEqual(verdict("/en/wiki/reality/", True, 5000), "")

    def test_only_reading_text_counts(self):
        self.assertEqual(words("<main><h1>Two words</h1><style>.a{b:c}</style><button>Play</button></main>"), 2)


if __name__ == "__main__":
    unittest.main()
