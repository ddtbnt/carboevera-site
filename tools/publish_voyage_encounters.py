#!/usr/bin/env python3
"""Publish the catalog-backed encounter rules into the generated Voyage asset."""
import hashlib
import json
import re
from pathlib import Path

VERSION = "voyage-catalog-encounters-v1"
GAME = "adventure/games/solar-system-voyage.js"

FLYBYS = (
    ("comet-3i-atlas", "comet", "3I/ATLAS"),
    ("jpl-1000036", "comet", "1P/Halley"),
    ("jpl-1000025", "comet", "2P/Encke"),
    ("rubin-2025-mn45", "asteroid", "2025 MN45"),
)

COPY = {
    "en": {
        "forecastHit": "Predicted collision with", "wait": "Wait for it to pass or change your aim.",
        "flybyNote": "The comet or asteroid is real; its path and timing here are fictional.",
        "rules": "Some moons, including Jupiter’s Io and Europa and Saturn’s Titan, move with their planets and can cross the flight path. The destination moon is a target, not an obstacle. A named flyby may cross some later routes. Follow the forecast marker or wait for the crossing to clear. Its route and timing are fictional.",
    },
    "vi": {
        "forecastHit": "Dự báo va chạm với", "wait": "Chờ thiên thể đi qua hoặc đổi hướng ngắm.",
        "flybyNote": "Đây là thiên thể thật; đường bay và thời điểm đi qua được dựng cho trò chơi.",
        "rules": "Một số vệ tinh, như Io và Europa của Sao Mộc hay Titan của Sao Thổ, di chuyển cùng hành tinh mẹ và có thể cắt đường bay. Vệ tinh đang là đích không tính là vật cản. Ở một số chặng sau, sao chổi hoặc tiểu hành tinh có tên sẽ bay ngang. Nhìn dấu va chạm dự báo hoặc chờ đường bay thông thoáng. Đường bay và thời điểm đi qua được dựng cho trò chơi.",
    },
    "fr": {
        "forecastHit": "Collision prévue avec", "wait": "Attends que l’astre passe ou modifie ta visée.",
        "flybyNote": "L’astre est réel, mais sa trajectoire et son passage sont fictifs.",
        "rules": "Certaines lunes, dont Io et Europe autour de Jupiter et Titan autour de Saturne, se déplacent avec leur planète et peuvent couper la trajectoire. Une lune choisie pour cible ne compte pas comme obstacle. Une comète ou un astéroïde nommé peut traverser certaines étapes suivantes. Suis le repère de collision ou attends que la voie se dégage. La trajectoire et le passage sont fictifs.",
    },
}

OLD_RULES = {
    "en": "From trip four, a comet shower can cross your path during flight.",
    "vi": "Từ chuyến thứ tư, mưa sao chổi có thể bất ngờ cắt ngang khi tàu đang bay.",
    "fr": "Dès la quatrième étape, un passage de comètes peut couper la trajectoire en vol.",
}


def _payload(data: dict) -> dict:
    records = data.get("records", {})
    labels = {}
    for local, catalog in (("io", "jupiter-io"), ("europa", "jupiter-europa"), ("titan", "saturn-titan")):
        names = records.get(catalog, {}).get("name", {})
        if isinstance(names, dict):
            labels[local] = {lang: names[lang] for lang in COPY if isinstance(names.get(lang), str) and names[lang]}
    encounters = []
    for ident, kind, fallback in FLYBYS:
        names = records.get(ident, {}).get("name")
        # Never present an absent editorial entry as linked/verified catalog content.
        if not isinstance(names, dict) or not names.get("en"):
            continue
        encounters.append({"id": ident, "kind": kind, "name": {lang: names.get(lang) or fallback for lang in COPY}})
    if not any(entry["kind"] == "comet" for entry in encounters):
        raise ValueError("Voyage requires at least one named catalog comet")
    return {"labels": labels, "flybys": encounters, "copy": COPY}


