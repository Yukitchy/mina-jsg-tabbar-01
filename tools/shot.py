"""全案×全タブをiPhone 13（WebKit）で撮り、iPhone 13/SE/Android360でmainのはみ出し量を実測→shots.json
usage: python3 -m http.server 8790 &  python3 tools/shot.py"""
import json, pathlib, sys
from playwright.sync_api import sync_playwright
sys.path.insert(0, str(pathlib.Path(__file__).parent)); from build import VARS
R = pathlib.Path(__file__).resolve().parent.parent; U = 'http://localhost:8790/'
(R / 'shots').mkdir(exist_ok=True)
OPEN = {'a1': "go('med','fever')", 'a2': "go('med','fever')", 'a3': "go('med','fever',true)", 'a4': "go('med','fever')", 'a5': "go('med');setShelf('fever')"}
OVER = "(()=>{const m=document.querySelector('#main');return m.scrollHeight-m.clientHeight})()"
out = {}; ok = True
with sync_playwright() as p:
    devs = {'iphone13': (p.webkit, p.devices['iPhone 13']), 'iphoneSE': (p.webkit, p.devices['iPhone SE']),
            'android360': (p.chromium, dict(viewport={'width': 360, 'height': 780}, device_scale_factor=2, is_mobile=True, has_touch=True))}
    for dn, (eng, dev) in devs.items():
        b = eng.launch(); pg = b.new_page(**dev); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)))
        for k, d in VARS.items():
            pg.goto(f'{U}{k}/', wait_until='networkidle'); pg.wait_for_timeout(300)
            states = [(t['id'], t['label'], f"go('{t['id']}')") for t in d['V']['tabs']]
            states.insert(1, ('med-open', d['V']['tabs'][0]['label'] + '（症状をタップ）', OPEN[k]))
            for sid, label, js in states:
                pg.evaluate(js); pg.wait_for_timeout(450)
                o = pg.evaluate(OVER); wide = pg.evaluate("document.documentElement.scrollWidth>innerWidth")
                broken = pg.evaluate("[...document.images].filter(i=>i.complete&&!i.naturalWidth).length")
                e = out.setdefault(k, {}).setdefault(sid, {'label': label})
                e[dn] = max(0, o); ok &= not wide and not broken
                if dn == 'iphone13': pg.screenshot(path=str(R / f'shots/{k}-{sid}.png'))
            if dn == 'iphone13':  # 薬ポップアップと（案2は）右上SOSシート
                pg.evaluate(OPEN[k]); pg.wait_for_timeout(300); pg.locator('#main [data-med]').first.click(); pg.wait_for_timeout(700)
                pg.screenshot(path=str(R / f'shots/{k}-pop.png')); pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
                if d['V'].get('sosTop'):
                    pg.click('[data-sosheet]'); pg.wait_for_timeout(600); pg.screenshot(path=str(R / f'shots/{k}-sheet.png')); pg.keyboard.press('Escape'); pg.wait_for_timeout(400)
        print(dn, 'errors:', errs[:2]); ok &= not errs; b.close()
    b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1280, 'height': 800})
    for k in VARS:
        pg.goto(f'{U}{k}/', wait_until='networkidle'); pg.evaluate(OPEN[k]); pg.wait_for_timeout(500); pg.screenshot(path=str(R / f'shots/{k}-pc.png'))
    b.close()
(R / 'shots.json').write_text(json.dumps(out, ensure_ascii=False, indent=1))
for k, v in out.items(): print(k, {s: (x['iphone13'], x['iphoneSE'], x['android360']) for s, x in v.items()})
print('OK' if ok else 'NG'); sys.exit(0 if ok else 1)
