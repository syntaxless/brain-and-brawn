#!/usr/bin/env python3
"""Make the Pirate and WW2 character creators.

Usage:  python3 source/creator/make_creators.py [pirate ww2 heist]

Each is derived from a published creator (Pirate from Western, WW2 from Modern, the same
way their books are) plus the setting's own character sheet:
  page 1 art and fonts  source/character-sheets/<setting>/sheet.html
  page 2 (reference)    the built pdfs/...-Character-Sheet.pdf, so build the sheet first
  backgrounds, gear     the tables below, copied from the setting's Rules
Writes character-creator/<setting>/index.html. Needs pdftoppm (poppler).
Re-run after the sheet, the Rules tables or the base creator change.
"""
import base64, json, os, re, subprocess, sys, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'source'))
import revised

HANDS = 'HANDS'
BELT = 'HANDS.concat(["belt","pack"])'
PACK = '["pack"]'
TORSO = '["torso"]'
HEAD = '["head"]'
WRIST = '["lwrist","rwrist"]'


def gear(names):
    """(name, cost, brain, brawn, where) rows in the order the Rules list them."""
    stats = [(5, 0, 0, HANDS), (15, 0, 0, HANDS), (20, 0, 0, HANDS), (40, 0, 0, HANDS), (40, 0, 0, HANDS),
             (50, 0, 1, HEAD), (50, 0, 1, TORSO), (200, 0, 2, TORSO), (450, 0, 3, TORSO),
             (50, 0, 1, HANDS), (50, 0, 1, WRIST), (50, 1, 0, 'WEAR'),
             (10, 0, 0, BELT), (1, 0, 0, PACK), (5, 0, 0, PACK), (3, 0, 0, PACK), (3, 0, 0, BELT),
             (20, 0, 0, PACK), (10, 0, 0, PACK), (10, 0, 0, PACK)]
    assert len(names) == len(stats) + 1
    rows = [f'[{json.dumps(n)},{c},{b},{w},{at}]' for n, (c, b, w, at) in zip(names, stats)]
    last, cost = names[-1]
    rows.append(f'[{json.dumps(last)},{cost},0,0,{PACK}]')
    return ',\n'.join(rows)


