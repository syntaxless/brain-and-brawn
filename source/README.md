# Source

Everything the published files are built from. **The repo is the single source of truth:**
edit here, rebuild, commit the source and the rebuilt PDFs together, open a PR.

| Folder | What it is | Builds |
| --- | --- | --- |
| `books/<setting>/` | Rules (`rules.html`), Players Reference (`qr.html`), Stewards Reference (`ref.html`), cover (`cover.html`) and `art/` for each setting | `pdfs/Brain-and-Brawn-<Setting>-{Rules,Players-Reference,Stewards-Reference}.pdf` |
| `modules/<module>/` | One markdown file per module plus its `art/` | `pdfs/Brain-and-Brawn-<Setting>-Module-*.pdf` |
| `character-sheets/<setting>/` | The two-page character sheet + quick reference as self-contained HTML (all seven settings) | `pdfs/Brain-and-Brawn-Fantasy-Character-Sheet.pdf` |
| `creator-kit/` | The Creator Kit docs, pieces and module renderer | `pdfs/Brain-and-Brawn-Creator-Kit.zip` (zip it up by hand; not yet scripted). The sample module PDF `pdfs/Brain-and-Brawn-Creator-Kit-Sample-Module.pdf` builds from `modules/creator-kit-sample/` |
| `art-briefs/` | Art briefs and aspect ratios | (reference only) |
| `creator/` | `make_creators.py`: Pirate and WW2 character creators, derived from the Western and Modern ones plus each setting's sheet | `character-creator/pirate/`, `character-creator/ww2/` |
| `legacy/` | The old build workspace (rules XML exports, generators, character sheet and character creator scripts) | Not yet wired up; see `legacy/README.md` |

## Build

```sh
pip install pypdf playwright pillow markdown
python3 source/books/build_books.py            # all six settings, or e.g. `fantasy`
python3 source/modules/build_modules.py         # all modules, or e.g. `fantasy-3-by-lamp-light`
python3 source/character-sheets/build_sheets.py [setting] # character sheets (all six by default)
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

## Settings

Every module, the gazetteer and The Gullet exist once per setting: `modules/<setting>-<name>/` (fantasy, western, scifi, modern, victorian, pirate, ww2).
Non-Fantasy builds add `modules/theme-<setting>.css` (`theme-sci-fi.css` for Sci-Fi): the setting's book fonts and a `zoom` that keeps page counts equal to Fantasy.

## Revised dates

Covers carry no date. Every PDF shows `Revised <date>` in the footer of every page, next to the copyright line, e.g.
`Brain & Brawn | Rules | Revised Dec. 18, 2026 ©2026 itschefff.ltd`. The build sets it; nobody types it.
`source/revised.py` hashes everything that changes a document's pages and compares it with the stamp file next to the
source. Different: today's date and the new hash. Same: the old date stays, so a rebuild with no changes never moves it.
Commit the stamp file with the PDF. A document with no stamp yet starts at the date of its last commit (today if uncommitted).

- Modules (including the gazetteer and handouts): stamp file `<module>/.revised`; inputs are the module `.md` (any old `revised:` line is ignored), its `art/`, `body.css`, `cover.css`, `typeset.py`.
- Books, all six settings: stamp file `books/<setting>/.revised`, one entry each for Rules (`rules.html`, `cover.html`), Players Reference (`qr.html`) and Stewards Reference (`ref.html`), plus the art each page uses, `pdf.py` and `typeset.py`. Each setting's `pdf.py` footer reads `BNB_REVISED`.
- Character sheets, all six settings: stamp file `character-sheets/<setting>/.revised`; input is `sheet.html`. `build_sheets.py` adds `Revised <date>` to both footer lines.
- Creator Kit renderer: stamps the build day in the footer (no stamp file; kit users build their own).
- Not built from `source/` yet, so no date: the Fantasy, Western, Sci-Fi, Modern and Victorian character creators. The Pirate and WW2 creators come from `creator/make_creators.py` (run it after building their character sheets; their exported PDFs carry the sheet's date). (The Creator Kit sample module PDF is `modules/creator-kit-sample/`; its `sample.md` body must match the kit's `Module-Template.md`, and the build stops if it doesn't.)

## Boon Cost

Each boon has a Cost, written into the boons tables of every book. Fantasy uses 1-5 (4-5 are Greater boons, placed by the Steward, not rolled); the other settings still use 1-3.
The yardstick is one standard die (1d6 to one target for one turn):
1 = one die or less, or a small utility; 2 = takes a foe out with a save, lasts an hour,
or blunts a whole turn; 3 = ends the fight for a foe with no roll;
4 = hits every foe in sight or lasts a scene; 5 = bends the story (raises the dead).
Fantasy boon rule: pay the Cost in Brain points (*) or Brawn points (†) and the boon works (no attack roll, no DC); then roll 1d20 for the twist: a 1 fizzles (Cost spent), 2-18 works, 19-20 works at its best and refunds the Cost. A boon may list steps, and you choose how much to spend. Items: single-use (scroll, wand; a set number of charges, Steward's choice or 1d6, that never return) and reusable (book, bow, ring; up to three boons, charges that all return each milestone). You always pay the Cost, and an item boon also spends a charge.
Final act (Fantasy): if the Cost is more than the stat, you may use the boon anyway, automatically and at its best; that stat drops to 0 and you die (the Steward can overrule).
Prices: scroll or charm 50 x Cost, wand or rod 200 x Cost, book 100 x total Cost, cursed relic 250 x Cost.
When adding a boon or a setting, give it a Cost column entry the same way.

## Verified

On Dec 13, 2026, rebuilding from this folder reproduced every published Rules,
Players Reference, Stewards Reference (all six settings) and the three Fantasy
modules with identical text and page counts, and page images matching what's published
(compared at low resolution). The only differences are the Fantasy boon Cost pages, which
main was missing.

## WW2

`books/ww2/` and `character-sheets/ww2/` are the WW2 skin: the Modern layout with the setting's words changed (scrip for money, wartime backgrounds, weapons, armor, boons and foes), same engine and numbers. Its headings use Stardos Stencil (OFL), inlined in the HTML. Build with `python3 source/books/build_books.py ww2` and `python3 source/character-sheets/build_sheets.py ww2`. Its art was made with ChatGPT. Released Jan 1, 2027.

## Cozy

Cozy is a village setting with no combat: `books/cozy/`, `character-sheets/cozy/`, `character-creator/cozy/` (from `creator/make_creators.py`) and `modules/cozy-*`. Same engine and numbers; fights become contests, weapons are tools, armor is comforts, and nobody dies (at 0 you are worn out). No magic unless the Steward adds it. Headings are Caprasimo (OFL), text Special Elite. Art is placeholder plates (see `art-briefs/Brain-and-Brawn-Cozy-Art-Brief.md`). Unpublished: Pages excludes its PDFs and creator.

## Pirate

Pirate is a sixth setting, skinned from the Western books and the Fantasy character sheet with the Dec 19 rules. Released Jan 1, 2027. Its art was made with ChatGPT.
