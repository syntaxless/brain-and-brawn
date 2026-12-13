"""No single word alone on the last line of a paragraph, bullet or table cell.

Every PDF build runs this right before Chromium prints a page (books, Stewards
Reference, covers and modules). It lays the page out at the printed width and,
for each block of body text whose last line holds one word, tries in order:
  1. letting Chromium rewrap the block (text-wrap: pretty, then balance);
  2. gluing the last two words (a no-break space; after a hyphen or dash, a word
     joiner too), tightening the letters by at most 0.03em if the pair almost fits;
     a table's columns are pinned first so they don't reshuffle;
  3. in a table, letting the columns share out the width again with the pair glued.
A change is kept only if it leaves fewer one-word lines, breaks no extra words at a
hyphen, adds no line and makes no box wider or taller, so nothing else on the page
moves and page counts hold. Headings and table headers may stack (the author's call).
Anything it can't fix is printed as "STILL ALONE" so the build log shows it.

Use:  import typeset; typeset.install()   # before any page.pdf() call
"""
import os, re

# Page width and side margins in CSS px (96 per inch).
_IN = {'in': 96, 'px': 1, 'pt': 96 / 72, 'cm': 96 / 2.54, 'mm': 96 / 25.4}


def _px(v, default):
    if v is None: return default
    m = re.match(r'\s*([\d.]+)\s*([a-z]*)', str(v))
    return float(m.group(1)) * _IN.get(m.group(2) or 'px', 1) if m else default


