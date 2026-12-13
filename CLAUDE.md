# Brain & Brawn: working rules

**This repo is the single source of truth.** Everything published is built from `source/`
(see `source/README.md`). Never rebuild from a private copy, a chat's own scratch files, or
the old archive on the author's drive.

1. Change the source (`source/books/<setting>/*.html`, `source/modules/<module>/*.md`, art), then rebuild:
   `python3 source/books/build_books.py <setting>` / `python3 source/modules/build_modules.py <module>`.
2. Commit the source change **and** the rebuilt PDFs together.
3. Work on a branch and open a pull request. Don't push straight to `main`.
4. Before opening the PR, check the rebuilt PDF only changed where you meant to:
   `diff <(pdftotext old.pdf - ) <(pdftotext new.pdf -)` and the page count.
5. Don't edit a PDF without its source. If a published file has no source in `source/`
   yet (character sheets, character creator, see `source/legacy/README.md`), move its
   pipeline into `source/` first.

Rules content that must survive every rebuild (it lives in the HTML, not in a post-build step):
- Boons have a Cost of 1-3 (see "Boon Cost" in `source/README.md`).

The website is published by `.github/workflows/pages.yml`, which leaves out `source/`,
`skins/`, `creator-templates/` and these docs.
