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
   - `UI-06` **Linear Essay Flow:** Zero mid-sentence links to internal subpages; external primary-source PDFs open in a new tab; companion Reference Dossiers live at the bottom under `## Further Reading`.
   - `UI-07` **4-Item Top Nav:** `Home | Writing | Projects | About` (`/`, `/writing/`, `/projects/`, `/about/`), with `/research/` holding the Schedule K overview + series table.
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
