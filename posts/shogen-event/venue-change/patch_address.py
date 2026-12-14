"""いただいたチラシ画像の住所行を、正しい住所（中村馬場沢20-20）に書き換える。

使い方: python3 posts/shogen-event/venue-change/patch_address.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

from make_notice import ADDRESS, CREAM, font

HERE = Path(__file__).parent

for name in ["soldout_user.png", "flyer_user_nophone.png"]:
    im = Image.open(HERE / name).convert("RGB")
    d = ImageDraw.Draw(im)
    d.rectangle((238, 1472, 805, 1506), fill=(255, 255, 255))
    d.text((244, 1476), ADDRESS.replace(" ", ""), font=font(23), fill=(70, 70, 70))
    im.save(HERE / name)
    post = Image.new("RGB", (1080, 1350), CREAM)
    f = im.resize((int(1350 * im.width / im.height), 1350), Image.LANCZOS)
    post.paste(f, ((1080 - f.width) // 2, 0))
    post.save(HERE / name.replace(".png", "_4x5.png"))
    print("patched", name)
