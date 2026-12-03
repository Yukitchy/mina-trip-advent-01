#!/usr/bin/env python3
"""見比べボード index.html と OGP画像を作る（先に tools/shot.sh で shots/*.png を撮る）"""
import json, html
from PIL import Image, ImageDraw, ImageFont
BASE = 'https://yukitchy.github.io/mina-trip-advent-01/'
V = [
 ('a', '扉の壁', 'Door wall', '18枚の扉が並んだ壁。今日の扉だけ押せて、開くと裏から写真が出る。開けた扉は写真のまま残るので、壁が少しずつ埋まっていく。', 'いちばん「アドベントカレンダー」らしい。説明なしで子どもが分かる。'),
 ('b', '地図が埋まっていく', 'The map fills in', '毎日ヒントが1つ出て、開けると日本地図にピンが立ち、赤い点線で旅のルートが伸びていく。右に見つけた場所の一覧。', '「どこに行くか」を当てる遊びになる。大人も楽しめる。ルートの全体像が最後にそろう。'),
 ('c', 'カウントダウン＋ミッション', 'Countdown + mission card', '大きな残り日数と、今日のカード1枚だけ。表はなぞなぞと家族でやるミッション（予想→地図で探す→当たった人が夕食を決める）。めくると答え。', '毎朝の家族の行事にしやすい。1日1枚に絞るので集中する。'),
 ('d', 'スクラッチ切符', 'Scratch tickets', '1日1枚の切符。今日の切符は銀色を指でこすると写真が出る。開けた切符は新しい順に下へたまる。', '指で削る手ざわりが子ども向き。スマホで遊ぶ前提。'),
 ('e', '毎日のストーリー', 'Daily story', '全画面のストーリー形式。表紙の「今日の話を見る」を押すと、なぞなぞ画面→タップで写真と説明。開けた日の丸アイコンから振り返れる。', 'インスタのストーリーと同じ操作。写真がいちばん大きく見える。'),
]
E = html.escape
D = json.load(open('tools/doors.json')); C = json.load(open('credits.json'))
for k, *_ in V:  # OGP 1200x630
    im = Image.open(f'shots/{k}-og.png').convert('RGB'); im = im.resize((1200, int(im.height * 1200 / im.width))).crop((0, 0, 1200, 630)); im.save(f'shots/og-{k}.jpg', quality=85)
    for s in ('pc', 'sp', 'act'): Image.open(f'shots/{k}-{s}.png').convert('RGB').save(f'shots/{k}-{s}.jpg', quality=82)
og = Image.new('RGB', (1200, 630), '#FAF8F4')
for i, (k, *_) in enumerate(V):
    s = Image.open(f'shots/{k}-sp.png').convert('RGB'); s = s.crop((0, 90, s.width, s.height)); s.thumbnail((214, 520)); og.paste(s, (32 + i * 230, 92))
