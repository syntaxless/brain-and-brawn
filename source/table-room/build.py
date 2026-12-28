#!/usr/bin/env python3
"""Build the table-room prototype into one self-contained HTML file.

Fonts are taken from the character creator so there is one copy in the repo.
Usage: python3 source/table-room/build.py OUTPUT.html      (demo, sample data)
       python3 source/table-room/build.py --live FOLDER    (files to upload to the host)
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

if sys.argv[1] == "--live":
    # A folder to upload to the web host.
    out = pathlib.Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    live = (here / "live.js").read_text(encoding="utf-8")
    page = page.replace('<script>\n"use strict";', '<script>window.LIVE=true;</script>\n<script>\n"use strict";')
    page = page.replace("</body>", f"<script>\n{live}</script>\n</body>")
    (out / "index.html").write_text(page, encoding="utf-8")
    for name in ("api.php", "config.sample.php", ".htaccess"):
        (out / name).write_bytes((here / "server" / name).read_bytes())
    print(out, len(page) // 1024, "KB")
else:
    pathlib.Path(sys.argv[1]).write_text(page, encoding="utf-8")
    print(sys.argv[1], len(page) // 1024, "KB")
