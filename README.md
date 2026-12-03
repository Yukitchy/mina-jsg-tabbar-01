# Japan Sick Guide 下固定タブ 5案ボード
- 各案 `a1`〜`a5/index.html` は `tools/build.py` が生成（案の違いはタブ構成 `V` だけ）。共通は `engine.js` / `tabs.css`、色と書体は本番の `base.css`
- 撮影と実測: `python3 -m http.server 8790 &` → `python3 tools/shot.py` → `python3 tools/board.py`
