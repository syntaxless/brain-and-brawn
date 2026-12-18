#!/usr/bin/env python3
"""Build the Rules, Players Reference and Stewards Reference PDFs from source.

Usage:  python3 source/books/build_books.py [setting ...]
        (settings: fantasy western scifi modern victorian; default: all)

Each setting folder holds the book pages as self-contained HTML (fonts are
inlined) plus its art/. Edit the HTML, then run this. The PDFs land in pdfs/
at the repo root, which is what the website serves.

Needs: pip install pypdf playwright pillow, and a Chromium for Playwright.
Set BNB_CHROMIUM to a Chromium binary if Playwright can't find its own.
"""
import os, sys, glob, shutil, subprocess, tempfile, zlib, runpy, json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..'))
import revised  # automatic Revised dates (source/revised.py)
import typeset   # no single word alone on a last line (source/typeset.py)
NAMES = {'fantasy': 'Fantasy', 'western': 'Western', 'scifi': 'SciFi',
         'modern': 'Modern', 'victorian': 'Victorian'}
# Settings whose art is printed in grayscale (keeps the PDFs small).
GRAY = {'fantasy'}


def launch(p):
    exe = os.environ.get('BNB_CHROMIUM')
    return p.chromium.launch(**({'executable_path': exe, 'args': ['--no-sandbox']} if exe else {}))


def stewards_ref(setting, out):
    """Render ref.html to one page, shrinking the zoom until it fits."""
    import pypdf
    from playwright.sync_api import sync_playwright
    d = os.path.join(HERE, setting)
    src = open(os.path.join(d, 'pdf.py')).read().split('with sync_playwright()')[0]
    ns = {'__file__': os.path.join(d, 'pdf.py'), '__name__': 'pdfdefs'}
    exec(compile(src, 'pdf.py', 'exec'), ns)          # just the footer helpers
    typeset.install()
    with sync_playwright() as p:
        b = launch(p); pg = b.new_page()
        pg.goto('file://' + os.path.join(d, 'ref.html')); pg.wait_for_timeout(1000)
        z = pg.evaluate("parseFloat(getComputedStyle(document.body).zoom)||1")
        for _ in range(25):
            pg.evaluate(f"document.body.style.zoom='{z}'")
            pg.pdf(path=out, prefer_css_page_size=True, print_background=True, display_header_footer=True,
                   header_template='<span></span>', footer_template=ns['foot']('Stewards Reference'),
                   margin={'top': '0.5in', 'bottom': '0.62in', 'left': '0.5in', 'right': '0.5in'})
            if len(pypdf.PdfReader(out).pages) == 1: break
            z = round(z - 0.02, 3)
        b.close()


def grayscale(path):
    """Re-encode every image in the PDF as 8-bit gray, losslessly (Flate)."""
    import pypdf
    from pypdf.generic import NameObject, NumberObject
    w = pypdf.PdfWriter(clone_from=pypdf.PdfReader(path))
    seen = set()
    for page in w.pages:
        for img in page.images:
            o = img.indirect_reference.get_object() if img.indirect_reference else None
            if o is None or id(o) in seen: continue
            seen.add(id(o))
            im = img.image.convert('L')
            for k in list(o.keys()):
                if k not in ('/Type', '/Subtype'): del o[k]
            o[NameObject('/Width')] = NumberObject(im.width)
            o[NameObject('/Height')] = NumberObject(im.height)
            o[NameObject('/ColorSpace')] = NameObject('/DeviceGray')
            o[NameObject('/BitsPerComponent')] = NumberObject(8)
            o[NameObject('/Filter')] = NameObject('/FlateDecode')
            o._data = zlib.compress(im.tobytes(), 9)
    w.write(path + '.tmp'); os.replace(path + '.tmp', path)


# Settings whose footers show "Revised <date>" (their pdf.py reads BNB_REVISED).
REVISED = {'fantasy'}
DOCS = {'Rules': ('rules.html', 'cover.html'), 'Players Reference': ('qr.html',), 'Stewards Reference': ('ref.html',)}


def revised_dates(setting):
    """{'Rules': 'Dec. 18, 2026', ...}: stamped from each document's source (see source/revised.py)."""
    d = os.path.join(HERE, setting)
    out = {}
    for doc, pages in DOCS.items():
        files = [os.path.join(d, 'pdf.py'), os.path.join(HERE, '..', 'typeset.py')]
        for pg in pages:
            files += [os.path.join(d, pg)] + revised.art_refs(os.path.join(d, pg))
        out[doc] = revised.stamp(os.path.join(d, '.revised'), doc, files)
    return out


def build(setting):
    name = NAMES[setting]
    if setting in REVISED:
        os.environ['BNB_REVISED'] = json.dumps(revised_dates(setting))
    tmp = tempfile.mkdtemp(prefix='bnb-')
    env = dict(os.environ, BNB_OUT=tmp)
    # pdf.py runs in its own process: a sitecustomize shim installs the typesetting
    # pass there (and points chromium.launch() at BNB_CHROMIUM when it is set).
    shim = os.path.join(tmp, 'shim'); os.makedirs(shim)
    open(os.path.join(shim, 'sitecustomize.py'), 'w').write(
        f"import os, sys\nsys.path.insert(0, {os.path.join(HERE, '..')!r})\nimport typeset\ntypeset.install()\n"
        "from playwright.sync_api._generated import BrowserType\n_o=BrowserType.launch\n"
        "def launch(self,*a,**k):\n    if os.environ.get('BNB_CHROMIUM'):\n"
        "        k.setdefault('executable_path',os.environ['BNB_CHROMIUM']); k.setdefault('args',['--no-sandbox'])\n"
        "    return _o(self,*a,**k)\nBrowserType.launch=launch\n")
    env['PYTHONPATH'] = shim + os.pathsep + env.get('PYTHONPATH', '')
    subprocess.run([sys.executable, os.path.join(HERE, setting, 'pdf.py')], env=env, check=True)
    out = {
        'Rules': glob.glob(os.path.join(tmp, 'Brain-and-Brawn*-Rules.pdf'))[0],
        'Players-Reference': glob.glob(os.path.join(tmp, 'Brain-and-Brawn*-Players-Reference.pdf'))[0],
        'Stewards-Reference': os.path.join(tmp, 'stewards.pdf'),
    }
    stewards_ref(setting, out['Stewards-Reference'])
    for kind, f in out.items():
        if setting in GRAY: grayscale(f)
        dest = os.path.join(ROOT, 'pdfs', f'Brain-and-Brawn-{name}-{kind}.pdf')
        shutil.copyfile(f, dest); print('wrote', os.path.relpath(dest, ROOT))
    shutil.rmtree(tmp)


if __name__ == '__main__':
    for s in sys.argv[1:] or list(NAMES):
        build(s)
