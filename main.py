#!/usr/bin/env python3
"""Deterministic one-image summary of the world's news of Sunday 6 December 2026.

Draws a dark-theme news infographic at 2048x2048 with Pillow, downscales to
1024x1024 with LANCZOS, writes /output/entry.png. No randomness, no network,
no clock: two runs are byte-identical.
"""
import os
import sys
from PIL import Image, ImageDraw, ImageFont

OUT = "/output/entry.png"
CANVAS = 2048
FINAL = 1024

BG = (16, 18, 26)          # near-black blue
PANEL = (28, 32, 44)       # story card
ACCENT = (232, 58, 58)     # news red
INK = (240, 242, 246)      # headline white
SUB = (168, 176, 192)      # muted grey-blue
GOLD = (240, 196, 92)

FONT_DIRS = [
    "/usr/share/fonts/truetype/dejavu/",
    "/usr/share/fonts/dejavu/",
]

def font(name, size):
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    # deterministic fallback: PIL's bundled bitmap font (ugly but present)
    return ImageFont.load_default()

def load_fonts():
    return {
        "mega": font("DejaVuSans-Bold.ttf", 108),
        "big": font("DejaVuSans-Bold.ttf", 76),
        "story": font("DejaVuSans-Bold.ttf", 56),
        "body": font("DejaVuSans.ttf", 40),
        "small": font("DejaVuSans.ttf", 34),
        "tag": font("DejaVuSans-Bold.ttf", 36),
    }

def center(d, y, text, f, fill):
    w = d.textlength(text, font=f)
    d.text(((CANVAS - w) / 2, y), text, font=f, fill=fill)

def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def jet(d, x, y, s, c):
    """simple fighter-jet silhouette, nose up"""
    d.polygon([(x, y - s), (x + s * 0.22, y), (x + s * 0.7, y + s * 0.55),
               (x + s * 0.5, y + s * 0.62), (x + s * 0.12, y + s * 0.42),
               (x - s * 0.12, y + s * 0.42), (x - s * 0.5, y + s * 0.62),
               (x - s * 0.7, y + s * 0.55), (x - s * 0.22, y)], fill=c)

def flame(d, x, y, s, c):
    d.polygon([(x, y - s), (x + s * 0.55, y + s * 0.15), (x + s * 0.3, y + s * 0.5),
               (x + s * 0.6, y + s * 0.5), (x + s * 0.22, y + s),
               (x, y + s * 0.7), (x - s * 0.22, y + s),
               (x - s * 0.6, y + s * 0.5), (x - s * 0.3, y + s * 0.5),
               (x - s * 0.55, y + s * 0.15)], fill=c)

def missile(d, x, y, s, c):
    d.polygon([(x, y - s), (x + s * 0.2, y - s * 0.5), (x + s * 0.2, y + s * 0.6),
               (x - s * 0.2, y + s * 0.6), (x - s * 0.2, y - s * 0.5)], fill=c)
    d.polygon([(x - s * 0.2, y + s * 0.4), (x - s * 0.5, y + s * 0.9),
               (x - s * 0.2, y + s * 0.6)], fill=c)
    d.polygon([(x + s * 0.2, y + s * 0.4), (x + s * 0.5, y + s * 0.9),
               (x + s * 0.2, y + s * 0.6)], fill=c)
    d.ellipse([x - s * 0.09, y - s * 0.2, x + s * 0.09, y], fill=(20, 22, 30))

def star(d, x, y, s, c):
    import math
    pts = []
    for i in range(10):
        r = s if i % 2 == 0 else s * 0.42
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    d.polygon(pts, fill=c)

def coin(d, x, y, s, c):
    d.ellipse([x - s, y - s, x + s, y + s], outline=c, width=int(s * 0.16))
    d.line([x - s * 0.3, y - s * 0.55, x + s * 0.3, y + s * 0.55], fill=c, width=int(s * 0.16))
    d.line([x + s * 0.3, y - s * 0.55, x - s * 0.3, y + s * 0.55], fill=c, width=int(s * 0.16))