def transform(source: str, data: dict) -> str:
    """Apply guarded mutations; a regenerated, incompatible base must fail loudly."""
    payload = json.dumps(_payload(data), ensure_ascii=True, separators=(",", ":"))
    if VERSION in source:
        # Rebuild on top of an already-published asset without retaining stale catalog data.
        result, count = re.subn(r"(?m)^var VOYAGE_CATALOG=.*;$", lambda _: "var VOYAGE_CATALOG=" + payload + ";", source)
        if count != 1:
            raise ValueError("Voyage catalog payload marker missing or repeated")
        return result

    def sub(old, new):
        nonlocal source
        if source.count(old) != 1:
            raise ValueError(f"Voyage base changed near {old[:95]!r}")
        source = source.replace(old, new, 1)

    sub('var W=900,', '/* ' + VERSION + ' */\nvar VOYAGE_CATALOG=' + payload + ';\nvar W=900,')
    sub('// Additional moons are shown for exploration. Only the mission bodies affect flights.',
        '// Additional moons appear in the atlas; Io also participates in flight collisions.')
    sub('io:{parent:"jupiter",orbit:18,', 'io:{parent:"jupiter",orbit:22,')
    sub('var PLANETS=', '''// Keep destination selection unchanged. Io is a moving obstacle, not a new forced route.
var MOON_OBSTACLES=["moon","io","europa","titan"];
var COLLISION_BODIES=FLIGHT_BODIES.concat(["io"]);
var PLANETS=''')
    sub('var FLYBY={ warning:1.9, start:3.4, end:6.4, radius:11 };',
        'var FLYBY={ warning:0, start:1.9, end:6.4, radius:9 };')
    sub('  if(flybyCollision(probe,event,clock))return event.kind;', '''  if(flybyCollision(probe,event,clock)) {
    probe.obstacle=event.object.id;
    return event.kind;
  }''')
    sub('for(var j=0;j<FLIGHT_BODIES.length;j++){\n    var obstacle=FLIGHT_BODIES[j];',
        'for(var j=0;j<COLLISION_BODIES.length;j++){\n    var obstacle=COLLISION_BODIES[j];')
    sub('function forecast(from,to,time,angle,power,points,event,clock){',
        'function forecast(from,to,time,angle,power,points,event,clock,hit){')
    sub('    if(result)return result;\n  }\n  return "missed";',
        '''    if(result){
      if(hit&&probe.obstacle){hit.id=probe.obstacle;hit.x=probe.x;hit.y=probe.y;}
      return result;
    }
  }
  return "missed";''')

    for lang, before in OLD_RULES.items():
        sub(before, COPY[lang]["rules"])

    sub('var arrivalMessage="", storm=[];', 'var arrivalMessage="", previewHit={};\n    var encounterCopy=VOYAGE_CATALOG.copy[ctx.lang]||VOYAGE_CATALOG.copy.en;')
    sub('    function name(id){return MOON_NAMES[id]||t(id);}', '''    function name(id){
      var label=VOYAGE_CATALOG.labels[id];
      return label&&label[ctx.lang]||MOON_NAMES[id]||t(id);
    }
    function encounterName(encounter){
      return encounter.name[ctx.lang]||encounter.name.en;
    }
    function obstacleName(id){
      var record=VOYAGE_CATALOG.flybys.find(function(item){return item.id===id;});
      return record?encounterName(record):name(id);
    }''')
    sub('      if(!plannedAim||previousEvent||ctx.rng()>=0.23)return null;',
        '''      if(visited<2||!plannedAim||previousEvent||ctx.rng()>=0.30)return null;''')
    sub('      return {kind:ctx.rng()<0.5?"comet":"asteroid",x:middle.x,y:middle.y,\n        dx:-Math.sin(rad)*145,dy:Math.cos(rad)*145};',
        '''      var pool=VOYAGE_CATALOG.flybys;
      var object=pool[Math.floor(ctx.rng()*pool.length)];
      return {kind:object.kind,object:object,x:middle.x,y:middle.y,
        dx:-Math.sin(rad)*145,dy:Math.cos(rad)*145};''')
    start = source.index("    function planStorm(){")
    stop = source.index("    function launch(){", start)
    source = source[:start] + source[stop:]
    sub('      storm=planStorm();\n', '')
    sub('reason==="storm"?facts.stormHit:(reason==="comet"||reason==="asteroid")?facts.hitFlyby+" "+facts[reason]:',
        '(reason==="comet"||reason==="asteroid")&&launchEvent?facts.hitFlyby+" "+encounterName(launchEvent.object):')
    sub('        var strike=storm.some(function(comet){return flybyCollision(probe,comet,elapsed);});\n        if(strike){trail.push({x:probe.x,y:probe.y});finish("storm");}\n        else if(result==="direct")arrive(result);',
        '        if(result==="direct")arrive(result);')

    sub('        if(!body.orbit||body.parent&&id!==to&&id!==from&&id!==inspected&&body.parent!==inspected)return;',
        '''        var relevant=body.parent&&(body.parent===to||body.parent===from||body.parent===BODIES[to].parent||body.parent===BODIES[from].parent);
        var activeMoon=MOON_OBSTACLES.includes(id)&&(relevant||id===previewHit.id);
        if(!body.orbit||body.parent&&!activeMoon&&id!==to&&id!==from&&id!==inspected&&body.parent!==inspected)return;''')
    sub('        g.strokeStyle=id===to?"#b59558":"#323e61";g.lineWidth=1;g.stroke();',
        '        g.strokeStyle=id===to?"#b59558":activeMoon?"#738ab4":"#323e61";g.lineWidth=1;g.stroke();')
    sub('var passing=state==="aim"?activePlan(clock):state==="flying"?launchEvent:null;',
        'var passing=state==="aim"?activePlan(clock):state==="flying"&&launchEvent&&clock<FLYBY.end?launchEvent:null;')
    sub('          g.fillText(passing.kind==="comet"?"☄":"◆",object.x,object.y+6);',
        '''          g.fillText(passing.kind==="comet"?"☄":"◆",object.x,object.y+6);
          g.font="bold 15px system-ui";
          g.fillText(encounterName(passing.object),Math.max(84,Math.min(W-84,object.x)),Math.max(18,object.y-14));''')
    start = source.index('      if(state==="flying")storm.forEach')
    stop = source.index('      if(state==="brief"||state==="aim"){', start)
    source = source[:start] + source[stop:]

    sub('        g.strokeStyle=forecastResult==="direct"?"#9beac5":"#d3e5ff";',
        '        g.strokeStyle=previewHit.id?"#ffb697":forecastResult==="direct"?"#9beac5":"#d3e5ff";')
    sub('      var ship=(state==="arrived"||state==="routing")?target:probe||position(from,time);', '''      if(state==="aim"&&previewHit.id){
        var hx=previewHit.x, hy=previewHit.y;
        g.strokeStyle="#ffd1ba";g.lineWidth=2;circle(hx,hy,9);g.stroke();
        g.beginPath();g.moveTo(hx-4,hy-4);g.lineTo(hx+4,hy+4);g.moveTo(hx+4,hy-4);g.lineTo(hx-4,hy+4);g.stroke();
      }
      var ship=(state==="arrived"||state==="routing")?target:probe||position(from,time);''')
    sub('''          if(state==="flying"&&storm.length&&elapsed>=Math.max(0,storm[0].start-0.4)&&elapsed<storm[2].end){
            if(flybyText.textContent!==facts.stormWarning)flybyText.textContent=facts.stormWarning;
          }else if(state!=="aim"&&flybyText.textContent)flybyText.textContent="";''',
        '''          if(state!=="aim"){
            var inFlight=state==="flying"&&launchEvent&&launchClock+elapsed<FLYBY.end;
            var note=inFlight?encounterName(launchEvent.object)+" · "+encounterCopy.flybyNote:"";
            if(flybyText.textContent!==note)flybyText.textContent=note;
          }''')
    sub('''            var warning=planned?(clock<FLYBY.start?facts.warn:facts.crossing)+" · "+facts[planned.kind]:"";
            if(flybyText.textContent!==warning)flybyText.textContent=warning;
            var previewAt=Math.floor(clock*12);
            if(lastPreview!==previewAt){
              preview=[];forecastResult=forecast(from,to,time,angle,power,preview,planned,clock);
              lastPreview=previewAt;
            }''',
        '''            var previewAt=Math.floor(clock*12);
            if(lastPreview!==previewAt){
              preview=[];previewHit={};forecastResult=forecast(from,to,time,angle,power,preview,planned,clock,previewHit);
              lastPreview=previewAt;
            }
            var warning=planned?(clock<FLYBY.start?facts.warn:facts.crossing)+" · "+encounterName(planned.object)+". "+encounterCopy.flybyNote:"";
            if(previewHit.id)warning+=(warning?" ":"")+encounterCopy.forecastHit+" "+obstacleName(previewHit.id)+". "+encounterCopy.wait;
            if(flybyText.textContent!==warning)flybyText.textContent=warning;''')
    return source


