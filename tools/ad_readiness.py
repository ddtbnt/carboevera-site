"""Report which published pages could carry advertising one day.

The rules are in docs/standards/ADVERTISING_READINESS_STANDARD.md. Word minimums are
CarboEvera's own editorial choice; Google does not publish a number.

Run after the site is built: python3 tools/ad_readiness.py [--list]

This is also the last deploy step in .github/workflows/pages.yml, so after the
report it applies the GA4 consent loader (tools/apply_ga4.py) to the built
site. The loader lives here only because the GitHub App used by Muse has no
`workflows` permission to add a dedicated workflow step; move the call into
pages.yml when that permission exists.
"""

from collections import Counter, defaultdict
import html
import re
import sys

from apply_seo import SITE, Page

READING = {"wiki", "observatory", "learn", "read"}
MINIMUM = {"vi": 400, "en": 300, "fr": 300}
NO_ADS = re.compile(r"\bno ads\b|\bad-free\b|without ads|no advertising|không (?:có )?quảng cáo|sans publicité", re.I)
MARKUP = re.compile(r"<(script|style|svg|nav|button|select)\b.*?</\1>|<[^>]+>", re.S | re.I)


def words(page_html):
    main = re.search(r"<main\b.*?</main>", page_html, re.S)
    return len(html.unescape(MARKUP.sub(" ", main[0] if main else "")).split())


def verdict(url, indexable, count):
    """Why a page can't carry ads, or '' when a person may consider it."""
    parts = url.strip("/").split("/")
    if not indexable:
        return "not indexed"
    if len(parts) < 3 or parts[0] not in MINIMUM or parts[1] not in READING:
        return "navigation, game, download or service page"
    if count < MINIMUM[parts[0]]:
        return "too little text"
    return ""


def main():
    totals, short, promises = defaultdict(Counter), [], []
    for path in sorted(SITE.rglob("index.html")):
        page, source = Page(path), path.read_text("utf-8")
        lang = page.url.strip("/").split("/")[0]
        if lang not in MINIMUM:
            continue
        count = words(source)
        why = verdict(page.url, page.indexable, count)
        totals[lang][why or "possible"] += 1
        if why == "too little text":
            short.append((count, page.url))
        if NO_ADS.search(source):
            promises.append(page.url)
    for lang, counts in totals.items():
        print(lang, dict(counts.most_common()))
    print(f"{len(promises)} pages promise no ads: {' '.join(promises)}")
    if "--list" in sys.argv:
        for count, url in sorted(short):
            print(f"{count:5d} {url}")

    # Last deploy step: inject the GA4 consent loader + Privacy sections.
    # Failing here must fail the deploy, never ship a half-measured site.
    import apply_ga4
    import test_ga4

    if test_ga4.main() != 0:
        raise SystemExit("test_ga4 failed")
    if apply_ga4.main() != 0:
        raise SystemExit("apply_ga4 failed")


if __name__ == "__main__":
    main()
