# Pinned astronomy source snapshots

These CSVs are selected subsets, retrieved December 8, 2026. Each row can
be matched to its source by identifier or official name. No catalog or media
text was copied into the English summaries.

| File | Primary source | What we kept |
|---|---|---|
| moons.csv | [NASA/JPL Planetary Satellite Discovery Circumstances](https://ssd.jpl.nasa.gov/sats/discovery.html) | Official name, Roman numeral relative to the parent, provisional designator when listed, and discovery year. Selected rows for Mars, Jupiter, Saturn, Uranus, Neptune, and Pluto. |
| asteroids.csv | [NASA/JPL SBDB Query API](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html) | `fields=spkid,full_name,pdes,name,class,a,e&sb-kind=a&sb-ns=n&sort=spkid&limit=250`. The first 101 named numbered asteroids after excluding Ceres, which has one dwarf planet record. |
| comets.csv | [NASA/JPL SBDB Query API](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html) | `fields=spkid,full_name,pdes,name,class,q,e&sb-kind=c&sb-ns=n&sb-xfrag=1&sort=spkid&limit=60`. A 45-entry subset, sorted by comet number within these results. 3I/ATLAS is separate and cited to NASA. |
| stars.csv | [IAU Catalog of Star Names, April 4, 2022 snapshot](https://www.pas.rochester.edu/~emamajek/WGSN/IAU-CSN.txt) | 58 established names. Prioritize a few familiar examples and select the rest by apparent magnitude in the V band. Name approval dates are not discoveries. Apparent magnitude is not intrinsic brightness. |

Use these rows for identity and research, not for computing live positions,
ship trajectories, or viewing times. A query result is not permission to
replace the reviewed subset. Add a new source citation or row only after
matching identities and checking the original evidence. See
[the catalog contract](../astronomy-catalog.md) for update rules.
