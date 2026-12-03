#!/usr/bin/env python3
"""本州西〜関東の海岸線SVG（出典 dataofjapan/land）。usage: map.py <japan.geojson>  → b/map.svg と tools/pins.json"""
import json, sys, math
W, H = 1000, 520; L0, L1, B0, B1 = 131.6, 140.6, 33.4, 36.5
def P(lng, lat):
    x = (lng - L0) / (L1 - L0) * W
    k = math.cos(math.radians(35)); y = (B1 - lat) / (L1 - L0) * W / k
    return round(x, 1), round(y, 1)
d = json.load(open(sys.argv[1])); out = []
for f in d['features']:
    g = f['geometry']; polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
    for poly in polys:
        ring = poly[0]
        if not any(L0-1 < a < L1+1 and B0-1 < b < B1+1 for a, b in ring): continue
        pts, last = [], None
        for a, b in ring:
            p = P(a, b)
            if last and abs(p[0]-last[0]) + abs(p[1]-last[1]) < 1.6: continue
            pts.append(p); last = p
        if len(pts) > 3: out.append('M' + 'L'.join(f'{x},{y}' for x, y in pts) + 'Z')
open('b/map.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><path d="{"".join(out)}" fill="#EDE9E1" stroke="#EDE9E1" stroke-width="1.2"/></svg>')
pins = {'osaka':(135.526,34.687),'hiroshima':(133.09,34.36),'kyoto':(135.772,34.967),'uji':(135.80,34.89),
        'hakone':(139.025,35.204),'fuji':(138.73,35.36),'tokyo':(139.77,35.70),'mitaka':(139.57,35.696),'takao':(139.244,35.625)}
json.dump({k: P(*v) for k, v in pins.items()}, open('tools/pins.json', 'w'))
print(len(out), 'paths', round(len(open('b/map.svg').read())/1024), 'KB')
