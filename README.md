# Grid-aware AI | Review atlas

Interactive companion to *From Green Data Centres to Grid-Aware AI Infrastructure: A Review*. Open **site/index.html** directly in a modern browser. All site dependencies are bundled. No server, API key or build is needed for reading.

## Publish on GitHub Pages

1. Create an empty repository such as **grid-aware-ai-atlas**. Under **Settings → Pages**, choose **GitHub Actions** as the source.
2. Extract the archive. From the directory containing this README and the hidden .github directory, run the following for a new empty repository owned by damarobe.

```bat
git init -b main
git add .
git commit -m "Publish grid-aware AI review atlas"
git remote add origin https://github.com/damarobe/grid-aware-ai-atlas.git
git push -u origin main
```

3. Inspect **Actions → Test and deploy atlas**. The workflow tests the atlas and publishes only the site folder. The expected address for this repository is https://damarobe.github.io/grid-aware-ai-atlas/ after a successful deployment. If Pages was enabled after pushing, run the workflow manually on main.

For an existing repository, put the extracted contents in a current clone and review the diff before committing. Keep .github/workflows/pages.yml. No force push is needed.

## Reading the site

Use / to focus global search. Hash URLs such as #fig/4, #table/58, #study/15 and #term/10 can be bookmarked. Study and table URL indices are zero-based. Figure numbers start at 1. The source order must be kept stable to preserve deep links.

- 123 separate records include 45 distinct works explicitly cited by the review and 78 bibliography-only records. Some cited works concern review methods. No reconstructed PRISMA totals are asserted.
- 87 source tables, 561 indexed entries and 131 passages preserve evidence links. The 226 citation groups define co-citation within the review. Study pages contain author and venue fields, available DOI or URL, selected abstract text when present, linked passages and title neighbours.
- The eight source themes in T06 are distinct from automatic keyword tags. Read Sources for rules, limitations and the retrieval experiment. Four repeated keys are disambiguated in source order. No cited key is ambiguous.
- The 66 views are grouped in eight sections. Many have SVG export and filtered CSV downloads. CSV lists source records rather than chart coordinates. A question mark indicates unassessed data. Tables and interactive selectors serve as qualitative views.
- Figures 20–32 evaluate title-to-abstract matching only, using the 111 supplied abstracts. The review does not supply matched trials of grid controllers. Formal risk-of-bias, certainty, adoption and technology readiness scores are unavailable. Reporting screens, publication counts and qualitative barriers carry explicit labels.
- Source assertions, bibliographic metadata and excerpts come from the supplied files. External reference verification and full-text coding are outside this dataset. Before public release, confirm publication permissions for review text, tables and abstract excerpts. Raw input files are excluded.

## Maintenance

Run **node tools/test.cjs** from this folder to check counts, cross-links, study and term templates and all 66 renderers. Browser tests use **python -m pip install playwright**, **python -m playwright install chromium** and **python tools/browser.py**.

The checked-in site/data.js is ready to publish. To regenerate from the original manuscript and bibliography, use Python 3.12 with NumPy 2 and run

```bat
python tools/build.py "cas-sc-template (2).tex" "cas-refs (5).bib"
node tools/test.cjs
```

The parser targets this manuscript's tabularx and BibTeX layout. Table indices, study order, curated claims in site/app.js and validation counts depend on this edition. Recheck them when adding papers or moving tables. Lexical aliases are in tools/terms.txt. Topic patterns and scoring are in tools/build.py. The experiment uses fixed full-corpus candidate sets, binary tokens and smoothed document frequency. Study similarity uses cosine on normalized title TF–IDF. Term associations can be incidental. The diagrams synthesize the review and do not reproduce the missing image files.

D3 v5.9.2 is bundled with its license in site. No additional reuse license for manuscript or article material is implied.
