#!/usr/bin/env python3
"""Draw the front page for Sunday 29 November 2026.

One 1024x1024 PNG, "THE WORLD", built only from shapes and text with
Pillow. Every story on it is a real event of 29 November 2026, as
reported that day (see README.md for the list and sources).
Run: python3 draw.py  ->  writes entry.png next to this file.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (246, 241, 227)
INK = (20, 20, 20)
NAVY = (18, 38, 74)
NAVY_LIGHT = (32, 58, 104)
RED = (178, 38, 30)
GREEN = (34, 110, 68)
TEAL = (14, 110, 105)
AMBER = (176, 112, 8)
GOLD = (214, 164, 60)
SLATE = (52, 64, 84)
WHITE = (255, 255, 255)
CREAM = (255, 252, 242)
RULE = (180, 172, 150)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_MAST = font("DejaVuSerif-Bold.ttf", 66)
F_DATE = font("DejaVuSans-Bold.ttf", 23)
F_SUB = font("DejaVuSans-Bold.ttf", 18)
F_TAG = font("DejaVuSans-Bold.ttf", 14)
F_LEAD = font("DejaVuSerif-Bold.ttf", 42)
F_DEK = font("DejaVuSans-Bold.ttf", 21)
F_BODY = font("DejaVuSans.ttf", 18)
F_HEAD = font("DejaVuSerif-Bold.ttf", 25)
F_BODY_SM = font("DejaVuSans.ttf", 16)
F_BIG = font("DejaVuSans-Bold.ttf", 62)
F_BIG_SUB = font("DejaVuSans-Bold.ttf", 17)
F_TICK = font("DejaVuSans.ttf", 15)
F_TICK_LBL = font("DejaVuSans-Bold.ttf", 14)
F_FOOT = font("DejaVuSans.ttf", 13)
F_CHART = font("DejaVuSans-Bold.ttf", 15)
F_CHART_T = font("DejaVuSans-Bold.ttf", 14)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns a list of lines."""
    lines = []
    for para in text.split("\n"):
        line = ""
        for word in para.split():
            trial = (line + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                line = trial
            else:
                if line:
                    lines.append(line)
                line = word
        if line:
            lines.append(line)
    return lines


def para(draw, xy, text, fnt, width, fill=INK, leading=5):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + leading
    return y


def tag(draw, x, y, label, fill):
    w = int(draw.textlength(label, font=F_TAG)) + 18
    draw.rounded_rectangle([x, y, x + w, y + 23], radius=4, fill=fill)
    draw.text((x + 9, y + 4), label, font=F_TAG, fill=WHITE)
    return w


def card(draw, box, fill=CREAM, outline=RULE):
    draw.rounded_rectangle(box, radius=10, fill=fill, outline=outline, width=2)


def drone(draw, cx, cy, s, fill=INK):
    """Simple quadcopter glyph, s = overall width."""
    draw.ellipse([cx - s * 0.26, cy - s * 0.14, cx + s * 0.26, cy + s * 0.14], fill=fill)
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        rx, ry = cx + dx * s * 0.52, cy + dy * s * 0.38
        draw.line([cx + dx * s * 0.2, cy + dy * s * 0.1, rx, ry], fill=fill, width=3)
        draw.ellipse([rx - s * 0.22, ry - s * 0.06, rx + s * 0.22, ry + s * 0.06],
                     outline=fill, width=3)


def ship(draw, x, y, w, h, fill=NAVY):
    """Simple cargo ship glyph in the box (x, y, w, h)."""
    hull = [(x, y + h * 0.55), (x + w, y + h * 0.55),
            (x + w * 0.88, y + h * 0.92), (x + w * 0.12, y + h * 0.92)]
    draw.polygon(hull, fill=fill)
    for i, col in enumerate((RED, GOLD, TEAL)):
        cx = x + w * (0.16 + i * 0.26)
        draw.rectangle([cx, y + h * 0.18, cx + w * 0.2, y + h * 0.55], fill=col)
    draw.rectangle([x + w * 0.72, y, x + w * 0.78, y + h * 0.55], fill=SLATE)
    for i in range(3):
        wx = x + w * (0.08 + i * 0.3)
        draw.arc([wx, y + h * 0.94, wx + w * 0.22, y + h * 1.06],
                 start=180, end=360, fill=SLATE, width=2)


def seats_chart(draw, x, y, w, h):
    """Horizontal bars: PP 133, PSOE 115, VOX 52, PP+VOX 185; 176 = majority."""
    draw.text((x, y), "SEATS IN PARLIAMENT — 350 TOTAL", font=F_CHART_T, fill=SLATE)
    rows = [("PP", 133, NAVY), ("PSOE", 115, RED), ("VOX", 52, GREEN),
            ("PP + VOX", 185, GOLD)]
    top = y + 26
    row_h = (h - 26) // len(rows)
    bar_x = x + 86
    bar_w = w - 86 - 44
    max_v = 185
    maj_x = bar_x + bar_w * 176 / max_v
    for i, (label, val, col) in enumerate(rows):
        ry = top + i * row_h
        draw.text((x, ry + 2), label, font=F_CHART, fill=INK)
        bw = bar_w * val / max_v
        draw.rectangle([bar_x, ry, bar_x + bw, ry + 22], fill=col)
        draw.text((bar_x + bw + 6, ry + 2), str(val), font=F_CHART, fill=INK)
    draw.line([maj_x, top - 4, maj_x, top + len(rows) * row_h - 6],
              fill=RED, width=2)
    lbl = "176 for a majority"
    draw.text((maj_x - 8 - draw.textlength(lbl, font=F_CHART_T),
               top + len(rows) * row_h + 2),
              lbl, font=F_CHART_T, fill=RED)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 104], fill=NAVY)
    d.text((24, 16), "THE WORLD", font=F_MAST, fill=WHITE)
    d.text((W - 24 - d.textlength("SUNDAY", font=F_DATE), 18),
           "SUNDAY", font=F_DATE, fill=GOLD)
    d.text((W - 24 - d.textlength("29 NOVEMBER 2026", font=F_DATE), 48),
           "29 NOVEMBER 2026", font=F_DATE, fill=WHITE)
    d.rectangle([0, 104, W, 108], fill=GOLD)

    # ---- lead: Spain ---------------------------------------------------
    lx, lw = 24, 560
    y = 126
    tag(d, lx, y, "ELECTION · MADRID", RED)
    y += 34
    d.text((lx, y), "SPAIN SWINGS", font=F_LEAD, fill=INK)
    d.text((lx, y + 48), "RIGHT", font=F_LEAD, fill=INK)
    y += 100
    d.text((lx, y), "Sánchez concedes as PP and Vox", font=F_DEK, fill=NAVY)
    d.text((lx, y + 26), "win a governing majority", font=F_DEK, fill=NAVY)
    y += 60
    y = para(d, (lx, y),
             "The conservative People's Party won 133 seats and the far-right "
             "Vox 52 — 185 together, past the 176 needed for a majority — "
             "ending Pedro Sánchez's eight years as prime minister. The "
             "Socialists took 115; turnout was the highest in decades.",
             F_BODY, lw)

    # seats chart, right of the lead text
    cx, cw = 620, 380
    d.line([604, 126, 604, 434], fill=RULE, width=2)
    seats_chart(d, cx, 130, cw, 300)

    d.line([24, 446, W - 24, 446], fill=RULE, width=2)

    # ---- row 2: Ukraine + Red Sea --------------------------------------
    ry = 460
    rh = 216
    # Ukraine
    card(d, [24, ry, 498, ry + rh])
    tag(d, 40, ry + 12, "WAR · UKRAINE", NAVY)
    drone(d, 440, ry + 52, 84)
    d.text((40, ry + 40), "1,246", font=F_BIG, fill=RED)
    d.text((40, ry + 106), "drones Russia says it shot", font=F_BIG_SUB, fill=INK)
    d.text((40, ry + 127), "down overnight", font=F_BIG_SUB, fill=INK)
    para(d, (40, ry + 154),
         "Strikes across Ukraine killed at least 10 people. Zelenskyy said "
         "he is ready for a ceasefire along the front line.",
         F_BODY_SM, 442)
    # Red Sea
    card(d, [526, ry, 1000, ry + rh])
    tag(d, 542, ry + 12, "CONFLICT · RED SEA", TEAL)
    ship(d, 886, ry + 24, 92, 58)
    d.text((542, ry + 42), "TROOPS TO RIYADH", font=F_HEAD, fill=INK)
    para(d, (542, ry + 78),
         "Pakistan sent troops to Saudi Arabia after Houthi attacks on "
         "Jeddah port and gas sites. The coalition downed three cruise "
         "missiles and a drone; Iran said two tankers hit mines in Hormuz.",
         F_BODY_SM, 330)

    # ---- row 3: Taiwan / Gaza / Myanmar --------------------------------
    ry2 = 690
    rh2 = 178
    cols = [(24, 316), (362, 316), (700, 300)]
    # Taiwan
    card(d, [24, ry2, 348, ry2 + rh2])
    tag(d, 40, ry2 + 12, "ELECTION · TAIPEI", NAVY_LIGHT)
    d.text((40, ry2 + 44), "DPP GAINS, KMT", font=F_HEAD, fill=INK)
    d.text((40, ry2 + 74), "HOLDS TAIPEI", font=F_HEAD, fill=INK)
    para(d, (40, ry2 + 108),
         "The ruling DPP nearly doubled the areas it controls; voters "
         "backed ending the nuclear-free policy.",
         F_BODY_SM, 292)
    # Gaza
    card(d, [362, ry2, 686, ry2 + rh2])
    tag(d, 378, ry2 + 12, "GAZA", RED)
    d.text((378, ry2 + 44), "FORCE GETS", font=F_HEAD, fill=INK)
    d.text((378, ry2 + 74), "GO-AHEAD", font=F_HEAD, fill=INK)
    para(d, (378, ry2 + 108),
         "Israel approved a pilot deployment of the stabilisation force; "
         "drone strikes injured five on Sunday.",
         F_BODY_SM, 292)
    # Myanmar
    card(d, [700, ry2, 1000, ry2 + rh2])
    tag(d, 716, ry2 + 12, "MYANMAR", AMBER)
    d.text((716, ry2 + 44), "60+ KILLED IN", font=F_HEAD, fill=INK)
    d.text((716, ry2 + 74), "AIRSTRIKES", font=F_HEAD, fill=INK)
    para(d, (716, ry2 + 108),
         "The military bombed a wedding venue, a market and a school; the "
         "toll may reach 70.",
         F_BODY_SM, 268)

    # ---- ticker ---------------------------------------------------------
    ty = 884
    d.rectangle([0, ty, W, ty + 96], fill=NAVY)
    d.text((24, ty + 10), "ALSO TODAY", font=F_TICK_LBL, fill=GOLD)
    ticker = ("Measles deaths hit a historic low, WHO says  •  Palmeiras beat "
              "Estudiantes 1–0 for a fourth Copa Libertadores  •  France win "
              "rugby's Nations Championship 40–34  •  Italy take a fourth "
              "straight Davis Cup  •  Antonelli wins the Qatar GP  •  Binance "
              "hack of ~$6.3bn blamed on North Korea  •  El Niño floods hit "
              "Peru and Ecuador  •  Uganda starts Africa's first mRNA Ebola "
              "vaccine trial")
    para(d, (24, ty + 32), ticker, F_TICK, W - 48, fill=WHITE, leading=4)

    # ---- footer ---------------------------------------------------------
    d.text((24, 992),
           "Drawn, not a photograph. Every event happened or was first reported on Sunday 29 November 2026,",
           font=F_FOOT, fill=SLATE)
    d.text((24, 1008),
           "as reported by AP, Reuters, AFP, the Guardian, BBC and Al Jazeera. One-sided claims are worded as claims.",
           font=F_FOOT, fill=SLATE)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
