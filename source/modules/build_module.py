#!/usr/bin/env python3
"""Brain & Brawn module renderer.

Usage:  python3 build_module.py my-module.md
Needs:  pip install markdown pypdf playwright && playwright install chromium
Reads the front matter and body from your .md file, and looks for art in ./art/
Writes: <Setting>-Module-<N>-<Title>.pdf next to your .md file.
        The cover date is stamped automatically (see _revised, file .revised)
        and file: (output file name); label: (footer text instead of "Module N: Title")
        and nocover: true (a short handout with no cover page).
        Flowing two-column text goes between @@cols and @@endcols.
"""
import re, sys, os, datetime, markdown, pypdf
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
try:   # in the repo: no single word alone on a last line (source/typeset.py)
    sys.path.insert(0, os.path.join(HERE, '..')); import typeset; typeset.install()
except ImportError:
    pass
SRC = os.path.abspath(sys.argv[1]); WORK = os.path.dirname(SRC)
BODY_CSS = open(os.path.join(HERE, 'body.css')).read()
COVER_CSS = open(os.path.join(HERE, 'cover.css')).read()
STYLE = ("Style: stark black-and-white ink illustration, no gray and no color, heavy crosshatching, "
         "stippling and bold solid blacks, in the gritty woodcut look of old fantasy rulebooks. "
         "White background, no text, no border.")

raw = open(SRC, encoding='utf-8').read()
fm, body_md = {}, raw
m = re.match(r'---\n(.*?)\n---\n', raw, re.S)
if m:
    for line in m.group(1).split('\n'):
        if ':' in line:
            k, v = line.split(':', 1); fm[k.strip()] = v.strip()
    body_md = raw[m.end():]
T = lambda k, d='': fm.get(k, d)

md = lambda s: markdown.markdown(s, extensions=['tables'])

def _dg(h):  # digits in bold/table headers use the typewriter face
    def fix(m):
        inner = re.sub(r'(?<![&#\w])(\d+)', r'<span class="dg">\1</span>', m.group(2)) if '<' not in m.group(2) else re.sub(r'>([^<]*)<', lambda t: '>' + re.sub(r'(\d+)', r'<span class="dg">\1</span>', t.group(1)) + '<', m.group(2))
        return m.group(1) + inner + m.group(3)
    return re.sub(r'(<(?:b|strong|th)[^>]*>)(.*?)(</(?:b|strong|th)>)', fix, h, flags=re.S)

def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def art(label, prompt, size=''):
    p = os.path.join(WORK, 'art', slug(label) + '.png')
    if os.path.exists(p):
        return f'<div class="artimg {size}"><img src="file://{p}"></div>'
    return (f'<div class="ph artslot"><span class="lb">Art: {label}</span>'
            f'<span class="pr"><b>GPT prompt:</b> {prompt} {STYLE}</span></div>')

def npc(t):
    lines = t.strip().split('\n'); head = lines[0]
    mm = re.match(r'\*\*(.*?)\.\*\*\s*(.*)', head)
    name, desc = mm.group(1), mm.group(2)
    name, title = (name.split(', ', 1) + [''])[:2]
    title = title[:1].upper() + title[1:]
    rows = ''
    for l in lines[1:]:
        l = l.strip()
        if not l.startswith('- ') or ': ' not in l: continue
        k, v = l[2:].split(': ', 1)
        v = v[:1].upper() + v[1:]; v = re.sub(r'\*(.+?)\*', r'<i>\1</i>', v)
        rows += f'<div class="r"><b>{k}</b> {v}</div>'
    return (f'<div class="npc"><div class="nh"><span class="nn">{name}</span><span class="nt">{title}</span></div>'
            f'<div class="nd">{md(desc)[3:-4]}</div>{rows}</div>')

