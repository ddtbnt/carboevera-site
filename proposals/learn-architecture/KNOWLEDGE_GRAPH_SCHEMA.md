# Knowledge graph schema (Phase 1)

Built by `tools/learn_graph.py`, exported to `site/learn/knowledge-graph.v1.json` (`ce.learn.knowledge-graph.v1`).

## Nodes
| kind | id | from |
|---|---|---|
| subject | `subject:<id>` | architecture.v1.json |
| concept | existing wiki ID | wiki-registry |
| math_topic | existing CE-MATH ID | math-registry |
| lab | `lab:<id>` | labs-registry |
| lesson | `lesson:<slug>` | learning-hub.json lessons |
| foundation | `foundation:<ID>` | learning-hub.json |
| chapter, topic | `chapter:<s>/<NN>`, `topic:<s>/<folder>` | created only when referenced |
| domain, pathway, pathway_step | `domain:<ID>`, `pathway:<ID>`, `pathway:<ID>.NN` | architecture.v1.json |
| track, progression_item | `track:<id>`, `PROG.<TRACK>.NN` | progressions.v1.json |

Each node carries `url.{en,vi,fr}` where a page exists and `label.{en,vi,fr}`.

## Edges
`HAS_CONCEPT`, `HAS_LAB`, `HAS_CHAPTER`, `HAS_TOPIC`, `CONTAINS` (domain → content), `DRAWS_ON` (domain → subject),
`IN_DOMAIN`, `HAS_STEP`, `USES` (step or ladder item → content), `HAS_TRACK`, `HAS_ITEM`, `PREREQUISITE_OF`,
`RELATED_TO`, `PART_OF`, `APPLIED_IN`, `MODELED_BY` (concept → lab), `TEACHES` (lesson → concept, from `data-ce-concept-id`),
plus the remaining stored wiki types upper-cased (`CONTRASTS_WITH`, `BROADER_THAN`, `NARROWER_THAN`, `CAUSES`, `INFLUENCES`, `DERIVED_FROM`).
`depends_on` is reversed into `PREREQUISITE_OF`, so the 22 missing inverses in the audit are derived, not hand-written.

## Validation (fails the deploy)
Every edge end is a node. Every URL exists and stays in its own language. Every ref resolves. Every ladder item sits inside its stage's level range.
Domains, pathways and ladder items are localised in en, vi and fr. IDs are unique.

## Today
436 nodes, 1,140 edges, 0 errors, 0 gaps.
