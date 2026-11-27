#!/usr/bin/env python3
"""Draw the 27 November 2026 newspaper front page (1024x1024 PNG).

Variant layouts (see --variant):
  1 = hero panel + five smaller panels
  2 = equal 3x2 grid (chosen layout family)
  3 = large left column + narrow right column
All drawing is deterministic: fixed palette, fixed geometry, no
randomness, no timestamps, no external files.
"""
import argparse, math, sys
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (250, 246, 236)
INK = (18, 18, 18)
RED = (178, 28, 28)
BLUE = (28, 62, 110)
GREY = (110, 108, 100)
LIGHT = (232, 226, 212)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def centred(draw, cx, y, text, fnt, fill=INK):
    draw.text((cx - draw.textlength(text, font=fnt) / 2, y), text, font=fnt, fill=fill)

def panel_frame(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(255, 255, 255), outline=INK, width=3)
    d.rectangle([x0, y0, x1, y0 + 3], fill=INK)

# ---- pictograms: each draws inside (x0,y0,x1,y1) picture area ----
def pic_storm(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(58, 74, 96))
    # rain
    for i in range(26):
        x = x0 + 14 + i * 11
        d.line([(x, y0 + 18), (x - 8, y0 + 58)], fill=(170, 200, 230), width=3)
    # cloud
    d.ellipse([x0 + 30, y0 + 8, x0 + 130, y0 + 52], fill=(220, 226, 232))
    d.ellipse([x0 + 90, y0 + 2, x0 + 190, y0 + 48], fill=(220, 226, 232))
    # houses, dark windows
    for j, hx in enumerate([x0 + 18, x0 + 108, x0 + 198]):
        d.rectangle([hx, y1 - 62, hx + 72, y1 - 6], fill=(30, 32, 40), outline=(255,255,255), width=2)
        d.polygon([(hx - 6, y1 - 62), (hx + 36, y1 - 92), (hx + 78, y1 - 62)], fill=(90, 30, 30))
        d.rectangle([hx + 26, y1 - 38, hx + 46, y1 - 6], fill=(12, 12, 12))
    # leaning power pole + fallen wire, at the right edge
    d.line([(x0 + 300, y0 + 16), (x0 + 276, y1 - 8)], fill=(20, 20, 20), width=6)
    d.line([(x0 + 276, y1 - 8), (x0 + 160, y1 - 30)], fill=(20, 20, 20), width=2)
    # balloon, drooping over the middle house
    d.ellipse([x0 + 128, y0 + 66, x0 + 186, y0 + 104], outline=(240, 200, 60), width=4)
    d.line([(x0 + 157, y0 + 104), (x0 + 157, y0 + 122)], fill=(240, 200, 60), width=3)

def pic_eu(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(32, 58, 130))
    cx, cy = (x0 + x1) // 2, y0 + (y1 - y0) // 2 - 14
    for k in range(12):
        a = math.radians(k * 30 - 90)
        sx, sy = cx + 78 * math.cos(a), cy + 62 * math.sin(a)
        d.polygon([(sx, sy - 11), (sx + 3, sy - 3), (sx + 11, sy - 3), (sx + 5, sy + 3),
                   (sx + 8, sy + 11), (sx, sy + 6), (sx - 8, sy + 11), (sx - 5, sy + 3),
                   (sx - 11, sy - 3), (sx - 3, sy - 3)], fill=(250, 210, 40))
    # table with two papers, no extra numerals
    d.rectangle([x0 + 40, y1 - 34, x1 - 40, y1 - 14], fill=(120, 72, 30))
    d.rectangle([x0 + 110, y1 - 52, x0 + 150, y1 - 34], fill=(255, 255, 255), outline=INK, width=2)
    d.rectangle([x1 - 150, y1 - 52, x1 - 110, y1 - 34], fill=(255, 255, 255), outline=INK, width=2)

def pic_gaza(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(214, 196, 160))
    # sky smoke
    d.ellipse([x0 + 170, y0 + 6, x0 + 250, y0 + 54], fill=(120, 118, 112))
    d.ellipse([x0 + 210, y0 + 20, x0 + 290, y0 + 66], fill=(140, 138, 130))
    for j, hx in enumerate([x0 + 16, x0 + 96, x0 + 176, x0 + 246]):
        hh = [86, 118, 96, 70][j]
        d.rectangle([hx, y1 - hh, hx + 62, y1 - 6], fill=(150, 132, 104), outline=INK, width=2)
        for wy in range(y1 - hh + 12, y1 - 12, 22):
            d.rectangle([hx + 10, wy, hx + 24, wy + 12], fill=(40, 38, 34))
            d.rectangle([hx + 38, wy, hx + 52, wy + 12], fill=(40, 38, 34))
    d.polygon([(x0 + 176, y1 - 96), (x0 + 207, y1 - 96), (x0 + 196, y1 - 78)], fill=(60, 58, 54))

