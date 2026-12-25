#!/usr/bin/env python3
"""Unified Learn knowledge graph (Phase 1, INTERDISCIPLINARY LEARNING ARCHITECTURE §12).

Joins what already exists (wiki, math and lab registries, lessons, subject
topic folders, the Learning Hub foundations) with the Phase 1 model in
publishing/learn/architecture.v1.json and publishing/learn/progressions.v1.json.
No ID is created for existing content; every node keeps its current ID.

    python3 tools/learn_graph.py build          # validate + write site/learn/knowledge-graph.v1.json
    python3 tools/learn_graph.py check          # validate only (exit 1 on error)
    python3 tools/learn_graph.py query CE-PHY-000001 [--lang vi]
"""
import collections, html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
PUB = ROOT / "publishing"
LANGS = ("en", "vi", "fr")
DISC = {"mathematics": "math"}
STORED_TO_GRAPH = {"depends_on": ("PREREQUISITE_OF", True), "foundation_for": ("PREREQUISITE_OF", False),
                   "part_of": ("PART_OF", False), "applied_in": ("APPLIED_IN", False)}
H1_RE = re.compile(r"<h1[^>]*>(.*?)</h1>", re.S)
TITLE_RE = re.compile(r"<title>(.*?)</title>", re.S)
TAG_RE = re.compile(r"<[^>]+>")


def jload(p):
    return json.loads(pathlib.Path(p).read_text(encoding="utf-8"))


def page_title(path):
    """The page's h1; lesson pages have none in the source, so use their <title> without the site name."""
    try:
        text = path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return None
    m = H1_RE.search(text) or TITLE_RE.search(text)
    return html.unescape(TAG_RE.sub("", m.group(1))).split(" | CarboEvera")[0].strip() if m else None


_CHAPTERS = {}


def chapter_titles(lang, subj):
    """Chapter titles as printed on the subject page (NN followed by its title).

    Biology was restructured into 18 BIO chapters (publishing/biology/
    chapters.json); legacy NN refs resolve through that mapping.
    """
    key = (lang, subj)
    if key not in _CHAPTERS and subj == "biology":
        data = jload(PUB / "biology" / "chapters.json")
        _CHAPTERS[key] = {nn: ch["titles"][lang]
                          for ch in data["chapters"] for nn in ch["legacy_prefixes"]}
    if key not in _CHAPTERS:
        h = (SITE / lang / "learn" / subj / "index.html").read_text(encoding="utf-8")
        h = re.sub(r"<script.*?</script>|<style.*?</style>", "", h[h.find("<main"):], flags=re.S)
        t = re.sub(r"(\s*\|\s*)+", "|", TAG_RE.sub("|", h))
        _CHAPTERS[key] = {nn: html.unescape(title).strip() for nn, title in re.findall(r"\|(\d\d)\|([^|]{3,90})\|", t)
                          if not re.match(r"^\d|chapters|chương|chapitres", title.strip())}
    return _CHAPTERS[key]


def url_ok(url):
    if not url:
        return False
    p = url.split("#")[0].split("?")[0]
    f = SITE / p.lstrip("/")
    return (f / "index.html").is_file() if p.endswith("/") else f.is_file()


class Graph:
    def __init__(self):
        self.nodes, self.edges, self.errors, self.warnings = {}, [], [], []

    def node(self, nid, kind, **kw):
        if nid in self.nodes:
            self.nodes[nid].update({k: v for k, v in kw.items() if v is not None})
        else:
            self.nodes[nid] = {"id": nid, "kind": kind, **kw}
        return nid

    def edge(self, a, rel, b, **kw):
        self.edges.append({"from": a, "rel": rel, "to": b, **kw})


