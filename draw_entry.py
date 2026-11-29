#!/usr/bin/env python3
"""Draws the bounty entry image: one poster summing up 28 November 2026's world news.

Rendered at 2x (2048x2048) and downscaled to 1024x1024 for clean edges.
Events sourced from Wikipedia's Current events portal for 2026-11-28 (accessed 29 Nov 2026).
"""
import math
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample factor
W = H = 1024 * S

# ---------- palette ----------
PAPER   = (247, 242, 231)   # cream newsprint
INK     = (26, 34, 56)      # dark navy ink
NAVY    = (21, 29, 51)
RED     = (192, 57, 43)     # masthead accent
GOLD    = (230, 179, 62)
WHITE   = (255, 255, 255)
GREY    = (110, 116, 130)
LIGHT   = (233, 226, 210)   # panel border on paper

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FONT_DIR + name, size * S)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- helpers ----------
def text_w(draw, s, font):
    b = draw.textbbox((0, 0), s, font=font)
    return b[2] - b[0]

def wrap(draw, s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if text_w(draw, t, font) <= maxw:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def para(draw, xy, s, font, maxw, fill, lh=None, align="left", maxlines=None):
    lines = wrap(draw, s, font, maxw)
    if maxlines and len(lines) > maxlines:
        lines = lines[:maxlines]
        lines[-1] = lines[-1].rsplit(" ", 1)[0] + "…" if " " in lines[-1] else lines[-1]
    x, y = xy
    lh = lh or int(font.size * 1.15)
    for ln in lines:
        if align == "center":
            draw.text((x - text_w(draw, ln, font) // 2, y), ln, font=font, fill=fill)
        else:
            draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y
# ---------- masthead (0..150) ----------
MH = 150 * S
d.rectangle([0, 0, W, MH], fill=NAVY)
d.rectangle([0, MH, W, MH + 6 * S], fill=RED)
para(d, (W // 2, 18 * S), "THE DAY IN PICTURES", F("DejaVuSans-Bold.ttf", 17), W, GOLD, align="center")
para(d, (W // 2, 46 * S), "WORLD NEWS", F("DejaVuSerif-Bold.ttf", 58), W, WHITE, align="center")
para(d, (W // 2, 120 * S), "SATURDAY 28 NOVEMBER 2026", F("DejaVuSans-Bold.ttf", 24), W, PAPER, align="center")

# ---------- panel grid ----------
TOP = MH + 6 * S
GRID_H = 890 * S - TOP          # leave 1024-890=134 for ticker
COLS, ROWS = 2, 3
GAP = 10 * S
MARG = 12 * S
PW = (W - MARG * 2 - GAP) // COLS
PH = (GRID_H - GAP * (ROWS - 1)) // ROWS

def panel(r, c, draw_fn, kicker, headline, sub, accent):
    x0 = MARG + c * (PW + GAP)
    y0 = TOP + r * (PH + GAP)
    d.rectangle([x0, y0, x0 + PW, y0 + PH], fill=WHITE, outline=LIGHT, width=S)
    IW = int(PW * 0.36)
    d.rectangle([x0, y0, x0 + IW, y0 + PH], fill=(250, 247, 239))
    draw_fn(x0, y0, IW, PH)
    tx = x0 + IW + 12 * S
    tw = x0 + PW - tx - 10 * S
    y = y0 + 10 * S
    para(d, (tx, y), kicker, F("DejaVuSans-Bold.ttf", 13), tw, accent)
    y += 19 * S
    y = para(d, (tx, y), headline, F("DejaVuSans-Bold.ttf", 21), tw, INK, lh=25 * S, maxlines=3)
    y += 3 * S
    d.line([tx, y, tx + tw, y], fill=LIGHT, width=S)
    y += 4 * S
    para(d, (tx, y), sub, F("DejaVuSans.ttf", 14), tw, GREY, lh=17 * S, maxlines=4)


# ----- 1. Gaza: MSF guards killed -----
def icon_gaza(x0, y0, iw, ih):
    by = y0 + ih - 40 * S
    bx = x0 + iw * 0.5
    d.rectangle([bx - 26 * S, by - 34 * S, bx + 26 * S, by], fill=WHITE, outline=INK, width=2 * S)
    d.rectangle([bx - 5 * S, by - 34 * S, bx + 5 * S, by], fill=GREY)
    d.rectangle([bx - 26 * S, by - 20 * S, bx + 26 * S, by - 9 * S], fill=GREY)
    ux, uy = x0 + iw * 0.5, y0 + 20 * S
    d.rectangle([ux - 10 * S, uy - 3 * S, ux + 10 * S, uy + 3 * S], fill=INK)
    d.line([ux - 18 * S, uy - 7 * S, ux - 6 * S, uy], fill=INK, width=2 * S)
    d.line([ux + 18 * S, uy - 7 * S, ux + 6 * S, uy], fill=INK, width=2 * S)
    for ox in (-14, 14):
        d.ellipse([ux + ox * S - 4 * S, uy - 9 * S, ux + ox * S + 4 * S, uy - 1 * S], outline=INK, width=2 * S)
    d.line([ux, uy + 3 * S, bx, by - 30 * S], fill=RED, width=S)
    for a in range(0, 360, 45):
        d.line([bx, by - 30 * S, bx + 8 * S * math.cos(math.radians(a)), by - 30 * S + 8 * S * math.sin(math.radians(a))], fill=RED, width=2 * S)
panel(0, 0, icon_gaza, "GAZA",
      "Israeli drone strike kills two MSF guards at clinic",
      "Israel says the men were Hamas members; MSF calls them its staff", (146, 43, 33))

# ----- 2. Myanmar airstrikes -----
def icon_myanmar(x0, y0, iw, ih):
    by = y0 + ih - 34 * S
    d.rectangle([x0 + 14 * S, by - 40 * S, x0 + 34 * S, by], fill=(224, 214, 190))
    d.polygon([(x0 + 18 * S, by - 40 * S), (x0 + 24 * S, by - 50 * S), (x0 + 30 * S, by - 50 * S), (x0 + 30 * S, by - 40 * S)], fill=(200, 170, 90))
    d.polygon([(x0 + 18 * S, by - 62 * S), (x0 + 24 * S, by - 54 * S), (x0 + 30 * S, by - 54 * S), (x0 + 30 * S, by - 62 * S)], fill=(146, 43, 33))
    d.rectangle([x0 + 34 * S, by - 8 * S, x0 + iw - 12 * S, by], fill=(206, 196, 172))
    d.rectangle([x0 + 46 * S, by - 26 * S, x0 + 58 * S, by], fill=(206, 196, 172))
    d.rectangle([x0 + 62 * S, by - 20 * S, x0 + 74 * S, by], fill=(206, 196, 172))
    d.rectangle([x0 + 44 * S, by - 34 * S, x0 + 60 * S, by - 28 * S], fill=(224, 214, 190))
    jx, jy = x0 + iw * 0.62, y0 + 22 * S
    d.polygon([(jx - 26 * S, jy), (jx + 26 * S, jy), (jx + 10 * S, jy + 8 * S), (jx - 10 * S, jy + 8 * S)], fill=NAVY)
    d.polygon([(jx - 5 * S, jy - 18 * S), (jx + 5 * S, jy - 18 * S), (jx + 2 * S, jy), (jx - 2 * S, jy)], fill=NAVY)
    for ox, oy in [(-24, 16), (-30, 22), (18, 24)]:
        ex, ey = jx + ox * S, jy + oy * S
        for a in range(0, 360, 45):
            d.line([ex, ey, ex + 7 * S * math.cos(math.radians(a)), ey + 7 * S * math.sin(math.radians(a))], fill=RED, width=2 * S)
    for i in range(3):
        d.arc([x0 + 8 * S + i * 6 * S, by + 4 * S, x0 + iw - 8 * S + i * 6 * S, by + 18 * S], 200, 340, fill=(120, 132, 150), width=S)
panel(1, 0, icon_myanmar, "MYANMAR",
      "Airstrikes kill more than 60 over three days",
      "Four hits in Shan, Rakhine and Magway, says the opposition", (120, 96, 40))

# ----- 3. West Bank settler attacks -----
def icon_westbank(x0, y0, iw, ih):
    by = y0 + ih - 40 * S
    for i, (hx, hw, hh, c) in enumerate([(0.10, 0.24, 30, (214, 200, 178)), (0.40, 0.22, 24, (196, 132, 92)), (0.68, 0.24, 34, (214, 200, 178))]):
        x1 = x0 + iw * hx
        d.rectangle([x1, by - hh * S, x1 + iw * hw, by], fill=c, outline=GREY, width=S)
        d.polygon([(x1, by - hh * S), (x1 + iw * hw / 2, by - hh * S - 8 * S), (x1 + iw * hw, by - hh * S)], fill=(120, 100, 80))
        d.rectangle([x1 + iw * hw / 2 - 3 * S, by - 10 * S, x1 + iw * hw / 2 + 3 * S, by], fill=(70, 60, 50))
    d.line([x0 + 8 * S, by + 10 * S, x0 + iw - 8 * S, by + 10 * S], fill=(120, 132, 150), width=2 * S)
    for i in range(3):
        cx2 = x0 + (0.22 + i * 0.28) * iw
        cy2 = y0 + 26 * S + (i % 2) * 10 * S
        d.ellipse([cx2 - 5 * S, cy2 - 9 * S, cx2 + 5 * S, cy2 + 1 * S], fill=(214, 200, 178))
        d.rectangle([cx2 - 4 * S, cy2 - 3 * S, cx2 + 4 * S, cy2 + 1 * S], fill=INK)
        d.polygon([(cx2 - 6 * S, cy2 + 2 * S), (cx2 + 6 * S, cy2 + 2 * S), (cx2 + 4 * S, cy2 + 14 * S), (cx2 - 4 * S, cy2 + 14 * S)], fill=(70, 78, 100))
panel(0, 1, icon_westbank, "WEST BANK",
      "Masked settler attacks wound six, seize three homes",
      "Violence in Al-Mughayyir and Deir Jarir near Ramallah", (120, 96, 40))

# ----- 4. US bank failure -----
def icon_bank(x0, y0, iw, ih):
    by = y0 + ih - 34 * S
    d.rectangle([x0 + 8 * S, by - 30 * S, x0 + iw - 8 * S, by], fill=(216, 220, 228), outline=GREY, width=S)
    d.polygon([(x0 + 4 * S, by - 30 * S), (x0 + iw * 0.5, by - 54 * S), (x0 + iw - 4 * S, by - 30 * S)], fill=(58, 110, 189))
    for i in range(4):
        cx2 = x0 + 14 * S + i * (iw - 30 * S) / 3.6
        d.rectangle([cx2, by - 24 * S, cx2 + 6 * S, by], fill=(240, 234, 218))
    d.rectangle([x0 + iw * 0.5 - 9 * S, by - 22 * S, x0 + iw * 0.5 + 9 * S, by], fill=(70, 78, 100))
    d.ellipse([x0 + iw * 0.5 - 22 * S, y0 + 14 * S, x0 + iw * 0.5 + 22 * S, y0 + 58 * S], fill=WHITE, outline=RED, width=2 * S)
    d.text((x0 + iw * 0.5, y0 + 36 * S), "$", font=F("DejaVuSerif-Bold.ttf", 30), fill=(0, 120, 70), anchor="mm")
panel(1, 1, icon_bank, "UNITED STATES",
      "Bank failure: Indy bank closed by regulators",
      "Largest since 2024; about $5.9bn in assets at stake", (0, 120, 70))

# ----- 5. Victoria election -----
def icon_victoria(x0, y0, iw, ih):
    bx, by = x0 + iw * 0.5, y0 + ih - 36 * S
    d.polygon([(bx - 30 * S, by + 22 * S), (bx - 18 * S, by - 18 * S), (bx + 8 * S, by - 20 * S), (bx + 22 * S, by - 6 * S), (bx + 34 * S, by + 22 * S)], fill=(70, 96, 150))
    d.line([bx - 32 * S, by + 14 * S, bx + 34 * S, by - 8 * S], fill=GOLD, width=S)
    d.line([bx - 30 * S, by + 2 * S, bx + 30 * S, by + 22 * S], fill=GOLD, width=S)
    for i, (h_, c) in enumerate([(34, (0, 120, 70)), (52, (146, 43, 33))]):
        d.rectangle([x0 + 10 * S + i * 26 * S, by - h_ * S, x0 + 28 * S + i * 26 * S, by], fill=c)
    d.rectangle([x0 + 10 * S + i * 26 * S + 2 * S, by - h_ * S - 6 * S, x0 + 28 * S + i * 26 * S - 2 * S, by - h_ * S], fill=(226, 92, 32))
    cx3, cy = x0 + iw * 0.5, y0 + 24 * S
    d.ellipse([cx3 - 20 * S, cy - 20 * S, cx3 + 20 * S, cy + 20 * S], outline=NAVY, width=3 * S)
    d.text((cx3, cy), "✓", font=F("DejaVuSans-Bold.ttf", 26), fill=(0, 120, 70), anchor="mm")
panel(2, 0, icon_victoria, "AUSTRALIA",
      "Victoria elects Jess Wilson as premier",
      "Labor's Carroll concedes; first woman to win a vote there", (70, 96, 150))

# ----- 6. Afghanistan school blast -----
def icon_school(x0, y0, iw, ih):
    by = y0 + ih - 36 * S
    d.rectangle([x0 + 16 * S, by - 30 * S, x0 + iw - 16 * S, by], fill=(222, 226, 232), outline=GREY, width=S)
    for i in range(3):
        d.rectangle([x0 + 22 * S + i * 16 * S, by - 22 * S, x0 + 32 * S + i * 16 * S, by - 10 * S], fill=(90, 100, 120))
    d.rectangle([x0 + iw * 0.5 - 5 * S, by - 10 * S, x0 + iw * 0.5 + 5 * S, by], fill=(90, 100, 120))
    fx, fy = x0 + iw * 0.72, by - 34 * S
    for i, (dx, r, c) in enumerate([(-8, 14, (226, 92, 32)), (6, 18, (230, 126, 34)), (16, 10, (230, 179, 62))]):
        d.polygon([(fx + (dx - r) * S, fy + 12 * S), (fx + dx * S, fy - r * S), (fx + (dx + r) * S, fy + 12 * S)], fill=c)
    d.line([x0 + 8 * S, by + 12 * S, x0 + iw - 8 * S, by + 12 * S], fill=(120, 132, 150), width=2 * S)
panel(2, 1, icon_school, "AFGHANISTAN",
      "Depot blast at Kunar school: 10 dead, 110 hurt",
      "Explosives from a mining depot hit a campus in Asadabad", (146, 43, 33))

# ---------- ticker (bottom band) ----------
TK = 890 * S
d.rectangle([0, TK, W, H], fill=NAVY)
d.rectangle([0, TK, W, TK + 4 * S], fill=GOLD)
para(d, (W // 2, TK + 16 * S), "ALSO ON 28 NOVEMBER 2026", F("DejaVuSans-Bold.ttf", 15), W, GOLD, align="center")
para(d, (24 * S, TK + 48 * S),
     "TAIWAN: DPP leads local polls, KMT 12 of 22   •   ALBANIA: anti-Rama protests in Tirana, 30 hurt   •   YEMEN COAST: Somali pirates hijack ship Marsa Virgo   •   FALKLANDS: ITLOS rejects Argentina's Sea Lion bid   •   PALMEIRAS: win fourth Copa Libertadores",
     F("DejaVuSans.ttf", 15), W - 48 * S, PAPER, lh=20 * S)

# ---------- finish: downscale and save ----------
out = img.resize((1024, 1024), Image.LANCZOS)
out.save("/home/thee2/.cline/data/workspaces/chat/makefun-news-image/entry28/repo/entry.png", optimize=True)
print("saved", out.size)