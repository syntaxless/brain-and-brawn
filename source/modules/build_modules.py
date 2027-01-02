#!/usr/bin/env python3
"""Build every module in source/modules/*/ and copy the PDFs to pdfs/.

Usage: python3 source/modules/build_modules.py [module-folder ...]
Each module folder holds one .md file (front matter + text) and an art/ folder.
"""
import os, sys, glob, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'books'))
from build_books import grayscale   # module art prints in gray
dirs = [d if os.path.isdir(d) else os.path.join(HERE, d) for d in sys.argv[1:]] or sorted(d for d in glob.glob(os.path.join(HERE, '*')) if os.path.isdir(d))
def body(path): return open(path, encoding='utf-8').read().split('\n---\n', 1)[1]
for d in dirs:
    if os.path.basename(d.rstrip('/')) == 'creator-kit-sample':   # the sample is the kit template, untouched
        tpl = os.path.join(ROOT, 'source', 'creator-kit', 'Brain-and-Brawn-Creator-Kit', 'Module-Template.md')
        if body(tpl) != body(os.path.join(d, 'sample.md')):
            sys.exit('creator-kit-sample/sample.md body differs from Module-Template.md: copy the template body over it')
    md = glob.glob(os.path.join(d, '*.md'))[0]
    before = set(glob.glob(os.path.join(d, '*.pdf')))
    subprocess.run([sys.executable, os.path.join(HERE, 'build_module.py'), md], check=True)
    for pdf in glob.glob(os.path.join(d, '*.pdf')):
        grayscale(pdf)
        dest = os.path.join(ROOT, 'pdfs', os.path.basename(pdf))
        shutil.move(pdf, dest); print('wrote', os.path.relpath(dest, ROOT))