def pic_kuwait(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(168, 196, 214))
    # radar tower
    tx = x0 + 60
    d.line([(tx, y1 - 10), (tx, y0 + 44)], fill=INK, width=5)
    d.line([(tx - 26, y1 - 10), (tx, y0 + 44)], fill=INK, width=3)
    d.line([(tx + 26, y1 - 10), (tx, y0 + 44)], fill=INK, width=3)
    d.ellipse([tx - 22, y0 + 26, tx + 22, y0 + 70], outline=RED, width=4)
    d.line([(tx, y0 + 48), (tx + 22, y0 + 30)], fill=RED, width=3)
    # drone
    dx, dy = x0 + 220, y0 + 42
    d.ellipse([dx - 34, dy - 8, dx + 34, dy + 8], fill=(40, 40, 40))
    d.ellipse([dx - 52, dy - 14, dx - 22, dy - 2], outline=INK, width=3)
    d.ellipse([dx + 22, dy - 14, dx + 52, dy - 2], outline=INK, width=3)
    d.line([(dx, dy + 8), (dx, dy + 30)], fill=INK, width=3)
    # ground / blast star sitting on the ground line
    d.rectangle([x0, y1 - 26, x1, y1], fill=(196, 178, 138))
    bx, by = x0 + 220, y1 - 26
    for a in range(0, 360, 45):
        r = math.radians(a)
        d.line([(bx, by), (bx + 24 * math.cos(r), by + 14 * math.sin(r))], fill=(240, 160, 30), width=3)
    d.ellipse([bx - 7, by - 7, bx + 7, by + 7], fill=(240, 160, 30))