pat = re.compile(r':::(read|steward|npc)(?: ([^\n]*))?\n(.*?)\n:::|\[\[ART\|(.*?)\|(.*?)(?:\|(sm|xs|xxs))?\]\]', re.S)
def render(src):
    out = []; pos = 0; npcs = []
    def flush():
        if npcs: out.append('<div class="npcs">' + ''.join(npcs) + '</div>'); npcs.clear()
    def plain(t):
        t = t.strip()
        if t: flush(); out.append(md(t))
    for m in pat.finditer(src):
        pre = src[pos:m.start()]
        if not (m.group(1) == 'npc' and not pre.strip()): plain(pre)
        pos = m.end()
        if m.group(1) == 'npc': npcs.append(npc(m.group(3))); continue
        flush()
        if m.group(1) == 'read':
            out.append('<div class="read"><div class="lab">Read aloud</div>' + md(m.group(3)) + '</div>')
        elif m.group(1) == 'steward':
            lab = 'Steward Notes: ' + m.group(2) if m.group(2) else 'For the Steward'
            out.append('<div class="stew"><div class="lab">' + lab + '</div>' + md(m.group(3)) + '</div>')
        else:
            out.append(art(m.group(4), m.group(5), m.group(6) or ''))
    plain(src[pos:]); flush()
    return '\n'.join(out)

two = re.compile(r'@@two\n(.*?)\n@@\|\n(.*?)\n@@end\n', re.S)
def withtwo(src):
    parts = []; p0 = 0
    for m in two.finditer(src):
        parts.append(render(src[p0:m.start()]))
        parts.append('<div class="two"><div>' + render(m.group(1)) + '</div><div>' + render(m.group(2)) + '</div></div>')
        p0 = m.end()
    parts.append(render(src[p0:]))
    return '\n'.join(parts)

colsre = re.compile(r'@@cols\n(.*?)\n@@endcols\n', re.S)   # flowing two-column text
def withcols(src):
    parts = []; p0 = 0
    for m in colsre.finditer(src):
        parts.append(withtwo(src[p0:m.start()]))
        parts.append('<div class="cols" style="break-inside:avoid">' + render(m.group(1)) + '</div>')
        p0 = m.end()
    parts.append(withtwo(src[p0:]))
    return '\n'.join(parts)

body = _dg(withcols(body_md))
open(os.path.join(WORK, '_body.html'), 'w').write(f'<!doctype html><meta charset=utf-8><style>{BODY_CSS}</style>{body}')

def _fmt(d):
    mon = d.strftime('%B')
    return (mon if len(mon) <= 4 else d.strftime('%b') + '.') + f' {d.day}, {d.year}'

def _revised():
    """Cover date, stamped automatically. A hash of everything that changes the PDF (this module's
    text with the old `revised:` line removed, its art, the shared CSS and typeset.py) is kept in
    <module>/.revised. Same hash: keep the stored date. Different hash: today. No stamp yet:
    the date of the last commit that touched the module (today if it has uncommitted changes)."""
    import hashlib, json, subprocess
    h = hashlib.sha256()
    h.update(re.sub(r'^revised:.*\n', '', raw, flags=re.M).encode())
    files = [os.path.join(HERE, n) for n in ('body.css', 'cover.css', os.path.join('..', 'typeset.py'))]
    for dp, _, fns in os.walk(os.path.join(WORK, 'art')):
        files += [os.path.join(dp, f) for f in fns]
    for f in sorted(files):
        if os.path.exists(f):
            h.update(os.path.relpath(f, HERE).encode()); h.update(open(f, 'rb').read())
    digest = h.hexdigest()[:16]
    stamp = os.path.join(WORK, '.revised')
    try:
        st = json.load(open(stamp))
    except (OSError, ValueError):
        st = {}
    if st.get('hash') == digest and st.get('date'):
        return st['date']
    today = datetime.date.today()
    date = today
    if not st:
        try:
            dirty = subprocess.run(['git', 'status', '--porcelain', '-uno', '--', WORK], capture_output=True, text=True, cwd=WORK).stdout.strip()
            out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', WORK, ':(exclude)*.pdf'], capture_output=True, text=True, cwd=WORK).stdout.strip()
            if out and not dirty:
                date = datetime.date.fromisoformat(out)
        except (OSError, ValueError):
            pass
    json.dump({'hash': digest, 'date': _fmt(date)}, open(stamp, 'w')); open(stamp, 'a').write('\n')
    print(f'revised date: {_fmt(date)} (content changed)' if st else f'revised date: {_fmt(date)} (new stamp)')
    return _fmt(date)

if T('revised'):
    print('note: front-matter "revised:" is ignored now; the date is stamped automatically (.revised)')
