# Release handoff for Codex

The review branch is prepared for the site owner to publish. Do not publish
this PR automatically. The separate beginner astronomy lesson (PR #36)
is optional; it is not part of this catalog release.

1. Read `AGENTS.md`, this handoff, the [catalog contract](astronomy-catalog.md),
   and the [Wiki framework](astronomy-wiki-framework.md). Check the latest
   base branch and resolve only relevant conflicts.
2. Run `python3 tools/test_astronomy_catalog.py`,
   `node --test tools/test_stardust_observatory.cjs`, and
   `python3 tools/publish_astronomy.py`. Run the same pipeline documented
   in `.github/workflows/pages.yml` on the candidate. Do not commit the
   generated output under `site/`.
3. Preview and exercise the English hub and
   `/en/adventure/astronomy-library/`, the Vietnamese hub and
   `/vi/adventure/kho-thien-van/`, and the optional practice on the
   Vietnamese Stardust Flap page. Check the library at phone width, use
   only the keyboard, filter by object type, search **Europa**, **Sao Moc**
   and **2024 YR4**, open a source, and follow a record anchor on a fresh
   visit. Disable JS and verify the directory is still readable.
4. Verify 300 distinct IDs, English name and fact on all 300, the old
   JSON contract and ID lookups still working, and the two practice
   examples keeping classic scores and controls unchanged.
5. Publish only when authorized by the owner. Verify the resulting Pages
   workflow, the actual public routes, and a response containing
   `schemaVersion: 1`, `dataVersion: "2026-12-08.2"`, and 300
   `records`. Report the live links and anything you could not verify.