def pic_bangkok(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(210, 178, 140))
    # towers
    for tx, tw, th in [(x0 + 30, 34, 96), (x0 + 84, 44, 128), (x0 + 150, 34, 108), (x0 + 214, 52, 140)]:
        d.rectangle([tx, y1 - th, tx + tw, y1 - 6], fill=(120, 122, 126), outline=INK, width=2)
        d.line([(tx + tw // 2, y1 - th), (tx + tw // 2, y1 - th - 18)], fill=INK, width=3)
    # flame
    fx, fy = x0 + 236, y1 - 118
    d.polygon([(fx - 30, fy + 56), (fx - 12, fy + 8), (fx, fy - 26), (fx + 14, fy + 10), (fx + 32, fy + 56)],
              fill=(235, 110, 20))
    d.polygon([(fx - 14, fy + 56), (fx - 4, fy + 22), (fx + 6, fy + 2), (fx + 16, fy + 56)], fill=(250, 200, 40))
    # smoke
    d.ellipse([x0 + 190, y0 + 8, x0 + 260, y0 + 44], fill=(70, 70, 70))
    d.ellipse([x0 + 230, y0 + 22, x0 + 300, y0 + 58], fill=(90, 90, 90))

def pic_mine(d, b):
    x0, y0, x1, y1 = b
    d.rectangle(b, fill=(150, 178, 130))
    d.polygon([(x0, y1), (x0 + 110, y0 + 52), (x1 - 90, y0 + 34), (x1, y1)], fill=(110, 84, 56))
    d.polygon([(x0, y1), (x0 + 110, y0 + 52), (x0 + 190, y1)], fill=(126, 98, 64))
    # shaft hole + water
    d.ellipse([x0 + 128, y1 - 78, x0 + 196, y1 - 30], fill=(16, 16, 18))
    d.ellipse([x0 + 140, y1 - 66, x0 + 184, y1 - 40], fill=(50, 110, 170))
    # rope + rescuer
    d.line([(x0 + 162, y0 + 30), (x0 + 162, y1 - 62)], fill=(230, 220, 180), width=4)
    d.ellipse([x0 + 150, y1 - 100, x0 + 174, y1 - 76], fill=(240, 120, 30))
    d.rectangle([x0 + 152, y1 - 78, x0 + 172, y1 - 52], fill=(240, 120, 30))
    # rain / river
    for i in range(10):
        x = x0 + 20 + i * 30
        d.line([(x, y0 + 10), (x - 6, y0 + 34)], fill=(220, 230, 240), width=2)

STORIES = [
    ("U.S.  •  WEATHER", "THANKSGIVING STORM", "900,000 without power; Macy's parade postponed", pic_storm),
    ("EUROPE  •  BRUSSELS", "EU SUMMIT SPLIT", "Budget and Ukraine loan: no deal yet, talks run on", pic_eu),
    ("GAZA", "NINE KILLED IN GAZA", "Medics say strikes hit overnight, despite ceasefire", pic_gaza),
    ("KUWAIT  •  GULF", "TWO ITALIANS KILLED", "Drone strike blamed on Iran; Tehran denies it", pic_kuwait),
    ("BANGKOK", "REFINERY FIRE", "Blast shuts plant; at least 7 people injured", pic_bangkok),
    ("INDONESIA  •  BOGOR", "MINE FLOOD", "13 dead, 13 missing in illegal gold mine", pic_mine),
]

def draw_panel(d, box, story, big=False):
    kicker, head, sub, pic = story
    x0, y0, x1, y1 = box
    panel_frame(d, box)
    pic_h = int((y1 - y0) * 0.56) if not big else int((y1 - y0) * 0.62)
    pic(d, (x0 + 3, y0 + 3, x1 - 3, y0 + pic_h))
    d.line([(x0 + 3, y0 + pic_h), (x1 - 3, y0 + pic_h)], fill=INK, width=3)
    ty = y0 + pic_h + 8
    f_k = font(SANS_B, 19 if not big else 24)
    f_h = font(SERIF_B, 27 if not big else 38)
    f_s = font(SANS, 19 if not big else 24)
    centred(d, (x0 + x1) // 2, ty, kicker, f_k, fill=RED)
    ty += 26 if not big else 32
    for line in wrap(d, head, f_h, (x1 - x0) - 22):
        centred(d, (x0 + x1) // 2, ty, line, f_h)
        ty += 32 if not big else 44
    ty += 2
    for line in wrap(d, sub, f_s, (x1 - x0) - 22):
        centred(d, (x0 + x1) // 2, ty, line, f_s, fill=(60, 58, 52))
        ty += 23 if not big else 29

def masthead(d, top=0):
    d.rectangle([0, top, W, top + 118], fill=PAPER)
    d.rectangle([0, top + 118, W, top + 122], fill=INK)
    centred(d, W // 2, top + 8, "THE WORLD IN ONE PAGE", font(SERIF_B, 54))
    centred(d, W // 2, top + 70, "FRIDAY, 27 NOVEMBER 2026", font(SANS_B, 30), fill=RED)
    centred(d, W // 2, top + 70, "FRIDAY, 27 NOVEMBER 2026", font(SANS_B, 30), fill=RED)

def ticker(d, y):
    d.rectangle([0, y, W, y + 36], fill=INK)
    centred(d, W // 2, y + 7, "ALSO:  JAZAN REFINERY HIT, 1 WORKER KILLED  •  LONDON TUBE STRIKE RUNS INTO FRIDAY",
            font(SANS_B, 17), fill=(255, 255, 255))

def build(variant):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    masthead(d)
    top = 122
    if variant == 1:
        # hero storm, then 3 + 2
        draw_panel(d, (16, top + 8, W - 16, top + 330), STORIES[0], big=True)
        y = top + 342
        ph = 246
        for i, s in enumerate(STORIES[1:4]):
            x0 = 16 + i * 330
            draw_panel(d, (x0, y, x0 + 318, y + ph), s)
        y += ph + 12
        for i, s in enumerate(STORIES[4:6]):
            x0 = 16 + i * 496
            draw_panel(d, (x0, y, x0 + 484, y + 246), s)
        ticker(d, H - 36)
    elif variant == 3:
        # large left column (2 stories), narrow right column (4 stories)
        draw_panel(d, (16, top + 8, 640, top + 420), STORIES[0], big=True)
        draw_panel(d, (16, top + 432, 640, top + 844), STORIES[2], big=True)
        y = top + 8
        for s in STORIES[1], STORIES[3], STORIES[4], STORIES[5]:
            draw_panel(d, (652, y, W - 16, y + 203), s)
            y += 209
        ticker(d, H - 36)
    else:
        # variant 2: equal 3x2 grid
        y = top + 8
        ph = 402
        for row in range(2):
            for col in range(3):
                s = STORIES[row * 3 + col]
                x0 = 16 + col * 330
                draw_panel(d, (x0, y, x0 + 318, y + ph), s)
            y += ph + 12
        ticker(d, H - 36)
    return img

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--variant", type=int, default=2)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    img = build(a.variant)
    img.save(a.out, "PNG", optimize=True)

if __name__ == "__main__":
    main()