def build():
    g = Graph()
    arch = jload(PUB / "learn" / "architecture.v1.json")
    prog = jload(PUB / "learn" / "progressions.v1.json")
    hub = jload(PUB / "learning-hub.json")

    # subjects --------------------------------------------------------------
    for s in arch["subjects"]:
        url = {l: f"/{l}/learn/{s['id']}/" for l in LANGS} if s["route"] else None
        g.node(f"subject:{s['id']}", "subject", status=s["status"], icon=s["icon"], url=url)

    # wiki concepts ---------------------------------------------------------
    wiki = {l: {c["id"]: c for c in jload(SITE / f"learn/wiki-registry.{l}.json")["concepts"]} for l in LANGS}
    status_alias = {a: k["id"] for k in arch["vocab"]["knowledge_status"] for a in k["alias"] + [k["id"]]}
    for cid, c in wiki["en"].items():
        urls, labels = {}, {}
        for l in LANGS:
            cl = wiki[l].get(cid)
            if not cl:
                g.errors.append(f"concept {cid} missing in {l} registry")
                continue
            u = cl["article_url"]
            urls[l] = u[l] if isinstance(u, dict) else u
            labels[l] = cl["title"]
        g.node(cid, "concept", slug=c["slug"], label=labels, url=urls, category=c["category"],
               knowledge_status=status_alias.get(c["status"], c["status"]), depth=c.get("depth"))
        for d in c["disciplines"]:
            sid = f"subject:{DISC.get(d, d)}"
            if sid in g.nodes:
                g.edge(sid, "HAS_CONCEPT", cid)
        for r in c.get("relations", []):
            t = r.get("target_id")
            rel, rev = STORED_TO_GRAPH.get(r["type"], (r["type"].upper(), False))
            g.edge(*((t, rel, cid) if rev else (cid, rel, t)), stored=r["type"])

    # math registry ---------------------------------------------------------
    math = {l: jload(SITE / f"learn/math-registry.{l}.json") for l in LANGS}
    by_code = {}
    for t in math["en"]["topics"]:
        by_code[t["code"]] = t["id"]
        loc = {l: next(x for x in math[l]["topics"] if x["id"] == t["id"]) for l in LANGS}
        url = {l: loc[l]["article_url"] for l in LANGS} if t["article_url"] else None
        g.node(t["id"], "math_topic", code=t["code"], status=t["status"], depth=t["depth_hidden"],
               label={l: loc[l]["title"] for l in LANGS}, url=url)
        g.edge("subject:math", "HAS_CONCEPT", t["id"])
        for s in t.get("related_subjects", []):
            g.edge(t["id"], "APPLIED_IN", f"subject:{s}")

    # labs ------------------------------------------------------------------
    labs = {l: {x["id"]: x for x in jload(SITE / f"learn/labs-registry.{l}.json")["labs"]} for l in LANGS}
    concept_by_url = {}
    for cid, n in g.nodes.items():
        if n["kind"] == "concept":
            for l, u in n["url"].items():
                concept_by_url[u.split("#")[0]] = cid
    for lid, x in labs["en"].items():
        g.node(f"lab:{lid}", "lab", label={l: labs[l][lid]["title"] for l in LANGS},
               url={l: labs[l][lid]["article_url"] for l in LANGS}, level=x["level"], depth=x["depth"],
               simulation={l: labs[l][lid]["simulation_url"] for l in LANGS})
        for s in {x["primary_subject"], *x["related_subjects"]}:
            g.edge(f"subject:{s}", "HAS_LAB", f"lab:{lid}")
        cid = concept_by_url.get(x["article_url"].split("#")[0])
        if cid:
            g.edge(cid, "MODELED_BY", f"lab:{lid}")
        for tag in x["tags"]:
            for c2, n in g.nodes.items():
                if n["kind"] == "concept" and n["slug"] == tag.replace(" ", "-"):
                    g.edge(c2, "MODELED_BY", f"lab:{lid}")

    # lessons ---------------------------------------------------------------
    for slug in hub["lessons"]:
        nid = f"lesson:{slug}"
        g.node(nid, "lesson", url={l: f"/{l}/learn/{slug}/" for l in LANGS},
               label={l: page_title(SITE / l / "learn" / slug / "index.html") for l in LANGS})
        for l in LANGS:
            p = SITE / l / "learn" / slug / "index.html"
            for cid in set(re.findall(r'data-ce-concept-id="([^"]+)"', p.read_text(encoding="utf-8"))):
                g.edge(nid, "TEACHES", cid)

    # foundations -----------------------------------------------------------
    for f in hub["foundations"]:
        g.node(f"foundation:{f['id']}", "foundation", icon=f["icon"],
               url={l: f"/{l}/learn/#foundation-{f['slug']}" for l in LANGS},
               label={l: hub["strings"][l]["foundation"][f["id"]]["title"] for l in LANGS})

    # Little Explorers playroom (L0 activities) -------------------------------
    little_cfg = PUB / "learn" / "little-explorers.v1.json"
    if little_cfg.is_file():
        little = jload(little_cfg)
        slug = little["slug"]
        for a in little["activities"]:
            g.node(f"play:{a['id']}", "activity", icon=a["icon"], stage=a["stage"],
                   url={l: f"/{l}/learn/{slug}/#{a['id']}" for l in LANGS}, label=a["title"])

    # refs -> nodes ---------------------------------------------------------
    def resolve(ref):
        kind, _, val = ref.partition(":")
        if kind in ("lesson", "lab", "foundation", "play"):
            nid = ref
        elif kind == "concept":
            nid = val
        elif kind == "math":
            nid = by_code.get(val)
        elif kind == "chapter":
            subj, nn = val.split("/")
            d = SITE / "en" / "learn" / subj
            first = sorted(p.name for p in d.iterdir() if p.is_dir() and p.name.startswith(nn + "-")) if d.is_dir() else []
            if not first:
                return None
            nid = f"chapter:{val}"
            g.node(nid, "chapter", subject=subj, code=nn, url={l: f"/{l}/learn/{subj}/{first[0]}/" for l in LANGS},
                   label={l: chapter_titles(l, subj).get(nn) for l in LANGS})
            if not all(g.nodes[nid]["label"].values()):
                g.errors.append(f"chapter {val}: title not found on subject page")
            g.edge(f"subject:{subj}", "HAS_CHAPTER", nid)
        elif kind == "topic":
            subj, slug = val.split("/")
            if not all((SITE / l / "learn" / subj / slug / "index.html").is_file() for l in LANGS):
                return None
            nid = ref
            g.node(nid, "topic", subject=subj, url={l: f"/{l}/learn/{subj}/{slug}/" for l in LANGS},
                   label={l: page_title(SITE / l / "learn" / subj / slug / "index.html") for l in LANGS})
            if not all(g.nodes[nid]["label"].values()):
                g.errors.append(f"{nid}: page has no title")
            g.edge(f"subject:{subj}", "HAS_TOPIC", nid)
        else:
            return None
        return nid if nid in g.nodes else None

    def link(src, refs, rel, where):
        out = []
        for r in refs:
            nid = resolve(r)
            if not nid:
                g.errors.append(f"{where}: ref {r} does not resolve to existing content")
                continue
            g.edge(src, rel, nid)
            out.append(nid)
        return out

    for d in arch["domains"]:
        g.node(f"domain:{d['id']}", "domain", icon=d["icon"], label=d["title"], question=d["question"])
        for s in d["subjects"]:
            g.edge(f"domain:{d['id']}", "DRAWS_ON", f"subject:{s}")
        link(f"domain:{d['id']}", d["refs"], "CONTAINS", d["id"])
    for p in arch["pathways"]:
        pid = f"pathway:{p['id']}"
        g.node(pid, "pathway", icon=p["icon"], label=p["title"], question=p["question"], domains=p["domains"])
        for d in p["domains"]:
            if f"domain:{d}" not in g.nodes:
                g.errors.append(f"{p['id']}: unknown domain {d}")
            g.edge(pid, "IN_DOMAIN", f"domain:{d}")
        for i, s in enumerate(p["steps"], 1):
            sid = f"{pid}.{i:02d}"
            got = link(sid, s["refs"], "USES", sid)
            g.node(sid, "pathway_step", label=s["title"], order=i, gap=not got)
            g.edge(pid, "HAS_STEP", sid)
            if not got:
                g.warnings.append(f"{sid} is a gap: no existing content yet")

    levels = [x["id"] for x in arch["vocab"]["levels"]]
    for t in prog["tracks"]:
        tid = f"track:{t['id']}"
        g.node(tid, "track", icon=t["icon"], label=t["title"])
        if f"foundation:{t['foundation']}" in g.nodes:
            g.edge(f"foundation:{t['foundation']}", "HAS_TRACK", tid)
        last = None
        for st in t["stages"]:
            for it in st["items"]:
                if it["level"] not in levels or not (levels.index(st["levels"][0]) <= levels.index(it["level"]) <= levels.index(st["levels"][1])):
                    g.errors.append(f"{it['id']}: level {it['level']} outside stage {st['id']} {st['levels']}")
                got = link(it["id"], it["refs"], "USES", it["id"])
                published = any(g.nodes[n].get("url") and (g.nodes[n]["kind"] != "math_topic" or g.nodes[n]["status"] == "published") for n in got)
                g.node(it["id"], "progression_item", label=it["title"], level=it["level"], stage=st["id"],
                       journey=st["journey"], source=it["source"], status="available" if published else "framework")
                g.edge(tid, "HAS_ITEM", it["id"])
                if last:
                    g.edge(last, "PREREQUISITE_OF", it["id"])
                last = it["id"]

    # integrity checks --------------------------------------------------------
    seen = collections.Counter(n for n in g.nodes)
    for e in g.edges:
        for end in (e["from"], e["to"]):
            if end not in g.nodes:
                g.errors.append(f"edge {e['from']} {e['rel']} {e['to']}: {end} is not a node")
    for nid, n in g.nodes.items():
        u = n.get("url")
        if isinstance(u, dict):
            for l, v in u.items():
                if v and not url_ok(v):
                    g.errors.append(f"{nid}: {l} url {v} missing")
                if v and not v.startswith(f"/{l}/") and not v.startswith("/learn/"):
                    g.errors.append(f"{nid}: {l} url {v} points at another language")
    ids_track = collections.Counter(it["id"] for t in prog["tracks"] for st in t["stages"] for it in st["items"])
    for k, v in ids_track.items():
        if v > 1:
            g.errors.append(f"duplicate progression id {k}")
    for loc in ("title", "question"):
        for d in arch["domains"] + arch["pathways"]:
            if set(d[loc]) != set(LANGS) or not all(d[loc].values()):
                g.errors.append(f"{d['id']}: {loc} not localised in {LANGS}")
    # dedupe edges
    uniq = {}
    for e in g.edges:
        uniq[(e["from"], e["rel"], e["to"])] = e
    g.edges = list(uniq.values())
    return g, arch, prog


