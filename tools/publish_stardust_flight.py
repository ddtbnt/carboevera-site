"""Install the VI Stardust scored encounter adapter from durable sources."""
import json
import re

IDS = ("jupiter", "jupiter-io", "jupiter-europa", "saturn", "saturn-titan", "saturn-enceladus",
       "jpl-1000036", "jpl-1000025", "comet-3i-atlas", "rubin-2025-mn45", "swift-tde-2025abcr")
VISION = "/adventure/games/stardust-flap-flight.v2.js"
ORIGINAL = "/adventure/games/stardust-flap.js"
CASES = {
    "planet": ("Chạm hành tinh hoặc vệ tinh", "Quỹ đạo và kích thước trong game đã được giản lược."),
    "comet": ("Chạm sao chổi", "Trong game, sao chổi bay ngang qua với chiếc đuôi sáng."),
    "asteroid": ("Chạm tiểu hành tinh hoặc đá vụn", "Các mảnh đá đi theo những đường khác nhau."),
    "fragment": ("Chạm mảnh văng từ cảnh sao bị xé", "Ngoài đời, lực hút chênh lệch của hố đen kéo ngôi sao thành dòng vật chất, không phải các tảng đá. Mảnh sáng ở đây là hiệu ứng game."),
}


def patch_once(text, old, new):
    if text.count(old) != 1:
        raise ValueError(f"Stardust integration anchor changed: {old[:85]}")
    return text.replace(old, new, 1)


def wire_game(game):
    pairs = (
        ('    create: function (ctx) {', '''    create: function (ctx) {
      var flight = window.CE_STARDUST_FLIGHT.create(ctx, CE_STARDUST_FLIGHT_RECORDS);'''),
        ('        if (lv !== lastHud)', '''        var encounterName = flight.hud();
        if (encounterName) lv = encounterName + " · " + lv;
        if (lv !== lastHud)'''),
        ('      function endRun(cause) {', '''      var catalogCauses = CE_STARDUST_FLIGHT_CAUSES;
      function endRun(cause) {'''),
        ('        var causeTitle = ctx.t("death_" + deathCause + "_title");', '''        var catalogCause = deathCause.indexOf("catalog_") === 0 ? catalogCauses[deathCause.slice(8)] : null;
        var record = CE_STARDUST_FLIGHT_RECORDS[flight.hit()];
        var causeTitle = catalogCause ? catalogCause[0] + (record && deathCause !== "catalog_fragment" ? " · " + record.name.vi : "") :
          ctx.t("death_" + deathCause + "_title");'''),
        ('            fact: ctx.t("death_" + deathCause + "_fact")', '''            fact: catalogCause ? catalogCause[1] : ctx.t("death_" + deathCause + "_fact")'''),
        ('        // Spawning.', '''        var encounterHit = flight.update(dt, player, hazardLoad() === 0 && !wind && !nova && !inNebula);
        if (encounterHit) { endRun(encounterHit); return; }
        var encounterActive = flight.active();

        // Spawning.'''),
        ('if (kind === 1) nebT -= dt;', 'if (kind === 1 && !encounterActive) nebT -= dt;'),
        ('if (kind === 1 && hazardLoad()', 'if (kind === 1 && !encounterActive && hazardLoad()'),
        ('if (kind === 2 && hazardLoad() < 1.5) cometT -= dt;', '// Named comet crossings are scheduled by the catalog encounters.'),
        ('if (kind === 3 && hazardLoad() < 1.5) dwarfT', 'if (kind === 3 && !encounterActive && hazardLoad() < 1.5) dwarfT'),
        ('if (kind === 3 && hazardLoad() < 1) pulsarT', 'if (kind === 3 && !encounterActive && hazardLoad() < 1) pulsarT'),
        ('if (kind === 4) windT -= dt;', 'if (kind === 4 && !encounterActive) windT -= dt;'),
        ('if (kind === 4) novaT -= dt;', 'if (kind === 4 && !encounterActive) novaT -= dt;'),
        ('if (kind === 4) astT -= dt;', '// The catalog encounter replaces random asteroid bursts.'),
        ('if (kind === 4) whT -= dt;', 'if (kind === 4 && !encounterActive) whT -= dt;'),
        ('        drawPlayer();', '        flight.draw();\n        drawPlayer();'),
        ('          cometSurprise:', '          catalogEncounter: flight.state(),\n          cometSurprise:'),
        ('          makeBgStars();', '          flight.reset();\n          makeBgStars();'),
    )
    for old, new in pairs:
        game = patch_once(game, old, new)
    return game


def publish_scored_flight(root, data, html):
    source = root / "publishing/stardust-flight/encounters.js"
    # Test fixtures for the old practice panel can provide the production source
    # separately. A real checkout always has this file.
    if not source.exists():
        return html
    records = data["records"]
    payload = {key: {"name": records[key]["name"]} for key in IDS}
    for planet, moons in (("jupiter", ("jupiter-io", "jupiter-europa")), ("saturn", ("saturn-titan", "saturn-enceladus"))):
        if any(records[moon].get("parentId") != planet for moon in moons):
            raise ValueError("Stardust moon catalog hierarchy changed")
    site = root / "site"
    game = (site / ORIGINAL.lstrip("/")).read_text("utf-8")
    teaser = '<!-- ce-stardust-flight:begin -->' + (
        '<p><strong>Mới trong lượt tính điểm:</strong> Hành tinh, '
        'vệ tinh, sao chổi và mảnh văng có thể băng ngang đường bay. Quỹ đạo, kích thước và thời gian chỉ để minh họa. '
        '<a href="/vi/adventure/kho-thien-van/#jupiter">Sao Mộc</a> · '
        '<a href="/vi/adventure/kho-thien-van/#saturn">Sao Thổ</a> · '
        '<a href="/vi/adventure/kho-thien-van/#swift-tde-2025abcr">Hiện tượng sao bị xé</a>.</p>'
    ) + '<!-- ce-stardust-flight:end -->'
    if "CE_STARDUST_FLIGHT_RECORDS" in game and "flight.update(" in game:
        # Unified engine already carries the encounter adapter, records and
        # causes for every language. Re-wiring it would patch stale anchors
        # and fail; keep the shared script and only refresh the teaser.
        updated = re.sub(r'<!-- ce-stardust-flight:begin -->.*?<!-- ce-stardust-flight:end -->', '', html, flags=re.S)
        return patch_once(updated, '<div class="ce-game" id="ceGame"', teaser + '<div class="ce-game" id="ceGame"')
    storage = site / VISION.lstrip("/")
    storage.write_text(source.read_text("utf-8") + "\nvar CE_STARDUST_FLIGHT_RECORDS = " +
                       json.dumps(payload, ensure_ascii=False) + ";\nvar CE_STARDUST_FLIGHT_CAUSES = " +
                       json.dumps(CASES, ensure_ascii=False) + ";\n" + wire_game(game), "utf-8")
    pattern = r'src="(?:' + re.escape(ORIGINAL) + r'|/adventure/games/stardust-flap-flight\.v\d+\.js)(?:\?[^"]*)?"'
    updated, count = re.subn(pattern, 'src="' + VISION + '"', html)
    if count != 1:
        raise ValueError("Expected a single VI Stardust game script")
    updated = re.sub(r'<!-- ce-stardust-flight:begin -->.*?<!-- ce-stardust-flight:end -->', '', updated, flags=re.S)
    return patch_once(updated, '<div class="ce-game" id="ceGame"', teaser + '<div class="ce-game" id="ceGame"')

