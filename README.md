# Jim Krider — Writing & Projects (`jimkrider.github.io`)

Minimalist, Google-SEO-indexed Jekyll blog and project hub hosted on GitHub Pages at **[https://jimkrider.github.io](https://jimkrider.github.io)**.

## Publish a New Essay in 3 Steps

1. **Scaffold a post**:
   ```bash
   python3 scripts/new_post.py "Your Essay Title" \
     --track schedule-k \
     --description "One-sentence summary for RSS, Google Search, and post previews."
   ```
2. **Audit with Trip Sitter (Key 1 Gate + Full `/trip-check` before publish)**:
   ```bash
   python3 ../trip-sitter/scripts/grounding_check.py \
     --audit-doc _posts/YYYY-MM-DD-your-essay-title.md --abort-on-key1-fail
   ```
   *(Standalone `--log-run` records `DRIFTING -- REVISE` while Key 2 is pending; run `/trip-check` to log the full Two-Key verdict.)*
3. **Commit & Push (`master`)**:
   ```bash
   git add -A && git commit -m "post: publish <title>" && git push origin master
   ```
   GitHub Pages builds automatically in ~30 seconds, updating `/sitemap.xml`, `/atom.xml`, and `Person`/`TechArticle` JSON-LD metadata. *(Note: Trip Sitter and open-source utilities publish on `jimkrider.github.io` and Hacker News `Show HN` only — never LinkedIn.)*