def neighbours(g, nid):
    out = collections.defaultdict(list)
    for e in g.edges:
        if e["from"] == nid:
            out[e["rel"]].append(e["to"])
        elif e["to"] == nid:
            out["←" + e["rel"]].append(e["from"])
    return out


def label(g, nid, lang):
    n = g.nodes.get(nid, {})
    lb = n.get("label")
    return (lb or {}).get(lang) if isinstance(lb, dict) else None


def query(g, nid, lang):
    if nid not in g.nodes:
        hits = [k for k, n in g.nodes.items() if n.get("slug") == nid or n.get("code") == nid]
        if not hits:
            sys.exit(f"unknown id {nid}")
        nid = hits[0]
    n = g.nodes[nid]
    print(f"{nid}  [{n['kind']}]  {label(g, nid, lang) or ''}")
    if n.get("url"):
        print("  url:", n["url"].get(lang) if isinstance(n["url"], dict) else n["url"])
    nb = neighbours(g, nid)
    subjects = sorted({x for k, v in nb.items() for x in v if x.startswith("subject:")})
    domains = sorted({x for x in nb.get("←CONTAINS", []) if x.startswith("domain:")})
    pathways = sorted({x.rsplit(".", 1)[0] for x in nb.get("←USES", []) if x.startswith("pathway:")})
    print("  subjects:", ", ".join(s.split(":")[1] for s in subjects) or "—")
    print("  domains: ", ", ".join(d.split(":")[1] for d in domains) or "—")
    print("  pathways:", ", ".join(p.split(":")[1] for p in pathways) or "—")
    for rel, vs in sorted(nb.items()):
        if rel in ("←HAS_CONCEPT",):
            continue
        print(f"  {rel}: " + ", ".join(f"{v}{' (' + label(g, v, lang) + ')' if label(g, v, lang) else ''}" for v in sorted(set(vs))))


def export(g, arch, prog):
    out = {"schema": "ce.learn.knowledge-graph.v1",
           "_note": "Generated by tools/learn_graph.py from the registries and publishing/learn/*.json. Do not edit.",
           "vocab": arch["vocab"],
           "counts": dict(collections.Counter(n["kind"] for n in g.nodes.values())),
           "nodes": sorted(g.nodes.values(), key=lambda n: (n["kind"], n["id"])),
           "edges": sorted(g.edges, key=lambda e: (e["from"], e["rel"], e["to"]))}
    p = SITE / "learn" / "knowledge-graph.v1.json"
    p.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
    return p


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "check"
    g, arch, prog = build()
    if cmd == "query":
        lang = argv[argv.index("--lang") + 1] if "--lang" in argv else "en"
        query(g, argv[2], lang)
        return 0
    for e in g.errors:
        print("ERROR", e)
    kinds = collections.Counter(n["kind"] for n in g.nodes.values())
    print(f"graph: {len(g.nodes)} nodes, {len(g.edges)} edges, {len(g.errors)} errors, {len(g.warnings)} gaps · {dict(kinds)}")
    if g.errors:
        return 1
    if cmd == "build":
        print("wrote", export(g, arch, prog).relative_to(ROOT))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
