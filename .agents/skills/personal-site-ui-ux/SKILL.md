---
name: personal-site-ui-ux
description: >-
  Enforces the editorial UI/UX, typography, CSS, navigation, linear essay flow,
  and deterministic linter standards for JimKrider.github.io. Activate before
  editing or publishing any page, layout, stylesheet, post, or reference dossier
  in JimKrider.github.io.
---

# Personal Site UI/UX & Publishing Standards (`JimKrider.github.io`)

Use this skill whenever creating, editing, or reviewing pages, layouts, CSS, posts, or reference dossiers in `JimKrider.github.io` so the site maintains its clean editorial design (inspired by Substack, *Bits about Money*, and Mitchell Hashimoto) and never regresses into double borders, numeric code-pill clutter, inline CSS hacks, or circular navigation.

## Mandatory Workflow

1. **Archive Before Replacing Pages/Posts:** Copy modified files to `/Volumes/blueOne/ETF_Data/cold_storage_lake/into_the_crypt_published_snapshots/<YYYYMMDD>_<reason>/` with `COPYFILE_DISABLE=1` and run `dot_clean -m` (zero data destruction).
2. **Follow the 12 UI/UX Gates (`UI-01` .. `UI-12`):**
   - `UI-01` **No Double Dividers:** Never place `<section class="site-section">` (`border-top`) directly after `<header class="post-header">` (`border-bottom`). Use `.writing-feed.section-split` or rely on `.post-header + .site-section`.
   - `UI-02` **No Numeric/Date/Currency Pills:** Never wrap plain numbers, years, year ranges, dollar amounts, percentages, multiples, dates, citations (`Ref. [N]`), or brand names in `<code>` or Markdown backticks.
   - `UI-03` **No Inline `style="..."`:** All styling belongs in `assets/css/site.css` using `:root` CSS variables.
   - `UI-04` **No Triple-Nested Bands:** Never nest `{% include substack-callout.html %}` inside `.projects-band`.
   - `UI-05` **Ascending Chronological Tables:** Sort all chronological tables strictly by ascending start year.
   - `UI-06` **Linear Essay Flow & Clean Slugs:** Essays live at `/writing/<slug>/`, reference dossiers at `/writing/reference/<slug>/`, and project pages at `/projects/schedule-k/` and `/projects/genealogy/`. Zero mid-sentence links to internal subpages; external primary-source PDFs open in a new tab; companion dossiers sit under `## Further Reading`.
   - `UI-07` **4-Item Top Nav:** `Home | Writing | Projects | About` (`/`, `/writing/`, `/projects/`, `/about/`), with `/projects/schedule-k/` holding the Schedule K overview + series table.
   - `UI-08` **Cache-Bust CSS:** Bump `site.css?v=<N>` in `_layouts/layout.html` whenever `assets/css/site.css` changes.
   - `UI-09` **Clean Hygiene:** Zero Unicode emojis, zero meta-update callouts, zero `"started in August"` lines, and zero private infra/licensed-vendor names.
   - `UI-10` **Editorial Grid:** Preserve `.page-shell` (`min(92vw, 1360px)`), `.section-split` on `/writing/`, and `.table-card` (`overflow-x: auto`).
   - `UI-11` **No Double Footers or Stacked Bottom Boxes:** `<footer class="site-footer">` already carries `Substack · RSS · GitHub · LinkedIn`. Never add `substack-callout.html`, `.series-pager` `border-bottom` collisions, duplicate `## Where to Start` links, or `primary_sources:` alongside `## Further Reading`.
   - `UI-12` **Plain English Over Internal Jargon:** Never dump internal schema column names (`FtM_ID`, `FDIC_Cert`, `RSSD_ID`, `Series_ID`, `Class_ID`, `WALCL`, `MTS/DTS`), stale `200M+` counts, or stiff bureaucratic acronym expansions on public pages.
3. **Run the Deterministic Linter Before Committing:**
   ```bash
   python3 scripts/audit_site_ui_ux.py
   ```
   (Or run the bundled script `./scripts/audit_site_ui_ux.py <repo_root>`.) Must exit `0` (`0` violations across `UI-01..UI-12`) before `git push origin master`.
4. **Verify Live Deployment:** After pushing to `origin/master`, wait for GitHub Pages to build and verify `HTTP 200` on modified routes plus `site.css?v=<N>`.

## Standalone Master Index & Reference HTML Tools (`UI-13` .. `UI-17`)

Apply these rules to standalone generated HTML master directories, index pages, and reference tables (`scripts/build_universal_index.py` and similar tools):

- `UI-13` **Plain Native HTML (Whitespace CSS Only):** Do not apply custom `font-family`, custom brand colors, shaded table header backgrounds, or double borders (`<nav>` + `<section>`) to standalone master/reference HTML tools. Limit `<style>` strictly to margins, padding, gap, and single-line table borders so native browser typography and elements breathe cleanly.
- `UI-14` **Mandatory `<details><summary>` Toggles + Working Controls:** Wrap every multi-row group or table in a collapsible `<details>` element with a single-line inline `<summary>` (never nest `<div>` inside `<summary>`, which breaks native disclosure arrow alignment), paired with working vanilla JS for `Expand All`, `Collapse All`, category filter `<button>`s, live `<input type="search">`, and URL `#hash` auto-expand.
- `UI-15` **Separated, Breathable Header & Link Delimiters:** Separate page header, top navigation, filter/search toolbar, and `<details>` sections with generous vertical margins (`1rem–1.5rem`), and always place explicit ` | ` or `&middot;` delimiters between adjacent `<a>` links.
- `UI-16` **Clean Human Titles & 4-Column Row Layout (`#sec-people` Standard):** Use the clean 4-column table layout (`Name & Subtitle | Summary | Scope / Year | Citations`), lowercase English prepositions/articles in titles (`and`, `of`, `in`, `vs.`, `to`), and concise human summaries — never mechanical `.title()` or `"Analytical dataset (...) with N records"` boilerplate.
- `UI-17` **Logical Collapsible Sub-Groups Over Monolithic Slabs:** Partition large inventories (`78` datasets, `311` primary sources, `212` terms) into logical domain or archival `<details>` groups (`<= 150` rows per group, ascending chronological order).
