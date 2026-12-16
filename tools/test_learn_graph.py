#!/usr/bin/env python3
"""Checks for the Phase 1 Learn model: every reference resolves, one concept is
reachable from several subjects without being duplicated, ladders climb L0 to
L7, and the audit finds no blocker."""
import collections, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import learn_graph  # noqa: E402


def main():
    g, arch, prog = learn_graph.build()
    assert not g.errors, "\n".join(g.errors[:20])
    levels = [l["id"] for l in arch["vocab"]["levels"]]
    assert levels == [f"L{i}" for i in range(8)]
    # Completion condition of Phase 1: one concept, several subjects, one node.
    gravity = [n for n in g.nodes.values() if n.get("slug") == "gravity"]
    assert len(gravity) == 1, "gravity must be a single concept node"
    subs = {e["from"] for e in g.edges if e["to"] == gravity[0]["id"] and e["from"].startswith("subject:")}
    assert len(subs) >= 2, subs
    hit_domains = {e["from"] for e in g.edges if e["to"] == gravity[0]["id"] and e["from"].startswith("domain:")}
    hit_paths = {e["from"] for e in g.edges if e["to"] == gravity[0]["id"] and e["from"].startswith("pathway:")}
    assert hit_domains and hit_paths, "gravity should be reachable from a domain and a pathway"
    # Eight domains, six pathways, as the architecture defines.
    assert len(arch["domains"]) == 8 and len(arch["pathways"]) == 6
    # Ladders: each track starts at L0, reaches L7, never steps back a stage.
    for t in prog["tracks"]:
        seq = [it["level"] for st in t["stages"] for it in st["items"]]
        assert seq[0] == "L0" and seq[-1] == "L7", (t["id"], seq[0], seq[-1])
        idx = [levels.index(x) for x in seq]
        assert idx == sorted(idx), f"{t['id']}: levels go backwards"
        assert sum(1 for x in seq if x == "L0") >= 3, f"{t['id']}: L0 too thin"
    # Computer Science is a framework subject page (chapters/topics, detail later).
    cs = next(s for s in arch["subjects"] if s["id"] == "computer-science")
    assert cs["status"] == "framework" and cs["route"] == "learn/computer-science/"
    assert (ROOT / "site" / "en" / "learn" / "computer-science" / "index.html").exists()
    # Every pathway step and domain localised in three languages.
    for p in arch["pathways"]:
        for s in p["steps"]:
            assert set(s["title"]) == {"en", "vi", "fr"} and all(s["title"].values()), p["id"]
    for t in prog["tracks"]:
        for st in t["stages"]:
            for it in st["items"]:
                assert set(it["title"]) == {"en", "vi", "fr"} and all(it["title"].values()), it["id"]
    # Exported graph is current.
    out = json.loads((ROOT / "site" / "learn" / "knowledge-graph.v1.json").read_text(encoding="utf-8"))
    assert collections.Counter(n["kind"] for n in out["nodes"]) == collections.Counter(n["kind"] for n in g.nodes.values()), "re-run tools/learn_graph.py build"
    r = subprocess.run([sys.executable, str(ROOT / "tools" / "learn_audit.py"), "--check"], capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
    print(f"learn graph: ok · {len(g.nodes)} nodes · {len(g.edges)} edges · {len(g.warnings)} declared gaps")


if __name__ == "__main__":
    main()