JS = r"""() => {
const BLOCKISH = new Set(['block','list-item','table-cell','table-caption','inline-block','flow-root','flex','grid','inline-flex','inline-grid']);
const cs = e => getComputedStyle(e);
// The box a text node wraps inside: its nearest block, or a flex/grid item.
function host(n) {
  let e = n.parentElement;
  while (e && e !== document.body) {
    const p = e.parentElement, pd = p ? cs(p).display : '';
    if (BLOCKISH.has(cs(e).display) || /flex|grid/.test(pd)) return e;
    e = p;
  }
  return e;
}
function visible(e) { for (; e; e = e.parentElement) { const s = cs(e); if (s.display === 'none' || s.visibility === 'hidden') return false; } return true; }
// Collect text per host, splitting at <br>.
function segments() {
  const groups = new Map();
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT);
  let n;
  while ((n = tw.nextNode())) {
    if (n.nodeType === 1) {
      if (n.tagName === 'BR') { const h = host(n.firstChild || n) || n.parentElement; const g = groups.get(h); if (g) g.push(null); }
      continue;
    }
    if (!n.data.trim() || /^(SCRIPT|STYLE)$/.test(n.parentElement.tagName) || !visible(n.parentElement)) continue;
    if (cs(n.parentElement).whiteSpace.startsWith('nowrap') || cs(n.parentElement).whiteSpace === 'pre') continue;
    const h = host(n); if (!h) continue;
    if (!groups.has(h)) groups.set(h, []);
    groups.get(h).push(n);
  }
  const segs = [];
  for (const [h, list] of groups) {
    let cur = [];
    for (const x of list) { if (x === null) { if (cur.length) segs.push([h, cur]); cur = []; } else cur.push(x); }
    if (cur.length) segs.push([h, cur]);
  }
  return segs;
}
function rects(node, a, b) { const r = document.createRange(); r.setStart(node, a); r.setEnd(node, b); return [...r.getClientRects()].filter(x => x.width > 0.5 && x.height > 0.5); }
// Every character of a segment with its position, in reading order.
function chars(nodes) {
  const out = [];
  for (const nd of nodes) for (let i = 0; i < nd.data.length; i++) {
    const c = nd.data[i];
    if (/\s/.test(c) && c !== '\u00a0') { out.push({nd, i, c, ws: true}); continue; }
    const r = rects(nd, i, i + 1)[0];
    if (r) out.push({nd, i, c, ws: false, top: r.top, bot: r.bottom});
  }
  return out;
}
function label(h) { let s = h.tagName.toLowerCase(); if (h.className && typeof h.className === 'string') s += '.' + h.className.trim().split(/\s+/)[0]; return s; }
// Gluing two words widens a cell's minimum width, and an auto-layout table would then
// reshuffle its columns, grow, and push pages around. So before gluing inside a table,
// pin its columns at the widths they have now; a pair that can't fit its cell is left alone.
function freeze(t) {
  if (!t || t.dataset.typesetFrozen || !t.rows.length) return;
  let row = null, n = 0;
  for (const r of t.rows) { const cells = [...r.cells]; if (cells.some(c => c.colSpan > 1)) continue; if (cells.length > n) { n = cells.length; row = r; } }
  if (!row) return;
  const probe = document.createElement('div'); probe.style.cssText = 'width:100px;height:0;position:absolute';
  t.parentElement.appendChild(probe); const k = probe.getBoundingClientRect().width / 100; probe.remove();
  const px = [...row.cells].map(c => c.getBoundingClientRect().width / k);
  const cg = document.createElement('colgroup');
  for (const w of px) { const c = document.createElement('col'); c.style.width = w + 'px'; cg.appendChild(c); }
  for (const old of t.querySelectorAll(':scope > colgroup')) old.remove();
  t.insertBefore(cg, t.firstChild);
  t.style.width = t.getBoundingClientRect().width / k + 'px';
  t.style.tableLayout = 'fixed';
  t.dataset.typesetFrozen = '1';
}
// Glue every space between the last two words.
function glue(cs_, idx) {
  for (let k = idx - 1; k >= 0 && cs_[k].ws; k--) { const {nd, i} = cs_[k]; nd.data = nd.data.slice(0, i) + '\u00a0' + nd.data.slice(i + 1); }
}
// Undo a table's pinned columns, apply change(), and keep the result only if the table
// is no wider and no taller than before (so nothing else on the page moves).
function rebalance(t, change, accept) {
  const box = t.getBoundingClientRect();
  const texts = []; const tw = document.createTreeWalker(t, NodeFilter.SHOW_TEXT); let n; while ((n = tw.nextNode())) texts.push([n, n.data]);
  const style = t.getAttribute('style'), cg = t.querySelector(':scope > colgroup'), frozen = t.dataset.typesetFrozen;
  if (frozen) { if (cg) cg.remove(); t.style.width = ''; t.style.tableLayout = ''; delete t.dataset.typesetFrozen; }
  change();
  const now = t.getBoundingClientRect();
  if (now.width <= box.width + 0.5 && now.height <= box.height + 0.5 && accept()) return true;
  for (const [nd, d] of texts) nd.data = d;
  if (frozen) { if (cg) t.insertBefore(cg, t.firstChild); style === null ? t.removeAttribute('style') : t.setAttribute('style', style); t.dataset.typesetFrozen = frozen; }
  return false;
}
// Lay out one block of text: its characters, its lines, and which lines hold one word.
function measure(nodes) {
  const cs_ = chars(nodes), vis = cs_.filter(c => !c.ws);
  const lines = vis.length ? [[vis[0]]] : [];
  for (let k = 1; k < vis.length; k++) {
    const p = vis[k - 1], c = vis[k];   // a character starts a new line when it sits below the previous one
    if (c.top >= p.bot - 0.3 * (p.bot - p.top)) lines.push([c]); else lines[lines.length - 1].push(c);
  }
  // A line holds one word if no space (or no-break space) separates its characters and it
  // has a letter or digit; a lone bullet or dash doesn't count.
  const lone = l => { const a = cs_.indexOf(l[0]), b = cs_.indexOf(l[l.length - 1]);
    return !cs_.slice(a, b + 1).some(c => c.ws || c.c === '\u00a0') && /[\p{L}\p{N}]/u.test(l.map(c => c.c).join('')); };
  const single = lines.length > 1 ? lines.filter(lone).length : 0;
  // Lines that end inside a word (after a hyphen or dash).
  const split = lines.slice(0, -1).filter(l => { const b = cs_.indexOf(l[l.length - 1]); return b + 1 < cs_.length && !cs_[b + 1].ws; }).length;
  const lastLone = lines.length > 1 && lone(lines[lines.length - 1]);
  return {cs_, lines, single, lastLone, split};
}
function check(fix) {
  const report = [];
  for (const [h, nodes] of segments()) {
    // Headings and table headers may stack (the author's call); the rule is for body text.
    if (h.closest('h1,h2,h3,h4,h5,h6,th,caption,thead')) continue;
    const m = measure(nodes);
    if (!m.lastLone) continue;
    const {cs_, lines} = m, last = lines[lines.length - 1], first = last[0];
    const idx = cs_.indexOf(first), end = cs_.indexOf(last[last.length - 1]);
    const word = last.map(c => c.c).join(''), prev = cs_[idx - 1];
    const before = cs_.slice(0, idx).map(c => c.ws ? ' ' : c.c).join('').trim().slice(-30);
    // A short table label ("Heavy ranged", "3 each") that can't fit its column on one line
    // stacks like a heading; only longer cell text counts as body text when it can't be fixed.
    const short = !!h.closest('td') && cs_.filter((c, q) => !c.ws && (q === 0 || cs_[q - 1].ws)).length <= 3;
    report.push(label(h) + ': "' + before + ' / ' + word + '"' + (short ? ' [label]' : ''));
    if (!fix || !prev || h.dataset.typesetStuck) continue;
    // A change is kept only if the last line gets a second word and no other line is left
    // holding a single word that wasn't before.
    const better = () => { const n = measure(nodes); return !n.lastLone && n.single < m.single && n.split <= m.split && n.lines.length <= lines.length; };
    const saved = nodes.map(n => [n, n.data]), restore = () => { for (const [n, d] of saved) n.data = d; };
    // 1. Let Chromium rewrap the block ('pretty', then 'balance'). This only moves line
    //    breaks, never the block's width, so tables and columns keep their shape.
    const style = h.getAttribute('style');
    let done = false;
    for (const w of ['pretty', 'balance']) {
      if (cs(h).textWrapStyle === w) continue;
      h.style.textWrap = w;
      if (better()) { report[report.length - 1] += ' (rewrapped: ' + w + ')'; done = true; break; }
      style === null ? h.removeAttribute('style') : h.setAttribute('style', style);
    }
    if (done) continue;
    // 2. Glue the last two words together (no-break space; after a hyphen or dash, a word joiner).
    const join = () => {
      if (prev.ws) return glue(cs_, idx);
      // The line broke inside a word, after a hyphen or dash: forbid that break, and glue the
      // whole word to the one before it so it doesn't just move down alone.
      let k = idx - 1; while (k >= 0 && !cs_[k].ws) k--;
      first.nd.data = first.nd.data.slice(0, first.i) + '\u2060' + first.nd.data.slice(first.i);
      if (k >= 0) glue(cs_, k + 1);
    };
    const table = h.closest('table');
    // In a table, pin the columns first so the glued pair can't reshuffle them.
    let cg = null; const tstyle = table && table.getAttribute('style'), wasFrozen = table && table.dataset.typesetFrozen;
    if (table && !wasFrozen) { freeze(table); cg = table.querySelector(':scope > colgroup'); }
    join();
    // If the pair is a little too wide, tighten the letters a touch (as the old short-line
    // pass did), never more than 0.03em.
    let ok = false;
    for (const ls of [null, -0.015, -0.03]) {
      if (ls !== null) h.style.letterSpacing = ls + 'em';
      if (better() && !overflows(h)) { ok = true; report[report.length - 1] += ls === null ? ' (glued)' : ' (glued, letter-spacing ' + ls + 'em)'; break; }
    }
    if (ok) continue;
    style === null ? h.removeAttribute('style') : h.setAttribute('style', style);
    restore();
    if (table && !wasFrozen && cg) { cg.remove(); tstyle === null ? table.removeAttribute('style') : table.setAttribute('style', tstyle); delete table.dataset.typesetFrozen; }
    // 3. In a table, let the browser share the width out again with the pair glued; keep it
    //    only if the table ends up no wider and no taller (so nothing else on the page moves).
    if (table && rebalance(table, join, better)) { report[report.length - 1] += ' (columns rebalanced)'; continue; }
    report[report.length - 1] += ' (no fix found)'; h.dataset.typesetStuck = '1';
  }
  return report;
}
// Does text stick out of this block's box?
function overflows(h) {
  const r = h.getBoundingClientRect(), st = cs(h), z = h.offsetWidth ? r.width / h.offsetWidth : 1;
  const right = r.right - (parseFloat(st.paddingRight) + parseFloat(st.borderRightWidth)) * z + 0.5;
  const range = document.createRange(); range.selectNodeContents(h);
  return [...range.getClientRects()].some(x => x.right > right);
}
return (async () => {
  await document.fonts.ready;
  const fixed = [];
  for (let pass = 0; pass < 8; pass++) { const r = check(true).filter(x => !fixed.includes(x)); if (!r.length) break; fixed.push(...r); }
  const left = check(false);
  return {fixed, left: left.filter(x => !x.endsWith('[label]')), labels: left.filter(x => x.endsWith('[label]'))};
})();
}"""