d = ImageDraw.Draw(og); f = ImageFont.truetype('/System/Library/Fonts/Supplemental/Georgia.ttf', 40)
d.text((32, 30), 'Japan 2027 · 5 advent page drafts', font=f, fill='#1B1A18'); og.save('shots/og-board.jpg', quality=85)
cards = ''.join(f'''<section class=v id={k}><div class=vh><b>{k.upper()}</b><div><h2>{E(j)}</h2><p class=en>{E(en)}</p></div><a class=go href="{k}/">開いて触る →</a></div>
<p>{E(how)}</p><p class=good>向いているところ: {E(good)}</p>
<div class=shots><figure class=pc><img src="shots/{k}-pc.jpg" alt="" loading=lazy><figcaption>PC</figcaption></figure><figure><img src="shots/{k}-sp.jpg" alt="" loading=lazy><figcaption>スマホ</figcaption></figure><figure><img src="shots/{k}-act.jpg" alt="" loading=lazy><figcaption>開けたあと</figcaption></figure></div></section>''' for k, j, en, how, good in V)
cred = ''.join(f'<li>{E(k)}: <a href="{c["page"]}">{E(c["title"][5:])}</a> — {E(c["author"] or "?")}, {E(c["license"])}</li>' for k, c in C.items())
open('index.html', 'w').write(f'''<!doctype html><html lang=ja><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><meta name=robots content=noindex>
<title>家族旅行アドベントページ 5案 見比べボード</title><link rel=icon href=favicon.png>
<meta property="og:type" content="website"><meta property="og:url" content="{BASE}"><meta property="og:title" content="家族旅行アドベントページ 5案 見比べボード">
<meta property="og:description" content="毎日1つ開けて、日本旅行の中身が少しずつ分かるページ。開け方の違う5案。"><meta property="og:image" content="{BASE}shots/og-board.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel=stylesheet href="shared/base.css"><style>
body{{background:#fff;font-family:Inter,'Hiragino Sans',sans-serif}}
.w{{max-width:1180px;margin:0 auto;padding:48px 24px 80px}}
h1{{font:600 32px/1.3 'Hiragino Sans',sans-serif}}
.lead{{color:var(--sub);margin:10px 0 20px;max-width:760px}}
.how{{background:var(--paper);border-radius:8px;padding:16px 20px;font-size:14px;max-width:760px}}
.toc{{display:flex;gap:8px;flex-wrap:wrap;margin:24px 0 8px}}
.toc a{{padding:6px 12px;border:1px solid var(--line);border-radius:20px;text-decoration:none;font-size:14px}}
.v{{border-top:1px solid var(--line);padding:40px 0}}
.vh{{display:flex;align-items:center;gap:16px}}
.vh b{{font:400 56px/1 var(--serif);color:var(--red);width:48px}}
.vh h2{{font:600 22px/1.3 'Hiragino Sans',sans-serif}}
.en{{color:var(--sub);font-size:14px}}
.go{{margin-left:auto;padding:10px 18px;background:var(--ink);color:#fff;border-radius:6px;text-decoration:none;font-weight:600;font-size:14px;white-space:nowrap}}
.v>p{{margin-top:14px;max-width:760px}}
.good{{color:var(--sub);font-size:15px}}
.shots{{display:grid;grid-template-columns:3.2fr 1fr 1fr;gap:16px;margin-top:20px;align-items:start}}
.shots img{{border:1px solid var(--line);border-radius:6px}}
figcaption{{font-size:12px;color:var(--sub);margin-top:6px}}
.notes{{border-top:1px solid var(--line);padding-top:32px;font-size:14px}}
.notes h3{{font-size:16px;margin:20px 0 8px}}
.notes li{{margin:4px 0 4px 18px;color:var(--sub)}}
@media(max-width:760px){{h1{{font-size:24px}}.vh{{flex-wrap:wrap}}.go{{margin-left:64px}}.shots{{grid-template-columns:1fr 1fr}}.shots .pc{{grid-column:1/-1}}}}
</style></head><body><div class=w>
<h1>家族旅行アドベントページ 5案</h1>
<p class=lead>2027年3月24日〜4月9日の日本旅行（大阪→京都→箱根→東京→日本橋）を、出発前の18日間で毎日1つずつ明かしていくページの素案です。中身はレッスンで決まった行程と行きたい場所18件。開け方だけを5通りに変えています。</p>
<p class=how>各案の上の黒いバーは下見用です。つまみを動かすと「今日」が3/6〜3/23のどの日かを切り替えられ、開き方を確かめられます（本番では外します）。開けた状態は端末に残るので、やり直す時は Reset。</p>
<nav class=toc>{''.join(f'<a href="#{k}">{k.upper()} {E(j)}</a>' for k, j, *_ in V)}</nav>
{cards}
<section class=notes><h3>決まっていないので、ページに書いていないこと</h3><ul>
<li>大阪・京都・箱根の各日程（東京 3/30〜4/3 だけ日付を出しています）</li><li>忍者体験の場所（地図にピンを立てていません）／相撲の観戦形式／ポケモンカフェの予約状況</li><li>アキバツアーは「地元のガイドが案内」とだけ書き、名前は出していません</li></ul>
<h3>プライバシー</h3><ul><li>家族の名前は一切出していません（呼び方は we / the family）。検索に出ないよう noindex を付けています</li></ul>
<h3>写真（すべて Wikimedia Commons の実写・CCライセンス。各ページに撮影者を表記）</h3><ul>{cred}</ul>
<p style="margin-top:12px;color:var(--sub)">ポケモンカフェ店内・忍者体験の当日の写真は自由に使える実写が見つからず、ポケモンセンターと伊賀流忍者ショーの写真で代用しています。本番では依頼者側の写真や公式素材に差し替えるのがおすすめです。</p></section>
</div></body></html>''')
print('board ok')
