#!/usr/bin/env python3
"""Build the table-room prototype into one self-contained HTML file.

Fonts are taken from the character creator so there is one copy in the repo.
Usage: python3 source/table-room/build.py OUTPUT.html
"""
import json, pathlib, re, sys

here = pathlib.Path(__file__).resolve().parent
creator = (here.parent.parent / "character-creator/index.html").read_text(encoding="utf-8")
fonts = json.loads(re.search(r"var FONTS=(\{.*?\});", creator, re.S).group(1))
faces = {"Trade Winds": "ts", "IM Fell English SC": "fell", "Special Elite": "elite"}
css = "".join(
    f"@font-face{{font-family:'{name}';src:url(data:font/woff2;base64,{fonts[key]}) format('woff2');font-display:swap}}\n"
    for name, key in faces.items())
page = (here / "table.html").read_text(encoding="utf-8").replace("/*FONTS*/", css)
pathlib.Path(sys.argv[1]).write_text(page, encoding="utf-8")
print(sys.argv[1], len(page) // 1024, "KB")
