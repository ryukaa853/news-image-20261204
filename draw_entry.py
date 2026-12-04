#!/usr/bin/env python3
"""Draw entry.png for news-image-20261204 deterministically (Pillow only).

A newspaper front page, 1024x1024, summing up Friday 4 December 2026 in
three panels: Kyiv's day of mourning, Italy's general strike, Trump's
TSMC / Reagan Forum day. No network, no clock, no randomness: running this
script twice produces byte-identical output.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (20, 20, 20)
NAVY = (18, 33, 61)
RED = (178, 34, 34)
GOLD = (212, 175, 55)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, max_w):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text_block(x, y, lines, font, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y

# ---- outer border ----
d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=4)

# ---- masthead ----
d.rectangle([10, 10, W - 11, 138], fill=NAVY)
mast = F(SERIF_B, 62)
t = "THE WORLD IN ONE IMAGE"
d.text(((W - d.textlength(t, font=mast)) / 2, 26), t, font=mast, fill=(255, 255, 255))
sub = F(SANS, 24)
t2 = "One day  ·  Three stories  ·  The whole world"
d.text(((W - d.textlength(t2, font=sub)) / 2, 100), t2, font=sub, fill=(200, 210, 225))
d.rectangle([10, 138, W - 11, 144], fill=RED)

# ---- date line ----
date_f = F(SANS_B, 40)
t3 = "FRIDAY, 4 DECEMBER 2026"
tw = d.textlength(t3, font=date_f)
d.line([60, 176, (W - tw) / 2 - 24, 176], fill=INK, width=3)
d.line([(W + tw) / 2 + 24, 176, W - 60, 176], fill=INK, width=3)
d.text(((W - tw) / 2, 152), t3, font=date_f, fill=INK)

# ---- panels ----
PANELS = [
    # (y0, y1, bg, kicker, headline, subhead, art)
    (196, 446, (223, 232, 239), "KYIV  ·  UKRAINE", "KYIV MOURNS",
     "Friday is a day of mourning for the 13 killed in three days of Russian strikes on the capital.",
     "kyiv"),
    (452, 702, (243, 230, 207), "ROME  ·  ITALY", "ITALY STOPS",
     "A 24-hour general strike halts trains and flights as unions demand higher pay, pensions and public services.",
     "italy"),
    (708, 958, (228, 236, 223), "PHOENIX & SIMI VALLEY  ·  USA", "TRUMP HEADS WEST",
     "President to mark TSMC's new Arizona chip plant, then keynote the Reagan defence forum — a first for a sitting president.",
     "usa"),
]

def art_kyiv(x0, y0, x1, y1):
    # dusk sky, skyline, flagpole with the Ukrainian flag at half-mast
    d.rectangle([x0, y0, x1, y1], fill=(52, 68, 92))
    d.ellipse([x1 - 62, y0 + 18, x1 - 22, y0 + 58], fill=(232, 220, 180))
    base = y1 - 34
    heights = [70, 110, 88, 130, 96, 118, 78]
    bw = (x1 - x0 - 16) // len(heights)
    for i, h in enumerate(heights):
        bx = x0 + 8 + i * bw
        d.rectangle([bx, base - h, bx + bw - 6, base], fill=(28, 40, 60))
        for wy in range(base - h + 12, base - 8, 22):
            d.rectangle([bx + 6, wy, bx + 12, wy + 8], fill=(240, 210, 90))
    # flagpole + half-mast flag (blue over yellow, lowered)
    px = x0 + 34
    d.rectangle([px, y0 + 22, px + 4, base], fill=(220, 220, 220))
    d.rectangle([px + 4, y0 + 62, px + 74, y0 + 82], fill=(0, 91, 172))
    d.rectangle([px + 4, y0 + 82, px + 74, y0 + 102], fill=(255, 213, 0))

def art_italy(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(196, 120, 60))
    d.ellipse([x1 - 70, y0 + 16, x1 - 14, y0 + 72], fill=(245, 222, 160))
    # rails
    d.rectangle([x0, y1 - 46, x1, y1 - 40], fill=(60, 60, 60))
    d.rectangle([x0, y1 - 22, x1, y1 - 16], fill=(60, 60, 60))
    # train front
    tx0, ty0, tx1, ty1 = x0 + 26, y0 + 62, x0 + 168, y1 - 52
    d.rounded_rectangle([tx0, ty0, tx1, ty1], radius=18, fill=(24, 90, 130))
    d.rounded_rectangle([tx0 + 14, ty0 + 16, tx1 - 14, ty0 + 66], radius=8, fill=(190, 225, 240))
    d.line([tx0 + 14, ty0 + 44, tx1 - 14, ty0 + 44], fill=(24, 90, 130), width=4)
    d.ellipse([tx0 + 22, ty1 - 12, tx0 + 52, ty1 + 18], fill=(30, 30, 30))
    d.ellipse([tx1 - 52, ty1 - 12, tx1 - 22, ty1 + 18], fill=(30, 30, 30))
    # picket sign
    sx = x1 - 92
    d.rectangle([sx, y0 + 58, sx + 6, y1 - 52], fill=(120, 80, 40))
    d.rectangle([sx - 62, y0 + 30, sx + 68, y0 + 76], fill=(255, 255, 255), outline=INK, width=3)
    sf = F(SANS_B, 22)
    st = "STRIKE"
    d.text((sx - 62 + (130 - d.textlength(st, font=sf)) / 2, y0 + 40), st, font=sf, fill=RED)

def art_usa(x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(58, 74, 96))
    d.ellipse([x1 - 66, y0 + 16, x1 - 18, y0 + 64], fill=(245, 200, 90))
    # chip
    cx0, cy0, cx1, cy1 = x0 + 34, y0 + 56, x0 + 166, y0 + 188
    for i in range(5):
        px = cx0 + 18 + i * 26
        d.rectangle([px, cy0 - 14, px + 8, cy0], fill=(200, 200, 200))
        d.rectangle([px, cy1, px + 8, cy1 + 14], fill=(200, 200, 200))
    for i in range(5):
        py = cy0 + 18 + i * 26
        d.rectangle([cx0 - 14, py, cx0, py + 8], fill=(200, 200, 200))
        d.rectangle([cx1, py, cx1 + 14, py + 8], fill=(200, 200, 200))
    d.rectangle([cx0, cy0, cx1, cy1], fill=(16, 24, 40), outline=(180, 190, 210), width=3)
    d.rectangle([cx0 + 34, cy0 + 34, cx1 - 34, cy1 - 34], fill=(36, 90, 140))
    cf = F(SANS_B, 30)
    d.text((cx0 + 48, cy0 + 48), "AI", font=cf, fill=(255, 255, 255))
    # small four-point stars, clear of the chip and the sun
    for sx, sy in [(x0 + 208, y0 + 118), (x1 - 34, y1 - 64)]:
        d.line([sx - 10, sy, sx + 10, sy], fill=(255, 255, 255), width=3)
        d.line([sx, sy - 10, sx, sy + 10], fill=(255, 255, 255), width=3)

kick_f = F(SANS_B, 25)
head_f = F(SERIF_B, 50)
sub_f = F(SANS, 27)

for (y0, y1, bg, kicker, headline, subhead, art) in PANELS:
    d.rectangle([22, y0, W - 23, y1], fill=bg, outline=INK, width=3)
    ax0, ay0, ax1, ay1 = 34, y0 + 12, 268, y1 - 12
    {"kyiv": art_kyiv, "italy": art_italy, "usa": art_usa}[art](ax0, ay0, ax1, ay1)
    tx = 292
    d.text((tx, y0 + 22), kicker, font=kick_f, fill=RED)
    d.text((tx, y0 + 56), headline, font=head_f, fill=INK)
    lines = wrap(subhead, sub_f, W - 23 - tx - 28)
    assert len(lines) <= 3, (headline, lines)
    text_block(tx, y0 + 128, lines, sub_f, INK, 36)
    # headline must fit
    assert d.textlength(headline, font=head_f) <= W - 23 - tx - 20, headline

# ---- also-today strip ----
d.rectangle([10, 972, W - 11, 1014], fill=NAVY)
strip_f = F(SANS_B, 19)
t4 = "ALSO TODAY:  US jobs report due  ·  Sydney heat peaks at 41°C  ·  EU on shadow fleet"
assert d.textlength(t4, font=strip_f) <= W - 40, d.textlength(t4, font=strip_f)
d.text(((W - d.textlength(t4, font=strip_f)) / 2, 983), t4, font=strip_f, fill=(255, 255, 255))

img.save("/home/hatch/workspace/makefun/entries/news-image-20261204/entry.png",
         format="JPEG", quality=90, optimize=True)
print("saved entry.png")