SETTINGS = {
    'pirate': dict(
        base='western', base_name='Western', name='Pirate', race='Race',
        fonts={'ts': 'UnifrakturCook', 'fell': None, 'elite': 'Special Elite'},
        css={'Rye': 'UnifrakturCook', 'Sancreek': 'Special Elite'},
        boons='Prayer, hexes or miracles.',
        known='everyone in port knows',
        slots='Six slots to start. Belt pouch +2, satchel +4, seabag +6, sea chest +4, ship\'s hold +12. '
              'Bundles of 6 small items share a slot. Coins are free to 1,000.',
        gear=gear(['Light weapon (dagger, knife, boarding axe)', 'Standard weapon (cutlass, flintlock pistol, club)',
                   'Musket or bow', 'Heavy ranged weapon', 'Two-hander',
                   'Hat or cap', 'Padded coat or leather jerkin', 'Oilskin or heavy coat', 'Iron plate',
                   'Buckler', 'Bracers or cuffs', 'Charm, badge, hat or keepsake',
                   'Good light (lantern, oil lamp)', 'Basic light, bundle of 6', 'Rations, bundle of 6 days',
                   'Rope or chain, 50 ft', 'Crowbar, pole, hammer and spikes, or similar tool', 'Lockpicks',
                   'Healing supplies (bandages, rum)', 'Calming supplies (tea, tobacco)', ('Sea chest', 20)]),
        backgrounds=[
            ['Smuggler', 'Sneaking, locks, pockets, traps', 'Lockpicks'],
            ['Marine', 'Drill, tactics, war stories', 'A leather jerkin'],
            ['Surgeon', 'First aid, remedies, poisons', '2 healing supplies'],
            ['Navigator', 'Charts, stars, languages, forgery', 'A chart case and writing tools'],
            ['Marksman', 'Sharp eyes, ranged weapons, spotting sails', 'A ranged weapon and ammo'],
            ['Sailor', 'Rigging, knots, tides, weather', '50 ft of rope'],
            ['Mystic', 'Omens, sea-lore, strange charms', 'One random boon'],
            ['Shipwright', 'Carpentry, caulking, repair', 'A heavy mallet (as a club)'],
            ['Gambler', 'Bluffing, odds, cheating', 'Marked cards, fine clothes'],
            ['Chaplain', 'Rites, comfort, talking folk down', 'A symbol of faith, 1 calming supply'],
            ['Diver', 'Deep water, wrecks, darkness', 'A hooked knife and a lamp'],
            ['Entertainer', 'Songs, rumors, high society', 'An instrument']]),
    'ww2': dict(
        base='modern', base_name='Modern', name='WW2', race='Unit',
        fonts={'ts': 'Stardos Stencil', 'fell': 'Barlow Condensed', 'elite': 'Courier Prime'},
        css={'Bebas Neue': 'Stardos Stencil'},
        boons='Luck, tradecraft or strange gifts.',
        known=None,
        slots='Six slots to start. Belt pouch +2, satchel +4, rucksack +6, jeep +4, truck +12. '
              'Bundles of 6 small items share a slot. Scrip is free to 1,000.',
        gear=gear(['Light weapon (trench knife, grenade, sidearm)', 'Standard weapon (pistol, revolver, machete, club)',
                   'Rifle', 'Heavy ranged weapon', 'Two-hander',
                   'Cap or steel helmet', 'Leather jacket or webbing', 'Flak vest or heavy greatcoat', 'Heavy flak gear',
                   'Trench shield', 'Gauntlets or gloves', 'Charm, medal, rosary or keepsake',
                   'Good light (lantern, field lamp)', 'Basic light, bundle of 6', 'Rations, bundle of 6 days',
                   'Rope or wire, 50 ft', 'Crowbar, pole, wire cutters, entrenching tool, or similar tool', 'Lockpicks',
                   'Healing supplies (first-aid kit, sulfa powder)', 'Calming supplies (coffee, cigarettes)', ('Jeep', 50)]),
        backgrounds=[
            ['Partisan', 'Sneaking, locks, sabotage, traps', 'Lockpicks'],
            ['Rifleman', 'Drill, tactics, war stories', 'A trench shield'],
            ['Medic', 'First aid, field surgery, remedies', '2 healing supplies'],
            ['Interpreter', 'Languages, maps, codes, forgery', 'Phrasebook and forged papers'],
            ['Scout', 'Tracking, patrols, ranged weapons', 'A ranged weapon and ammo'],
            ['Driver', 'Driving, maps, vehicles, convoys', 'A toolkit'],
            ['Spy', 'Cover stories, codes, listening in', 'One random boon'],
            ['Sapper', 'Demolitions, engines, repair', 'A heavy tool (as a club)'],
            ['Gambler', 'Bluffing, odds, black-market deals', 'Loaded dice, a deck of cards'],
            ['Chaplain', 'Comfort, last rites, talking people down', 'A prayer book, 1 calming supply'],
            ['Tunneler', 'Darkness, tunnels, digging in', 'A trench tool and a lamp'],
            ['Entertainer', 'Songs, rumors, morale', 'A harmonica']]),
    'heist': dict(
        base='modern', base_name='Modern', name='Heist', race='Nickname',
        fonts={'ts': 'Racing Sans One', 'fell': 'Barlow Condensed', 'elite': 'Special Elite'},
        css={'Bebas Neue': 'Racing Sans One'},
        boons='Signature moves, gadgets or tradecraft.',
        known='the rest of the crew knows',
        slots='Six slots to start. Belt pouch +2, satchel +4, duffel +6, beater +4, van +12. '
              'Bundles of 6 small items share a slot. Cash is free to 1,000.',
        gear=gear(['Light weapon (knife, taser, baton)', 'Standard weapon (pistol, tire iron, bat)', 'Long gun', 'Heavy ranged weapon', 'Two-hander', 'Cap or helmet', 'Leather jacket or vest', 'Kevlar vest or heavy coat', 'Riot gear', 'Riot shield', 'Wristguards or gloves', 'Charm, badge, hoodie or keepsake', 'Good light (work light)', 'Flares, bundle of 6', 'Rations, bundle of 6 days', 'Rope or cable, 50 ft', 'Crowbar, bolt cutters, cutting torch, or similar tool', 'Lockpicks', 'Healing supplies (first-aid kit, painkillers)', 'Calming supplies (coffee, gum)'] + [('Beater (car)', 50)]),
        backgrounds=[
            ['Wheel', 'Driving, chases, reading traffic', 'Keys to a Beater'],
            ['Grinder', 'Safes, locks, alarms, patience', 'Lockpicks'],
            ['Hacker', 'Cameras, networks, phones, code', 'A laptop'],
            ['Grifter', 'Lies, disguises, uniforms, marks', 'Fine clothes and a fake badge'],
            ['Muscle', 'Brawling, lifting, looking scary', 'A sledgehammer'],
            ['Climber', 'Rooftops, vents, leaps, balance', '50 ft of cable'],
            ['Mechanic', 'Engines, welding, building rigs', 'A toolkit'],
            ['Medic', 'First aid, sedatives, staying calm', '2 healing supplies'],
            ['Sparkie', 'Charges, wiring, timing, smoke', '2 flash-bangs (boon, 1 charge each)'],
            ['Lookout', 'Spotting trouble, tailing, marksmanship', 'A scope and a radio'],
            ['Pickpocket', 'Sleight of hand, sneaking, crowds', 'A deck of cards, lockpicks'],
            ['Fixer', 'Contacts, fences, bargaining, paperwork', 'A burner phone, 50 dollars']]),
}