UPD = _revised()
title = T('title', 'Untitled Module'); setting = T('setting', 'Fantasy'); num = T('module', '1')
cover_art = T('cover', 'art/cover.png')
cover_art_abs = os.path.join(WORK, cover_art)
art_html = (f'<div class="ph art cva"><img src="file://{cover_art_abs}"></div>' if os.path.exists(cover_art_abs)
            else f'<div class="cva" style="padding:20pt;display:flex"><span>Art: Cover (2250 x 2250 px, art/cover.png)</span><span style="text-transform:none;letter-spacing:0;font:400 8pt/1.4 \'Special Elite\';margin-top:8pt;max-width:75%">GPT prompt: {T("coverprompt")} {STYLE} Exact size 2250 x 2250 px, square.</span></div>')
cover = (f'<div class="cv"><div style="display:flex;justify-content:space-between;align-items:baseline;margin:0 0 8pt;'
         f"font:400 14pt 'Special Elite',monospace;letter-spacing:.02em;white-space:nowrap;color:#fff\">"
         f'<span style="flex:1;text-align:left">Brain &amp; Brawn</span>'
         f'<span style="flex:1;text-align:center">{setting} &middot; Module <span class="dg">{num}</span></span>'
         f'<span style="flex:1;text-align:right">{T("tier", "New Players")}</span></div>'
         f'<div class="cvt"><span>{title.lower()}</span></div>{art_html}'
         f'<div class="cvu" style="margin:0;color:#fff;font-size:14pt;letter-spacing:.02em;white-space:nowrap">{T("tagline")}</div>'
         f'<div class="cvu" style="margin-top:26pt;font-size:11.5pt;color:#ccc">Revised {UPD}</div>'
         f'<div class="cvf dg" style="margin-top:34pt">{T("credit")}</div></div>')
FITJS = "<script>document.fonts.ready.then(function(){var t=document.querySelector('.cvt'),s=t.querySelector('span'),f=56,max=t.clientWidth-2*54*1.3333;while(s.getBoundingClientRect().width>max&&f>24){f-=1;t.style.fontSize=f+'pt'}})</script>"
open(os.path.join(WORK, '_cover.html'), 'w').write(f'<!doctype html><meta charset=utf-8><style>{COVER_CSS}.cvt{{padding-left:54pt!important;padding-right:54pt!important}}</style>{cover}' + FITJS)

fell = re.search(r"@font-face\{[^}]*IM Fell English SC[^}]*\}", BODY_CSS).group(0)
foot = (f'<style>{fell}</style><div style="width:100%;box-sizing:border-box;padding:0 0.5in;font:11px \'IM Fell English SC\';'
        f'letter-spacing:.06em;color:#444;display:flex;justify-content:space-between"><span class="pageNumber"></span>'
        f'<span>Brain &amp; Brawn &nbsp;|&nbsp; {T("label") or f"Module {num}: {title}"} &nbsp; {T("credit")}</span></div>')
out_name = T('file') or f'Brain-and-Brawn-{setting}-Module-{num}-{slug(title).title().replace(" ", "")}.pdf'.replace('--', '-')
out_path = os.path.join(WORK, out_name)
with sync_playwright() as p:
    exe = os.environ.get('BNB_CHROMIUM')
    b = p.chromium.launch(**({'executable_path': exe, 'args': ['--no-sandbox']} if exe else {}))
    pg = b.new_page(); pg.goto('file://' + os.path.join(WORK, '_body.html')); pg.wait_for_timeout(800)
    pg.pdf(path=os.path.join(WORK, '_body.pdf'), prefer_css_page_size=True, print_background=True,
           display_header_footer=True, header_template='<span></span>', footer_template=foot,
           margin={'top': '0.5in', 'bottom': '0.62in', 'left': '0.5in', 'right': '0.5in'})
    pg = b.new_page(); pg.goto('file://' + os.path.join(WORK, '_cover.html')); pg.wait_for_timeout(800)
    pg.pdf(path=os.path.join(WORK, '_cover.pdf'), width='8.5in', height='11in', print_background=True,
           margin={'top': '0', 'bottom': '0', 'left': '0', 'right': '0'})
    b.close()
w = pypdf.PdfWriter()
for n in (('_body.pdf',) if T('nocover') else ('_cover.pdf', '_body.pdf')):
    for x in pypdf.PdfReader(os.path.join(WORK, n)).pages: w.add_page(x)
w.write(out_path)
for n in ('_cover.pdf', '_body.pdf', '_body.html', '_cover.html'):
    try: os.remove(os.path.join(WORK, n))
    except OSError: pass
print(out_path, len(w.pages), 'pages')
