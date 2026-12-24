#!/usr/bin/env python3
"""Draw the Wisp Open golf card (1024x1024) with Pillow. Build-time only;
the grader entrypoint main.py just copies the committed entry.png."""
import math
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

S = 2  # supersample, downscale at the end for clean edges
W = H = 1024 * S
INK = (18, 49, 42)
CREAM = (255, 246, 223)
PAPER = (255, 251, 238)
GOLD = (232, 179, 61)
CORAL = (228, 87, 61)
GREEN = (27, 122, 78)
MINT = (168, 230, 190)

SERIF = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSansDisplay-Black.ttf"
SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/noto/NotoSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size * S)


def spaced(draw, xy, text, fnt, fill, tracking=6):
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + tracking * S
    return x


def spaced_width(draw, text, fnt, tracking=6):
    return sum(draw.textlength(c, font=fnt) + tracking * S for c in text) - tracking * S


img = Image.new("RGB", (W, H), (6, 40, 31))
d = ImageDraw.Draw(img, "RGBA")

# night-fairway gradient background
for y in range(H):
    t = y / H
    d.line([(0, y), (W, y)], fill=(int(5 + 10 * t), int(38 + 42 * t), int(30 + 26 * t)))

random.seed(49)
for _ in range(90):  # fireflies / stars
    x, y = random.uniform(0, W), random.uniform(0, H * 0.75)
    r = random.uniform(1.2, 3.2) * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 240, 180, random.randint(50, 170)))

# rolling hills at the bottom
for base, col in [(880, (10, 74, 50, 255)), (940, (7, 58, 40, 255))]:
    pts = [(0, H)]
    for x in range(0, W + 40 * S, 40 * S):
        pts.append((x, (base + 26 * math.sin(x / (210 * S) + base)) * S))
    pts.append((W, H))
    d.polygon(pts, fill=col)

# card shadow + cream card
d.rounded_rectangle([86 * S, 82 * S, 954 * S, 966 * S], radius=38 * S, fill=(0, 0, 0, 110))
img = img.filter(ImageFilter.GaussianBlur(2 * S))
d = ImageDraw.Draw(img, "RGBA")
d.rounded_rectangle([70 * S, 58 * S, 954 * S, 950 * S], radius=38 * S, fill=CREAM)
d.rounded_rectangle([70 * S, 58 * S, 954 * S, 950 * S], radius=38 * S, outline=GOLD, width=5 * S)
d.rounded_rectangle([92 * S, 80 * S, 932 * S, 928 * S], radius=28 * S, outline=(18, 49, 42, 60), width=2 * S)

# header
f_small = font(SANSB, 27)
txt = "THE WISP OPEN  ·  CODE GOLF"
spaced(d, ((W - spaced_width(d, txt, f_small, 5)) / 2, 108 * S), txt, f_small, GREEN, 5)
f_title = font(SERIF, 96)
d.text((W / 2, 148 * S), "GOLF CARD", font=f_title, fill=INK, anchor="ma")
d.line([(300 * S, 262 * S), (724 * S, 262 * S)], fill=GOLD, width=5 * S)
d.ellipse([502 * S, 252 * S, 522 * S, 272 * S], fill=CORAL)

# golfer name block (left) + wisp mascot (right)
d.text((128 * S, 292 * S), "GOLFER", font=font(SANSB, 24), fill=(120, 110, 80))
d.text((124 * S, 322 * S), "@lrsx163", font=font(SANS, 84), fill=INK)
d.text((128 * S, 430 * S), "6 HOLES SOLVED", font=font(SANSB, 34), fill=CORAL)

# glowing wisp: layered translucent flame-orb with a face, holding the flag
cx, cy = 828 * S, 368 * S
for r, a in [(118, 36), (92, 60), (70, 110)]:
    d.ellipse([cx - r * S, cy - r * S, cx + r * S, cy + r * S], fill=(140, 255, 205, a))
