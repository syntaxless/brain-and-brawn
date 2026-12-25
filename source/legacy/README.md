# Legacy build workspace

Imported Dec 13, 2026 from the build archive on the author's drive
(`_Build-Source/BrainAndBrawn-build-source.tgz`), so nothing lives only on one machine.

- `rules-xml/`: the old Rules and Players Reference exports. The books were generated
  from these by `workspace/docs*/build.py` + `conv.py`. **They are no longer the source**:
  the generated HTML in `source/books/` is, and it has edits (boon Costs, Fantasy art and layout)
  the XML does not.
- `workspace/`: every script from that archive. Paths are hard-coded to `/home/claude/bnb`.
  Still the only source for:
  - the character creator (`character-creator/`): `app/template.html` + `app/build_char*.py`, `build_app*.py`
  - the creator kit sample module (`pdfs/Brain-and-Brawn-Creator-Kit-Sample-Module.pdf`): `kit/`, `module/`

  These have not been re-verified against the published files. The published files in
  the repo are authoritative until each pipeline is moved into `source/` and checked.
- Builds of the Fantasy Rules and Players Reference made after Dec 11 used scripts that were
  never saved here. Their output is preserved as the HTML in `source/books/fantasy/`.

- Fantasy character sheet: the published PDF was rendered from `workspace/final-print.html` (Chromium print of the `export7.py` output); re-rendering it reproduced the PDF with identical text and pixels. That HTML, fonts inlined, is now the source in `source/character-sheets/fantasy/sheet.html`. The generator scripts (`wire7*`, `wire8`, `gen7`) are older than it and don't reproduce its text, so don't use them for Fantasy.

- Western, Sci-Fi, Modern and Victorian character sheets (Dec 23, 2026): same recipe as Fantasy. The published PDFs were rendered from `workspace/final-print-w.html`, `-s`, `-modern`, `-victorian`; with fonts inlined those are now `source/character-sheets/<setting>/sheet.html`. Their text is unchanged (the rebuild only re-wraps a few lines through `typeset.py`) and they still carry the pre-Dec 19 rules; the generator scripts are not needed.