def sub(text, pattern, repl, count=1, flags=0):
    """Replace, and fail loudly if the base creator no longer matches."""
    out, n = re.subn(pattern, lambda m: repl, text, count=0 if count is None else count, flags=flags)
    assert n, f'no match for {pattern[:80]!r}'
    return out


def set_var(html, name, value):
    return sub(html, rf'(?m)^var {name}=.*;$', f'var {name}={value};')


def font(sheet, family):
    m = re.search(rf"""font-family:['"]{family}['"];src:url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\)""", sheet)
    return m.group(1)


def pirate_star(white):
    """The Pirate books' nautical star, as a CSS url(), recoloured for a black page."""
    book = open(os.path.join(ROOT, 'source/books/pirate/rules.html'), encoding='utf-8').read()
    url = re.search(r'h1::after\{content:"";width:14pt;height:14pt;background:(url\("[^"]+"\))', book).group(1)
    return url.replace('%23000', '%23TMP').replace('%23fff', '%23000').replace('%23TMP', '%23fff') if white else url


def build(setting):
    c = SETTINGS[setting]
    read = lambda *p: open(os.path.join(ROOT, *p), encoding='utf-8').read()
    html = read('character-creator', c['base'], 'index.html')
    sheet = read('source/character-sheets', setting, 'sheet.html')
    date = revised.stamp(os.path.join(ROOT, 'source/character-sheets', setting, '.revised'), 'Character Sheet',
                         [os.path.join(ROOT, 'source/character-sheets', setting, 'sheet.html')])

    # Names, links, storage key, setting words
    html = sub(html, rf"{c['base_name']} Edition", f"{c['name']} Edition", None)
    html = sub(html, f'href="/#{c["base"]}"', f'href="/#{setting}"')
    html = sub(html, f'var KEY="bnb-{c["base"]}-v1";', f'var KEY="bnb-{setting}-v1";')
    html = sub(html, r'(?<=<label class="f">)Race(?=</label>)', c['race'])
    html = sub(html, r'(?<=<div class="hint" style="margin-bottom:8px">)[^<]*?(?= The sheet has four lines\.)', c['boons'])
    html = sub(html, r'Six slots to start\.[^<]*', c['slots'])
    if c['known']:
        html = sub(html, 'everyone in town knows', c['known'])
    html = sub(html, r'(?s)(?<=\n)\["Light weapon.*?\["(?:Horse or mule|Car)",50,0,0,\["pack"\]\]', c['gear'])
    html = sub(html, r'(?m)^var BGS=\[\[.*\]\];$', 'var BGS=' + json.dumps(c['backgrounds'], separators=(',', ':')) + ';')

    # Fonts
    for old, new in c['css'].items():
        html = sub(html, f"'{old}'", f"'{new}'", None)
    m = re.search(r'(?m)^var FONTS=(\{.*\});$', html)
    fonts = json.loads(m.group(1)) if m.group(1).startswith('{"') else None
    assert fonts, 'FONTS is no longer JSON'
    for key, family in c['fonts'].items():
        fonts[key] = font(sheet, family) if family else ''
    html = set_var(html, 'FONTS', json.dumps(fonts, separators=(',', ':')))
    faces = ','.join(f"'{fam}':FONTS.{key}" for key, fam in c['fonts'].items() if fam)
    html = set_var(html, 'FACES', '{' + faces + ",'Rock Salt':FONTS.salt}")
    if setting == 'ww2':  # same size as in the WW2 books
        html = sub(html, r"format\('woff2'\);font-display:swap\}",
                   "format('woff2');font-display:swap\"+(k===\"Stardos Stencil\"?\";size-adjust:80%\":\"\")+\"}")
    if setting == 'pirate':  # nautical stars in place of the Western five-point star
        mark = 'content:"";width:{0}px;height:{0}px;background:{1} center/contain no-repeat'
        html = sub(html, r'content:"\\2605";position:absolute;top:50%;font:400 12px/1 sans-serif;color:#fff',
                   mark.format(15, pirate_star(True)) + ';position:absolute;top:50%')
        html = sub(html, r'\.dv i::before\{content:"\\2605"\}',
                   '.dv i::before{display:block;' + mark.format(16, pirate_star(True)) + '}')

    # Site icons sit two folders up
    html = sub(html, r'href="\.\./(?=favicon|icons/)', 'href="../../', None)
    # Sheet art: page 1 as vectors, page 2 as the built PDF page
    svg = sheet[sheet.index('<svg'):sheet.index('</svg>')]
    svg = re.sub(r'(?s)<style>.*?</style>', '', svg[svg.index('>') + 1:])
    svg = sub(svg, r'Character Sheet(?=\s+©2026)', f'Character Sheet  |  Revised {date} \u00a0')
    html = set_var(html, 'STATIC_SVG', json.dumps(svg).replace('</', '<\\/'))
    pdf = os.path.join(ROOT, 'pdfs', f'Brain-and-Brawn-{c["name"]}-Character-Sheet.pdf')
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(['pdftoppm', '-f', '2', '-l', '2', '-r', '300', '-jpeg', '-jpegopt', 'quality=85',
                        '-singlefile', pdf, os.path.join(tmp, 'p')], check=True)
        jpg = open(os.path.join(tmp, 'p.jpg'), 'rb').read()
    html = set_var(html, 'PAGE2_JPEG', json.dumps(base64.b64encode(jpg).decode()))

    out = os.path.join(ROOT, 'character-creator', setting)
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, 'index.html'), 'w', encoding='utf-8').write(html)
    print('wrote', out)


if __name__ == '__main__':
    for s in (sys.argv[1:] or list(SETTINGS)):
        build(s)
