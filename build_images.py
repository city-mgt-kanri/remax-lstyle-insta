# -*- coding: utf-8 -*-
"""posts_1215_1231.py から 1080x1350 のPNGを作る。既存の12/1〜14分（紺×クリーム×赤）に合わせたデザイン。"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

import json  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 1080, 1350
NAVY = (30, 42, 82)
CREAM = (250, 246, 240)
RED = (208, 52, 44)
PINK = (244, 143, 143)
GRAY = (110, 116, 130)
WHITE = (255, 255, 255)
BODY = (52, 60, 84)
MARGIN = 90
FONT = os.path.join(HERE, "fonts", "BIZUDGothic.ttc")  # BIZ UDGothic (SIL OFL 1.1)
OUT = os.path.join(HERE, "images")
CTA_SLIDE = {}
BRAND = "RE/MAX L-STYLE エルスタイル"


def font(size, w=7):
    # 太さ6以上はBold、それ未満はRegular
    return ImageFont.truetype(FONT, size, index=1 if w >= 6 else 0)


def parse(text, hi):
    """**強調** を (文字, 色) の列へ。改行は '\n' 文字で保持。"""
    out, on = [], False
    i = 0
    while i < len(text):
        if text.startswith("**", i):
            on = not on
            i += 2
            continue
        out.append((text[i], on))
        i += 1
    return out


def layout(d, text, fnt, width):
    """行ごとの [(char, hi)] を返す。"""
    lines, cur, cw = [], [], 0
    for ch, hi in parse(text, None):
        if ch == "\n":
            lines.append(cur)
            cur, cw = [], 0
            continue
        w = d.textlength(ch, font=fnt)
        if cw + w > width and cur and ch not in "、。，．）」』！？・":
            lines.append(cur)
            cur, cw = [], 0
        cur.append((ch, hi))
        cw += w
    if cur:
        lines.append(cur)
    return lines


def draw_text(d, x, y, text, fnt, color, width, hi_color=None, lh=1.4, align="left"):
    lines = layout(d, text, fnt, width)
    step = int(fnt.size * lh)
    for ln in lines:
        lw = sum(d.textlength(c, font=fnt) for c, _ in ln)
        cx = x if align == "left" else x + (width - lw) / 2
        for ch, hi in ln:
            d.text((cx, y), ch, font=fnt, fill=(hi_color if (hi and hi_color) else color))
            cx += d.textlength(ch, font=fnt)
        y += step
    return y


def top_bar(d, cover=False):
    cut = int(W * 0.24)
    if cover:
        d.rectangle([0, 0, cut, 24], fill=WHITE)
        d.rectangle([cut, 0, W, 24], fill=RED)
    else:
        d.rectangle([0, 0, cut, 24], fill=RED)
        d.rectangle([cut, 0, W, 24], fill=NAVY)


def footer(d, n=None, total=None, dark=False):
    c = (190, 196, 214) if dark else GRAY
    d.text((MARGIN, 1250), BRAND, font=font(28, 5), fill=c)
    if n:
        t = f"{n} / {total}"
        f = font(30, 7)
        d.text((W - MARGIN - d.textlength(t, font=f), 1248), t, font=f, fill=(WHITE if dark else RED))


def pill(d, x, y, text, fill=RED, color=WHITE, size=32):
    f = font(size, 7)
    tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + tw + 56, y + size + 28], radius=(size + 28) // 2, fill=fill)
    d.text((x + 28, y + 12), text, font=f, fill=color)
    return y + size + 28


def check(d, cx, cy, r=24):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
    d.line([(cx - 11, cy + 1), (cx - 3, cy + 10), (cx + 12, cy - 9)], fill=WHITE, width=6, joint="curve")


def cover(p, total):
    im = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(im)
    top_bar(d, cover=True)
    y = draw_text(d, MARGIN, 430, "\n".join(p["cover"]), font(90, 7), WHITE, W - MARGIN * 2, hi_color=PINK, lh=1.3)
    y += 28
    d.rectangle([MARGIN, y, W - MARGIN, y + 3], fill=RED)
    draw_text(d, MARGIN, y + 40, p["sub"], font(48, 6), WHITE, W - MARGIN * 2)
    footer(d, 1, total, dark=True)
    return im


def content(sl, n, total):
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    top_bar(d)
    y = pill(d, MARGIN, 100, sl["tag"]) + 50
    y = draw_text(d, MARGIN, y, sl["head"], font(78, 7), NAVY, W - MARGIN * 2, lh=1.3) + 20
    y = draw_text(d, MARGIN, y, sl["body"], font(44, 5), BODY, W - MARGIN * 2, hi_color=RED, lh=1.6)
    if sl.get("note"):
        draw_text(d, MARGIN, 1175, sl["note"], font(28, 5), GRAY, W - MARGIN * 2)
    # ポイント枠
    top = 880
    d.rounded_rectangle([MARGIN, top, W - MARGIN, top + 250], radius=28, fill=NAVY)
    pill(d, MARGIN + 36, top + 34, sl["ptitle"], size=26)
    draw_text(d, MARGIN + 36, top + 118, sl["ptext"], font(42, 7), WHITE, W - MARGIN * 2 - 72, lh=1.4)
    footer(d, n, total)
    return im


def cta(n, total):
    sl = CTA_SLIDE
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    top_bar(d)
    pill(d, MARGIN, 100, "最後に")
    y = draw_text(d, MARGIN, 250, sl["head"], font(88, 7), NAVY, W - MARGIN * 2, lh=1.3) + 30
    draw_text(d, MARGIN, y, sl["body"], font(44, 5), BODY, W - MARGIN * 2, lh=1.7)
    d.rounded_rectangle([MARGIN, 880, W - MARGIN, 1170], radius=32, fill=RED)
    draw_text(d, MARGIN + 40, 925, "お部屋探しの条件を\n送るだけ。", font(50, 7), WHITE, W - MARGIN * 2 - 80, lh=1.3)
    draw_text(d, MARGIN + 40, 1085, "LINEはプロフィールのリンクから", font(40, 6), WHITE, W - MARGIN * 2 - 80)
    footer(d, n, total)
    return im


def single_img(p):
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 400], fill=NAVY)
    top_bar(d)
    pill(d, MARGIN, 80, p["tag"], size=30)
    draw_text(d, MARGIN, 190, p["head"], font(72, 7), WHITE, W - MARGIN * 2, lh=1.25)
    y = 450
    fnt = font(42, 7)
    for it in p["items"]:
        ln = layout(d, it, fnt, W - MARGIN * 2 - 90)
        h = len(ln) * int(42 * 1.35)
        check(d, MARGIN + 26, y + 26)
        draw_text(d, MARGIN + 80, y, it, fnt, NAVY, W - MARGIN * 2 - 90, lh=1.35)
        y += max(h, 56) + 38
    if p.get("note"):
        draw_text(d, MARGIN, min(y + 10, 1000), "※ " + p["note"], font(28, 5), GRAY, W - MARGIN * 2)
    d.rounded_rectangle([MARGIN, 1085, W - MARGIN, 1215], radius=26, fill=RED)
    draw_text(d, MARGIN + 36, 1105, "お部屋探しの条件を送るだけ。\nLINEはプロフィールのリンクから", font(34, 7), WHITE, W - MARGIN * 2 - 72, lh=1.35)
    d.text((MARGIN, 1250), BRAND, font=font(28, 5), fill=GRAY)
    return im


def main(week_json, only=None):
    global CTA_SLIDE
    data = json.load(open(week_json, encoding="utf-8"))
    CTA_SLIDE = data["cta_slide"]
    for p in data["posts"]:
        if only and p["key"] not in only:
            continue
        pd_ = os.path.join(OUT, p["date"].replace("-", "") + "_" + p["key"])
        os.makedirs(pd_, exist_ok=True)
        if p["type"] == "carousel":
            total = len(p["slides"]) + 2
            imgs = [cover(p, total)] + [content(sl, i + 2, total) for i, sl in enumerate(p["slides"])] + [cta(total, total)]
        else:
            imgs = [single_img(p)]
        for i, im in enumerate(imgs, 1):
            im.save(os.path.join(pd_, f"{i:02d}.png"))
        with open(os.path.join(pd_, "caption.txt"), "w", encoding="utf-8") as f:
            f.write(p["caption"])
    print("done", len(data["posts"]))


if __name__ == "__main__":
    # 使い方: python build_images.py weeks/2026-12-15.json [投稿key ...]
    main(sys.argv[1], sys.argv[2:] or None)
