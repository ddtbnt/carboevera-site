"""Validate/copy the astronomy catalog and render the optional VI Stardust stop."""
from datetime import date
from html import escape
import json
from pathlib import Path
import re
from shutil import copyfile

BASE = Path(__file__).resolve().parents[1]
BEGIN = "<!-- ce-stardust-observatory:begin -->"
END = "<!-- ce-stardust-observatory:end -->"
ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
TARGET = 'id="ceGame" data-game="stardust-flap" data-lang="vi"></div>'
OLD_COPY = "thoát khỏi hố đen — vòng sáng càng rực, lực hút càng mạnh!"
NEW_COPY = "thoát khỏi hố đen. Trong trò chơi, vòng cảnh báo đánh dấu vùng hút; độ sáng không cho biết lực hút ngoài đời."


def need(ok, detail):
    if not ok:
        raise ValueError(detail)


def validate(data):
    need(data.get("schemaVersion") == 1 and data.get("defaultLocale") == "vi", "Invalid catalog version")
    records, sources, profiles = (data[k] for k in ("records", "sources", "gameProfiles"))
    for key, source in sources.items():
        need(ID.fullmatch(key) and source["url"].startswith("https://") and source["publisher"], f"Bad source: {key}")
    for key, row in records.items():
        parent = row.get("parentId")
        need(ID.fullmatch(key) and row["name"]["vi"] and row["fact"]["vi"], f"Bad record: {key}")
        need(row["system"] in ("solar-system", "outside-solar-system"), f"Bad setting: {key}")
        need(row["sourceIds"] and set(row["sourceIds"]) <= set(sources), f"Bad evidence: {key}")
        need(not parent or parent in records and records[parent]["system"] == row["system"], f"Bad parent: {key}")
        seen = {key}
        while parent:
            need(parent not in seen, f"Orbital hierarchy loop: {key}")
            seen.add(parent)
            parent = records[parent].get("parentId")
        if "profileId" in row:
            profile = profiles[row["profileId"]]
            need(row["type"] in profile["scienceRecordTypes"] and profile["model"] == "illustrative", f"Bad model: {key}")
        for kind, when in row.get("dates", {}).items():
            if kind == "firstObservedMonth":
                need(bool(re.fullmatch(r"\d{4}-\d{2}", when)), f"Invalid month: {key}")
                date.fromisoformat(when + "-01")
            else:
                need(kind in ("announced", "occurred", "published", "discovered"), f"Bad date role: {key}")
                date.fromisoformat(when)
    for key in ("swift-tde-2025abcr", "rubin-2025-mn45"):
        need(key in records, f"Missing practice record: {key}")
    return data


def render_panel(data):
    cards = []
    for key in ("swift-tde-2025abcr", "rubin-2025-mn45"):
        record = data["records"][key]
        source = data["sources"][record["sourceIds"][0]]
        cards.append(f'<li><a href="{escape(source["url"], quote=True)}">{escape(record["name"]["vi"])}</a>: {escape(record["fact"]["vi"])}</li>')
    return f"""
{BEGIN}
<section id="ce-stardust-observatory" class="ce-stardust-observatory" aria-labelledby="ce-stardust-observatory-title">
  <h3 id="ce-stardust-observatory-title">Trạm quan sát tự chọn</h3>
  <p>Thử đọc dấu hiệu và chọn lối an toàn cho Carbo. Đây là bài tập riêng, không tính điểm và không đổi lượt chơi ở trên. Hình dạng, khoảng cách và thời gian chỉ để minh họa.</p>
  <button type="button" data-start hidden>Bắt đầu quan sát</button>
  <p role="status" data-feedback></p>
  <div data-routes hidden aria-label="Hai lối bay" role="group">
    <button type="button">Lối trên: <span data-cue></span></button>
    <button type="button">Lối dưới: <span data-cue></span></button>
  </div>
  <p data-fact hidden></p><a data-source hidden></a>
  <details>
    <summary>Hai hiện tượng thật đằng sau bài tập</summary>
    <ul>{''.join(cards)}</ul>
  </details>
</section>
<script defer src="/adventure/stardust-observatory.v1.js"></script>
{END}
"""


def publish(root=BASE):
    publishing, site = root / "publishing", root / "site"
    catalog = publishing / "astronomy-catalog.v1.json"
    data = validate(json.loads(catalog.read_text("utf-8")))
    target = site / "vi/adventure/games/stardust-flap/index.html"
    original = target.read_text("utf-8")
    need(original.count(TARGET) == 1 and "</head>" in original, "Stardust VI anchor moved")
    normalized = re.sub(re.escape(BEGIN) + ".*?" + re.escape(END) + r"\n?", "", original, flags=re.S)
    normalized = normalized.replace('<link rel="stylesheet" href="/adventure/stardust-observatory.v1.css">\n', "")
    normalized = normalized.replace(OLD_COPY, NEW_COPY)
    rendered = normalized.replace(TARGET, TARGET + render_panel(data).strip("\n") + "\n", 1)
    rendered = rendered.replace("</head>", '<link rel="stylesheet" href="/adventure/stardust-observatory.v1.css">\n</head>', 1)
    target.write_text(rendered, "utf-8")
    copyfile(catalog, site / "adventure/astronomy-catalog.v1.json")
    for extension in ("js", "css"):
        copyfile(publishing / f"stardust-observatory/stardust-observatory.{extension}", site / f"adventure/stardust-observatory.v1.{extension}")
    # Only replace the one exact sentence per locale in the shared game copy.
    game_copy = site / "adventure/games-data.js"
    copy_text = game_copy.read_text("utf-8")
    for old, new in (
        ("Every atom in your body was once drifting stardust like the grain you just flew.",
         "Much of the carbon in your body and many other elements formed in stars, but most hydrogen formed before stars existed."),
        ("Mọi nguyên tử trong cơ thể bạn từng là bụi sao trôi dạt như hạt bụi bạn vừa dẫn bay.",
         "Nhiều nguyên tử cacbon trong cơ thể bạn và nhiều nguyên tố khác được tạo ra trong các sao, nhưng phần lớn hydro có từ trước khi sao xuất hiện."),
        ("Chaque atome de ton corps a un jour dérivé dans l’espace, comme le grain que tu viens de guider.",
         "Une grande partie du carbone de ton corps et bien d’autres éléments se sont formés dans les étoiles, mais la majeure partie de l’hydrogène les précède."),
    ):
        copy_text = copy_text.replace(old, new)
    game_copy.write_text(copy_text, "utf-8")
    return len(data["records"])


if __name__ == "__main__":
    print(f"Published {publish()} astronomy records and VI Stardust practice")
