# Personal Site UI/UX & Publishing Standards (`JimKrider.github.io`)

Every edit to `JimKrider.github.io` (HTML, CSS, Markdown posts, `_layouts/`, `_includes/`, `_reference/`) MUST preserve these 10 non-negotiable UI/UX standards and pass `python3 scripts/audit_site_ui_ux.py` with `0` violations before committing or pushing.

1. **`UI-01` Single Clean Dividers:** Never stack `<section class="site-section">` (`border-top`) directly underneath `<header class="post-header">` (`border-bottom`). Keep the `.post-header + .site-section` CSS guard in `assets/css/site.css`.
2. **`UI-02` Zero Numeric/Date/Currency Code Pills:** Never wrap plain numbers, years (`1982`), year spans (`1982–2008`), dollar amounts (`$132.4B`), percentages (`-42.7%`), multiples (`37.1x`), or counts (`400.8M`, `850,000 BTC`) in `<code>` or Markdown backticks. Reserve monospace code formatting strictly for identifiers, statutes, form codes, tickers, CLI flags, and math expressions.
3. **`UI-03` Zero Inline `style="..."` Attributes:** Put all layout, spacing, and typography rules in `assets/css/site.css` using `:root` tokens and bump `site.css?v=<N>` in `_layouts/layout.html` whenever CSS changes.
4. **`UI-04` Clean Card Hierarchy (No Triple-Nesting):** Keep `{% include substack-callout.html %}` outside `.projects-band` so white callout cards are not stacked inside grey recessed bands with large tables.
5. **`UI-05` Strict Chronological Table Order:** All chronological tables must sort strictly in ascending start-year order from top to bottom.
6. **`UI-06` Linear Substack-Style Essay Flow:** Keep readers inside each essay (`0` mid-sentence links to internal subpages; external primary sources open in a new tab; optional companion dossiers sit cleanly at the bottom under `## Further Reading`). Never re-introduce links to the retired `/into-the-crypt/` hub.
7. **`UI-07` Flat 4-Item Navigation:** Top navigation is strictly `Home | Writing | Projects | About`, with `/writing/` holding essays, `/projects/` holding the 3 project cards, and `/research/` holding the Schedule K overview and 12-part series table.
8. **`UI-08` Cache-Busted Assets:** Increment `site.css?v=<N>` in `_layouts/layout.html` on every CSS edit.
9. **`UI-09` Hygiene & Voice:** Zero Unicode emojis, zero meta-update banners (`Update (December ...)`), zero `"started in August"` references, and zero private infrastructure/licensed-vendor names.
10. **`UI-10` Editorial Grid & Responsive Tables:** Preserve `.page-shell` (`min(92vw, 1360px)`), `.section-split` (`270px` sidebar + content column) on `/writing/`, and `.table-card` (`overflow-x: auto`).
