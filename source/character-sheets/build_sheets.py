#!/usr/bin/env python3
"""Build the Character Sheet PDF(s) from source.

Usage:  python3 source/character-sheets/build_sheets.py [setting ...]   (default: all six)

<setting>/sheet.html is the self-contained two-page sheet (fonts inlined): page 1 the
sheet, page 2 the quick reference. Edit the text right in the HTML, then run this.
The footer "Revised <date>" is added here, not typed in the HTML: source/revised.py hashes
sheet.html and keeps <setting>/.revised (commit it with the PDF).
The PDF lands in pdfs/, which is what the website serves. Set BNB_CHROMIUM if
Playwright can't find its own Chromium.
"""
import os, re, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..'))
import typeset, revised
NAMES = {'fantasy': 'Fantasy', 'western': 'Western', 'scifi': 'SciFi', 'modern': 'Modern', 'victorian': 'Victorian', 'ww2': 'WW2', 'pirate': 'Pirate', 'samurai': 'Samurai'}


def build(setting):
    from playwright.sync_api import sync_playwright
    exe = os.environ.get('BNB_CHROMIUM')
    out = os.path.join(ROOT, 'pdfs', f'Brain-and-Brawn-{NAMES[setting]}-Character-Sheet.pdf')
    src = os.path.join(HERE, setting, 'sheet.html')
    date = revised.stamp(os.path.join(HERE, setting, '.revised'), 'Character Sheet', [src])
    html = open(src, encoding='utf-8').read()
    html, n = re.subn(r'(Character Sheet|Quick Reference)(\s+)(©2026)', lambda m: f'{m.group(1)}  |  Revised {date}{m.group(2)}{m.group(3)}', html)
    assert n == 2, f'{setting}: expected 2 footer lines, found {n}'
    tmp = tempfile.NamedTemporaryFile('w', suffix='.html', delete=False, encoding='utf-8'); tmp.write(html); tmp.close()
    typeset.install()
    with sync_playwright() as p:
        b = p.chromium.launch(**({'executable_path': exe, 'args': ['--no-sandbox']} if exe else {}))
        pg = b.new_page(viewport={'width': 1700, 'height': 1100})
        pg.goto('file://' + tmp.name); pg.wait_for_timeout(1500)
        pg.pdf(path=out, width='8.5in', height='11in', print_background=True, prefer_css_page_size=True)
        b.close()
    os.unlink(tmp.name)
    print('wrote', out)


if __name__ == '__main__':
    for s in (sys.argv[1:] or list(NAMES)):
        build(s)
