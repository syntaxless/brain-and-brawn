"""Automatic "Revised <date>" stamps for every PDF built from source/.

A stamp file (JSON, committed next to the source) maps a document name to
{"hash": ..., "date": ...}. The hash covers everything that changes the PDF's pages.
Same hash: the stored date stays, so a rebuild with no edits never moves it.
Different hash: today's date. No stamp yet: the date of the last commit that touched
the files (today if they have uncommitted changes).
"""
import os, re, json, hashlib, datetime, subprocess


def fmt(d):
    mon = d.strftime('%B')
    return (mon if len(mon) <= 4 else d.strftime('%b') + '.') + f' {d.day}, {d.year}'


def art_refs(html_path):
    """art/ files an HTML page points at (relative to its folder)."""
    base = os.path.dirname(html_path)
    refs = set(re.findall(r'art/[\w./ -]+?\.(?:png|jpe?g|webp|svg)', open(html_path, encoding='utf-8').read()))
    return [os.path.join(base, r) for r in sorted(refs)]


def stamp(stamp_file, key, files, strip=None):
    """Return the Revised date for document `key`. `strip` is a regex removed from the
    first file's text before hashing (the old hand-typed `revised:` line)."""
    h = hashlib.sha256()
    existing = []
    for i, f in enumerate(sorted(set(files))):
        if not os.path.exists(f): continue
        data = open(f, 'rb').read()
        if strip and f.endswith('.md'):
            data = re.sub(strip, '', data.decode(), flags=re.M).encode()
        h.update(os.path.basename(f).encode()); h.update(data); existing.append(f)
    digest = h.hexdigest()[:16]
    try:
        st = json.load(open(stamp_file))
    except (OSError, ValueError):
        st = {}
    cur = st.get(key, {})
    if cur.get('hash') == digest and cur.get('date'):
        return cur['date']
    date, why = datetime.date.today(), 'content changed' if cur else 'new stamp'
    if not cur:
        try:
            cwd = os.path.dirname(os.path.abspath(stamp_file))
            dirty = subprocess.run(['git', 'status', '--porcelain', '-uno', '--'] + existing, capture_output=True, text=True, cwd=cwd).stdout.strip()
            out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--'] + existing, capture_output=True, text=True, cwd=cwd).stdout.strip()
            if out and not dirty:
                date = datetime.date.fromisoformat(out)
        except (OSError, ValueError):
            pass
    st[key] = {'hash': digest, 'date': fmt(date)}
    json.dump(st, open(stamp_file, 'w'), indent=1, sort_keys=True); open(stamp_file, 'a').write('\n')
    print(f'revised date for {key}: {fmt(date)} ({why})')
    return fmt(date)
