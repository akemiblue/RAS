"""満席・受付終了のお知らせ画像（会場変更の案内つき）を作る。

使い方: python3 posts/shogen-event/venue-change/make_soldout.py
出力:   posts/shogen-event/venue-change/soldout.png（1080x1350）
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

from make_notice import (ADDRESS, ASSETS, CREAM, GRAY, GREEN, INK, NEW_VENUE,
                         RED, WHITE, font, text)

HERE = Path(__file__).parent
NAVY = (36, 52, 92)


def make_soldout():
    W, H = 1080, 1350
    img = Image.new("RGB", (W, H), CREAM)
    art = Image.open(ASSETS / "flyer.png").convert("RGB").crop((600, 430, 1414, 1170))
    art = art.resize((W, int(W * art.height / art.width))).filter(ImageFilter.GaussianBlur(6))
    img.paste(Image.blend(art, Image.new("RGB", art.size, CREAM), 0.55), (0, H - art.height))
    d = ImageDraw.Draw(img)

    d.rectangle((0, 0, W, 300), fill=NAVY)
    text(d, (W // 2, 70), "ペンキ画家 SHOGEN トークイベント", 44, WHITE, anchor="mm")
    text(d, (W // 2, 170), "満席御礼", 120, (255, 220, 90), anchor="mm")
    text(d, (W // 2, 262), "お申込みの受付を締め切りました", 52, WHITE, anchor="mm")

    text(d, (W // 2, 360), "たくさんのお申込み、本当にありがとうございました。", 34, INK, anchor="mm")

    card = Image.new("RGBA", (960, 560), (255, 255, 255, 245))
    img.paste(card, (60, 420), card)
    d = ImageDraw.Draw(img)

    d.rounded_rectangle((100, 455, 470, 515), 30, fill=RED)
    text(d, (285, 485), "会場が変更になりました", 32, WHITE, anchor="mm")
    text(d, (110, 540), "大郷町文化会館", 36, GRAY, bold=False)
    tw = d.textlength("大郷町文化会館", font=font(36))
    d.line((105, 562, 115 + tw, 562), fill=GRAY, width=3)
    text(d, (130 + tw, 540), "→", 36, RED)

    text(d, (110, 595), NEW_VENUE, 72, RED)
    text(d, (115, 685), "「道の駅おおさと」の隣　" + ADDRESS.replace("〒981-3521 ", ""), 28, INK, bold=False)

    rows = [("日時", "12月17日（木）19:00〜20:30（開場18:30）"),
            ("駐車場", "「道の駅おおさと」の駐車場")]
    y = 760
    for label, value in rows:
        d.rounded_rectangle((100, y, 250, y + 56), 28, fill=GREEN)
        text(d, (175, y + 28), label, 30, WHITE, anchor="mm")
        text(d, (275, y + 8), value, 36, INK, bold=False)
        y += 90

    text(d, (W // 2, 1060), "お申込み済みの皆さま、", 40, INK, anchor="mm")
    text(d, (W // 2, 1120), "新会場でお会いできるのを楽しみにしています", 40, INK, anchor="mm")

    d.rectangle((0, H - 90, W, H), fill=WHITE)
    text(d, (W // 2, H - 45), "主催：はんずあっぷ", 32, INK, bold=False, anchor="mm")
    return img


if __name__ == "__main__":
    make_soldout().save(HERE / "soldout.png")
    print("ok")
