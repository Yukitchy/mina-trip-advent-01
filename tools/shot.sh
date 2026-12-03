#!/bin/sh
# 5案をPC/スマホ/開けたあと/OGP用に撮る。先に `python3 -m http.server 8765` を立てておく
U=http://localhost:8765; cd "$(dirname "$0")/.."
for x in a b c d e; do
  python3 tools/shot.py "$U/$x/?day=7" shots/$x-pc.png 1440 900 >/dev/null
  python3 tools/shot.py "$U/$x/?day=7" shots/$x-sp.png 390 844 --mobile >/dev/null
  python3 tools/shot.py "$U/$x/?day=7&nobar" shots/$x-og.png 1440 900 >/dev/null
done
python3 tools/shot.py "$U/a/?day=7" shots/a-act.png 390 844 --mobile "--js=document.querySelector('.door.today').click()" >/dev/null
python3 tools/shot.py "$U/b/?day=7" shots/b-act.png 390 844 --mobile "--js=document.getElementById('go').click()" >/dev/null
python3 tools/shot.py "$U/c/?day=7" shots/c-act.png 390 844 --mobile "--js=document.getElementById('flip').click()" >/dev/null
python3 tools/shot.py "$U/d/?day=7" shots/d-act.png 390 844 --mobile "--js=ADV.open(7);render()" >/dev/null
python3 tools/shot.py "$U/e/?day=7" shots/e-act.png 390 844 --mobile "--js=play(7)" >/dev/null