flame = []
for i in range(41):
    t = i / 40 * 2 * math.pi
    rr = 62 * (1 + 0.16 * math.sin(3 * t + 1.2))
    flame.append((cx + rr * S * math.cos(t), cy + rr * S * math.sin(t) - 10 * S * max(0, -math.sin(t))))
d.polygon(flame, fill=(196, 255, 224, 255))
d.ellipse([cx - 34 * S, cy - 16 * S, cx - 14 * S, cy + 10 * S], fill=INK)
d.ellipse([cx + 14 * S, cy - 16 * S, cx + 34 * S, cy + 10 * S], fill=INK)
d.arc([cx - 20 * S, cy + 8 * S, cx + 20 * S, cy + 38 * S], 15, 165, fill=INK, width=6 * S)
d.ellipse([cx - 52 * S, cy + 12 * S, cx - 30 * S, cy + 28 * S], fill=(255, 170, 150, 190))
d.ellipse([cx + 30 * S, cy + 12 * S, cx + 52 * S, cy + 28 * S], fill=(255, 170, 150, 190))

# dotted ball-flight trail into the wisp, and the hole flag it guards
for i in range(9):
    t = i / 8
    x = (560 + 170 * t) * S
    y = (470 - 150 * math.sin(t * math.pi * 0.72)) * S
    r = (4 + 3 * t) * S
    d.ellipse([x - r, y - r, x + r, y + r], fill=(232, 179, 61, 200))
d.line([(902 * S, 292 * S), (902 * S, 472 * S)], fill=INK, width=6 * S)
d.polygon([(902 * S, 292 * S), (902 * S, 340 * S), (848 * S, 316 * S)], fill=CORAL)
d.ellipse([872 * S, 464 * S, 932 * S, 484 * S], fill=INK)

# score table
holes = [
    ("1", "Hello, Wisp", "18"),
    ("2", "FizzBuzz", "42"),
    ("3", "Reverse It", "27"),
    ("4", "Palindrome", "33"),
    ("5", "Prime Time", "58"),
    ("6", "Sort the Fairway", "49"),
]
tx0, tx1, ty = 128 * S, 896 * S, 492 * S
d.rounded_rectangle([tx0, ty, tx1, ty + 52 * S], radius=14 * S, fill=INK)
d.text((tx0 + 28 * S, ty + 26 * S), "HOLE", font=font(SANSB, 26), fill=CREAM, anchor="lm")
d.text((tx0 + 150 * S, ty + 26 * S), "PROBLEM SOLVED", font=font(SANSB, 26), fill=CREAM, anchor="lm")
d.text((tx1 - 28 * S, ty + 26 * S), "BYTES", font=font(SANSB, 26), fill=GOLD, anchor="rm")

row_h = 52 * S
for i, (num, name, byts) in enumerate(holes):
    y = ty + 52 * S + i * row_h
    if i % 2 == 0:
        d.rectangle([tx0, y, tx1, y + row_h], fill=(243, 234, 205, 255))
    d.ellipse([tx0 + 22 * S, y + 10 * S, tx0 + 58 * S, y + 46 * S], fill=GREEN)
    d.text((tx0 + 40 * S, y + 28 * S), num, font=font(SANSB, 26), fill=(255, 255, 255), anchor="mm")
    d.text((tx0 + 150 * S, y + 29 * S), name, font=font(SANSB, 34), fill=INK, anchor="lm")
    d.text((tx1 - 28 * S, y + 29 * S), byts + " B", font=font(MONO, 40), fill=INK, anchor="rm")

# total bar
y = ty + 52 * S + 6 * row_h + 14 * S
d.rounded_rectangle([tx0, y, tx1, y + 62 * S], radius=14 * S, fill=CORAL)
d.text((tx0 + 28 * S, y + 32 * S), "TOTAL  ·  BYTES ARE STROKES", font=font(SANSB, 28),
       fill=(255, 255, 255), anchor="lm")
d.text((tx1 - 28 * S, y + 32 * S), "227 B", font=font(MONO, 46), fill=(255, 255, 255), anchor="rm")

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("wrote entry.png", img.size)
