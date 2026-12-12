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
- `instagram/caption.md` … キャプション

大事な文字は左右60pxより内側に置いてあるので、プロフィールのグリッド（3:4）で端が切れても読めます。
Instagramの投稿ではQRコードもリンクも押せないので、5枚目は「プロフィールのリンクから」予約していただく案内にしています。

## ストーリーズ用（1080 x 1920・9:16 の3枚）

- `stories/slide_1.png` 〜 `slide_3.png` … 見出し → 悩みのチェック → 体験価格とリンクスタンプの場所
- `stories.html` … 元データ。書き出しは `NODE_PATH=$(npm root -g) node render_instagram.js stories.html stories 1080 1920`

上下250pxずつ（名前のバーと返信欄が重なる場所）には大事な文字を置いていません。
3枚目の点線の枠に、Instagramの「リンク」スタンプ（https://ras-touhoku-saishin.netlify.app）を重ねて置いてください。

## LINE用（1040 x 1040・正方形1枚）

- `line/line_1040.png` … LINE公式アカウントの「リッチメッセージ」の大きさ。普通のトークに写真として送っても使えます
- `line.html` … 元データ。書き出しは `NODE_PATH=$(npm root -g) node render_instagram.js line.html line 1040 1040`
  （書き出すと `line/slide_1.png` になるので、`line_1040.png` に名前を変えてください）

リッチメッセージにする場合は、画像全体のタップ先を https://ras-touhoku-saishin.netlify.app にします。

## LINEリッチメニュー（2500 x 1686・大）

- `richmenu/richmenu_2500x1686.jpg` … 管理画面にアップロードする画像（約250KB。上限は1MB）
- `richmenu.html` … 元データ

テンプレートは「大」の **上1つ＋下3つ** を選びます。

| 場所 | 表示 | おすすめの動作 |
| --- | --- | --- |
| 上（A） | 体験セッション・ご予約はこちら | リンク：https://ras-touhoku-saishin.netlify.app |
| 下左（B） | RAS®とは | リンク：ホームページのRAS®の説明ページ |
| 下中（C） | メニュー・料金 | リンク：ホームページのメニューのページ |
| 下右（D） | Instagram | リンク：InstagramのプロフィールURL（https://www.instagram.com/アカウント名/） |
