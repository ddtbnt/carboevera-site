"""Publish the durable Gravity Slingshot upgrade; consumes the shared astronomy catalog."""
from pathlib import Path
import json
import re
from shutil import copyfile

SOURCE = Path(__file__).resolve().parents[1] / "publishing" / "gravity-encounters"
LEGACY = re.compile(r'<script src="/adventure/games/gravity-slingshot\.js(?:\?[^"]*)?"></script>')
HREF = "/adventure/games/gravity-encounters/"
SCRIPTS = "".join(f'<script src="{HREF}{f}"></script>' for f in
                  ("catalog.js", "moon-model.js", "gravity-slingshot.js"))
IDS = {"jupiter-europa": "jupiter", "saturn-titan": "saturn"}
ROUTES = ("adventure", "vi/adventure", "fr/adventure")


def publish(root: Path, data: dict) -> None:
    records = data.get("records", {})
    selected = {}
    for moon_id, parent_id in IDS.items():
        moon = records.get(moon_id, {})
        parent = records.get(parent_id, {})
        if (moon.get("type") != "moon" or parent.get("type") != "planet"
                or moon.get("parentId") != parent_id):
            raise ValueError("Gravity encounter requires valid catalog IDs: " + moon_id + ", " + parent_id)
        for entry_id, record in ((moon_id, moon), (parent_id, parent)):
            names = record.get("name", {})
            if not names.get("en") or not names.get("vi"):
                raise ValueError("Gravity encounter requires localized names: " + entry_id)
            selected[entry_id] = {"type": record["type"], "name": names}
        selected[moon_id]["parentId"] = parent_id

    edits = []
    site = root / "site"
    for route in ROUTES:
        page = site / route / "games/gravity-slingshot/index.html"
        content = page.read_text(encoding="utf-8")
        if SCRIPTS not in content:
            replaced, count = LEGACY.subn(SCRIPTS, content)
            if count != 1:
                raise ValueError("Expected one Gravity Slingshot script on " + str(page))
            edits.append((page, replaced))

    assets = site / HREF.strip("/")
    assets.mkdir(parents=True, exist_ok=True)
    for name in ("moon-model.js", "gravity-slingshot.js"):
        copyfile(SOURCE / name, assets / name)
    catalog = json.dumps({"records":selected}, ensure_ascii=True, separators=(",", ":"))
    (assets / "catalog.js").write_text("window.CEGravityCatalog = " + catalog + ";\n", encoding="utf-8")
    for page, content in edits:
        page.write_text(content, encoding="utf-8")
