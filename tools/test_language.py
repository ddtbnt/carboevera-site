"""Release gate for wording: text in the wrong language or broken by a generator stops the deploy."""
import re
import unittest

from apply_language import LANGS, NESTED, SITE, outside_code, repair_bold, written_terms

VIETNAMESE = re.compile(r"[ăđơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.I)
MAY_QUOTE_VIETNAMESE = ("Tiếng Việt", "Việt Nam", "Việt / Français", "Tết")
ENGLISH_LABELS = ("Image viewer", "Saga navigation", "Chapter navigation", "billion years ago", "Explore Subjects",
                  "canonical registry record", "Click a subject chip")


def visible(page):
    parts = []
    outside_code(page, lambda chunk: parts.append(chunk) or chunk)
    return " ".join(parts)


class Language(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pages = {lang: {p.relative_to(SITE).as_posix(): visible(p.read_text("utf-8")) for p in (SITE / lang).rglob("index.html")}
                     for lang in LANGS}

    def test_no_link_inside_a_title(self):
        bad = [name for pages in self.pages.values() for name, page in pages.items() if NESTED.search(page)]
        self.assertFalse(bad[:10])

    def test_bold_marks_are_repaired(self):
        source = "a **One.</p><p>Two.** b <strong>c</strong>"
        self.assertEqual(repair_bold(source), "a <strong>One.</strong></p><p><strong>Two.</strong> b <strong>c</strong>")
        bad = [name for pages in self.pages.values() for name, page in pages.items()
               if "/wiki/" in name and re.search(r"(?<!\*)\*\*(?!\*)", page)]
        self.assertFalse(bad)

    def test_planned_terms_link_once_written(self):
        self.assertEqual(written_terms("ENTITY (planned)", "en"), '<a href="/en/wiki/entity/">ENTITY</a>')
        self.assertEqual(written_terms("SOCIAL SUBJECT (planned)", "en"), "SOCIAL SUBJECT (planned)")

    def test_no_english_labels_in_vi_and_fr(self):
        bad = [f"{name}: {label}" for lang in ("vi", "fr") for name, page in self.pages[lang].items()
               for label in ENGLISH_LABELS if label in page]
        self.assertFalse(bad[:10])

    def test_no_vietnamese_interface_in_en_and_fr(self):
        bad = []
        for lang in ("en", "fr"):
            for name, page in self.pages[lang].items():
                if any(part in name for part in ("/learn/languages/", "/wiki/", "/observatory/")):  # these quote Vietnamese on purpose
                    continue
                for text in re.findall(r">([^<>]+)<", page):
                    if VIETNAMESE.search(text) and not any(q in text for q in MAY_QUOTE_VIETNAMESE):
                        bad.append(f"{name}: {text.strip()[:80]}")
        self.assertFalse(bad[:15], len(bad))


if __name__ == "__main__":
    unittest.main()
