#!/usr/bin/env python3
"""Deploy isolated Orbital Saucer Breaker encounter into generated site assets."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re


CATALOG_ID = "rubin-2025-mn45"
ASSET = Path("adventure/games/orbital-saucer-breaker.js")
MARKER = "/* CE-BREAKER-ENCOUNTER compiled v1 */"
RUBIN = "https://rubinobservatory.org/news/rubin-record-breaking-asteroid-pre-survey"
HERE = Path(__file__).resolve().parents[1]
HOOKS = (
    ('var EARTH_Y = H - 16;', 'var EARTH_Y = H - 16;\n      var encounter = window.CEBreakerEncounter.create(ctx, window.CEBreakerEncounterData);'),
    ('        // Bullets.\n        for (i = bullets.length - 1;', '        encounter.update(dt);\n\n        // Bullets.\n        for (i = bullets.length - 1;'),
    ('          b.x += (b.vx || 0) * dt;\n          b.y += b.vy * dt;\n          if (b.y < -12 || b.x < -12 || b.x > W + 12) {', '          b.lastX = b.x; b.lastY = b.y;\n          b.x += (b.vx || 0) * dt;\n          b.y += b.vy * dt;\n          if (b.y < -12 || b.x < -12 || b.x > W + 12) {'),
    ('          if (consumed) bullets.splice(i, 1);', '          if (consumed) bullets.splice(i, 1);\n          else encounter.strike(b);'),
    ('        // Bullets.\n        for (i = 0;', '        encounter.draw();\n        // Bullets.\n        for (i = 0;'),
    ('          g.moveTo(b.x - (b.vx || 0) * 0.022, b.y - b.vy * 0.022);', '          if (b.banked) {\n            g.strokeStyle = "#7DFFED";\n            g.lineWidth = 3.5;\n            g.moveTo(b.x - b.vx * 0.031, b.y - b.vy * 0.031);\n          } else g.moveTo(b.x - (b.vx || 0) * 0.022, b.y - b.vy * 0.022);'),
    ('          makeStars();\n          ctx.setScore(0);', '          makeStars();\n          encounter.start();\n          ctx.setScore(0);'),
)

RULE_TEXT = {
    "en": "When the named asteroid crosses, shoot either edge to bank your shot into a target. Debris can redirect a later shot, but cannot hurt Earth or your turret. The flyby and ricochet are fiction; 2025 MN45 is a real main-belt asteroid.",
    "vi": "Khi tiểu hành tinh có tên bay ngang, bắn vào một mép để viên đạn nảy chéo về phía mục tiêu. Mảnh đá có thể đổi hướng phát bắn sau nhưng không làm hại Trái Đất hay tháp pháo. Cảnh bay ngang và cú nảy là hư cấu; 2025 MN45 là tiểu hành tinh có thật ở vành đai chính.",
    "fr": "Quand l’astéroïde nommé traverse l’écran, vise l’un de ses bords pour faire ricocher le tir vers une cible. Les fragments peuvent dévier un tir suivant sans menacer la Terre ni ta tourelle. Le passage et le ricochet sont fictifs ; 2025 MN45 appartient bien à la ceinture principale.",
}


def _patch_script(script: str, data: dict) -> str:
    if script.startswith(MARKER):
        # Strip only our deploy block; retain exactly one game module and refresh data.
        end = "/* CE-BREAKER-ENCOUNTER end generated prefix */\n"
        prefix, found, script_body = script.partition(end)
        if not found or not prefix.startswith(MARKER):
            raise ValueError("Incomplete Breaker encounter prefix")
        # Body contains previous hooks/rules. Undo known changes before regeneration.
        for old, new in reversed(HOOKS):
            if script_body.count(new) != 1:
                raise ValueError(f"Breaker deploy hook changed: {old!r}")
            script_body = script_body.replace(new, old, 1)
        script = re.sub(r"(?<=</p>)<p data-ce-breaker-rule>.*?</p>", "", script_body)

    names = data["records"][CATALOG_ID]["name"]
    if not isinstance(names["en"], str) or not isinstance(names["vi"], str):
        raise ValueError("Catalog requires EN and VI names for 2025 MN45")
    label_fr = names.get("fr") or "Astéroïde 2025 MN45"
    meta = json.dumps({"id": CATALOG_ID, "names": {
        "en": names["en"], "vi": names["vi"], "fr": label_fr,
    }}, ensure_ascii=True, separators=(",", ":"))
    runtime = (HERE / "publishing/breaker-encounters/encounter.js").read_text(encoding="utf-8").rstrip()
    for old, new in HOOKS:
        if script.count(old) != 1:
            raise ValueError(f"Breaker deploy hook changed: {old!r}")
        script = script.replace(old, new, 1)
    for language, message in RULE_TEXT.items():
        marker = re.compile(r'(^      '+language+r': ".*?</p>)("[:,]?$)', re.M)
        para = (f'<p data-ce-breaker-rule>{message} '
                f"<a href='{RUBIN}'>Rubin Observatory: 2025 MN45</a></p>")
        script, count = marker.subn(lambda match: match[1] + para + match[2], script)
        if count != 1:
            raise ValueError(f"Breaker {language} game rules hook changed")
    return (f"{MARKER}\nwindow.CEBreakerEncounterData={meta};\n{runtime}\n"
            f"/* CE-BREAKER-ENCOUNTER end generated prefix */\n{script}")


def publish(root: Path, data: dict) -> tuple[Path, ...]:
    """Inject from catalog + assets into EN/VI/FR, cache-busting the shared game script.

    Accept a checkout root or generated site/ directory; don't edit checked-in
    generated routes when this hook runs in deploy-stage assembly.
    """
    site = root / "site" if (root / "site" / ASSET).is_file() else root
    asset = site / ASSET
    original = asset.read_text(encoding="utf-8")
    updated = _patch_script(original, data)
    revision = hashlib.sha256(updated.encode()).hexdigest()[:12]
    routes = []
    for lang in ("", "vi", "fr"):
        route = site / lang / ASSET.with_suffix("") / "index.html"
        html = route.read_text(encoding="utf-8")
        pattern = re.compile(r'(src="/'+re.escape(ASSET.as_posix())+r')(?:\?v=[a-f0-9]+)?"')
        html, count = pattern.subn(lambda match: f'{match[1]}?v={revision}"', html)
        if count != 1:
            raise ValueError(f"Breaker script reference changed in {route}")
        routes.append((route, html))
    asset.write_text(updated, encoding="utf-8")
    for route, html in routes:
        route.write_text(html, encoding="utf-8")
    return (asset, *(route for route, _ in routes))