def publish(root: Path, data: dict) -> None:
    site = root / "site"
    game = site / GAME
    result = transform(game.read_text(encoding="utf-8"), data)
    version = hashlib.sha256(result.encode("utf-8")).hexdigest()[:12]
    pages = {}
    for locale in COPY:
        folder = site if locale == "en" else site / locale
        page = folder / GAME.removesuffix(".js") / "index.html"
        original = page.read_text(encoding="utf-8")
        updated, count = re.subn(r'(/' + re.escape(GAME) + r')(?:\?[^"]*)?(?=")', r'\g<1>?v=voyage-' + version, original)
        if count != 1:
            raise ValueError(f"Voyage script tag missing or repeated for {locale}")
        pages[page] = updated
    # Some builds add a localized English redirect. Leave it alone unless it actually hosts the game.
    alias = site / "en" / GAME.removesuffix(".js") / "index.html"
    if alias.exists():
        original = alias.read_text(encoding="utf-8")
        updated, count = re.subn(r'(/' + re.escape(GAME) + r')(?:\?[^"]*)?(?=")', r'\g<1>?v=voyage-' + version, original)
        if count > 1:
            raise ValueError("Voyage script tag repeated for the English alias")
        if count:
            pages[alias] = updated
    game.write_text(result, encoding="utf-8")
    for page, updated in pages.items():
        page.write_text(updated, encoding="utf-8")
