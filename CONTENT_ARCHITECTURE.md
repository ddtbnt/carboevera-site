# CarboEvera content architecture v1

## Contract
Static HTML is the canonical public representation. Every published chapter, encyclopedia entry and Observatory story has its own stable URL and complete semantic article, localized title, description, canonical, reciprocal hreflang for published translations, and crawlable navigation. JavaScript enhances the page, never fetches or replaces the primary text. No framework build is required for a prose edit.

Use shared CSS tokens and the existing preference store. Exactly three themes: blue, light, dark. Preserve the production blue palette. Shared components use light DOM so existing styles and accessibility semantics apply. No per-story scripts, inline CSS, duplicated reader logic or visible internal IDs. Story prose uses paragraphs, dialogue and optional scene breaks, not numbered teaching sections.

## Migration
Keep existing URLs and canonical Library allocation. Do not change existing chapter, saga or wiki content until migration parity is verified. Introduce the shared shell on a draft branch first. Extract localized navigation from approved Library data rather than maintaining a second hardcoded book list. Reader initialization must occur after shell mounting; failures must leave the article readable. Preserve feedback, progress, language switching, print and accessibility. Do not assume existing reader.js supports dynamically mounted controls without testing.

## Publishing
Each locale is an independent static HTML file. Metadata and indexes may be generated from the HTML, with stable IDs and explicit publication status. Drafts remain outside public site. Update catalog, sitemap and reciprocal alternate links for affected content only. GitHub Pages still deploys a complete artifact; no full application compilation is needed. Existing generators remain until replaced and tested, and must never overwrite migrated pages. Separate content validation from application regression tests.

## Acceptance gates
- JavaScript disabled: article, title, canonical and essential links remain available.
- Shared shell loads once; errors leave static content usable.
- Three themes, mobile and desktop, keyboard and screen reader checks.
- Existing reader, feedback, progress and language behavior verified.
- No duplicate IDs, broken internal links or stale hreflang.
- Native editorial review for each locale; no visible editorial metadata.
- No production merge until CI and visual review pass.