def fix(page, width_px):
    """Lay the page out at the printed width and fix lone last words (see above)."""
    vp = page.viewport_size
    page.emulate_media(media='print')
    page.set_viewport_size({'width': round(width_px), 'height': (vp or {}).get('height', 1000)})
    page.wait_for_timeout(100)
    r = page.evaluate(JS)
    found = {re.sub(r' \(.*\)$', '', x) for x in r['fixed']}
    print(f'  typeset: {len(found)} lone last word(s) found, {len(r["left"])} left')
    if os.environ.get('BNB_TYPESET_VERBOSE'):
        for s in r['fixed']: print('  typeset:', s)
    for s in r['left']: print('  typeset: STILL ALONE', s)
    for s in r['labels']: print('  typeset: stacked table label, left as is:', s)
    return r


def install():
    """Run fix() before every Playwright page.pdf() in this process."""
    from playwright.sync_api._generated import Page
    if getattr(Page.pdf, '_typeset', False): return
    orig = Page.pdf

    def pdf(self, *a, **k):
        w = _px(k.get('width'), 816)
        m = k.get('margin') or {}
        if k.get('prefer_css_page_size'):
            # All our @page rules are letter size; read the side margins from the page's own CSS.
            css = self.evaluate("""() => { for (const s of document.styleSheets) { try { for (const r of s.cssRules)
                if (r.type === CSSRule.PAGE_RULE) return [r.style.width || r.style.size, r.style.marginLeft, r.style.marginRight]; } catch (e) {} } return null }""")
            if css:
                size = (css[0] or '').split()
                w = _px(size[0] if size else None, w)
                m = {'left': css[1] or m.get('left'), 'right': css[2] or m.get('right')}
        width = w - _px(m.get('left'), 0) - _px(m.get('right'), 0)
        fix(self, width)
        return orig(self, *a, **k)
    pdf._typeset = True
    Page.pdf = pdf
