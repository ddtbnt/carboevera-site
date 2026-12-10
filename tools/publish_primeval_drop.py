"""Put one cache-busted Primeval Drop build on the three locale routes."""
from hashlib import sha256
from html import escape
import json
from pathlib import Path
import re

DIR = "adventure/games/primeval-descent"
MODULES = ("catalog.js", "rules.js", "orbits.js", "primeval-drop.js")
SCRIPTS = re.compile(
    r'<script src="/adventure/games/primeval-drop\.js(?:\?[^"]*)?"></script>'
    rf'|<!-- ce-primeval-descent:start -->.*?<!-- ce-primeval-descent:end -->', re.S
)
COPY = {
    "adventure": (
        "An endless fall: collect water, dodge supernova debris and slip past planets with moving moons.",
        "Real astronomical objects inspired the space hazards; their paths and encounters here are fictional.",
        "Explore the Astronomy Library", "/en/wiki/astronomy/",
    ),
    "vi/adventure": (
        "Rơi vô hạn: nhặt nước, né mảnh văng siêu tân tinh và lách qua hành tinh có mặt trăng đang quay.",
        "Vật thể thật truyền cảm hứng cho chướng ngại; đường bay và các cuộc gặp trong game là hư cấu.",
        "Khám phá Kho thiên văn", "/vi/wiki/astronomy/",
    ),
    "fr/adventure": (
        "Une chute sans fin : récupère de l’eau, esquive les débris de supernova et contourne les planètes et leurs lunes.",
        "Les obstacles s’inspirent d’objets astronomiques réels ; leurs trajectoires et rencontres sont fictives.",
        "Explorer le catalogue astronomique (en anglais)", "/en/wiki/astronomy/",
    ),
}
FR = {"Asteroid 2025 MN45": "Astéroïde 2025 MN45", "Sun": "Soleil",
      "Black hole in Cygnus X-1": "Trou noir de Cygnus X-1"}


def publish(root: Path, data: dict) -> None:
    records = data["records"]
    by_type = lambda kind: [key for key, value in records.items() if value["type"] == kind]
    holes = by_type("black-hole")
    pools = {
        "sun": by_type("star"),
        "meteor": by_type("comet"),
        "rock": by_type("asteroid"),
        "hole": holes,
    }
    if any(not pool for pool in pools.values()):
        raise ValueError("Primeval Drop requires stars, comets, asteroids and individually named black holes")
    localized = {}
    for kind, keys in pools.items():
        items = []
        for key in keys:
            r = records[key]
            n = r["name"]
            en = n["en"]
            items.append({"id": key, "name": {**n, "fr": n.get("fr", FR.get(en, en))}})
        localized[kind] = items
    systems = []
    for planet, moons in (
        ("jupiter", ("io", "europa", "ganymede", "callisto")),
        ("saturn", ("enceladus", "titan", "dione", "rhea")),
        ("uranus", ("miranda", "ariel", "titania", "oberon")),
        ("neptune", ("triton", "nereid", "proteus")),
    ):
        if records[planet]["type"] != "planet":
            raise ValueError(f"bad planet in Primeval Drop: {planet}")
        chosen = []
        for moon in moons:
            key = f"{planet}-{moon}"
            record = records[key]
            if record["type"] != "moon" or record["parentId"] != planet:
                raise ValueError(f"bad moon parent in Primeval Drop: {key}")
            chosen.append({"id": key, "name": {**record["name"], **(
                {"fr": {"europa": "Europe", "ganymede": "Ganymède", "callisto": "Callisto",
                        "rhea": "Rhéa", "titania": "Titania", "oberon": "Obéron",
                        "nereid": "Néréide", "proteus": "Protée"}[moon]}
                if moon in {"europa", "ganymede", "callisto", "rhea", "titania", "oberon", "nereid", "proteus"} else {})}})
        name = records[planet]["name"]
        fr = {"jupiter": "Jupiter", "saturn": "Saturne", "uranus": "Uranus", "neptune": "Neptune"}[planet]
        systems.append({"planet": {"id": planet, "name": {**name, "fr": fr}}, "moons": chosen})
    payload = "window.CEPrimevalCatalog=" + json.dumps(
        {"version": data["dataVersion"], "pools": localized, "systems": systems}, ensure_ascii=True, separators=(",", ":")
    ) + ";\n"
    src = root / "publishing/primeval-drop"
    raws = {"catalog.js": payload.encode(), **{name: (src / name).read_bytes() for name in MODULES[1:]}}
    version = sha256(b"".join(raws.values())).hexdigest()[:12]
    dest = root / "site" / DIR
    dest.mkdir(parents=True, exist_ok=True)
    for name, body in raws.items():
        (dest / name).write_bytes(body)
    tag = (
        '<!-- ce-primeval-descent:start -->'
        + "".join(f'<script src="/{DIR}/{name}?v={version}"></script>' for name in MODULES)
        + '<!-- ce-primeval-descent:end -->'
    )
    for route, (subtitle, detail, label, href) in COPY.items():
        p = root / "site" / route / "games/primeval-drop/index.html"
        html, found = SCRIPTS.subn(lambda _: tag, p.read_text("utf-8"))
        if found != 1:
            raise ValueError(f"{p}: expected one Primeval Drop script group")
        html, found = re.subn(
            r'<p class="sub desc">[^<]+</p>(?:<!-- ce-primeval-note -->.*?<!-- /ce-primeval-note -->)?',
            lambda _: f'<p class="sub desc">{escape(subtitle)}</p><!-- ce-primeval-note -->'
            f'<p class="sub desc">{escape(detail)} <a href="{href}">{escape(label)}</a>.</p><!-- /ce-primeval-note -->',
            html, count=1, flags=re.S,
        )
        if found != 1:
            raise ValueError(f"{p}: expected game description")
        p.write_text(html, "utf-8")

    copy = root / "site/adventure/games-data.js"
    text = copy.read_text("utf-8")
    start = text.index('{id:"primeval-drop"')
    end = text.index('{id:"element-fusion-2048"', start)
    section = text[start:end]
    old = re.compile(r'desc:\{en:".*?",vi:".*?",fr:".*?"\},', re.S)
    descriptions = {lang: COPY[route][0] for lang, route in
                    (("en", "adventure"), ("vi", "vi/adventure"), ("fr", "fr/adventure"))}
    # This script is shared by the game's overlay and the catalog cards.
    replacement = "desc:" + json.dumps(descriptions, ensure_ascii=False) + ","
    if old.search(section):
        section = old.sub(lambda _: replacement, section, count=1)
    elif replacement not in section:
        raise ValueError("Primeval Drop game catalog description moved")
    copy.write_text(text[:start] + section + text[end:], "utf-8")
