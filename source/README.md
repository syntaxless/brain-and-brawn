# Source

Everything the published files are built from. **The repo is the single source of truth:**
edit here, rebuild, commit the source and the rebuilt PDFs together, open a PR.

| Folder | What it is | Builds |
| --- | --- | --- |
| `books/<setting>/` | Rules (`rules.html`), Players Reference (`qr.html`), Stewards Reference (`ref.html`), cover (`cover.html`) and `art/` for each setting | `pdfs/Brain-and-Brawn-<Setting>-{Rules,Players-Reference,Stewards-Reference}.pdf` |
| `modules/<module>/` | One markdown file per module plus its `art/` | `pdfs/Brain-and-Brawn-<Setting>-Module-*.pdf` |
| `creator-kit/` | The Creator Kit docs, pieces and module renderer | `pdfs/Brain-and-Brawn-Creator-Kit.zip` (zip it up by hand; not yet scripted) |
| `art-briefs/` | Art briefs and aspect ratios | (reference only) |
| `legacy/` | The old build workspace (rules XML exports, generators, character sheet and character creator scripts) | Not yet wired up; see `legacy/README.md` |

## Build

```sh
pip install pypdf playwright pillow markdown
python3 source/books/build_books.py            # all five settings, or e.g. `fantasy`
python3 source/modules/build_modules.py         # all modules, or e.g. `fantasy-3-by-lamp-light`
```

If Playwright can't find its own Chromium, set `BNB_CHROMIUM=/path/to/chromium`.

The book HTML files are self-contained (fonts inlined). Edit the text right in the HTML.
Before every page is printed, `source/typeset.py` keeps a single word from sitting alone on the
last line of a paragraph, bullet or table cell. It tries, in order: letting Chromium rewrap the block,
gluing the last two words (tightening letters by at most 0.03em if they almost fit), and in a table
letting the columns share out the width again. It keeps a change only if it leaves fewer one-word lines
and no box grows, so nothing else on the page moves. It prints how many it fixed and lists any
it couldn't as `STILL ALONE`. `BNB_TYPESET_VERBOSE=1` lists every fix.

Each setting's `pdf.py` holds its footer and page-fitting; `build_books.py` runs it,
renders the one-page Stewards Reference (shrinking zoom until it fits on one page), and re-encodes
Fantasy and module images as gray (this replaces the old `shrink.py` step, same file sizes).

## Revised dates

Every PDF shows a date, and the build sets it; nobody types it. `source/revised.py` hashes everything that
changes a document's pages and compares it with the stamp file next to the source. Different: today's date and the new
hash. Same: the old date stays, so a rebuild with no changes never moves it. Commit the stamp file with the PDF.
A document with no stamp yet starts at the date of its last commit (today if uncommitted).

- Modules: `Revised <date>` on the cover; stamp file `<module>/.revised`; inputs are the module `.md` (any old `revised:` line is ignored), its `art/`, `body.css`, `cover.css`, `typeset.py`.
- Books (Fantasy so far): `Revised <date>` in the footer of every page, between the title and the copyright, e.g. `Brain & Brawn | Rules | Revised Dec. 18, 2026 ©2026 itschefff.ltd`. Stamp file `books/<setting>/.revised`, one entry each for Rules (`rules.html`, `cover.html`), Players Reference (`qr.html`) and Stewards Reference (`ref.html`), plus the art each page uses, `pdf.py` and `typeset.py`. To roll out to another setting, make its `pdf.py` footer read `BNB_REVISED` like Fantasy's and add the setting to `REVISED` in `build_books.py`.
- Character sheets and the Creator Kit sample are not built from `source/` yet; they get a date when their pipeline moves in.

## Boon Cost

Each boon has a Cost of 1-3, written into the boons tables of every book.
The yardstick is one standard die (1d6 to one target for one turn):
1 = one die or less, or a small utility; 2 = takes a foe out with a save, lasts an hour,
or blunts a whole turn; 3 = ends the fight for a foe with no roll.
A one-shot or source book takes the Cost from the stat, win or lose; a charged device spends one charge.
Prices: one-shot 50 x Cost, charged device 200 x Cost, book 100 x total Cost, cursed relic 250 x Cost.
When adding a boon or a setting, give it a Cost column entry the same way.

## Verified

On Dec 13, 2026, rebuilding from this folder reproduced every published Rules,
Players Reference, Stewards Reference (all five settings) and the three Fantasy
modules with identical text and page counts, and page images matching what's published
(compared at low resolution). The only differences are the Fantasy boon Cost pages, which
main was missing.
