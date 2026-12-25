# CarboEvera Global Design System & Learning Academy V3.0

Author-approved 2026-12-25 (owner confirmed the execution-risk flag on the
source and authorized redesign, test and production deploy).

## Audit summary (2026-12-25, main d8f6d99)

- Public repo `ddtbnt/carboevera-site`; production is GitHub Pages built from
  `site/` plus deploy-stage transforms in `.github/workflows/pages.yml`.
  `site/` is generated — structural change belongs in a transform, the same
  pattern as `tools/apply_library.py` / `tools/apply_learning_hub.py`.
- 3,603 HTML pages; EN 1,180 / FR 1,192 / VI 1,192; Learn 1,097 per language.
  3,583 pages carried the old global header, with inconsistent entries
  (homepage lacked Apps/Wiki/Observatory; Learn lacked Feedback/About).
- Three themes (blue/white/dark) in `site/reader.css` + `site/reader.js`;
  progress keys `carboevera.preferences.v2`, `carboevera.reading.v1`,
  `ce-learn-v1`, `ce-activity-v1`, `ce-lang`, analytics opt-out.
- Learn hub main is the supplied standalone hub (6 stages, radial subjects)
  rendered by `apply_learning_hub.py`; stage/subject/level data lives in
  `publishing/learning-hub.json` and `publishing/learn/*.v1.json`
  (6 stages ages 3–5…18+, L0–L7, 8 disciplines incl. planned CS/Languages).
- 11 games in `site/adventure/games-data.js`; game pages were linked only
  from the old mega menu (SEO orphan check depends on those links).
- Reference: CryptoEvera centralized tokens (`assets/css/tokens.css`) and
  Academy stage cards — structure borrowed, CarboEvera identity kept
  (royal blue / cyan / star gold, Fraunces + Inter).

## What V3 changes

- `publishing/design-v3/design-v3.css` — centralized tokens, exactly two
  themes: Light and Dark. Legacy mapping blue → Dark (keeps the Classic
  Blue identity inside Dark), white → Light. Legacy CSS variables are
  re-pointed so every existing page recolors without markup edits.
- `publishing/design-v3/design-v3.js` — theme toggle (persists only the
  theme field of `carboevera.preferences.v2`), grouped dropdowns
  (keyboard/Escape/outside-click), mobile drawer, site search over a
  deploy-generated per-language index, Academy subject filter.
- `tools/apply_design_v3.py` — deploy-stage transform, idempotent:
  grouped header Discover/Read/Learn/Explore/Play/Community/About mapping
  only existing routes (asserted; Play lists all 11 games), search /
  language / theme / drawer controls, homepage reconstruction and Academy
  reconstruction around existing content kept verbatim, `reader.js` theme
  patch, search index generation. Runs before `apply_seo.py` so canonical,
  hreflang, sitemap and orphan checks still validate the final pages.
- Academy `/{en,fr,vi}/learn/` (owner simplification 2026-12-25): exactly
  two frames. 1 Learning Journeys — professional tree with central spine,
  numbered nodes alternating sides on desktop (single column on mobile),
  6 stages with age guidance, themes/outcomes from registry data, stage
  completion checkboxes + progress bar/reset stored in the existing
  `ce-learn-v1` key (recent history preserved). 2 Explore Subjects —
  subject directory (8 subjects, real status + published page counts,
  search/status filter). Hero, How Learning Works, Start Your Journey and
  the legacy radial hub are no longer rendered on the Learn page; routes
  and anchors (`#learning-journeys`, `#learning-paths`,
  `#explore-subjects`, `#subject-directory`) are preserved.
- `tools/test_design_v3.py` — structural verification in the workflow.

## Preserved

URLs, game logic, reading/learning progress keys, statistics, analytics,
canonical/hreflang, supplied content (homepage and hub content remain
verbatim below/inside the new structure; only heading levels demote so each
page keeps exactly one H1). Redirect stubs are untouched.

## Known gaps

- FR copy is new UI text, not yet native-reviewed (same status as the rest
  of the French edition).
- Search indexes titles/descriptions, not full text.
- Legacy page-level inline styles still exist under the token layer;
  V3 overrides surfaces/text for the standalone hub but does not rewrite
  every inline style in 3,600 generated pages.
- WCAG: tokens target AA contrast, 44px targets, visible focus, reduced
  motion; no formal audit was run — do not claim certification.
