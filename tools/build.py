"""5案の index.html を生成する。案の違いは V（タブ構成）だけ。usage: python3 tools/build.py"""
import json, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
BASE = 'https://yukitchy.github.io/mina-jsg-tabbar-01/'
T = lambda i, label, icon, blocks, title=None, cls='': dict(id=i, label=label, icon=icon, blocks=blocks, title=title or label, cls=cls)
VARS = {
  'a1': dict(name='5タブ均等', V=dict(tabs=[
      T('med', 'Medicine', 'med', ['symGrid'], 'What hurts?'),
      T('ph', 'Phrases', 'talk', ['phrases'], 'At the counter'),
      T('doc', 'Doctor?', 'doc', ['tiers'], 'Pharmacy or doctor?'),
      T('sos', 'SOS', 'sos', ['contacts'], 'Emergency', 'red'),
      T('info', 'About', 'info', ['about'], 'About this guide')])),
  'a2': dict(name='3タブ＋右上SOS常駐', V=dict(sosTop=True, tabs=[
      T('med', 'Medicine', 'med', ['symChips'], 'What hurts?'),
      T('ph', 'Phrases', 'talk', ['phrases'], 'At the counter'),
      T('doc', 'Doctor?', 'doc', ['tiers', 'gap', 'disc'], 'Pharmacy or doctor?')])),
  'a3': dict(name='4タブ＋症状を押して進む', V=dict(tabs=[
      T('med', 'Symptoms', 'med', ['symTiles'], 'What hurts?'),
      T('ph', 'Counter', 'talk', ['phrases'], 'At the counter'),
      T('doc', 'Doctor?', 'doc', ['tiers'], 'Pharmacy or doctor?'),
      T('sos', '119', 'sos', ['contacts', 'gap', 'disc'], 'Emergency', 'red')])),
  'a4': dict(name='中央に丸いSOS', V=dict(tabs=[
      T('med', 'Medicine', 'med', ['symAcc'], 'What hurts?'),
      T('ph', 'Phrases', 'talk', ['phrases'], 'At the counter'),
      T('sos', 'SOS', 'sos', ['contacts'], 'Emergency', 'big'),
      T('doc', 'Doctor?', 'doc', ['tiers'], 'Pharmacy or doctor?'),
      T('info', 'About', 'info', ['about'], 'About this guide')])),
  'a5': dict(name='薬の棚', V=dict(tabs=[
      T('med', 'Shelf', 'shelf', ['shelf'], 'Medicine shelf'),
      T('ph', 'Phrases', 'talk', ['phrases'], 'At the counter'),
      T('doc', 'Doctor?', 'doc', ['tiers'], 'Pharmacy or doctor?'),
      T('sos', 'SOS', 'sos', ['contacts', 'gap', 'disc'], 'Emergency', 'red')])),
}
PAGE = '''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Japan Sick Guide — 案{n} {name}</title>
<meta name="theme-color" content="#0B7A55">
<meta property="og:title" content="Japan Sick Guide 下固定タブ 案{n} {name}">
<meta property="og:url" content="{base}{k}/">
<meta property="og:image" content="{base}og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="../favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Noto+Sans+JP:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../base.css"><link rel="stylesheet" href="../tabs.css">
</head><body><div class="app">
<header class="top" id="top"></header>
<main id="main"></main>
<nav class="tb" id="tb" aria-label="Sections"></nav>
<dialog class="pop" id="pop" aria-label="Details"><div id="pc"></div></dialog>
</div>
<script>window.V={v}</script>
<script src="../data.js"></script><script src="../meds.js"></script><script src="../engine.js"></script>
</body></html>
'''
if __name__ == '__main__':
    for n, (k, d) in enumerate(VARS.items(), 1):
        (R / k).mkdir(exist_ok=True)
        (R / k / 'index.html').write_text(PAGE.format(n=n, k=k, name=d['name'], base=BASE, v=json.dumps(d['V'], ensure_ascii=False)))
    print('built', list(VARS))
