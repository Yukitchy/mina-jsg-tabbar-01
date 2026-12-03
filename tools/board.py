"""見比べボード index.html を shots.json と shots/*.png から作る。usage: python3 tools/board.py（先に shot.py）"""
import json, pathlib, html, sys
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from build import VARS, BASE
R = pathlib.Path(__file__).resolve().parent.parent; W = R / 'shots' / 'web'; W.mkdir(exist_ok=True)
D = json.loads((R / 'shots.json').read_text())
MEMO = {
 'a1': ('タブを全部分ける型。5タブが同じ幅で並ぶ',
        ['Medicine：症状8つを4×2の絵タイルで1画面に。タップした症状の薬3品が同じ画面の下に出る',
         'Phrases：8フレーズ（英・日・ローマ字）', 'Doctor?：受診目安3段階', 'SOS：連絡先3つ（タップで発信）', 'About：免責と出典']),
 'a2': ('タブは3つに絞り、SOSを右上に常駐させる型。どのタブからでも1タップで緊急連絡先が出る',
        ['Medicine：症状は横スクロール1行。選んだ症状の薬3品と効き目の説明・受診の目安まで1画面',
         'Phrases：8フレーズ', 'Doctor?：受診目安3段階＋免責', '右上SOS：連絡先3つを下からシートで出す']),
 'a3': ('症状の大きな絵タイルを押すと、薬だけの画面へ進む型。戻るで症状一覧に戻る',
        ['Symptoms：症状8つを2×4の大タイルで。押すと薬の画面へ（絵・症状名・薬3品・受診の目安）',
         'Counter：8フレーズ', 'Doctor?：受診目安3段階', '119：連絡先3つ＋免責']),
 'a4': ('タブバー中央に丸い赤のSOSを置く型。症状は開閉リストで、開いた行に薬を横並びで出す',
        ['Medicine：症状8行のリスト。開くと薬3品が写真つきで横に並び、受診の目安が続く（他の行は閉じたまま見える）',
         'Phrases：8フレーズ', '中央SOS：連絡先3つ', 'Doctor?：受診目安3段階', 'About：免責と出典']),
 'a5': ('薬18品の棚を先に見せる型。症状チップで棚を絞り込む',
        ['Shelf：最初は18品の箱写真を4列の棚で全部。症状を選ぶと該当の薬だけ名前つきで残り、受診の目安が出る',
         'Phrases：8フレーズ', 'Doctor?：受診目安3段階', 'SOS：連絡先3つ＋免責']),
}
def web(name, w):
    src = R / 'shots' / f'{name}.png'
    if not src.exists(): return None
    im = Image.open(src).convert('RGB'); im = im.resize((w, round(im.size[1] * w / im.size[0])), Image.LANCZOS)
    im.save(W / f'{name}.webp', quality=82); return f'shots/web/{name}.webp'
def badge(x):
    a, b = x['iphone13'], x['iphoneSE']
    t = 'スクロールなし' if a == 0 else f'+{a}px'
    return f'<span class="b{" ng" if a else ""}">iPhone 13 {t}</span><span class="b s">SE {"なし" if b == 0 else f"+{b}px"}</span>'
