# 起業塾向け 体験セッションチラシ（A4縦）

- `flyer.pdf` … 印刷用（A4・1枚）
- `flyer.png` … 画像版（約350dpi）。LINEやSNSで送るとき用
- `flyer.html` … 元データ。文言や価格はここを直します
- `flyer_rose.pdf` / `flyer_rose.png` / `flyer_rose.html` … ピンクのバラを背景に入れたバージョン
- `render.js` … PDFとPNGを書き出します（`NODE_PATH=$(npm root -g) node render.js`、
  バラ版は `node render.js flyer_rose.html flyer_rose`）

構成はCOMPASSのチラシと同じ流れです：
悩みのチェック → RAS®でできること3つ → プロフィール → 体験価格 → QRで予約。

QRコードはパンフレットのものと同じ予約ページ
（https://ornate-cactus-1e52b8.netlify.app/）につながります。読み取りも確認済みです。
