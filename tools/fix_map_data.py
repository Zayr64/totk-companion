"""Corrects the data of TotK Unexplored (lud99).

Usage: python fix_map_data.py <map_data.json> <static.json of objmap-totk> <map_pct.json of radar-totk>

- static.json: https://github.com/zeldamods/objmap-totk  public/game_files/map_summary/MainField/static.json
- map_pct.json: https://github.com/zeldamods/radar-totk   map_pct.json

Writes map_data.json again in the same format (indent 4, UTF-8, LF).
"""
import json
import math
import sys


def mm3(s, seed=0):
    data = s.encode()
    h = seed
    c1, c2 = 0xcc9e2d51, 0x1b873593
    n = len(data)
    for i in range(0, n // 4 * 4, 4):
        k = int.from_bytes(data[i:i + 4], 'little')
        k = (k * c1) & 0xffffffff
        k = ((k << 15) | (k >> 17)) & 0xffffffff
        k = (k * c2) & 0xffffffff
        h ^= k
        h = ((h << 13) | (h >> 19)) & 0xffffffff
        h = (h * 5 + 0xe6546b64) & 0xffffffff
    tail = data[n // 4 * 4:]
    k = 0
    for j, b in enumerate(tail):
        k |= b << (8 * j)
    if tail:
        k = (k * c1) & 0xffffffff
        k = ((k << 15) | (k >> 17)) & 0xffffffff
        k = (k * c2) & 0xffffffff
        h ^= k
    h ^= n
    h ^= h >> 16
    h = (h * 0x85ebca6b) & 0xffffffff
    h ^= h >> 13
    h = (h * 0xc2b2ae35) & 0xffffffff
    h ^= h >> 16
    return h


def pos(t):
    return {"x": round(t[0], 2), "y": round(t[1], 2), "z": round(t[2], 2)}


# 5. Seven locations with the name of a quest instead of the map's. Name in the original data -> name in the game's texts
#    (LocationMarker). The flags stay: "Break-a-Part Shop" and "Tarrey Town Race" do use their neighbour's, which is the
#    one the game gives them (OverrideIconFlagHash in RSDB/Location, 1.2.1).
LOCATION_NAMES = {
    'Guardian of the Rising Island Chain': 'Rising Island Chain',
    'Lurker in the Lost Woods': 'Lost Woods',
    'Lost Gorondia Rediscovered': 'Fire Temple',
    "The Vessel of Spirit's Resting Place": 'Spirit Temple',
    "The Mural's Myth, Risen from the Sands": 'Lightning Temple',
    'The Great Wellspring of Hyrule': 'Water Temple',
    'The Legendary Stormwind Ark': 'Wind Temple',
}


def fix_location_names(data):
    for e in data['locations']:
        if e['display_name'] in LOCATION_NAMES:
            e['display_name'] = LOCATION_NAMES[e['display_name']]


def main(map_path, static_path, pct_path):
    data = json.load(open(map_path, encoding='utf-8'))
    markers = json.load(open(static_path, encoding='utf-8'))['markers']
    pct = json.load(open(pct_path, encoding='utf-8'))
    pct_flags = {e['flag'] for v in pct.values() for e in v}

    # 1. Caves, wells and chasms: each entrance counts with the flag of the cave AND its own.
    cave_markers = markers['Cave'] + markers['Chasm']
    used = set()
    for cat in ('caves', 'wells', 'chasms'):
        for e in data[cat]:
            name = e['internal_name']
            cands = [m for m in cave_markers if m['MessageID'] == name and m['hash_id'] not in used]
            p = (e['position']['x'], e['position']['y'], e['position']['z'])
            m = min(cands, key=lambda m: math.dist(p, (m['Translate']['X'], m['Translate']['Y'], m['Translate']['Z'])))
            d = math.dist(p, (m['Translate']['X'], m['Translate']['Y'], m['Translate']['Z']))
            assert d < 3.0, (name, d)  # the chasm of Rito Village is 2.5 m away
            assert e['completion_hash'] == mm3('IsVisitLocation.' + name), name
            used.add(m['hash_id'])
            entrance = str(int(m['hash_id'], 16))
            flag = 'IsVisitLocation.%s && IsVisitLocationArea_CaveEntrance.%s' % (name, entrance)
            assert flag in pct_flags, flag
            e.pop('entrance_id', None)
            e.pop('completion_hash2', None)
            e['entrance_id'] = entrance
            # Ancient Zora Waterworks: the flag of the entrance is off even in the 100% save (tests/100.sav).
            if name != 'ZoraZonauTerminal':
                e['completion_hash2'] = mm3('IsVisitLocationArea_CaveEntrance.' + entrance)

    # 2. Locations that were not there: towers (visited + launched), ancient tablets and temples.
    have = {e['completion_hash'] for e in data['locations']}
    added = []
    for e in sorted(pct['Towers'], key=lambda e: e['name']):
        tower = e['name']
        cannon = 'IsOpenCannon.' + tower
        assert cannon in pct_flags, cannon
        added.append({"completion_hash": mm3(e['flag']), "completion_hash2": mm3(cannon),
                      "display_name": e['ui_name'], "position": pos(e['Trans'][0])})
    for e in sorted(pct['Zonau Reliefs'], key=lambda e: e['name']):
        num = e['name'].rsplit('_', 1)[1]
        added.append({"completion_hash": mm3(e['flag']),
                      "display_name": "Ancient Tablet %s (show to Wortsworth)" % num, "position": pos(e['Trans'][0]),
                      "layer": "Sky"})  # all on sky islands (Sky__SkyIsland_Monument_*), two below 750 m
    for e in sorted(pct['Large Dungeons'], key=lambda e: e['name']):
        added.append({"completion_hash": mm3(e['flag']), "display_name": e['ui_name'], "position": pos(e['Trans'][0])})
    for a in added:
        if a['completion_hash'] not in have:
            data['locations'].append(a)

    # 3. Koroks that the rule of the height (sky >= 750) puts on the wrong layer: the layer of the game's marker.
    korok_layer = {m['hash_id']: m['map_name'] for m in markers['Korok']}
    for cat in ('hidden_koroks', 'carry_koroks'):
        for e in data[cat]:
            e.pop('layer', None)
            y = e['position']['y']
            by_height = 'Sky' if y >= 750 else ('Depths' if y < -50 else 'Surface')
            real = korok_layer[e['internalHash']]
            if real != by_height:
                e['layer'] = real

    # 4. Sky shrines that the original raised by 500 m to land on the sky layer: the real height and a fixed layer
    #    (so that the distance from Link is right).
    dungeons = {m['MessageID']: m for m in markers['Dungeon']}
    for e in data['shrines']:
        real_y = dungeons[e['internal_name']]['Translate']['Y']
        if abs(e['position']['y'] - real_y - 500) < 1:
            e['position']['y'] = round(real_y, 4)
            e['layer'] = 'Sky'

    fix_location_names(data)

    with open(map_path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(data, indent=4, ensure_ascii=False))


if __name__ == '__main__':
    main(*sys.argv[1:4])
