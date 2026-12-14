"""会場変更のお知らせ画像と、新会場に差し替えたチラシを作る。

使い方: python3 posts/shogen-event/venue-change/make_notice.py
出力:   posts/shogen-event/venue-change/notice.png   （お知らせ 1080x1350）
        posts/shogen-event/venue-change/flyer_new_venue.png（新会場版チラシ）
        posts/shogen-event/venue-change/flyer_new_venue_4x5.png（SNS用 1080x1350）
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).parent
ASSETS = HERE.parent / "assets"
FONT = "/usr/share/fonts/opentype/ipafont-gothic/ipagp.ttf"

INK, GRAY, WHITE = (40, 40, 40), (110, 110, 110), (255, 255, 255)
RED, GREEN, CREAM = (214, 40, 40), (140, 205, 90), (255, 248, 230)

NEW_VENUE = "大郷町中央公民館"
NEW_VENUE_SUB = "「道の駅おおさと」の隣です"
PARKING = "駐車場は「道の駅おおさと」の駐車場をご利用ください"
ADDRESS = "〒981-3521 宮城県黒川郡大郷町中村馬場沢20-20"


def font(size):
    return ImageFont.truetype(FONT, size)


def text(d, xy, s, size, fill, bold=True, anchor="la"):
    d.text(xy, s, font=font(size), fill=fill, anchor=anchor,
           stroke_width=max(1, size // 36) if bold else 0, stroke_fill=fill)


def remove_phone(flyer):
    """チラシの電話番号（申込み欄・お問合せ欄）を白で隠す。"""
    d = ImageDraw.Draw(flyer)
    d.rectangle((748, 1836, 1125, 1906), fill=WHITE)
    d.rectangle((488, 1918, 1190, 1972), fill=WHITE)


def make_flyer():
    flyer = Image.open(ASSETS / "flyer.png").convert("RGB")
    remove_phone(flyer)
    d = ImageDraw.Draw(flyer)
    # 会場欄（会館名・住所・駐車場）を書き換える
    d.rectangle((240, 1395, 885, 1542), fill=WHITE)
    text(d, (248, 1396), NEW_VENUE, 60, INK)
    text(d, (250, 1464), ADDRESS, 22, INK, bold=False)
    text(d, (250, 1491), NEW_VENUE_SUB + "（会場が変更になりました）", 22, RED, bold=False)
    text(d, (250, 1518), PARKING, 20, INK, bold=False)
    # 右上に「会場変更」の赤い帯
    band = Image.new("RGBA", (620, 110), RED + (255,))
    bd = ImageDraw.Draw(band)
    text(bd, (310, 55), "会場変更", 70, WHITE, anchor="mm")
    band = band.rotate(-18, expand=True, resample=Image.BICUBIC)
    flyer.paste(band, (870, 300), band)
    return flyer


def make_notice(flyer_new):
    W, H = 1080, 1350
    img = Image.new("RGB", (W, H), CREAM)
    # 背景にチラシの絵（海）をうっすら
    art = Image.open(ASSETS / "flyer.png").convert("RGB").crop((600, 430, 1414, 1170))
    art = art.resize((W, int(W * art.height / art.width))).filter(ImageFilter.GaussianBlur(6))
    img.paste(Image.blend(art, Image.new("RGB", art.size, CREAM), 0.55), (0, H - art.height))
    d = ImageDraw.Draw(img)

    d.rectangle((0, 0, W, 190), fill=RED)
    text(d, (W // 2, 70), "【重要】", 52, WHITE, anchor="mm")
    text(d, (W // 2, 140), "会場変更のお知らせ", 84, WHITE, anchor="mm")

    text(d, (W // 2, 255), "ペンキ画家 SHOGEN トークイベント", 46, INK, anchor="mm")
    text(d, (W // 2, 310), "会場の都合により、会場が変更になりました。", 34, INK, bold=False, anchor="mm")

    card = Image.new("RGBA", (960, 590), (255, 255, 255, 245))
    img.paste(card, (60, 360), card)
    d = ImageDraw.Draw(img)

    text(d, (110, 395), "変更前", 34, GRAY)
    text(d, (260, 390), "大郷町文化会館", 46, GRAY, bold=False)
    tw = d.textlength("大郷町文化会館", font=font(46))
    d.line((255, 418, 265 + tw, 418), fill=GRAY, width=4)

    text(d, (W // 2, 490), "▼", 44, RED, anchor="mm")

    d.rounded_rectangle((100, 540, 250, 600), 30, fill=RED)
    text(d, (175, 570), "新会場", 34, WHITE, anchor="mm")
    text(d, (275, 535), NEW_VENUE, 76, RED)
    text(d, (280, 625), NEW_VENUE_SUB, 36, INK, bold=False)
    text(d, (280, 672), ADDRESS, 28, GRAY, bold=False)

    d.line((110, 722, 970, 722), fill=(225, 225, 225), width=2)
    rows = [("日時", "12月17日（木）19:00〜20:30（開場18:30）"),
            ("駐車場", "「道の駅おおさと」の駐車場")]
    y = 745
    for label, value in rows:
        d.rounded_rectangle((100, y, 250, y + 56), 28, fill=GREEN)
        text(d, (175, y + 28), label, 30, WHITE, anchor="mm")
        text(d, (275, y + 8), value, 36, INK, bold=False)
        y += 90
    text(d, (W // 2, 922), "※日時・料金・内容に変更はありません", 30, GRAY, bold=False, anchor="mm")

    text(d, (W // 2, 1030), "お申込みは プロフィールのリンクから（締切 12/16）", 36, INK, anchor="mm")

    d.rectangle((0, H - 90, W, H), fill=(255, 255, 255))
    text(d, (W // 2, H - 45), "主催：はんずあっぷ　ご迷惑をおかけし申し訳ありません", 30, INK, bold=False, anchor="mm")
    return img


def main():
    flyer = make_flyer()
    flyer.save(HERE / "flyer_new_venue.png")
    make_notice(flyer).save(HERE / "notice.png")
    # Instagram の 4:5 に収まるよう余白をつけた版（切れないように）
    post = Image.new("RGB", (1080, 1350), CREAM)
    f = flyer.resize((int(1350 * flyer.width / flyer.height), 1350), Image.LANCZOS)
    post.paste(f, ((1080 - f.width) // 2, 0))
    post.save(HERE / "flyer_new_venue_4x5.png")
    print("ok")


if __name__ == "__main__":
    main()
