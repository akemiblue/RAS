"""満席御礼・新会場のお知らせ動画（縦型 1080x1920 / 30fps）を生成する。

告知動画（make_video.py）の部品を使い回し、内容だけ差し替えたもの。
使い方: python3 posts/shogen-event/make_video_soldout.py
出力:   posts/shogen-event/shogen_soldout_1217.mp4
"""
import subprocess

from PIL import Image, ImageDraw, ImageFilter

import make_video as mv
from make_video import (CREAM, FPS, GREEN, H, HERE, INK, RED, W, WHITE, bg_zoom, ease,
                        fade, font, paste_alpha, rounded_panel, scene_title, text_layer)

OUT = HERE / "shogen_soldout_1217.mp4"
YELLOW = (255, 220, 80)

# いただいた SOLD OUT 版チラシ（電話番号は隠し済み）
SOLDOUT = Image.open(HERE / "venue-change/soldout_user_v3.png").convert("RGB")
SOLDOUT_FIT = SOLDOUT.resize((int(W * 0.86), int(W * 0.86 * SOLDOUT.height / SOLDOUT.width)),
                             Image.LANCZOS)


def scene_thanks(t):
    """0–5s: 満席御礼"""
    img = bg_zoom(t, 5).convert("RGBA")
    a1 = fade(t, 0.3) * (1 - fade(t, 4.4))
    a2 = fade(t, 1.6) * (1 - fade(t, 4.4))
    paste_alpha(img, text_layer([("満席御礼", 190, YELLOW, 700)], a1, (1 - fade(t, 0.3)) * 30))
    paste_alpha(img, text_layer([("たくさんのお申込み", 76, WHITE, 1000),
                                 ("ありがとうございました", 76, WHITE, 1100)], a2))
    return img


def scene_flyer(t, dur=8):
    """10–18s: SOLD OUT チラシ全体 → 会場欄へゆっくりズーム"""
    img = bg_zoom(t + 10, 32).convert("RGBA")
    a = fade(t, 0.0, 0.8) * (1 - fade(t, dur - 0.6))
    k = ease(max(0, (t - 3.0) / (dur - 3.6)))
    z = 1 + 1.1 * k
    fw, fh = int(SOLDOUT_FIT.width * z), int(SOLDOUT_FIT.height * z)
    fl = SOLDOUT_FIT.resize((fw, fh), Image.BILINEAR)
    # ズームの焦点: 会場欄（横 38%・縦 74% あたり）
    fx = (W - fw) / 2 + k * (fw * (0.5 - 0.38))
    fy = (H - fh) / 2 + 40 * (1 - fade(t, 0, 0.8)) + k * (fh * (0.5 - 0.74))
    card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    shadow = rounded_panel((fw, fh), (0, 0, 0, 120), 8).filter(ImageFilter.GaussianBlur(20))
    card.paste(shadow, (int(fx) + 12, int(fy) + 18), shadow)
    card.paste(fl, (int(fx), int(fy)))
    card.putalpha(card.getchannel("A").point(lambda v: int(v * a)))
    paste_alpha(img, card)
    return img


def scene_venue(t, dur=8):
    """18–26s: 会場変更のご案内"""
    img = bg_zoom(t + 18, 32).convert("RGBA")
    a = fade(t, 0.1) * (1 - fade(t, dur - 0.6))
    paste_alpha(img, text_layer([("会場が変更になりました", 72, YELLOW, 250)], a))

    panel = rounded_panel((940, 1100), (255, 255, 255, int(240 * a)))
    img.paste(panel, (70, 400), panel)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)

    def al(start):
        return int(255 * a * fade(t, start))

    # 変更前（取り消し線）
    ra = al(0.3)
    old = "大郷町文化会館"
    d.text((130, 450), "変更前", font=font(40), fill=(130, 130, 130, ra))
    d.text((300, 444), old, font=font(52), fill=(130, 130, 130, ra))
    ow = d.textlength(old, font=font(52))
    d.line((295, 474, 305 + ow, 474), fill=(130, 130, 130, ra), width=4)

    ra = al(0.8)
    d.text((W // 2, 560), "▼", font=font(52), fill=RED + (ra,), anchor="mm")

    ra = al(1.2)
    d.rounded_rectangle((120, 630, 290, 700), 35, fill=RED + (ra,))
    d.text((205, 665), "新会場", font=font(40), fill=WHITE + (ra,), anchor="mm",
           stroke_width=1, stroke_fill=WHITE + (ra,))
    d.text((W // 2, 790), "大郷町中央公民館", font=font(92), fill=RED + (ra,), anchor="mm",
           stroke_width=3, stroke_fill=RED + (ra,))
    d.text((W // 2, 885), "「道の駅おおさと」の隣", font=font(48), fill=INK + (ra,), anchor="mm")
    d.text((W // 2, 950), "宮城県黒川郡大郷町中村馬場沢20-20", font=font(36),
           fill=(90, 90, 90, ra), anchor="mm")

    rows = [("駐車場", "「道の駅おおさと」の駐車場"),
            ("日時", "12月17日（木）19:00〜20:30"),
            ("開場", "18:30")]
    y = 1040
    for i, (label, value) in enumerate(rows):
        ra = al(2.0 + i * 0.35)
        d.rounded_rectangle((120, y, 290, y + 70), 35, fill=GREEN + (ra,))
        d.text((205, y + 35), label, font=font(38), fill=WHITE + (ra,), anchor="mm",
               stroke_width=1, stroke_fill=WHITE + (ra,))
        d.text((320, y + 10), value, font=font(46), fill=INK + (ra,))
        y += 130
    paste_alpha(img, layer)
    paste_alpha(img, text_layer([("お間違えのないよう、ご注意ください", 46, WHITE, 1600)],
                                a * fade(t, 3.2)))
    return img


def scene_close(t, dur=6):
    """26–32s: 締めくくり"""
    img = bg_zoom(t + 26, 32).convert("RGBA")
    a = fade(t, 0.1)
    paste_alpha(img, text_layer([("おかげさまで満席となり", 70, WHITE, 640),
                                 ("お申込みを締め切りました", 70, WHITE, 740)], a))
    paste_alpha(img, text_layer([("新会場で", 84, YELLOW, 950),
                                 ("お会いできるのを", 84, YELLOW, 1060),
                                 ("楽しみにしています", 84, YELLOW, 1170)], fade(t, 1.2)))
    paste_alpha(img, text_layer([("主催：はんずあっぷ", 42, (220, 220, 220), 1500)], fade(t, 2.0)))
    return img


def scene_title_shifted(t):
    """5–10s: タイトル（告知動画と同じもの）"""
    return scene_title(t)


SCENES = [(scene_thanks, 5), (scene_title_shifted, 5), (scene_flyer, 8),
          (scene_venue, 8), (scene_close, 6)]


def main():
    total = sum(d for _, d in SCENES)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-t", str(total), "-i", "anullsrc=r=44100:cl=stereo",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-shortest", "-movflags", "+faststart", str(OUT)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for fn, dur in SCENES:
        for i in range(int(dur * FPS)):
            proc.stdin.write(fn(i / FPS).convert("RGB").tobytes())
    proc.stdin.close()
    proc.wait()
    print(OUT, f"{total}s")


if __name__ == "__main__":
    main()
