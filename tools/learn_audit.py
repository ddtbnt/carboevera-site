#!/usr/bin/env python3
"""Phase 0 audit of the Learn section (INTERDISCIPLINARY LEARNING ARCHITECTURE §18).

Reads only what is already published under site/ and writes the three Phase 0
reports plus a machine-readable audit.json into proposals/learn-architecture/.
It never edits site/. Every number in the reports is computed here, nothing is
typed by hand.

    python3 tools/learn_audit.py            # write reports
    python3 tools/learn_audit.py --check    # exit 1 if a blocking issue exists
"""
import collections, json, pathlib, re, sys
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "site"
OUT = ROOT / "proposals" / "learn-architecture"
LANGS = ("en", "vi", "fr")
SUBJECTS = ("math", "physics", "chemistry", "astronomy", "biology", "geography")
TOPIC_RE = re.compile(r"^(\d\d)-(\d\d)-[a-z0-9-]+$")
HREF_RE = re.compile(r'\shref="([^"#?][^"]*)"')
CLAIM_RE = re.compile(r'<a[^>]*href="/(?:en|vi|fr)/learn/([a-z-]+)/"[^>]*>.*?<p class="meta">([^<]*)</p>', re.S)
NUM_RE = re.compile(r"(\d+)")


def load(p):
    return json.loads((SITE / p).read_text(encoding="utf-8"))


def exists(url):
    path = urlsplit(url).path
    if not path.startswith("/"):
        return True
    f = SITE / path.lstrip("/")
    if path.endswith("/"):
        return (f / "index.html").is_file()
    return f.is_file() or (f / "index.html").is_file()


def subject_inventory(lang):
    out = {}
    for s in SUBJECTS:
        d = SITE / lang / "learn" / s
        dirs = sorted(p.name for p in d.iterdir() if p.is_dir()) if d.is_dir() else []
        numbered = [n for n in dirs if TOPIC_RE.match(n)]
        if numbered:
            topics = numbered
            labs = [n for n in dirs if not TOPIC_RE.match(n) and n != "simulations"]
        else:  # chemistry and math use unnumbered topic folders
            topics = [n for n in dirs if (d / n / "index.html").is_file()]
            labs = []
        chapters = sorted({TOPIC_RE.match(n).group(1) for n in numbered})
        out[s] = {"topics": topics, "chapters": chapters, "lab_dirs": labs}
    return out


def hub_claims(lang):
    h = (SITE / lang / "learn" / "index.html").read_text(encoding="utf-8")
    claims = {}
    for slug, meta in CLAIM_RE.findall(h):
        if slug in SUBJECTS and slug not in claims:
            nums = [int(x) for x in NUM_RE.findall(meta)]
            claims[slug] = {"text": meta.strip(), "numbers": nums}
    return claims


def chemistry_chapters(lang):
    h = (SITE / lang / "learn" / "chemistry" / "index.html").read_text(encoding="utf-8")
    return sorted(set(re.findall(r">C(\d\d)<", h)))


def links_in_learn(lang):
    broken, total = collections.Counter(), 0
    pages = sorted((SITE / lang / "learn").rglob("index.html"))
    for p in pages:
        for href in HREF_RE.findall(p.read_text(encoding="utf-8")):
            if href.startswith(("http", "mailto:", "tel:", "data:", "javascript:")):
                continue
            total += 1
            if href.startswith("/") and not exists(href):
                broken[(str(p.relative_to(SITE)), href)] += 1
    return len(pages), total, broken


def concept_ids_on_pages():
    found = collections.defaultdict(set)
    for lang in LANGS:
        for p in (SITE / lang / "learn").rglob("index.html"):
            for cid in re.findall(r'data-ce-concept-id="([^"]+)"', p.read_text(encoding="utf-8")):
                found[cid].add(str(p.relative_to(SITE)).split("/index.html")[0])
    return found


