#!/usr/bin/env python3
"""Tests for the GA4 consent deploy step (apply_ga4.py + ga4-consent.js)."""
from __future__ import annotations

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_ga4  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FAILURES = []


def check(name: str, cond: bool) -> None:
    print(("PASS " if cond else "FAIL ") + name)
    if not cond:
        FAILURES.append(name)


def main() -> int:
    # Consent loader contract
    js = (ROOT / "site" / "ga4-consent.js").read_text(encoding="utf-8")
    check("measurement id present", "G-16TK0KTC44" in js)
    check("gtag only inside loadGA", js.count("googletagmanager.com") == 1)
    check("accept loads GA", "save('granted'); box.remove(); loadGA();" in js)
    check("decline never loads GA", "save('denied'); box.remove();" in js)
    check("DNT/GPC respected", "doNotTrack" in js and "globalPrivacyControl" in js)
    check("ad signals denied", "ad_storage: 'denied'" in js and "allow_google_signals: false" in js)
    # Compact cookie banner wording (owner directive 2026-12-26): exact
    # VI/EN/FR copy, and no measurement/analytics wording inside the banner.
    banner = js.split("var TEXT = {", 1)[1].split("};", 1)[0]
    for text in (
        "Chúng tôi sử dụng cookie để mang đến trải nghiệm tốt hơn cho bạn.",
        "Chấp nhận", "Từ chối", "Chính sách riêng tư",
        "We use cookies to give you a better experience.",
        "Accept", "Decline", "Privacy Policy",
        "Nous utilisons des cookies pour vous offrir une meilleure expérience.",
        "Accepter", "Refuser", "Politique de confidentialité",
    ):
        check(f"banner text {text}", text in banner)
    for word in ("đo", "measure", "analytics", "Analytics", "Google"):
        check(f"banner has no {word!r}", word not in banner)
    check("banner compact width", "max-width:480px" in js)
    check("banner dark theme", 'html[data-theme="dark"] #ce-ga4-banner' in js)
    check("banner light theme overrides OS dark",
          'html[data-theme="white"] #ce-ga4-banner' in js
          and js.index('html[data-theme="white"]') > js.index("prefers-color-scheme:dark"))
    check("banner mobile inset", "@media (max-width:480px){#ce-ga4-banner{left:10px" in js)

    # Injection
    page = "<html><body><main>x</main></body></html>"
    out = apply_ga4.inject_html(page)
    check("script injected before /body", out.index("ga4-consent.js") < out.index("</body>"))
    check("injection idempotent", apply_ga4.inject_html(out) == out)

    # CSP extension only when a CSP meta already exists
    csp = ('<meta http-equiv="Content-Security-Policy" '
           'content="default-src \'self\'; script-src \'self\'; connect-src \'self\'">'
           "<body></body>")
    out = apply_ga4.inject_html(csp)
    check("CSP script-src extended", "script-src 'self' https://www.googletagmanager.com" in out)
    check("CSP connect-src extended", "https://region1.google-analytics.com" in out)
    check("no CSP invented", "Content-Security-Policy" not in apply_ga4.inject_html(page))

    # Privacy sections per locale
    for loc in ("vi", "en", "fr"):
        out = apply_ga4.add_privacy(page, loc)
        check(f"privacy section {loc}", 'id="privacy"' in out and "data-ce-ga4-reset" in out)
        check(f"privacy idempotent {loc}", apply_ga4.add_privacy(out, loc) == out)

    # Whole-tree run on a fixture site
    with tempfile.TemporaryDirectory() as td:
        site = Path(td)
        (site / "index.html").write_text(page, encoding="utf-8")
        for loc in ("vi", "en", "fr"):
            d = site / loc / "about"
            d.mkdir(parents=True)
            (d / "index.html").write_text(page, encoding="utf-8")
        game = site / "vi" / "adventure" / "game"
        game.mkdir(parents=True)
        (game / "index.html").write_text(page, encoding="utf-8")
        dash = site / "en" / "dashboard"
        dash.mkdir(parents=True)
        (dash / "index.html").write_text(page, encoding="utf-8")

        check("fixture run ok", apply_ga4.main(site) == 0)
        check("root redirect skipped", "ga4-consent" not in (site / "index.html").read_text())
        check("dashboard skipped", "ga4-consent" not in (dash / "index.html").read_text())
        check("game page injected", "ga4-consent" in (game / "index.html").read_text())
        for loc in ("vi", "en", "fr"):
            about = (site / loc / "about" / "index.html").read_text()
            check(f"about {loc} has privacy+loader",
                  'id="privacy"' in about and "ga4-consent" in about)
        # Second run changes nothing
        before = {p: p.read_text() for p in site.rglob("*.html")}
        apply_ga4.main(site)
        check("second run no-op", all(p.read_text() == t for p, t in before.items()))

    print(f"test_ga4: {'ALL PASS' if not FAILURES else str(len(FAILURES)) + ' FAILURES'}")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    raise SystemExit(main())
