# Astronomy in the Encyclopedia

The public catalog retains 300 structured records, their stable anchors, and data sources. These three editorial files add **20 first-edition explainers**, not 20 new records. For each article, the original US English is followed by the Vietnamese companion at each reading layer.

- `cosmos.txt`, `galaxies.txt`, `solar-system.txt`: header fields are `@ slug | English title | Vietnamese title | comma-separated source IDs | related article slugs | optional catalog record IDs`. Eight following lines alternate English and Vietnamese: direct answer, concrete observation/model, mechanism, and evidence & uncertainty. Keep each paragraph on one line. Use a stable lowercase slug once public.
- `sources.txt`: pipe-separated source ID, HTTPS link, publisher or instrument, and a short bilingual description of what the source actually supports. Last editorial source check for this batch: 2026-12-08. These are linked references, not copied text.
- The build reuses the shell of the published Good Luck article. Leave the generated HTML in `site/` uncommitted. The upload pipeline follows the same render on every run.
- Canonical indexes are `/en/wiki/astronomy/` and `/vi/wiki/astronomy/`. The legacy EN / VI Adventure index URLs continue to serve browsable copies with the same anchors for existing game and shared links; only the Wiki catalog is canonical/indexable. The independent catalog JSON and game rules are unchanged.
- Validate with `python3 tools/apply_library.py`, `python3 tools/apply_knowledge_review.py`, `python3 tools/test_astronomy_wiki.py`, and `python3 tools/index_static_content.py`.
