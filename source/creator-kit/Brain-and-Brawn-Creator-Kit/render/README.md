# Renderer

`build_module.py` turns a Brain & Brawn module in Markdown into a PDF.

```
pip install markdown pypdf playwright
playwright install chromium
python3 build_module.py ../my-module.md
```

`body.css` and `cover.css` hold the fonts and styles. The fonts are embedded, so nothing else is needed.
Edit them if you want to adapt the look for your own supplement.
