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
- Boons have a Cost of 1-3 (see "Boon Cost" in `source/README.md`). A new boon needs a Cost.
- Fantasy boons can use Brawn (marked *). The other four settings don't have that yet.

## Decisions (from the author)

- **Fantasy first.** Polish a change in Fantasy, then roll it out to Western, Sci-Fi, Modern and Victorian.
- **Difficulty:** DC 12 is fair, 16 is hard or dangerous, 20 is heroic.
- **Revision dates:** a module's cover date changes with every PDF update. Set `revised:` in the module's front matter when you rebuild it.
- **Art:** generate banners at their slot ratio (4:1); see `source/art-briefs/Art-Ratios.md`. Midjourney art with the shared style reference has replaced the GPT art.
- **Copyright line:** "©2026 itschefff.ltd".
- **Modules:** taglines are story teasers. Module 3 is for Advanced Players. Module 1 is being redone in the Module 2/3 layout (one beat per page), with new art.
- **Steward voice:** describe a foe's condition in words only. Leave downtime for shopping, healing and talking to townspeople. No unplanned rescues.

## Known issues

- Stewards Reference, "Items with boons": the lead ("Roll 1d8 ... or roll 1d12") mixes the item roll and the boon roll. Reword it in each setting's `ref.html`.

The website is published by `.github/workflows/pages.yml`, which leaves out `source/`,
`skins/`, `creator-templates/` and these docs.
