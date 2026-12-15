# Concept schema (Phase 1)

Existing records are the source of truth: `site/learn/wiki-registry.{en,vi,fr}.json` (concepts) and
`site/learn/math-registry.{en,vi,fr}.json` (math topics). This schema describes how the graph reads them
and what a future record should add. It does not ask anyone to rewrite the current files.

| Field (spec §12.6) | Today | Graph field |
|---|---|---|
| Canonical ID | `id` (CE-AST/PHY/MAT/CON-nnnnnn, CE-MATH-nnnnnn) | `id` |
| Canonical / localised name | `title` per language file | `label.{en,vi,fr}` |
| Definition | `short_definition` | not exported yet |
| Subject associations | `disciplines` (`mathematics` → `math`) | `HAS_CONCEPT` edges |
| Exploration domains | none | `CONTAINS` edges from architecture.v1.json |
| Prerequisites / related | `relations[]` | `PREREQUISITE_OF`, `RELATED_TO`, … |
| Depth progression | `depth` (all L0–L5) / `depth_hidden` (one value per chapter) | `depth` |
| Knowledge classification | `status` established / proposed | `knowledge_status` via alias |
| Assumptions, limitations, evidence, references, last reviewed | partly in article text | **to add** (Phase 2) |

## ID rules (spec §12.4)
- Never rename an ID that a lesson, wiki article, lab, resource or My Journey entry already uses.
- `CE-MAT-000001` (eccentricity) and `CE-MATH-…` coexist. Both stay. `CE-MAT` is registered as an alias namespace.
- Reserved for new work: `CE-CHEM`, `CE-BIO`, `CE-GEO`, `CE-CS`.
- Same meaning in two subjects means one ID. A different technical meaning gets its own concept and a relation.

## Knowledge status
`ESTABLISHED_KNOWLEDGE`, `SCIENTIFIC_MODEL`, `SCIENTIFIC_HYPOTHESIS`, `OPEN_QUESTION`, `HISTORICAL_INTERPRETATION`, `FICTION`.
Aliases: `ESTABLISHED_FACT`/`established` → `ESTABLISHED_KNOWLEDGE`; `HYPOTHESIS`/`proposed` → `SCIENTIFIC_HYPOTHESIS`.
The six CE-CON concepts are CarboEvera's own definitions and stay `proposed`, so they show as hypotheses rather than established fact.
