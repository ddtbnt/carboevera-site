# CarboEvera Astronomy Library

Start here: [Codex release handoff](astronomy-release-handoff.md) ·
[Astronomy Wiki framework](astronomy-wiki-framework.md) ·
[Source snapshots](astronomy-seed/SOURCES.md)

## One library, three uses

The first release contains 300 records. American English is the original
editorial language; Vietnamese is a companion translation, not a separate
record. A source index record is a checked name, identity, and fact or catalog
entry, not necessarily a fully written Wiki article. A curated record can
identify a disputed inference or open question; “curated” is not a scientific
confidence level.

The public data URL is `/adventure/astronomy-catalog.v1.json`. The production
build combines `publishing/astronomy-catalog.v1.json` (curated records and
existing game profiles), pinned CSV subsets in `publishing/astronomy-seed/`,
and the editorial additions in `tools/astronomy_seed.py`. The build makes
no third-party requests. Neither the library nor a game fetches source data
directly from an observatory when a reader visits.

| Field | Contract |
|---|---|
| `schemaVersion` | The major public contract. Existing v1 consumers keep their URL, field names, and IDs. |
| `dataVersion` | Bump when the editorial data changes. It is not a discovery date. |
| Record ID and `aliases` | Keep the same ID when adding a translation, correcting an assertion, or changing a display name. Aliases are a search aid, not keys. |
| `sourceIds`, `sourceUrl` | Name and link the relevant institution or paper. An optional record-level URL must belong to a cited provider. |
| `type`, `system`, `status`, `contentTier` | A moon, an eclipse, and a source collection are different kinds of records. Mark candidates, mixed evidence, and source-index items as such. |
| `parentId`, `relations` | `parentId` is the orbital parent when recorded. Typed links connect related phenomena or concepts without copying their descriptions. |
| `dates`, `metadata`, `claims` | Report when the observation, announcement, event, or naming decision actually occurred. Give measurements their units and context. Claims carry their own evidence state and source; do not invent missing data. |
| `gameProfiles` | Illustrative gameplay rules, separate from science. Never derive gravity from image brightness or confuse a historical event with a hazard near Earth. |

**Games select records, not an entire catalog.** Start with an explicit set of
compatible IDs and a game-specific profile. In Stardust Flap, a rotating
asteroid and the aftermath of a tidal disruption teach two different choices,
with advance notice and a safe route. Solar System Voyage can later use
moon IDs for a predicted crossing; a moon that is the destination is not a
hazard. Add more records without changing existing scores, difficulty, or
starting routes. If catalog data is missing or incompatible, preserve the
baseline game.

**Learn selects a question and evidence.** Europa can support a counting
activity, a comparison of observations, and a Wiki entry. The lesson references
`jupiter-europa`; it does not copy a second set of facts. Keep an independent
exact fallback for essential UI. The optional lesson integration is in a
separate PR (#36). The full Wiki is a proposed next layer, not a prerequisite
for using the library.

## Editorial update workflow

1. Check the actual name or designator against a primary source. Check the
   description, type, orbital parent, dates, and any reported uncertainty.
2. Match against stable IDs **and** source identifiers before adding an
   entry. Record alternate spellings on the existing entry. Add only the
   rows reviewed; do not replace the pinned selection wholesale with the
   latest query response.
3. If the evidence changes, update the claim and source on the same ID.
   Add a dated discovery note if useful. Do not turn a candidate into a
   confirmed object because it appears in a press release.
4. Add a concise original English summary and verify the Vietnamese text
   independently. If a number is needed, include its unit and reference.
   Keep gameplay mechanics outside claims.
5. Bump `dataVersion`, run the checks below, and open a PR that lists the
   IDs affected. Do not publish directly from an automated discovery feed.
6. Approve which new records a game or lesson uses only after checking the
   experience, accessibility, and any other effect on the player.

```sh
python3 tools/test_astronomy_catalog.py
node --test tools/test_stardust_observatory.cjs
python3 tools/publish_astronomy.py
```
