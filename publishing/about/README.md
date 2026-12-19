# About presentation

Owner-supplied About HTML (2026-12-19) is the presentation reference:
full-bleed hero, anchor nav, principle / knowledge-map / ecosystem / method /
values cards, story + shared-knowledge artwork, starry manifesto finale.

Canonical site rules win over the reference file's own style: Inter body,
Fraunces headings, `--ce-content-width` (78% desktop / 92% mobile), and the
exactly-three Blue / White / Dark themes via `reader.css` variables. Do not
reintroduce the reference file's Be Vietnam Pro / Lora, 1180px container, or
classic/light/midnight theme names.

Content rule: presentation only. `tools/apply_about_presentation.py` moves the
existing VI/EN/FR About elements into the new layout without rewriting them
(verified block-for-block: VI 137/137, EN 139/139, FR 139/139, no old link
lost). It is idempotent — pages already carrying `.ce-about` are untouched.
Run it after regenerating plain About pages:

```bash
python3 tools/apply_about_presentation.py
```

Artwork extracted from the owner-supplied HTML lives in
`site/about-assets/` (WebP + JPEG): hero Carbo/Earth, Carbo explorer
(section 3), shared knowledge (section 6). Hero is also the OG/Twitter image.
