# Learn architecture: Phase 0 and Phase 1

Standardises the Learn section against the *Interdisciplinary Learning Architecture* review.
Proposed by Claude (Opus 5.5) for author review. Nothing here changes locked canon or renames an existing ID.

| File | Phase | What it is |
|---|---|---|
| [LEARNING_HUB_AUDIT.md](LEARNING_HUB_AUDIT.md) | 0 | Issues found, by severity (generated) |
| [EXISTING_CONTENT_INVENTORY.md](EXISTING_CONTENT_INVENTORY.md) | 0 | What exists today, counted (generated) |
| [CONCEPT_RELATION_AUDIT.md](CONCEPT_RELATION_AUDIT.md) | 0 | Wiki relations, ID namespaces, concept IDs on pages (generated) |
| [INTERDISCIPLINARY_KNOWLEDGE_ARCHITECTURE.md](INTERDISCIPLINARY_KNOWLEDGE_ARCHITECTURE.md) | 1 | The model in one page |
| [CONCEPT_SCHEMA.md](CONCEPT_SCHEMA.md) | 1 | Concept record, statuses, ID rules |
| [EXPLORATION_DOMAIN_SCHEMA.md](EXPLORATION_DOMAIN_SCHEMA.md) | 1 | Domains and pathways |
| [LEARNING_ACTIVITY_SCHEMA.md](LEARNING_ACTIVITY_SCHEMA.md) | 1 | Activities, steps, the three level axes, labs |
| [KNOWLEDGE_GRAPH_SCHEMA.md](KNOWLEDGE_GRAPH_SCHEMA.md) | 1 | Nodes, edges, refs, export |
| [PROGRESSIONS.md](PROGRESSIONS.md) | 1 | L0→L7 ladders for Mathematics, Language and Computer Science |
| [MIGRATION_PLAN.md](MIGRATION_PLAN.md) | 1→5 | What changes next, in order |
| `audit.json` | 0 | Machine-readable audit |

Regenerate: `python3 tools/learn_audit.py` · `python3 tools/learn_graph.py build` · `python3 tools/test_learn_graph.py`.