def column(d, x, y, s, c):
    d.rectangle([x - s * 0.12, y - s * 0.2, x + s * 0.12, y + s * 0.55], fill=c)
    d.rectangle([x - s * 0.45, y - s * 0.55, x + s * 0.45, y - s * 0.2], fill=c)
    d.rectangle([x - s * 0.35, y + s * 0.55, x + s * 0.35, y + s * 0.8], fill=c)

def story_card(d, f, box, tag, head, body, icon, icon_color):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, 36, fill=PANEL, outline=(52, 58, 76), width=3)
    d.rounded_rectangle([x0, y0, x0 + 10, y1], 6, fill=icon_color)
    # icon, top-right of card
    icx, icy = x1 - 108, y0 + 112
    icon(d, icx, icy, 62, icon_color)
    # region tag chip
    d.rounded_rectangle([x0 + 34, y0 + 34, x0 + 60 + d.textlength(tag, font=f["tag"]), y0 + 106],
                        26, fill=(44, 50, 66))
    d.text((x0 + 47, y0 + 47), tag, font=f["tag"], fill=GOLD)
    # headline (wrapped, up to 2 lines)
    hy = y0 + 140
    for line in wrap(d, head, f["story"], (x1 - x0) - 170):
        d.text((x0 + 34, hy), line, font=f["story"], fill=INK)
        hy += 66
    # body copy
    y = max(hy + 26, y0 + 262)
    for line in wrap(d, body, f["small"], (x1 - x0) - 240):
        d.text((x0 + 34, y), line, font=f["small"], fill=SUB)
        y += 44

def build():
    f = load_fonts()
    d = ImageDraw.Draw

    img = Image.new("RGB", (CANVAS, CANVAS), BG)
    dr = d(img)

    # masthead
    dr.rectangle([0, 0, CANVAS, 14], fill=ACCENT)
    center(dr, 62, "THE WORLD IN ONE FRAME", f["mega"], INK)
    center(dr, 196, "SUNDAY 6 DECEMBER 2026", f["big"], ACCENT)
    center(dr, 306, "the day's news, in six stories", f["small"], SUB)
    # divider
    dr.rectangle([320, 396, CANVAS - 320, 402], fill=(60, 66, 84))

    cards = [
        ("MIDDLE EAST", "US F-16 DOWN NEAR HORMUZ",
         "US-Iran standoff costs a jet; cause disputed. IRGC says five tankers ablaze in the strait.", jet, ACCENT),
        ("CHINA", "TUNNEL FIRE KILLS 26",
         "Truck blaze traps drivers in a Fujian expressway tunnel; deadliest road-tunnel fire in years.", flame, (255, 138, 56)),
        ("EUROPE", "RUSSIAN MISSILES HIT POLAND",
         "Three cruise missiles crossed in and crashed during drills; Germany's chief calls it an attack.", missile, (86, 156, 255)),
        ("UNITED STATES", "FIRING SQUAD EXECUTION",
         "Fort Hood shooter Nidal Hasan executed; the army's first death sentence in over 60 years.", star, GOLD),
        ("MARKETS", "BITCOIN SLUMPS TO $43K",
         "Down 14.7% in a day, halved in a month, as 'quantum fear' shakes crypto.", coin, (74, 222, 128)),
        ("SOUTH ASIA", "INDIA REDRAWS PARLIAMENT",
         "India sets its biggest electoral redrawing in decades ahead of the 2029 vote.", column, (192, 132, 252)),
    ]

    # 2-column x 3-row grid of cards
    gx, gy, gw, gh, pad = 100, 440, 892, 468, 36
    for i, (tag, head, body, icon_fn, col) in enumerate(cards):
        row, colx = divmod(i, 2)
        x0 = gx + colx * (gw + pad)
        y0 = gy + row * (gh + pad)
        story_card(dr, f, (x0, y0, x0 + gw, y0 + gh), tag, head, body, icon_fn, col)

    # footer
    center(dr, 1934, "Source: wire reports of 6 December 2026  ·  make.fun picture of the day entry", f["small"], (110, 118, 136))

    out = img.resize((FINAL, FINAL), Image.LANCZOS)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    out.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    build()
