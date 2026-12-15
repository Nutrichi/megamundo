"""
De kaart van gta6map.io bijhouden: tegelversie, plaatsen en iconen.

Sinds 4 december 2026 is gta6map.io de bron van de kaart (keuze van Nutri,
PROJECT_SPEC §2.4 en §9). Hun site is een Next.js-app; alles wat wij nodig
hebben staat in één script dat de homepage laadt:

* het tegeladres, `https://tile.gta6map.io/<versie>/{z}/{x}/{y}.jpg`, met een
  versie als "day-20261119";
* een JSON-blok `{"groups":[...],"categories":[...],"markers":[...]}` met alle
  plaatsen: id, naam, categorie en x/y in kaarteenheden (dezelfde eenheden als
  onze gebieden, nagemeten op 4 december 2026 tegen de kustlijn).

Gebruik:
    python3 scripts/update_gta6map.py --check   # alleen melden wat er nieuw is
    python3 scripts/update_gta6map.py           # data en iconen bijwerken
    python3 scripts/update_gta6map.py --tiles   # idem, na nieuwe tegels

--check schrijft niets. Het meldt de tegelversie van hun site tegenover de
onze, en hoeveel plaatsen er bij kwamen of weg gingen. Bij een nieuwe
tegelversie: eerst `python3 scripts/fetch_gta6map_tiles.py <versie>` in een
lege map, dan de oude tegels vervangen (zie STATUS.md, dagelijkse check).

Schrijft src/data/map-poi.json en public/map/icons/<naam>.webp.
"""
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DATA = os.path.join(ROOT, 'src', 'data', 'map-poi.json')
ICONS = os.path.join(ROOT, 'public', 'map', 'icons')
SITE = 'https://gta6map.io'
UA = {'User-Agent': 'megamundo-map-sync/1.0', 'Accept-Language': 'en-US,en'}

#: Categorieën die zij zelf verbergen, behalve deze twee: plaatsnamen en
#: bezienswaardigheden tonen wij als tekst op de kaart.
LABEL_CATEGORIES = {'city-town', 'landmark'}


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def find_bundle():
    """Zoekt het script met de tegel-URL en het plaatsenblok."""
    html = get(SITE + '/').decode('utf-8', 'replace')
    chunks = sorted(set(re.findall(r'/_next/static/chunks/[A-Za-z0-9_.-]+\.js', html)))
    for path in chunks:
        js = get(SITE + path).decode('utf-8', 'replace')
        if 'tile.gta6map.io' in js and '{"groups":' in js:
            return js
    sys.exit('Geen script met tegels en plaatsen gevonden: is gta6map.io veranderd?')


JS_ESCAPES = {'n': '\n', 't': '\t', 'r': '\r', 'b': '\b', 'f': '\f', 'v': '\v', '0': '\0'}


def js_unescape(s):
    """The value of a JavaScript string literal (without its quotes)."""
    def one(m):
        e = m.group(1)
        if e[0] in 'xu':
            return chr(int(e[1:], 16))
        return JS_ESCAPES.get(e, e)
    return re.sub(r'\\(x[0-9A-Fa-f]{2}|u[0-9A-Fa-f]{4}|.)', one, s, flags=re.S)


def parse(js):
    m = re.search(r'https://tile\.gta6map\.io/([A-Za-z0-9_.-]+)/\{z\}/\{x\}/\{y\}\.jpg', js)
    if not m:
        sys.exit('Tegeladres niet gevonden.')
    version = m.group(1)
    start = js.index("JSON.parse('{\"groups\":") + len("JSON.parse('")
    end = js.index("')", start)
    # The block is a JavaScript string literal in single quotes: undo its escapes
    # one by one (\\, \', \n, \xNN, \uNNNN, ...) before reading the JSON. Since
    # 15 December 2026 a name contains quotes ("I Knew You Would Do This" Note),
    # which come through as \\" and broke the old replace of \' alone.
    raw = js_unescape(js[start:end])
    data = json.loads(raw)
    return version, data


def build(version, data):
    cats = []
    for c in data['categories']:
        if c.get('hidden') and c['id'] not in LABEL_CATEGORIES:
            continue
        icon = c.get('icon')
        cats.append({
            'id': c['id'],
            'group': c['group'],
            'name': c['name'],
            'icon': os.path.basename(icon) if icon else None,
            'minZoom': c.get('minZoom'),
            'label': c['id'] in LABEL_CATEGORIES,
        })
    keep = {c['id'] for c in cats}
    markers = [
        [m['id'], m['category'], m['x'], m['y'], m['name']]
        for m in data['markers'] if m['category'] in keep
    ]
    used = {m[1] for m in markers}
    cats = [c for c in cats if c['id'] in used]
    groups = [g for g in data['groups'] if any(c['group'] == g['id'] for c in cats)]
    return {
        'source': SITE,
        'tiles': version,
        'groups': [{'id': g['id'], 'name': g['name']} for g in groups],
        'categories': cats,
        'markers': markers,
    }


def main():
    check = '--check' in sys.argv
    version, data = parse(find_bundle())
    new = build(version, data)
    old = json.load(open(DATA)) if os.path.exists(DATA) else {'tiles': None, 'markers': []}
    # De tegelversie in ons bestand is die van public/map/tiles. Die gaat alleen
    # mee als de tegels ook vervangen zijn: --tiles.
    if old['tiles'] and '--tiles' not in sys.argv:
        new['tiles'] = old['tiles']
    old_ids = {m[0] for m in old['markers']}
    new_ids = {m[0] for m in new['markers']}
    moved = sum(1 for a in old['markers'] for b in new['markers']
                if a[0] == b[0] and (a[2], a[3], a[4]) != (b[2], b[3], b[4]))
    print(f'tegels: wij {old["tiles"]}, gta6map.io {version}'
          + ('  << NIEUWE TEGELVERSIE' if old['tiles'] != version else ''))
    if '--tiles' in sys.argv:
        new['tiles'] = version
    print(f'plaatsen: {len(new_ids)} ({len(new_ids - old_ids)} nieuw, '
          f'{len(old_ids - new_ids)} weg, ~{moved} gewijzigd), '
          f'{len(new["categories"])} categorieën')
    names = open(os.path.join(ROOT, 'src', 'data', 'map-poi-names.ts')).read()
    missing = [c['id'] for c in new['categories'] if f"'{c['id']}'" not in names and f"  {c['id']}:" not in names]
    missing += [g['id'] for g in new['groups'] if f"'{g['id']}'" not in names and f"  {g['id']}:" not in names]
    if missing:
        print('zonder vertaling in src/data/map-poi-names.ts:', ', '.join(missing))
    if check:
        return
    os.makedirs(ICONS, exist_ok=True)
    src = {c['id']: c.get('icon') for c in data['categories']}
    for c in new['categories']:
        if not c['icon']:
            continue
        path = os.path.join(ICONS, c['icon'])
        if not os.path.exists(path):
            with open(path, 'wb') as f:
                f.write(get(SITE + src[c['id']]))
    with open(DATA, 'w') as f:
        json.dump(new, f, ensure_ascii=False, separators=(',', ':'))
        f.write('\n')
    print('geschreven:', os.path.relpath(DATA, ROOT))


if __name__ == '__main__':
    main()
