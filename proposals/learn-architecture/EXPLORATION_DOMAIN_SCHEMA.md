# Exploration domain and pathway schema (Phase 1)

Source: `publishing/learn/architecture.v1.json`.

```json
{"id": "SOLAR_SYSTEM", "icon": "🪐",
 "title": {"en": "…", "vi": "…", "fr": "…"}, "question": {"en": "…", "vi": "…", "fr": "…"},
 "subjects": ["astronomy", "physics", "math", "geography"],
 "refs": ["chapter:astronomy/03", "lab:lab-eight-planets-kepler", "concept:CE-AST-000001", "lesson:day-night"]}
```

A pathway has the same header plus `domains` and ordered `steps`, each `{title, refs}`.

## Ref grammar
| Ref | Resolves to |
|---|---|
| `lesson:<slug>` | `/{lang}/learn/<slug>/` |
| `lab:<id>` | the lab's `article_url` in labs-registry |
| `concept:<ID>` | the wiki article |
| `math:<code>` | the math topic; linked only if `published` |
| `chapter:<subject>/<NN>` | first topic of that chapter; title read from the subject page |
| `topic:<subject>/<folder>` | that topic page, which must exist in en, vi and fr |
| `foundation:<ID>` | the foundation card on the hub |

`tools/learn_graph.py` refuses any ref that does not resolve. A step with no ref is a declared **gap**: it shows as a dashed "coming" dot,
never as an empty page. Today there are 0 gaps: all 43 pathway steps point at published pages.

## The eight domains and six pathways
Domains: World around us, Matter and energy, Life and living systems, Earth system, Solar System, Stars and galaxies, Universe, Humanity and technology.
Pathways: From the sky to the Earth (8 steps), How Earth works (7), Origin of life (8), From atoms to stars (6), Scale of the Universe (7), Life on a changing planet (7).