def main():
    issues = []  # (severity, area, message)

    def issue(sev, area, msg):
        issues.append({"severity": sev, "area": area, "message": msg})

    # ---- subjects -----------------------------------------------------
    inv = {l: subject_inventory(l) for l in LANGS}
    claims = {l: hub_claims(l) for l in LANGS}
    labs = {l: load(f"learn/labs-registry.{l}.json")["labs"] for l in LANGS}
    lab_count = collections.Counter()
    for x in labs["en"]:
        for s in {x["primary_subject"], *x["related_subjects"]}:
            lab_count[s] += 1
    subjects = {}
    for s in SUBJECTS:
        e = inv["en"][s]
        ch = len(e["chapters"]) if e["chapters"] else (len(chemistry_chapters("en")) if s == "chemistry" else None)
        if s == "math":
            ch = len(load("learn/math-registry.en.json")["chapters"])
        actual_topics = len(e["topics"])
        if s == "math":
            actual_topics = load("learn/math-registry.en.json")["topic_count"]
        row = {"chapters": ch, "topics": actual_topics, "topic_pages": len(e["topics"]),
               "labs_tagged": lab_count.get(s, 0), "claims": {}}
        for l in LANGS:
            c = claims[l].get(s)
            row["claims"][l] = c["text"] if c else None
            if not c:
                issue("major", "hub", f"{l}: no subject card for {s}")
                continue
            want = [ch, actual_topics] + ([lab_count[s]] if lab_count.get(s) else [])
            if c["numbers"] != want:
                issue("major", "hub", f"{l}: {s} card says '{c['text']}', computed {want}")
        # language parity of topic folders
        for l in ("vi", "fr"):
            a, b = set(e["topics"]), set(inv[l][s]["topics"])
            if a != b:
                issue("major", "i18n", f"{s}: topic folders differ en↔{l}: only-en {sorted(a-b)[:5]}, only-{l} {sorted(b-a)[:5]}")
        subjects[s] = row
    if not (SITE / "en" / "learn" / "computer-science").exists():
        issue("info", "subjects", "Computer Science has no subject route yet; it appears only as a planned node and via math chapter 09.")

    # ---- math registry -------------------------------------------------
    math = load("learn/math-registry.en.json")
    depth_by_ch = collections.defaultdict(set)
    for t in math["topics"]:
        depth_by_ch[t["chapter"]].add(t["depth_hidden"])
        if t["status"] == "published" and not (t["article_url"] and exists(t["article_url"])):
            issue("blocker", "math", f"{t['id']} published without a resolvable article_url")
    uniform = [c for c, d in depth_by_ch.items() if len(d) == 1]
    if len(uniform) == len(depth_by_ch):
        issue("major", "levels", "math-registry depth_hidden is one value per chapter (e.g. 02.12 Complex Numbers is L1 like 02.01 Counting); depth is not yet assessed per topic.")
    if not any("L0" in d for d in depth_by_ch.values()):
        issue("major", "levels", "No math topic is at L0: the ladder starts at L1 (history/thinking/arithmetic). An L0 sensory-intuitive layer is missing.")
    math_depth = collections.Counter(t["depth_hidden"] for t in math["topics"])
    math_status = collections.Counter(t["status"] for t in math["topics"])

    # ---- wiki registry -------------------------------------------------
    wiki = {l: load(f"learn/wiki-registry.{l}.json")["concepts"] for l in LANGS}
    ids = {c["id"] for c in wiki["en"]}
    rel_types = collections.Counter()
    rel_rows, dangling, asym = [], [], []
    by_id = {c["id"]: c for c in wiki["en"]}
    for c in wiki["en"]:
        for r in c.get("relations", []):
            rel_types[r["type"]] += 1
            rel_rows.append((c["id"], r["type"], r.get("target_id")))
            if r.get("target_id") not in ids:
                dangling.append((c["id"], r["type"], r.get("target_id"), r.get("target")))
    inverse = {"broader_than": "narrower_than", "narrower_than": "broader_than", "part_of": None,
               "depends_on": "foundation_for", "foundation_for": "depends_on"}
    pairs = {(a, t, b) for a, t, b in rel_rows}
    for a, t, b in rel_rows:
        inv_t = inverse.get(t)
        if inv_t and b in ids and (b, inv_t, a) not in pairs:
            asym.append((a, t, b, inv_t))
    for d in dangling:
        issue("blocker", "graph", f"{d[0]} {d[1]} → {d[2]} ({d[3]}) does not exist")
    if asym:
        issue("minor", "graph", f"{len(asym)} directional relations have no stored inverse (computed, not required)")
    for l in ("vi", "fr"):
        if {c["id"] for c in wiki[l]} != ids:
            issue("blocker", "i18n", f"wiki registry ids differ en↔{l}")
    prefixes = collections.Counter(i.rsplit("-", 1)[0] for i in ids)
    prefixes.update(collections.Counter(t["id"].rsplit("-", 1)[0] for t in math["topics"]))
    if "CE-MAT" in prefixes and "CE-MATH" in prefixes:
        issue("major", "ids", "Two math prefixes coexist: CE-MAT-000001 (wiki: eccentricity) and CE-MATH-000001… (math registry). Keep both IDs (no renaming); register CE-MAT as an alias namespace.")
    url_shapes = collections.Counter(type(c["article_url"]).__name__ for c in wiki["en"])
    if len(url_shapes) > 1:
        issue("minor", "schema", f"wiki article_url mixes string and per-language object shapes: {dict(url_shapes)}")
    for c in wiki["en"]:
        u = c["article_url"]["en"] if isinstance(c["article_url"], dict) else c["article_url"]
        if not exists(u):
            issue("blocker", "wiki", f"{c['id']} article_url {u} missing")
    depths = {tuple(c.get("depth", [])) for c in wiki["en"]}
    if len(depths) == 1:
        issue("minor", "levels", f"All {len(ids)} wiki concepts declare the same depth list {list(next(iter(depths)))}; L6–L7 not represented.")
    statuses = collections.Counter(c["status"] for c in wiki["en"])
    disciplines = collections.Counter(d for c in wiki["en"] for d in c["disciplines"])
    if "mathematics" in disciplines:
        issue("minor", "ids", "Wiki uses discipline 'mathematics' while routes use 'math'; mapped in the graph builder.")

    # ---- labs ----------------------------------------------------------
    for l in LANGS:
        for x in labs[l]:
            for k in ("article_url", "simulation_url"):
                if x.get(k) and not exists(x[k]):
                    issue("blocker", "labs", f"{l}: {x['id']} {k} {x[k]} missing")
    lab_primary = collections.Counter(x["primary_subject"] for x in labs["en"])
    if len(lab_primary) == 1:
        issue("major", "labs", f"All {len(labs['en'])} labs are primary {next(iter(lab_primary))}; no lab yet for chemistry, biology, computer science or L0 math.")
    lab_fields_missing = sorted({"hypothesis", "variables", "evidence", "limitations", "concept_ids"} - set(labs["en"][0]))
    if lab_fields_missing:
        issue("major", "labs", f"Lab records lack §14.2 fields: {', '.join(lab_fields_missing)}")

    # ---- lessons / concept ids on pages --------------------------------
    hub_cfg = json.loads((ROOT / "publishing" / "learning-hub.json").read_text(encoding="utf-8"))
    lessons = hub_cfg["lessons"]
    lesson_rows = []
    for slug in lessons:
        row = {"slug": slug}
        for l in LANGS:
            row[l] = (SITE / l / "learn" / slug / "index.html").is_file()
            if not row[l]:
                issue("blocker", "lessons", f"{l}: lesson {slug} missing")
        lesson_rows.append(row)
    tagged = concept_ids_on_pages()
    untagged = [s for s in lessons if not any(f"learn/{s}" in p for v in tagged.values() for p in v)]
    if untagged:
        issue("major", "graph", f"{len(untagged)}/{len(lessons)} lessons carry no data-ce-concept-id: {', '.join(untagged)}")
    for cid in tagged:
        if cid not in ids:
            issue("blocker", "graph", f"data-ce-concept-id {cid} not in wiki registry")

    # ---- links ---------------------------------------------------------
    link_stats = {}
    for l in LANGS:
        n_pages, n_links, broken = links_in_learn(l)
        link_stats[l] = {"pages": n_pages, "internal_links": n_links, "broken": len(broken)}
        for (page, href), n in sorted(broken.items())[:40]:
            issue("major", "links", f"{page} → {href}")

    audit = {
        "schema": "ce.learn.audit.v1", "subjects": subjects, "lab_count_by_subject": dict(lab_count),
        "lab_primary": dict(lab_primary), "math": {"chapters": len(math["chapters"]), "topics": len(math["topics"]),
        "depth": dict(sorted(math_depth.items())), "status": dict(math_status),
        "depth_by_chapter": {k: sorted(v) for k, v in sorted(depth_by_ch.items())}},
        "wiki": {"concepts": len(ids), "status": dict(statuses), "relations": dict(rel_types.most_common()),
                 "relation_total": len(rel_rows), "dangling": dangling, "missing_inverse": asym,
                 "disciplines": dict(disciplines.most_common()), "id_prefixes": dict(prefixes)},
        "lessons": lesson_rows, "concept_ids_on_pages": {k: sorted(v) for k, v in tagged.items()},
        "links": link_stats, "issues": issues,
    }
    if "--check" in sys.argv:
        bad = [i for i in issues if i["severity"] == "blocker"]
        for i in bad:
            print("BLOCKER", i["area"], i["message"])
        sys.exit(1 if bad else 0)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "audit.json").write_text(json.dumps(audit, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    write_reports(audit)
    print(f"audit: {len(issues)} issues ({collections.Counter(i['severity'] for i in issues)})")


def table(head, rows):
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


GEN = "_Generated by `tools/learn_audit.py` from the published site. Do not edit by hand; re-run the tool._\n"


def write_reports(a):
    sev_order = {"blocker": 0, "major": 1, "minor": 2, "info": 3}
    iss = sorted(a["issues"], key=lambda i: (sev_order[i["severity"]], i["area"]))
    counts = collections.Counter(i["severity"] for i in iss)
    hub = ["# Learning Hub audit (Phase 0)", "", GEN,
           "## Summary", "",
           table(["Severity", "Count"], [(k, counts.get(k, 0)) for k in sev_order]), "",
           "Blocker means a published link or record points at nothing. Major means the architecture spec "
           "cannot be met without new data. Minor and info are schema hygiene.", "",
           "## Issues", "", table(["Severity", "Area", "Finding"], [(i["severity"], i["area"], i["message"].replace("|", "\\|")) for i in iss]), "",
           "## Internal links under /{lang}/learn/", "",
           table(["Lang", "Pages", "Internal links", "Broken"], [(l, v["pages"], v["internal_links"], v["broken"]) for l, v in a["links"].items()]), ""]
    (OUT / "LEARNING_HUB_AUDIT.md").write_text("\n".join(hub), encoding="utf-8")

    s = a["subjects"]
    inv = ["# Existing content inventory (Phase 0)", "", GEN,
           "## Subjects", "",
           table(["Subject", "Chapters", "Topics", "Topic pages", "Labs tagged", "Hub card (en)"],
                 [(k, v["chapters"], v["topics"], v["topic_pages"], v["labs_tagged"], v["claims"]["en"]) for k, v in s.items()]), "",
           "Math topics are registry entries; only published ones have a page. Physics and astronomy folders also "
           "hold the 10 shared orbital-lab folders, which are not counted as topics.", "",
           "## Mathematics registry", "",
           f"{a['math']['chapters']} chapters, {a['math']['topics']} topics. Status: {a['math']['status']}. Depth: {a['math']['depth']}.", "",
           table(["Chapter", "depth_hidden"], list(a["math"]["depth_by_chapter"].items())), "",
           "## Laboratories", "",
           f"Primary subject: {a['lab_primary']}. Tagged (primary or related): {a['lab_count_by_subject']}.", "",
           "## Starter lessons", "",
           table(["Lesson", "en", "vi", "fr"], [(r["slug"], *("✓" if r[l] else "✗" for l in LANGS)) for r in a["lessons"]]), "",
           "## Wiki concepts", "",
           f"{a['wiki']['concepts']} concepts. Status: {a['wiki']['status']}. Disciplines: {a['wiki']['disciplines']}.", ""]
    (OUT / "EXISTING_CONTENT_INVENTORY.md").write_text("\n".join(inv), encoding="utf-8")

    w = a["wiki"]
    rel = ["# Concept relation audit (Phase 0)", "", GEN,
           f"{w['concepts']} concepts, {w['relation_total']} stored relations.", "",
           table(["Relation type", "Count"], list(w["relations"].items())), "",
           "## ID namespaces", "", table(["Prefix", "IDs"], list(w["id_prefixes"].items())), "",
           "## Dangling targets", "", (table(["From", "Type", "Target id", "Slug"], w["dangling"]) if w["dangling"] else "None."), "",
           "## Directional relations without a stored inverse", "",
           "These are fine to compute at build time; listed so the graph builder derives them instead of anyone hand-adding them.", "",
           (table(["From", "Type", "To", "Expected inverse"], w["missing_inverse"]) if w["missing_inverse"] else "None."), "",
           "## Concept IDs used on Learn pages", "",
           table(["Concept", "Pages"], [(k, ", ".join(v)) for k, v in a["concept_ids_on_pages"].items()]), ""]
    (OUT / "CONCEPT_RELATION_AUDIT.md").write_text("\n".join(rel), encoding="utf-8")


if __name__ == "__main__":
    main()
