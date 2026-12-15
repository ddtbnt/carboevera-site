# -*- coding: utf-8 -*-
"""Shared hub shell for CarboEvera registry hubs (Wiki / Observatory / Learn).

One canonical layout pattern (2026-12-15, Thọ: search on top, interface and
features unified across hubs):
  hero (eyebrow, h1, lead, popular) -> search & filters -> card grid
  (progressive loading 12) -> explore-by-group click-to-filter ->
  pathways -> recently updated.
Colours/fonts only from site theme variables (Classic Blue / White / Dark)
and the typography standard (Inter, --ce-body-size, --ce-content-width).
Class names are cehub-*; wiki-* aliases are kept so the live Wiki hub,
which uses the same rules under its historical names, never regresses.
Fix the pattern here once; every hub inherits it.
"""

CSS = """
.cehub-disc,.wiki-disc{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:18px 0}
.cehub-disc button,.wiki-disc button{text-align:left;background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:16px;color:var(--text);cursor:pointer;font:inherit}
.cehub-disc button:hover,.wiki-disc button:hover{background:var(--surface-raised)}
.cehub-disc button:focus-visible,.wiki-disc button:focus-visible,.cehub-filters input:focus,.wiki-filters input:focus,.cehub-filters select:focus,.wiki-filters select:focus,.cehub-filters button:focus,.wiki-filters button:focus{outline:2px solid var(--gold2);outline-offset:2px}
.cehub-disc h3,.wiki-disc h3{margin:0 0 4px;color:var(--heading);font-family:var(--font-display)}
.cehub-disc .n,.wiki-disc .n{color:var(--text-muted)}
.cehub-filters,.wiki-filters{display:flex;flex-wrap:wrap;gap:12px;align-items:end;background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:16px;margin:18px 0}
.cehub-filters label,.wiki-filters label{display:flex;flex-direction:column;gap:5px;font-size:.82em;font-weight:700;color:var(--text-muted)}
.cehub-filters input[type=search],.wiki-filters input[type=search]{min-width:min(340px,80vw)}
.cehub-filters input,.wiki-filters input,.cehub-filters select,.wiki-filters select{padding:10px 14px;border-radius:999px;border:1px solid var(--border);background:var(--surface-raised);color:var(--text);font:inherit}
.cehub-reset,.wiki-reset,.cehub-more,.wiki-more{border:1px solid var(--border);background:var(--surface-raised);color:var(--text);border-radius:999px;padding:10px 18px;font-weight:700;cursor:pointer;font:inherit}
.cehub-count,.wiki-count{font-weight:700;color:var(--text-muted)}
.cehub-grid,.wiki-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:16px;margin:18px 0}
.cehub-card,.wiki-card{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:18px;display:flex;flex-direction:column;gap:8px}
.cehub-card h3,.wiki-card h3{margin:0;color:var(--heading);font-family:var(--font-display)}
.cehub-card p,.wiki-card p{margin:0;color:var(--text-muted)}
.cehub-card .go,.wiki-card .go{margin-top:auto;color:var(--gold2);font-weight:700;text-decoration:none}
.cehub-badges,.wiki-badges{display:flex;flex-wrap:wrap;gap:6px}
.cehub-badge,.wiki-badge{font-size:.78em;font-weight:700;border:1px solid var(--border);border-radius:999px;padding:2px 10px;color:var(--text-muted)}
.cehub-badge.feat,.wiki-badge.feat{background:var(--action-bg);color:var(--action-text);border-color:transparent}
.cehub-paths,.wiki-paths{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:16px;margin:18px 0}
.cehub-path,.wiki-path{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:18px}
.cehub-path h3,.wiki-path h3{margin-top:0;color:var(--heading);font-family:var(--font-display)}
.wiki-graph{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:10px;margin:18px 0;overflow-x:auto}
.wiki-graph svg{width:100%;height:auto;min-width:640px}
.wiki-graph .edge{stroke:var(--border);stroke-width:1.4}
.wiki-graph .node circle{fill:var(--surface-raised);stroke:var(--gold2);stroke-width:1.6}
.wiki-graph .node text{fill:var(--text);font-size:12.5px;text-anchor:middle}
.wiki-graph .node:hover circle,.wiki-graph .node:focus circle{fill:var(--action-bg)}
@media (prefers-reduced-motion: reduce){.wiki-graph *{transition:none!important;animation:none!important}}
.wiki-meta{background:var(--surface);border:1px solid var(--border);border-radius:18px;padding:18px;margin:26px 0}
.wiki-meta h2{margin-top:0;color:var(--heading);font-family:var(--font-display)}
.wiki-meta ul{margin:6px 0;padding-left:1.2em}
[hidden]{display:none!important}
@media(max-width:640px){.cehub-grid,.wiki-grid,.cehub-disc,.wiki-disc,.cehub-paths,.wiki-paths{grid-template-columns:1fr}}
"""

# Diacritic-insensitive normaliser shared by every hub search.
NORM_JS = ("var ceNorm=function(s){return (s||'').toLowerCase()"
           ".normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')"
           ".replace(/đ/g,'d');};")
