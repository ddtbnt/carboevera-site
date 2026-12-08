"""Publish Gravity Slingshot using the same astronomy catalog as the Wiki."""
from hashlib import sha256
from pathlib import Path
import json
import re
from shutil import copyfile

SOURCE = Path(__file__).resolve().parents[1] / "publishing" / "gravity-encounters"
LEGACY = re.compile(r'<script src="/adventure/games/gravity-slingshot\.js(?:\?[^"]*)?"></script>')
ENGINE = '<script src="/adventure/games-engine.js"></script>'
HREF = "/adventure/games/gravity-encounters/"
MODULES = ("moon-model.js", "endless.js", "gravity-slingshot.js")
IDS = {"jupiter-europa": "jupiter", "saturn-titan": "saturn"}
PLANETS = ("mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune")
ROUTES = {
    "adventure": ("Play mode", "Endless", "Classic · 3 levels"),
    "vi/adventure": ("Chế độ chơi", "Vô hạn", "Luyện tập · 3 chặng"),
    "fr/adventure": ("Mode de jeu", "Sans fin", "Classique · 3 niveaux"),
}


def mode_engine(source: str) -> str:
    """Keep base game activity counts; isolate the incompatible scores inside that record."""
    patches = {
        ' var G=window.CE_GAME;': ''' var G=window.CE_GAME;
 var modeWords=G.modeWords&&(G.modeWords[lang]||G.modeWords.en);
 var modeNav=document.querySelector("[data-gravity-mode]");
 if(modeNav)modeNav.querySelectorAll("a").forEach(function(link){
   var current=link.hasAttribute(G.recordMode?"data-endless":"data-classic");
   link.classList.toggle("btn-gold",current);
   link.classList.toggle("btn-ink",!current);
   if(current)link.setAttribute("aria-current","page");
 });
 function scoreRecord(record,write){
   if(!G.recordMode)return record;
   if(write)record.modes=record.modes||{};
   if(write)record.modes[G.recordMode]=record.modes[G.recordMode]||{};
   return (record.modes&&record.modes[G.recordMode])||{};
 }''',
        'var rec=gameRecord(gameId);': 'var rec=scoreRecord(gameRecord(gameId));',
        'var r=gameRecord(gameId);': 'var r=scoreRecord(gameRecord(gameId));',
        '"+meta.desc[lang]+"</p>"+challengeBanner()': '"+(modeWords?modeWords.desc:meta.desc[lang])+"</p>"+challengeBanner()',
        'var newBest=sc>(r.best||0);': 'var m=scoreRecord(r,true); var newBest=sc>(m.best||0);',
        'r.best=Math.max(r.best||0,sc); r.stars=Math.max(r.stars||0,st);': 'm.best=Math.max(m.best||0,sc); m.stars=Math.max(m.stars||0,st);',
        'bestEl.textContent=r.best;': 'bestEl.textContent=m.best;',
        'u.searchParams.set("challenge",String(sc));return': '''u.searchParams.set("challenge",String(sc));
   if(G.recordMode){u.searchParams.set("mode",G.recordMode);u.searchParams.set("seed",String(G.activeSeed));
     if(G.ruleSet)u.searchParams.set("rules",G.ruleSet);}
   return''',
    }
    for old, new in patches.items():
        if source.count(old) != 1:
            raise ValueError("Unexpected Gravity Slingshot engine template: " + old)
        source = source.replace(old, new)
    return source


def publish(root: Path, data: dict) -> None:
    records = data.get("records", {})
    selected = {}
    for moon, parent in IDS.items():
        if (records.get(moon, {}).get("type") != "moon" or records[moon].get("parentId") != parent):
            raise ValueError("Gravity encounter requires valid catalog moon: " + moon)
    moons = [key for key, r in records.items()
             if r["type"] == "moon" and r.get("parentId") in PLANETS]
    rocks = [key for key, r in records.items() if r["type"] in {"asteroid", "comet"}]
    if len(moons) < 8 or len(rocks) < 20:
        raise ValueError("Gravity Endless requires the expanded catalog")
    for key in (*PLANETS, *moons, *rocks):
        record = records[key]
        names = record.get("name", {})
        if not names.get("en") or not names.get("vi"):
            raise ValueError("Gravity encounter requires localized names: " + key)
        selected[key] = {"type": record["type"], "name": names}
        if key in moons:
            selected[key]["parentId"] = record["parentId"]
    catalog = "window.CEGravityCatalog = " + json.dumps(
        {"records": selected, "endless": {"moons": moons, "rocks": rocks}},
        ensure_ascii=True, separators=(",", ":")) + ";\n"
    site = root / "site"
    engine = mode_engine((site / "adventure/games-engine.js").read_text(encoding="utf-8"))
    sources = (catalog + engine).encode() + b"".join((SOURCE / f).read_bytes() for f in MODULES)
    version = sha256(sources).hexdigest()[:12]
    scripts = "".join(f'<script src="{HREF}{f}?v={version}" defer></script>' for f in
                      ("catalog.js", *MODULES, "engine.js"))

    for route, (label, endless, classic) in ROUTES.items():
        page = site / route / "games/gravity-slingshot/index.html"
        content = page.read_text(encoding="utf-8")
        if scripts in content:
            continue
        content, count = re.subn(re.escape(ENGINE) + LEGACY.pattern, scripts, content)
        if count != 1:
            raise ValueError("Expected original Gravity Slingshot scripts on " + str(page))
        anchor = '<div class="ce-game" id="ceGame"'
        base = f"/{route}/games/gravity-slingshot/"
        nav = (f'<nav data-gravity-mode aria-label="{label}" style="display:flex;gap:.6rem;flex-wrap:wrap;'
               f'margin:0 0 1rem"><a class="btn btn-gold" data-endless href="{base}?mode=endless">{endless}</a>'
               f'<a class="btn btn-ink" data-classic href="{base}?mode=classic">{classic}</a></nav>')
        if content.count(anchor) != 1:
            raise ValueError("Missing unique Gravity Slingshot root on " + str(page))
        page.write_text(content.replace(anchor, nav + anchor), encoding="utf-8")

    assets = site / HREF.strip("/")
    assets.mkdir(parents=True, exist_ok=True)
    for name in MODULES:
        copyfile(SOURCE / name, assets / name)
    (assets / "catalog.js").write_text(catalog, encoding="utf-8")
    (assets / "engine.js").write_text(engine, encoding="utf-8")
