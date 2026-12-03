#!/usr/bin/env python3
"""Wikimedia Commons から実写を取得（ライセンス・作者を credits.json に記録）。usage: photos.py [key ...]"""
import json, sys, urllib.request, urllib.parse, re, os
Q = {
 'osaka': 'Osaka Castle cherry blossoms', 'dotonbori': 'Dotonbori night Glico',
 'kyoto': 'Fushimi Inari torii', 'hakone': 'Hakone shrine torii Lake Ashi',
 'fuji': 'Mount Fuji Lake Ashi Hakone', 'akiba': 'Akihabara Chuo-dori night',
 'kagurazaka': 'Kagurazaka street', 'nihonbashi': 'Nihonbashi bridge Tokyo',
 'nintendo': 'Nintendo Museum Uji', 'ghibli': 'Ghibli Museum Mitaka',
 'pokemon': 'Pokemon Center Mega Tokyo', 'sumo': 'Sumo Ryogoku Kokugikan tournament',
 'ninja': 'ninja show Japan', 'palace': 'Imperial Palace Tokyo Nijubashi',
 'takao': 'Mount Takao summit view', 'cycling': 'Shimanami Kaido bicycle',
 'sakura': 'Chidorigafuchi cherry blossoms',}
UA = {'User-Agent': 'design-draft-bot/1.0 (personal mockup; low volume)'}
import time
def get(u):
    time.sleep(6); return json.load(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30))
cred = json.load(open('credits.json')) if os.path.exists('credits.json') else {}
skip = json.load(open('tools/skip.json')) if os.path.exists('tools/skip.json') else {}
for k in sys.argv[1:] or [k for k in Q if not os.path.exists(f'img/{k}.jpg')]:
    q = Q[k]
    r = get('https://commons.wikimedia.org/w/api.php?' + urllib.parse.urlencode({'action':'query','format':'json','generator':'search','gsrsearch':f'filetype:bitmap {q}','gsrnamespace':6,'gsrlimit':15,'prop':'imageinfo','iiprop':'url|size|extmetadata','iiurlwidth':1600}))
    pages = sorted(r.get('query',{}).get('pages',{}).values(), key=lambda p: p['index'])
    for p in pages:
        ii = p['imageinfo'][0]; m = ii.get('extmetadata', {})
        lic = m.get('LicenseShortName', {}).get('value', '')
        if p['title'] in skip.get(k, []) or ii['width'] < 1400 or ii['width'] < ii['height'] or ii['width'] > 2*ii['height'] or not p['title'].lower().endswith(('.jpg','.jpeg')): continue
        if not re.search(r'CC|Public domain|PD', lic, re.I) or 'NC' in lic: continue
        time.sleep(6)
        open(f'img/{k}.jpg','wb').write(urllib.request.urlopen(urllib.request.Request(ii['thumburl'], headers=UA), timeout=60).read())
        cred[k] = {'title': p['title'], 'page': ii['descriptionurl'], 'license': lic,
                   'author': re.sub('<[^>]+>', '', m.get('Artist', {}).get('value', '')).strip()[:80]}
        print(k, p['title'], lic, flush=True); json.dump(cred, open('credits.json','w'), ensure_ascii=False, indent=1); break
    else: print(k, 'NOT FOUND')
json.dump(cred, open('credits.json','w'), ensure_ascii=False, indent=1)
