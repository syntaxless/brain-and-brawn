#!/usr/bin/env python3
"""Build the table-room prototype into one self-contained HTML file.

Fonts are taken from the character creator so there is one copy in the repo.
Usage: python3 source/table-room/build.py OUTPUT.html      (demo, sample data)
       python3 source/table-room/build.py --live FOLDER    (files to upload to the host)
       python3 source/table-room/build.py --kit FOLDER     (setup guide plus upload zip)
"""
import json, pathlib, re, sys, tempfile, zipfile

here = pathlib.Path(__file__).resolve().parent
creator = (here.parent.parent / "character-creator/index.html").read_text(encoding="utf-8")
fonts = json.loads(re.search(r"var FONTS=(\{.*?\});", creator, re.S).group(1))
faces = {"Trade Winds": "ts", "IM Fell English SC": "fell", "Special Elite": "elite"}
css = "".join(
    f"@font-face{{font-family:'{name}';src:url(data:font/woff2;base64,{fonts[key]}) format('woff2');font-display:swap}}\n"
    for name, key in faces.items())
page = (here / "table.html").read_text(encoding="utf-8").replace("/*FONTS*/", css)

style = (here / "server/setup.css").read_text(encoding="utf-8")

def live_folder(out):
    """Everything that goes on the web host."""
    out.mkdir(parents=True, exist_ok=True)
    live = (here / "live.js").read_text(encoding="utf-8")
    html = page.replace('<script>\n"use strict";', '<script>window.LIVE=true;</script>\n<script>\n"use strict";')
    html = html.replace("</body>", f"<script>\n{live}</script>\n</body>")
    (out / "index.html").write_text(html, encoding="utf-8")
    for name in ("api.php", "lib.php", "setup.php"):
        (out / name).write_bytes((here / "server" / name).read_bytes())
    (out / "setup.css").write_text(css + style, encoding="utf-8")
    print(out, len(html) // 1024, "KB")

def kit(folder):
    """The two files a person needs: the guide, and the zip to upload."""
    folder.mkdir(parents=True, exist_ok=True)
    guide = (here / "guide.html").read_text(encoding="utf-8")
    (folder / "START-HERE.html").write_text(guide.replace("/*FONTS*/", css).replace("/*STYLE*/", style), encoding="utf-8")
    with tempfile.TemporaryDirectory() as tmp:
        live_folder(pathlib.Path(tmp))
        with zipfile.ZipFile(folder / "table-room-upload.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for f in sorted(pathlib.Path(tmp).iterdir()):
                z.write(f, f.name)

if sys.argv[1] == "--live":
    live_folder(pathlib.Path(sys.argv[2]))
elif sys.argv[1] == "--kit":
    kit(pathlib.Path(sys.argv[2]))
else:
    pathlib.Path(sys.argv[1]).write_text(page, encoding="utf-8")
    print(sys.argv[1], len(page) // 1024, "KB")
