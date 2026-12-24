#!/usr/bin/env python3
"""Build the Character Sheet PDF(s) from source.

Usage:  python3 source/character-sheets/build_sheets.py [setting ...]   (fantasy, pirate)

<setting>/sheet.html is the self-contained two-page sheet (fonts inlined): page 1 the
sheet, page 2 the quick reference. Edit the text right in the HTML, then run this.
The PDF lands in pdfs/, which is what the website serves. Set BNB_CHROMIUM if
Playwright can't find its own Chromium.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..'))
import typeset
NAMES = {'fantasy': 'Fantasy', 'pirate': 'Pirate'}


def build(setting):
    from playwright.sync_api import sync_playwright
    exe = os.environ.get('BNB_CHROMIUM')
    out = os.path.join(ROOT, 'pdfs', f'Brain-and-Brawn-{NAMES[setting]}-Character-Sheet.pdf')
    typeset.install()
    with sync_playwright() as p:
        b = p.chromium.launch(**({'executable_path': exe, 'args': ['--no-sandbox']} if exe else {}))
        pg = b.new_page(viewport={'width': 1700, 'height': 1100})
        pg.goto('file://' + os.path.join(HERE, setting, 'sheet.html')); pg.wait_for_timeout(1500)
        pg.pdf(path=out, width='8.5in', height='11in', print_background=True, prefer_css_page_size=True)
        b.close()
    print('wrote', out)


if __name__ == '__main__':
    for s in (sys.argv[1:] or list(NAMES)):
        build(s)
