# Brain & Brawn Creator Kit

Everything you need to write a Brain & Brawn module or supplement that looks and plays like the official ones. You do not have to use any of it, but it is here so you can.

## What is in the kit

| File | What it is |
| --- | --- |
| `Module-Template.md` | A complete sample module with every piece in place. Copy it and replace the text. |
| `Pieces/` | One small file per reusable piece (read-aloud box, Steward box, NPC card, area page, tables). Copy only what you need. |
| `Style-Guide.md` | The rules the official modules follow: voice, numbers, layout, art. |
| `Module-Cover-Standard.md` | How the cover is laid out and what each slot means. |
| `Art-Brief-Template.md` | A fill-in prompt for the black-and-white ink art. |
| `render/` | An optional script that turns your Markdown file into a print-ready PDF in the official look. |

## Two ways to use it

1. **Write in anything you like.** Use the pieces and the style guide as a pattern in Word, Docs, Affinity, InDesign, or whatever you already use. The layout is just boxes, tables, and short lists.
2. **Write in Markdown and render a PDF.** Copy `Module-Template.md`, edit it, and run the renderer. It gives you the same fonts, boxes, cover, and page numbers as the official modules.

## Rendering a PDF

You need Python 3 and a few packages:

```
pip install markdown pypdf playwright
playwright install chromium
```

Put your module file, and an `art/` folder next to it, in one folder. Then run:

```
python3 render/build_module.py my-module.md
```

The PDF is written next to your file. If a piece of art is missing, the page shows a labelled placeholder with the art brief, so you can see what is still needed.

Art files are looked up by label: the banner `[[ART|The Sunken Chapel|...]]` loads `art/the-sunken-chapel.png`. The cover art comes from the `cover:` line at the top of your file.

## The module file format

Your file starts with a small header (see `Pieces/01-cover.md`), then normal Markdown, plus a few extras:

| You write | You get |
| --- | --- |
| `:::read` ... `:::` | A grey Read Aloud box |
| `:::steward` ... `:::` | A Steward notes box (add a name after `steward` to title it) |
| `:::npc` ... `:::` | An NPC card; cards sit in two columns |
| `@@two` ... `@@\|` ... `@@end` | Two columns |
| `[[ART\|Label\|brief]]` | An art banner (or a placeholder with the brief) |
| `<div style="break-before:page"></div>` | Start a new page |

## Using the Brain & Brawn name

Please say clearly that your work is unofficial, and credit Brain & Brawn (BrainAndBrawnRPG.com) as the game. Do not copy official modules or art. The kit itself is yours to use for making supplements.
