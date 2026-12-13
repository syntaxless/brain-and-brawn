"""Boon Cost: each boon costs what it is worth to use, buy or find.

Power ruler: one "standard die" = 1d6 to one target for one turn, the same as a
standard weapon, a standard focus or one healing supply. A boon's Cost is how
many of those it is worth:
  1  one standard die or less, or a small utility (a light, a lock, a jump)
  2  takes a foe out of play with a save, lasts an hour, or blunts a whole turn
  3  ends the fight for a foe with no roll
Use: a one-shot or source book costs the boon's Cost in that stat.
Price: one-shot 50 x Cost, charged device 200 x Cost, book 100 x total Cost
(at Cost 1 these are the old flat prices, so nothing else in the economy moves).

Run after build.py / build_ref.py in a docs dir:  python3 ../boon_cost.py
"""
import re, os, sys

COST = {'Bolt':1,'Mend':1,'Calm':1,'Shove':1,'Dread':1,'Unlock':1,'Leap':1,
        'Hush':1,'Glow':1,'Whisper':1,
        'Tangle':2,'Veil':2,'Surge':2,'Ironhide':2,
        'Sleep':3}

def sub(t, a, b, n=1, regex=False):
    c = len(re.findall(a, t)) if regex else t.count(a)
    assert c == n, (a, c, n)
    return re.sub(a, b, t) if regex else t.replace(a, b)

def table(t):
    t = sub(t, '<table><tr><th><span class="dg">1</span>d12</th><th>Boon</th><th>Effect</th>',
            '<table class="bt"><tr><th><span class="dg">1</span>d12</th><th>Boon</th><th>Cost</th><th>Effect</th>')
    def row(m):
        return f'<td>{m.group(1)}</td><td class="bc">{COST[m.group(2)]}</td><td>'
    names = '|'.join(COST)
    t, k = re.subn(r'<td>((' + names + r')\*?)</td><td>', row, t)
    assert k == 12, k
    return t

def rules(t):
    t = table(t)
    t = sub(t, r' (?:Using a one-shot or a source book|A one-shot or source book) costs 1 (?:of that stat|Brain)',
            lambda m: m.group(0).replace(' costs 1 of that stat', ' takes its Cost from that stat').replace(' costs 1 Brain', ' takes its Cost in Brain'), regex=True)
    t = sub(t, r'Spend a charge instead of (?:the cost|Brain)\.', 'Spend a charge instead of the Cost.', regex=True)
    t = sub(t, 'one-shot boon (roll 1d12)</td><td>50<', 'one-shot boon (roll 1d12)</td><td>50 × Cost<')
    return t

def qr(t):
    t = table(t)
    t = sub(t, r'A one-shot or source book costs 1 (?:of that stat|Brain)',
            lambda m: m.group(0).replace('costs 1 of that stat', 'takes its Cost from that stat').replace('costs 1 Brain', 'takes its Cost in Brain'), regex=True)
    t = sub(t, r'Spend a charge instead of (?:the cost|Brain)\.', 'Spend a charge instead of the Cost.', regex=True)
    return t

def ref(t):
    t = sub(t, r'(<td>One-shot boon(?: you choose)?</td><td>)50<', r'\g<1>50 × Cost<', 3, True)
    t = sub(t, r'(<td>1 boon, 1d6 charges</td><td>)200<', r'\g<1>200 × Cost<', 2, True)
    t = sub(t, r'(<td>[23] boons, reusable</td><td>)[23]00<', r'\g<1>100 × total Cost<', 2, True)
    t = sub(t, r'(<td>1 boon with a catch</td><td>)250<', r'\g<1>250 × Cost<', 1, True)
    return t

CSS = ('table.bt td:nth-child(-n+3),table.bt th:nth-child(-n+3){width:1%;white-space:nowrap}table.bt td.bc{text-align:center}'
       '.split.tl{grid-template-columns:1.25fr 1fr}.split.tl table.bt{font-size:7.8pt}.split.tl table.bt td,.split.tl table.bt th{padding-top:1.2pt;padding-bottom:1.2pt}')
if __name__ == '__main__':
    which = sys.argv[1:] or ['rules', 'qr']
    for n in which:
        f = n + '.html'
        t = open(f).read()
        if 'class="bc"' in t or '× Cost<' in t:
            print(f, 'already patched'); continue
        t = {'rules': rules, 'qr': qr, 'ref': ref}[n](t)
        if n != 'ref': t = t.replace('</style>', CSS + '</style>', 1)
        open(f, 'w').write(t); print(f, 'patched')
