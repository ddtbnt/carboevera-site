# Interdisciplinary knowledge architecture (Phase 1)

## Principle
Content stays where it already lives (subject trees, wiki, math registry, labs, lessons).
The new layer only **points at** it. One concept has one node and one ID, and every subject,
domain, pathway and ladder that needs it links to that node. Nothing is copied.

## Three ways in (spec §3.2)
| Entry | Hub anchor | Backed by |
|---|---|---|
| Explore the world | `#domains` | 8 exploration domains |
| Choose a subject | `#subjects` | the 6 existing subject trees, Computer Science planned |
| Start from a question | `#questions` | the 12 starter lessons |

## Layers
1. **Subjects**: 6 active plus Computer Science `planned`, with no route until it has content (spec §6).
2. **Concepts**: 22 wiki concepts and 143 math-registry topics, under their existing IDs.
3. **Exploration domains** (8) and **pathways** (6): `publishing/learn/architecture.v1.json`.
4. **Learning journeys** (5 stages, L0–L7): `publishing/learning-hub.json`, as before.
5. **Ladders** (Mathematics, Language and concepts, Computer Science): `publishing/learn/progressions.v1.json`.
6. **Graph**: `tools/learn_graph.py` joins everything and writes `site/learn/knowledge-graph.v1.json`.

## Phase 1 completion condition
"One concept can be queried across several subjects without duplication":

```
$ python3 tools/learn_graph.py query CE-PHY-000001
CE-PHY-000001  [concept]  Gravity
  subjects: astronomy, physics
  domains:  MATTER_AND_ENERGY
  pathways: EXP_SKY_TO_EARTH
  PREREQUISITE_OF: Orbit, Kepler's laws, Tidal locking, … Lagrange point
  ←TEACHES: lesson:why-fall
```
`tools/test_learn_graph.py` asserts this in CI.

## Standard names now used on the hub
L0 Exposure · L1 Recognition · L2 Comprehension · L3 Application · L4 Analysis · L5 Synthesis · L6 Evaluation · L7 Inquiry.
Knowledge status: Established knowledge · Scientific model · Scientific hypothesis · Open question · Historical interpretation · Fiction.
Journeys: Discover the World · Build Thinking · Learn Foundational Knowledge · Explore Scientific Disciplines · Research & Create.
Stored IDs (`ESTABLISHED_FACT`, `HYPOTHESIS`, wiki `established` / `proposed`) are kept and mapped by `alias`.
