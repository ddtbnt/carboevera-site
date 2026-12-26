#!/usr/bin/env python3
"""Inject GA4 consent loader into every public page (deploy step, runs last).

- Adds <script src="/ga4-consent.js" defer></script> before </body>.
  The loader itself only fetches Google code after the visitor accepts;
  decline / Do Not Track / Global Privacy Control run no Google code.
- Skips the root language-redirect page and the admin dashboard.
- If a page already carries a Content-Security-Policy meta tag, extends
  script-src/connect-src/img-src for Google Analytics only. GitHub Pages
  cannot set response headers, and pages without a CSP meta are left
  without one (adding a restrictive policy here would break games).
- Adds a localized Privacy section (id="privacy") to the About pages with
  a consent-reset button, so the banner's Privacy link resolves and
  consent can be withdrawn.
Idempotent: safe to run on every deploy.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
TAG = '<script src="/ga4-consent.js" defer></script>'
GA_HOSTS = {
    "script-src": "https://www.googletagmanager.com",
    "connect-src": "https://www.google-analytics.com https://region1.google-analytics.com",
    "img-src": "https://www.google-analytics.com",
}

PRIVACY = {
    "vi": (
        '<section id="privacy"><h2>Chính sách riêng tư</h2>'
        "<p>CarboEvera dùng Google Analytics (mã đo G-16TK0KTC44) để đếm lượt "
        "truy cập và hiểu nội dung nào được đọc nhiều, từ đó cải thiện trang. "
        "Mã của Google chỉ được tải sau khi bạn bấm Chấp nhận trên banner; nếu bạn "
        "từ chối, hoặc trình duyệt gửi tín hiệu Do Not Track / Global Privacy "
        "Control, mã Google không chạy. Tín hiệu quảng cáo bị tắt và dữ liệu "
        "không được bán. Bạn có thể rút lại lựa chọn bất cứ lúc nào:</p>"
        '<p><button type="button" data-ce-ga4-reset>Đặt lại lựa chọn cookie</button></p>'
        "</section>"
    ),
    "en": (
        '<section id="privacy"><h2>Privacy Policy</h2>'
        "<p>CarboEvera uses Google Analytics (measurement ID G-16TK0KTC44) to "
        "count visits and understand which content is read most, so the site "
        "can improve. Google code loads only after you click Accept on the "
        "banner; if you decline, or your browser sends Do Not Track / Global "
        "Privacy Control, no Google code runs. Advertising signals are off "
        "and data is not sold. You can withdraw your choice at any time:</p>"
        '<p><button type="button" data-ce-ga4-reset>Reset cookie choice</button></p>'
        "</section>"
    ),
    "fr": (
        '<section id="privacy"><h2>Politique de confidentialité</h2>'
        "<p>CarboEvera utilise Google Analytics (identifiant de mesure "
        "G-16TK0KTC44) pour compter les visites et comprendre quels contenus "
        "sont les plus lus, afin d'améliorer le site. Le code Google ne se "
        "charge qu'après un clic sur Accepter dans la bannière ; si vous "
        "refusez, ou si votre navigateur envoie Do Not Track / Global Privacy "
        "Control, aucun code Google ne s'exécute. Les signaux publicitaires "
        "sont désactivés et les données ne sont pas vendues. Vous pouvez "
        "retirer votre choix à tout moment :</p>"
        '<p><button type="button" data-ce-ga4-reset>Réinitialiser le choix des cookies</button></p>'
        "</section>"
    ),
}


def extend_csp(html: str) -> str:
    """Extend an existing CSP meta tag for GA hosts; leave others untouched."""
    m = re.search(
        r'(<meta[^>]+http-equiv=["\']Content-Security-Policy["\'][^>]+content=")([^"]*)(")',
        html, re.IGNORECASE,
    ) or re.search(
        r"(<meta[^>]+http-equiv=[\"']Content-Security-Policy[\"'][^>]+content=')([^']*)(')",
        html, re.IGNORECASE,
    )
    if not m:
        return html
    policy = m.group(2)
    for directive, hosts in GA_HOSTS.items():
        dm = re.search(rf"(^|;)\s*{directive}\s+([^;]*)", policy)
        if dm:
            current = dm.group(2)
            add = " ".join(h for h in hosts.split() if h not in current)
            if add:
                policy = policy[: dm.start(2)] + current.rstrip() + " " + add + policy[dm.end(2):]
        # No directive present: default-src governs; do not invent one here.
    return html[: m.start(2)] + policy + html[m.end(2):]


def inject_html(html: str) -> str:
    html = extend_csp(html)
    if "ga4-consent.js" in html:
        return html
    if "</body>" in html:
        return html.replace("</body>", TAG + "</body>", 1)
    return html + TAG


def add_privacy(html: str, locale: str) -> str:
    if "data-ce-ga4-reset" in html:
        return html
    section = PRIVACY[locale]
    if "</main>" in html:
        return html.replace("</main>", section + "</main>", 1)
    if "</body>" in html:
        return html.replace("</body>", section + "</body>", 1)
    return html + section


def should_skip(rel: Path) -> bool:
    parts = rel.parts
    if rel.as_posix() == "index.html":  # root language redirect
        return True
    return "dashboard" in parts  # admin only


def main(site: Path = SITE) -> int:
    changed = 0
    total = 0
    for path in sorted(site.rglob("*.html")):
        rel = path.relative_to(site)
        if should_skip(rel):
            continue
        total += 1
        html = path.read_text(encoding="utf-8", errors="ignore")
        new = inject_html(html)
        if len(rel.parts) >= 2 and rel.parts[1] == "about" and rel.parts[0] in PRIVACY:
            new = add_privacy(new, rel.parts[0])
        if new != html:
            path.write_text(new, encoding="utf-8")
            changed += 1
    print(f"apply_ga4: {changed}/{total} pages updated")
    if total == 0:
        print("apply_ga4: no pages found", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
