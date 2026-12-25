"""Generate the VI introductory lesson and attach its card to Learn."""
from pathlib import Path
import re
from shutil import copyfile

SOURCE = Path(__file__).resolve().parents[1] / "publishing" / "learn-astronomy-vi"
LESSON = "vi/learn/thien-van-co-ban/"
CARD_ID = "learn-astronomy-card"
CARD = """<section class="block" id="learn-astronomy-card" aria-labelledby="learn-astronomy-title"><div class="wrap">
<h2 class="sec" id="learn-astronomy-title">Thiên văn cơ bản: Bay cùng Carbo</h2>
<p class="sub">Đếm mặt trăng Sao Mộc, tìm ánh sáng đến từ đâu, rồi gửi về Trái Đất điều em vừa quan sát.</p>
<p><a class="btn btn-gold" href="/vi/learn/thien-van-co-ban/">Lên tàu cùng Carbo</a></p>
</div></section>"""
HERO_END = re.compile(r'(<main\b[^>]*>\s*<section\b[^>]*class="hero"[^>]*>.*?</section>)', re.S)


def publish(root: Path, source: Path = SOURCE) -> None:
    entry = root / "vi/learn/index.html"
    original = entry.read_text(encoding="utf-8")
    if f'id="{CARD_ID}"' not in original:
        revised, replaced = HERO_END.subn(lambda m: m.group(1) + "\n" + CARD, original, count=1)
        if replaced != 1:
            raise ValueError("Cannot find the Vietnamese Learn hero")
    else:
        revised = original
    output = root / LESSON
    output.mkdir(parents=True, exist_ok=True)
    for name in ("index.html", "lesson.css", "lesson.js"):
        copyfile(source / name, output / name)
    if revised != original:
        entry.write_text(revised, encoding="utf-8")
