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
- Boons use Brain (*) or Brawn (†) in all five settings (rolled out Dec 19, 2026). Pay the Cost and the boon works; the 1d20 is only for the twist.

## Decisions (from the author)

- **Fantasy leads.** Polish changes in Fantasy first. The author rolled the Dec 19, 2026 rules rewrite out to Western, Sci-Fi, Modern and Victorian (Rules, Players Reference, Stewards Reference). Their character sheets still aren't in `source/`, so they lag behind. Roll out further changes only when the author asks.
- **Difficulty:** DC 12 is fair, 16 is hard or dangerous, 20 is heroic.
- **Revision dates:** covers carry no date. Every PDF shows `Revised <date>` in the footer of every page, next to the copyright line (author's decision, Dec 18, 2026), and the build sets it. `source/revised.py` hashes what changes a document's pages; if the hash differs from the stamp file (`<module>/.revised`, `books/<setting>/.revised`) it stamps today's date, otherwise it keeps the old one. Commit the stamp file with the PDF. Never type a date or a `revised:` line (ignored). The Creator Kit sample module builds from `source/modules/creator-kit-sample/` (copy `Module-Template.md`'s body into `sample.md` after editing the template).
- **Every Fantasy PDF has an equivalent in every other setting** (author's decision, Jan 1, 2027): Western, Sci-Fi, Modern, Victorian, Pirate and WW2. Change or add a Fantasy document and make its twin in the other six. Module folders are `source/modules/<setting>-...`, each setting wears its book fonts (`source/modules/theme-<setting>.css`), page counts match Fantasy, and Module 4 and The Gullet stay off the site in every setting.
- **Each setting has its own setups and wording** (author's decision, Jan 2, 2027): module titles, objects, words and boon names may differ by setting; scenes, DCs, Costs and page counts match Fantasy. WW2, Modern and Sci-Fi leave magic out by default, each with a "Want the Supernatural?" note for the Steward; Western, Victorian and Pirate keep ghosts and curses. Fantasy words (delve, shrine) don't belong in other settings. Module folder names and `ART` labels stay as they are.
- **Art:** Midjourney, one engraved style. Add `--sref https://cdn.midjourney.com/46e31c12-84ed-42b5-bee8-4159dc0f86bb/0_1.png` to every prompt (default model V9, `--v 7` when using `--oref`). Process art before it goes in `art/` (grayscale, sharpen, resize to the slot, cut to 8 gray levels); the exact recipe, slot sizes and every prompt are in `source/art-briefs/midjourney-prompts.md`. Generate banners at 4:1 (see `source/art-briefs/Art-Ratios.md`). The page shows them cropped in a 5:1 slot (combat) or 5.5:1 slot (ruins), because full 4:1 pushed the Rules to 10 pages and the Players Reference to 5.
- **Page counts must hold:** Fantasy Rules 9, Players Reference 4, Stewards Reference 1, Modules 1-3: 16, 10, 12 (Modules 2 and 3 were regrouped by beat on Dec 13, 2026; a beat may run several pages but always starts on a fresh page, and only its first page carries a banner).
- **Art fills its width** (author's decision, Dec 19, 2026): every picture spans the full width of its column, or of the header it sits under. Art that stops short looks like an afterthought. Fit it by cropping or recomposing, and keep the page counts.
- **Batch art swaps** into one rebuild.
- **Copyright line:** "©2026 itschefff.ltd".
- **Modules:** tiers are Module 1 New Players, Module 2 Experienced Players, Module 3 Advanced Players. Taglines are the author's own wording (story teasers; avoid more taglines built on "how"). Module 1 has been redone in the Module 2/3 layout (one beat per page); a full-zoom page check was never done.
- **No single word alone on a line**, on the website or in the PDFs, at any screen width. On the site, each page ends with a small script that keeps the last two words of every text run together; keep it when you add or rebuild a page, and check new text at 320-1440px wide. The big stacked page titles ("brain & / brawn", "character / creator") are a designed lockup and stay stacked. In the PDFs, `source/typeset.py` runs inside every book and module build and fixes body text, bullets and table cells automatically (headings and table headers may stack). Read the build log: `STILL ALONE` means it found no fix that keeps the layout, so fix that one in the source.
- **Series titles:** write *Tollbrook Trilogy* capitalized and in italics, like any title.
- **Steward voice:** describe a foe's condition in words only. Leave downtime for shopping, healing and talking to townspeople. No unplanned rescues.

## Known issues

- Stewards Reference, "Items with boons": the lead ("Roll 1d8 ... or roll 1d12") mixes the item roll and the boon roll. Reword it in each setting's `ref.html`.

The website is published by `.github/workflows/pages.yml`, which leaves out `source/`,
`skins/`, `creator-templates/` and these docs.
