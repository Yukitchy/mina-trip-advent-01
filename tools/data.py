#!/usr/bin/env python3
"""doors.json + credits.json + pins.json → shared/data.js"""
import json, datetime as dt
D = json.load(open('tools/doors.json')); C = json.load(open('credits.json')); P = json.load(open('tools/pins.json'))
start = dt.date(2027, 3, 24) - dt.timedelta(days=len(D))
for i, x in enumerate(D):
    x['n'] = i + 1; x['unlock'] = (start + dt.timedelta(days=i)).isoformat()
    x['xy'] = P.get(x['pin']) if x['pin'] else None
    x['label'] = x['place'] if x['tag'] == x['place'] else f"{x['tag']} · {x['place']}"
    c = C[x['img']]; x['credit'] = {'by': c['author'] or 'Wikimedia Commons', 'lic': c['license'], 'url': c['page']}
open('shared/data.js', 'w').write('window.DOORS=' + json.dumps(D, ensure_ascii=False) + ';')
print(len(D), D[0]['unlock'], D[-1]['unlock'])
