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
    assert reg["modes"] == ["immersion", "bilingual", "assisted", "comparative"]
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
            for marker in ("lx-learning", "lx-support", "lx-mode", "ce-language-explorer.v1",
                           "CONCEPT.TREE", "data-lx-complete", "data-lx-speak"):
                assert marker in h, (p, marker)
            pages += 1
        entry = (site / ui / "learn/languages/index.html").read_text(encoding="utf-8")
        for route in ("english", "french", "vietnamese"):
            assert f"/{ui}/learn/languages/{route}/" in entry
    assert pages == 12
    for doc in ("CHARTER", "ARCHITECTURE", "EDUCATION_STANDARD", "INTERFACE_STANDARD",
                "MULTILINGUAL_STANDARD", "CONTENT_SCHEMA", "IMPLEMENTATION_ROADMAP", "QA_STANDARD"):
        assert list((ROOT / "publishing/language-explorer").glob(f"*{doc}*.md")), doc
    print("language explorer tests passed: 12 pages, registry, modes, concepts, governance")

if __name__ == "__main__":
    main()
