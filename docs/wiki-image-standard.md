# CARBOEVERA WIKI — IMAGE MANAGEMENT & VIEWER STANDARD

Version: 1.0 · Adopted: 2026-12-17 · Scope: All multilingual Wiki articles on CarboEvera.

## 1. Objective
Unified workflow for discovering, verifying, organizing, placing, rendering, and viewing images in CarboEvera Wiki articles: (1) Image Source Registry, (2) Article Image Placement, (3) Wiki Image Renderer with interactive viewing.

## 2. Image Source Registry
Every article maintains a structured image registry. Required fields: `image_id`, `article_id`, `title`, `title_en`, `image_url`, `source_url`, `source_name`, `creator_or_credit`, `license`, `alt`, `caption`, `section`, `anchor`, `position`, `status`. Every image has a unique, stable `image_id`. Image URL and source page URL are separate fields; never use an HTML page URL as an image source.

## 3. Article Image Placement
Explicit insertion location: `section`, stable `anchor`, `position` (before/after), `context`. No vague placement. Inspect current article structure before assigning anchors. Markdown marker: `<!-- WIKI_IMAGE:IMAGE_ID -->`, resolved at build against the registry.

## 4. Source Verification
Verify image identity/relevance, original source page, creator/institution, copyright/license, direct image URL accessibility, caption accuracy, and whether the image is an original photograph, scan, diagram, reconstruction, simulation, or artist impression. Never invent direct image URLs, source URLs, licenses, or provenance. Missing information = `pending`; do not publish as verified.

## 5. Image Rendering
Semantic HTML (`figure`, `img`, `figcaption`): responsive width, preserved aspect ratio, lazy loading, descriptive alt, title and caption, source attribution with external source link, visible zoom affordance, keyboard-accessible interaction.

## 6. Image Viewer / Lightbox
Click opens a modal viewer without navigating away: larger image, preserved scroll position, Escape to close, visible close control, backdrop click to close, title and caption, link to original source, background scroll prevented, focus restored on close, desktop/tablet/mobile. Use native `dialog` where supported.

## 7. Accessibility and Performance
Meaningful alt, contrast, keyboard focus indicators, no distorting fixed heights, lazy loading, responsive variants when available, no full-resolution load until viewer, graceful broken-image handling.

## 8. Multilingual Support
Same `image_id` and placement anchor across languages; titles, alt, captions, source descriptions may be localized. No duplicate records per language.

## 9. Publication Validation
Every marker resolves; every published image has valid image URL, source URL, acceptable license, existing anchor; no duplicate IDs, no broken URLs; lightbox works desktop/mobile; layout intact; captions/source links visible. Never silently publish unresolved markers.

## 10. AI Editorial Instruction
Produce a complete image manifest (IDs, source pages, verified direct URLs, captions, credits, licenses, anchors), explicitly distinguishing verified assets from pending research. Article and manifest must be consistent. No image published solely for attractiveness; every image provides contextual, historical, scientific, or explanatory value.
