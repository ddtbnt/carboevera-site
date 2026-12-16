# Learning Hub experience layer (Phase 1)

`tools/apply_learning_hub.py` adds a learner-oriented layer to
`site/{en,vi,fr}/learn/index.html` at deploy time. It only writes inside
`<!--lh:NAME-->…<!--/lh:NAME-->` regions, so it survives a fresh private export
and gives the same page when run twice. `tools/test_learning_hub.py` runs in CI
before it.

## Page order

| Section | Source | Notes |
| --- | --- | --- |
| A. Hero (`#start`) | `learning-hub.json` → `strings` | The page's only `h1`. Five journey chips jump to section C. |
| B. Continue learning (`#continue`) | `localStorage["ce-learn-v1"].recent` | Hidden until the learner has opened a lesson, lab or article from the hub on this device. Stored inside the existing My Journey key, so My Journey export and reset cover it. No invented progress. |
| C. Learning journeys (`#journeys`) | `journeys` + the 12 lesson pages | Each journey links to an existing page. Lesson titles are read from the lesson pages. The 12 "First questions" lessons were not linked from the hub before. |
| D. Foundational knowledge (`#foundations`) | `foundations` | Marked "Activities in development"; links only to related pages that exist. |
| E. Explore subjects (`#subjects`) | existing cards | Unchanged routes. "0 laboratories" counters are hidden. |
| Subject links + Computer Science bridge | `labs-registry.json`, `wiki-registry.{lang}.json`, `math-registry.{lang}.json` | Pair counts are computed, never typed. The CS bridge lists real Mathematics topics (chapter 09 and the logic, number-base and data topics) with their published or outline status. |
| F. Interactive laboratories (`#labs`) | existing cards, search and filters | Filter form and script untouched; the old hub intro sentence moves here. |
| G. Curated resources (`#resources`) | existing cards | Buttons say "Read article" or "Open collection" instead of "Open subject". |
| H. Scientific integrity (`#integrity`) | `evidence_types` | Wraps the original source paragraph, kept verbatim. |

## Adding content

- New journey start or foundation link: add the route to `learning-hub.json`.
  The generator refuses a route that has no `index.html` under `site/{lang}/`.
- New "First question" lesson: add its slug to `lessons`; title, icon and
  subject come from the lesson page.
- Every copy key must exist in EN, VI and FR; the loader checks this.

## Groundwork for Computer Science and large simulation libraries

The site already has the pieces a large library needs. Use them instead of new
structures:

1. **One concept, one ID.** Wiki concepts use `CE-AST-…`, `CE-PHY-…`,
   `CE-MAT-…`; Mathematics topics use `CE-MATH-…`. A Computer Science tree should
   get its own prefix and point at existing Mathematics IDs (logic, sets, graphs,
   algorithms, coding and information theory) instead of copying them.
2. **One simulation, many subjects.** `labs-registry.json` already lists
   `primary_subject` and `related_subjects`. A CS simulation of binary numbers
   is one entry with `primary_subject: "computer-science"` and
   `related_subjects: ["math"]`; the subject-link counts on the hub update by
   themselves.
3. **Fields every new simulation should carry** (additive to the current lab
   schema): `concept_ids` (existing IDs only), `depth` (L0–L7), `steps` (which of
   the eight steps it covers), `model` and `limitations` (one line each), and a
   localized `title`/`description` for EN, VI and FR.
4. **Scale.** The hub prints every lab card in the HTML. That works for tens of
   labs, not thousands. Before the library passes roughly 100 entries, the hub
   should show featured labs per subject and send the rest to per-subject
   collection pages (the astronomy simulations page is the model), with search
   reading the public registry JSON.

These are proposals for the authoring repo; Phase 1 does not change the lab
registry.

## Six-stage interdisciplinary architecture (2026-12-16)

`publishing/learn/stages.v1.json` is the data model: six developmental stages
(ages 3–5, 6–8, 9–11, 12–14, 15–18, 18+) with themes/outcomes/entry routes,
seven great themes, an eight-discipline registry (six active; Computer Science
and Languages planned, added by record), lesson/quiz-pack/parent-guide fields,
the screen-time policy (starts at age 3; WHO guidance distinguished from
CarboEvera product choices; no eye-safety guarantee) and the projects
progression. The hub renders stages, themes, parent note and projects from it
in EN/VI/FR; the same model is published at
`/learn/learning-architecture.v1.json`. Hierarchy: Journey → Theme → Lesson →
Activity / Quiz / Project. Age is a starting point; depth is L0–L7.
