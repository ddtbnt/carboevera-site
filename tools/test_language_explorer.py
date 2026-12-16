#!/usr/bin/env python3
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).parent))
import language_explorer as le

def main():
    site = ROOT / "site"
    le.build(site)
    reg = json.loads((site / "learn/language-explorer-registry.json").read_text(encoding="utf-8"))
    assert [l["code"] for l in reg["languages"]] == ["en", "fr", "vi"]
    assert "modes" not in reg and reg["phase"] == "native-first"
    assert reg["cross_language"] == "reserved-for-later-deep-lessons"
    assert len(reg["languages"][0]["domains"]) == 12
    assert len(reg["languages"][1]["domains"]) == 13
    assert len(reg["languages"][2]["domains"]) == 16
    for c in reg["concepts"]:
        assert set(c["expressions"]) == {"en", "fr", "vi"}, c
    pages = 0
    for ui in ("vi", "en", "fr"):
        for slug in ("languages", "languages/english", "languages/french", "languages/vietnamese"):
            p = site / ui / "learn" / slug / "index.html"
            assert p.is_file(), p
            h = p.read_text(encoding="utf-8")
            for marker in ("ce-language-explorer.v1", "s.learning=ui"):
                assert marker in h, (p, marker)
            # No learning-configuration table: support follows site locale.
            for banned in ('id="lx-learning"', 'id="lx-support"', 'id="lx-mode"', 'id="lx-age"',
                           "data-lx-mode-btn", "data-lx-mode-note", "data-lx-learning-chip",
                           "data-lx-expr", "CONCEPT.TREE", "Chế độ học", "Learning mode",
                           "Mode d'apprentissage", "Nhập vai", "Immersion", "Song ngữ", "Bilingual",
                           "Cấu hình học", "Learning configuration", "Configuration d'apprentissage"):
                assert banned not in h, (p, banned)
            pages += 1
        entry = (site / ui / "learn/languages/index.html").read_text(encoding="utf-8")
        own = {"vi": "vietnamese", "en": "english", "fr": "french"}[ui]
        for route in ("english", "french", "vietnamese"):
            if route != own:
                assert f"/{ui}/learn/languages/{route}/" not in entry, (ui, route)
        assert ("data-lx-complete=" in entry and "data-lx-quiz" in entry) if ui != "vi" else True
        for route in ("english", "french", "vietnamese"):
            page = (site / ui / "learn/languages" / route / "index.html").read_text(encoding="utf-8")
            if route == own:
                assert "data-lx-complete=" in page if ui != "vi" else True
            else:  # cross-language reserved for later deep lessons
                assert "data-lx-complete=" not in page and f"/{ui}/learn/languages/{own}/" in page
    assert pages == 12
    for doc in ("CHARTER", "ARCHITECTURE", "EDUCATION_STANDARD", "INTERFACE_STANDARD",
                "MULTILINGUAL_STANDARD", "CONTENT_SCHEMA", "IMPLEMENTATION_ROADMAP", "QA_STANDARD"):
        assert list((ROOT / "publishing/language-explorer").glob(f"*{doc}*.md")), doc
    vc = reg["vietnamese_curriculum"]
    assert [l["level"] for l in vc["levels"]] == [f"L{i}" for i in range(8)]
    assert vc["module_count"] == 149 == sum(len(l["modules"]) for l in vc["levels"])
    ids = [m["module_id"] for l in vc["levels"] for m in l["modules"]]
    assert len(set(ids)) == 149 and ids[0] == "L0.01" and ids[-1] == "L7.15"
    deep = [m["module_id"] for l in vc["levels"] for m in l["modules"] if m["status"] == "sample-deep"]
    assert deep == ["L0.05", "L1.13", "L1.14"], deep
    assert all(m["status"] in ("frame", "sample-deep") for l in vc["levels"] for m in l["modules"])
    assert len(vc["core_competencies"]) == 4 and len(vc["source_hierarchy"]) == 5
    vi = (site / "vi/learn/languages/index.html").read_text(encoding="utf-8")
    for marker in ("Hành trình L0 đến L7", "149 module"):
        assert marker in vi, marker
    assert vi.count('class="lx-card lx-level"') == 8
    for banned in ("Bài mẫu sâu", "Đánh giá theo năng lực", "Nguồn và kiểm chứng", "lx-build", "Đã làm chủ", "Tầng 1"):
        assert banned not in vi, banned
    print("language explorer tests passed: 12 pages, native-first, no modes/cross, governance")

if __name__ == "__main__":
    main()