secs = []
for n, (k, d) in enumerate(VARS.items(), 1):
    lead, pts = MEMO[k]; tabs = ' / '.join(t['label'] for t in d['V']['tabs'])
    cards = []
    for sid, x in D[k].items():
        src = web(f'{k}-{sid}', 390)
        cards.append(f'<figure><a href="{k}/" target="_blank"><img src="{src}" alt="" width="195" height="332" loading="lazy"></a><figcaption><b>{html.escape(x["label"])}</b>{badge(x)}</figcaption></figure>')
    for extra, cap in (('pop', '薬ポップアップ'), ('sheet', '右上SOSのシート')):
        src = web(f'{k}-{extra}', 390)
        if src: cards.append(f'<figure><img src="{src}" alt="" width="195" height="332" loading="lazy"><figcaption><b>{cap}</b></figcaption></figure>')
    pc = web(f'{k}-pc', 800)
    cards.append(f'<figure class="pc"><a href="{pc}" target="_blank"><img src="{pc}" alt="" width="390" height="244" loading="lazy"></a><figcaption><b>PC表示（1280×800）</b></figcaption></figure>')
    secs.append(f'''<section id="{k}"><header><p class="no">案{n}</p><h2>{html.escape(d["name"])}</h2><p class="tabs">{len(d["V"]["tabs"])}タブ　{html.escape(tabs)}</p>
<p class="lead">{lead}</p><ul class="pts">{"".join(f"<li>{html.escape(p)}</li>" for p in pts)}</ul><a class="go" href="{k}/" target="_blank">スマホで触る →</a></header>
<div class="row">{"".join(cards)}</div></section>''')
page = f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Japan Sick Guide 下固定タブ 5案ボード</title>
<meta property="og:title" content="Japan Sick Guide 下固定タブ 5案ボード"><meta property="og:description" content="下に長い1枚ページを、下固定タブで各タブ1画面に収める構成の見比べ">
<meta property="og:url" content="{BASE}"><meta property="og:image" content="{BASE}og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#F7F7F4;color:#1D2522;font:15px/1.6 Inter,"Noto Sans JP",sans-serif}}
.wrap{{max-width:1360px;margin:0 auto;padding:40px 24px 80px}}
h1{{font-size:28px;margin:0 0 6px;letter-spacing:-.01em}}.sub{{color:#5E6A66;margin:0 0 8px}}
.legend{{font-size:13px;color:#5E6A66;margin:0 0 32px}}
section{{border-top:1px solid #1D2522;padding:24px 0 32px;display:grid;grid-template-columns:300px 1fr;gap:28px}}
.no{{margin:0;font:700 40px/1 Inter;color:#0B7A55;letter-spacing:-.03em}}
h2{{font-size:20px;margin:8px 0 4px}}.tabs{{margin:0 0 10px;font-size:13px;font-weight:600;color:#0B7A55}}
.lead{{margin:0 0 8px}}.pts{{margin:0 0 14px;padding-left:18px;font-size:13px;color:#3d4743}}.pts li{{margin:2px 0}}
.go{{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:12px;background:#1D2522;color:#fff;text-decoration:none;font-weight:600;font-size:14px}}
.row{{display:flex;gap:16px;overflow-x:auto;padding-bottom:8px;align-items:flex-start}}
figure{{margin:0;flex:0 0 195px}}figure.pc{{flex-basis:390px}}
figure img{{display:block;width:100%;height:auto;border:1px solid #E2E4DF;border-radius:14px;background:#fff}}
figcaption{{font-size:12px;margin-top:6px;display:flex;flex-wrap:wrap;gap:4px 6px;align-items:center}}figcaption b{{width:100%;font-size:13px}}
.b{{padding:1px 6px;border-radius:6px;background:#E3F2EA;color:#0B7A55;font-weight:600}}.b.ng{{background:#FFF8EA;color:#9A6400}}.b.s{{background:#fff;color:#5E6A66;border:1px solid #E2E4DF}}
@media (max-width:760px){{h1{{font-size:24px}}section{{grid-template-columns:1fr;gap:16px}}.wrap{{padding:28px 16px 60px}}}}
</style></head><body><div class="wrap">
<h1>Japan Sick Guide <span style="display:inline-block">下固定タブ 5案</span></h1>
<p class="sub">下に長い1枚ページを、画面下のタブで切り替える形に組み替えた構成の見比べです。中身は本番の症状8・薬18品・フレーズ8・受診目安3段階・連絡先3・免責をそのまま使っています。</p>
<p class="legend">画像はiPhone 13（Safari表示域 390×664）の実写。バッジは各タブの中身がタブバーの上に収まらず縦にはみ出した量で、SEは375×548で測った値です。画像を押すとその案を開けます。</p>
{"".join(secs)}
</div></body></html>'''
(R / 'index.html').write_text(page); print('board ok')
