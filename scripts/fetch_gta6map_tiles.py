"""
Haalt de kaarttegels van gta6map.io op en zet ze in public/map/tiles.

Sinds 4 december 2026 is de basiskaart die van gta6map.io (keuze van Nutri,
zie PROJECT_SPEC §2.4 en §9). Hun tegels staan op
https://tile.gta6map.io/<versie>/{z}/{x}/{y}.jpg, met <versie> zoals
"day-20261119". Het raster is dat van OpenLayers: oorsprong linksboven op
(-16384, 16384), tegels van 256 px, op niveau z is één pixel 32 / 2^z
kaarteenheden. Niveau 6 is het diepste.

We halen alleen de tegels op die het eiland raken (hun binnenkader plus een
rand); de rest is open zee en die tekent de site als achtergrondkleur.

ONZE NUMMERING IS HUN NIVEAU PLUS ÉÉN. Hun niveau z staat bij ons in map
z + 1. Dan is ons niveau 6 één kaarteenheid per pixel, zoals bij YANIS, en
past de hele kaart in de wereld van MapKit in de app (met hun nummering was
die wereld maar 16384 eenheden breed en viel alles ten oosten van x = 0 eraf).
Ons niveau 0 bestaat bij hen niet: dat maakt dit script zelf, door telkens
vier tegels van niveau 1 te verkleinen (Pillow nodig).

Gebruik:
    python3 scripts/fetch_gta6map_tiles.py day-20261119 [doelmap]

Wat al op schijf staat, wordt niet opnieuw gehaald. Een tegel die hun server
niet heeft (404) laten we weg.
"""
import concurrent.futures as cf
import os
import sys
import time
import urllib.error
import urllib.request

ORIGIN = 16384
#: Hun binnenkader (west, east, south, north), met een rand van 600 eenheden.
WEST, EAST, SOUTH, NORTH = -9650 - 600, 2500 + 600, -8050 - 600, 9500 + 600
MAX_Z = 6


def tiles_for(z):
    span = 256 * 32 / 2 ** z  # kaarteenheden per tegel
    x0 = int((WEST + ORIGIN) // span)
    x1 = int((EAST + ORIGIN) // span)
    y0 = int((ORIGIN - NORTH) // span)
    y1 = int((ORIGIN - SOUTH) // span)
    return [(z, x, y) for x in range(x0, x1 + 1) for y in range(y0, y1 + 1)]


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    version = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(
        os.path.dirname(__file__), '..', 'public', 'map', 'tiles')
    jobs = [t for z in range(MAX_Z + 1) for t in tiles_for(z)]

    def get(job):
        z, x, y = job
        path = os.path.join(out, str(z + 1), str(x), f'{y}.jpg')
        if os.path.exists(path) and os.path.getsize(path) > 0:
            return 'skip', 0
        url = f'https://tile.gta6map.io/{version}/{z}/{x}/{y}.jpg'
        for attempt in range(5):
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'megamundo-map-sync/1.0'})
                with urllib.request.urlopen(req, timeout=30) as r:
                    data = r.read()
                os.makedirs(os.path.dirname(path), exist_ok=True)
                with open(path, 'wb') as f:
                    f.write(data)
                return 'ok', len(data)
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    return '404', 0
                time.sleep(2 * (attempt + 1))
            except Exception:
                time.sleep(2 * (attempt + 1))
        return 'fail', 0

    counts = {'ok': 0, 'skip': 0, '404': 0, 'fail': 0}
    size = 0
    with cf.ThreadPoolExecutor(8) as ex:
        for i, (state, n) in enumerate(ex.map(get, jobs), 1):
            counts[state] += 1
            size += n
            if i % 1000 == 0:
                print(f'{i}/{len(jobs)} {size / 1e6:.1f} MB {counts}', flush=True)
    print('KLAAR', len(jobs), f'{size / 1e6:.1f} MB', counts)
    if counts['fail']:
        sys.exit(1)
    build_level0(out)


SEA = (47, 144, 176)  # de zee op hun kaart, #2f90b0


def build_level0(out):
    """Ons niveau 0: elke tegel is vier tegels van niveau 1, half zo groot."""
    from PIL import Image
    level1 = os.path.join(out, '1')
    xs = [int(x) for x in os.listdir(level1)]
    ys = [int(f.split('.')[0]) for x in os.listdir(level1) for f in os.listdir(os.path.join(level1, x))]
    for x0 in range(min(xs) // 2, max(xs) // 2 + 1):
        for y0 in range(min(ys) // 2, max(ys) // 2 + 1):
            sheet = Image.new('RGB', (512, 512), SEA)
            for dx in (0, 1):
                for dy in (0, 1):
                    path = os.path.join(level1, str(2 * x0 + dx), f'{2 * y0 + dy}.jpg')
                    if os.path.exists(path):
                        sheet.paste(Image.open(path).convert('RGB'), (256 * dx, 256 * dy))
            target = os.path.join(out, '0', str(x0), f'{y0}.jpg')
            os.makedirs(os.path.dirname(target), exist_ok=True)
            sheet.resize((256, 256), Image.LANCZOS).save(target, quality=85)
    print('niveau 0 gemaakt')


if __name__ == '__main__':
    main()
