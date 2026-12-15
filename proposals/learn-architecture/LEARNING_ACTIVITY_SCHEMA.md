# Learning activity schema (Phase 1, definition only)

Lessons and activities are separate (spec §13.1). No activity records exist yet. This is the contract for the first ones (Phase 3).

```json
{"activity_id": "ACT-SHADOW-001",
 "lesson": "lesson:shadow-sun",
 "concept_ids": ["CE-AST-000003"],
 "steps": ["DISCOVER", "RECOGNIZE", "EXPLORE"],
 "depth_levels": ["L0", "L1", "L2"],
 "difficulty": 1,
 "support_level": "guided",
 "interaction_type": "OBSERVE",
 "learning_objectives": [], "instructions": [], "expected_output": [],
 "assessment_method": [], "evidence_requirements": ["PERFORMANCE"],
 "knowledge_status": "ESTABLISHED_KNOWLEDGE"}
```

- **Three separate axes** (spec §11.1): `depth_levels` (L0–L7, what is understood), `difficulty` (1–5, how hard), `support_level` (guided, scaffolded, independent).
- **Steps**: DISCOVER, RECOGNIZE, UNDERSTAND, CONNECT, EXPLORE, APPLY, REFLECT, ADVANCE, each with its question and output in `architecture.v1.json → vocab.steps`. An activity uses 3 or 4 of them.
- **Activity types**: OBSERVE … CREATE (15, `vocab.activity_types`).
- **Evidence**: RECALL, REASONING, PERFORMANCE, EXPERIMENTAL, DATA_ANALYSIS, RESEARCH. One correct answer never raises a level on its own.

## Labs (spec §14.2)
Today's lab records lack `concept_ids`, `hypothesis`, `variables`, `evidence` and `limitations` (audit: major). The graph infers concept links from
each lab's article URL and tags until those fields exist. Every lab today is astronomy-primary, so the first new labs should be chemistry,
biology, L0 mathematics and computer science.
