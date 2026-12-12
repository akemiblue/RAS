# 体験セッションチラシ（A4縦）

- `flyer.pdf` … 印刷用（A4・1枚）
- `flyer.png` … 画像版（約350dpi）。LINEやSNSで送るとき用
- `flyer.html` … 元データ。文言や価格はここを直します
- `render.js` … PDFとPNGを書き出します（`NODE_PATH=$(npm root -g) node render.js`）

構成はCOMPASSのチラシと同じ流れです：
悩みのチェック → RAS®でできること3つ → プロフィール → 体験価格 → QRで予約。

QRコードは予約ページ
（https://ras-touhoku-saishin.netlify.app/）につながります。読み取りも確認済みです。

## Instagram用（1080 x 1350・4:5 のカルーセル5枚）

- `instagram/slide_1.png` 〜 `slide_5.png` … 表紙 → 悩みのチェック → できること3つ → プロフィール → 体験価格と予約
- `instagram.html` … 元データ。書き出しは `NODE_PATH=$(npm root -g) node render_instagram.js`

大事な文字は左右60pxより内側に置いてあるので、プロフィールのグリッド（3:4）で端が切れても読めます。
Instagramの投稿ではQRコードもリンクも押せないので、5枚目は「プロフィールのリンクから」予約していただく案内にしています。
