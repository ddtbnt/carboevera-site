# Math registry V2.5

13 chapters (00–12), 143 topics (the expert file header says 138; its own
data counts 143 — the site reports the real number).

- `math_registry.py` — chapters/topics, status, article mapping, related links.
- `math_titles_i18n.json` — EN/FR chapter + topic titles.
- `math_hub.py` — hub body (shared hub shell, search/filter/tree/detail/quiz).
- Public JSON: `/learn/math-registry.json` (+ `.vi/.en/.fr.json`).

Add detail for one topic: write the article (origin → knowledge → worked
example → quiz), add its slug to `ARTICLE_BY_CODE` in `math_registry.py`,
rebuild. Status, counts, search and JSON update automatically; never
change a published code/id/slug. L0–L5 stays hidden metadata.

Full standard: goal `files/learn-math-standard-2026-12-15.md`.
