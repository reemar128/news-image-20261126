#!/usr/bin/env python3
"""Build the news-image-20261126 entry: a one-page newspaper front page
summing up Thursday 26 November 2026 in 32 verified stories.

Deterministic: solid colours, DejaVu fonts, no randomness, no network,
no timestamps. Two runs produce byte-identical PNGs.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (163, 22, 33)
NAVY = (31, 58, 95)
GREY = (110, 110, 104)
LIGHT = (232, 227, 216)
MAP_BG = (214, 222, 226)
MAP_LAND = (178, 190, 168)
MAP_LINE = (107, 122, 107)
WHITE = (255, 255, 255)
BLACK = (12, 12, 12)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, xy, text, fnt, width, fill, leading=None, max_lines=None):
    x, y = xy
    leading = leading or int(fnt.size * 1.28)
    lines = wrap(draw, text, fnt, width)
    if max_lines:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x0, x1, y, fill=INK, width=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- continents
# Rough equirectangular polygons: (lon, lat) -> map panel coords.
def project(lon, lat, x0, y0, mw, mh):
    x = x0 + (lon + 170.0) / 360.0 * mw
    y = y0 + (75.0 - lat) / 130.0 * mh
    return (x, y)


CONTINENTS = [
    # North America
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 80), (-85, 70),
     (-75, 62), (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40), (-125, 49),
     (-140, 60), (-165, 60)],
    # Greenland
    [(-45, 60), (-30, 68), (-20, 70), (-35, 76), (-55, 74), (-58, 64)],
    # South America
    [(-80, 10), (-70, 12), (-60, 8), (-50, 0), (-40, -5), (-35, -10),
     (-40, -20), (-48, -28), (-58, -35), (-65, -45), (-70, -55), (-75, -40),
     (-80, -20), (-80, -5)],
    # Europe
    [(-10, 36), (0, 44), (-5, 48), (0, 51), (8, 55), (10, 57), (18, 56),
     (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50), (30, 45),
     (23, 40), (15, 38), (8, 44), (3, 42), (-2, 37), (-9, 38)],
    # Africa
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (48, 11), (51, 10), (44, 0), (40, -10), (35, -20), (32, -29),
     (20, -35), (15, -27), (12, -18), (9, -2), (9, 4), (-8, 5), (-15, 12)],
    # Asia
    [(30, 70), (45, 68), (60, 70), (70, 72), (90, 75), (110, 77), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (150, 60), (142, 50), (140, 40), (130, 35), (127, 35), (122, 30),
     (120, 22), (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
     (80, 8), (77, 8), (72, 20), (66, 25), (60, 25), (55, 26), (50, 29),
     (48, 30), (44, 29), (40, 32), (36, 36), (30, 36), (27, 40), (28, 45),
     (30, 50), (32, 55), (35, 60), (40, 65)],
    # Australia
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (146, -39), (150, -37), (153, -32), (153, -27), (146, -19),
     (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (114, -21)],
]

# (number, lon, lat, short label)
MARKERS = [
    (1, 107.0, -6.5, "West Java mine"),
    (2, 127.0, 37.5, "Seoul rates"),
    (3, 41.9, 44.6, "Nevinnomyssk plant"),
    (4, 34.5, 31.5, "Gaza strikes"),
    (5, 30.5, 50.4, "Kyiv / Kharkiv"),
    (6, -83.0, 42.3, "Detroit: Bears win"),
    (7, 4.4, 50.8, "EU budget, Brussels"),
]

TIMELINE = [
    ("00:30", "Asia shares"),
    ("02:00", "BoK raises rates"),
    ("08:27", "Gaza strikes"),
    ("17:45", "Europa League"),
    ("18:00", "Bears-Lions"),
    ("21:30", "Eagles-Cowboys"),
]

STATS = [
    ("BRENT $94.71", "OIL, UP THU"),
    ("3.25%", "BANK OF KOREA RATE"),
    ("NIKKEI +1.6%", "ASIAN SHARES"),
    ("113 / 87", "DRONES / DOWNED"),
    ("39-35", "BEARS BEAT LIONS"),
]

FEATURES = [
    # (number, kicker, headline, deck)
    (19, "UKRAINE", "Russia's overnight barrage: 113 drones, 87 downed",
     "Iskander and Tsirkon missiles hit 20 sites into Thursday; two killed "
     "in Kharkiv as air defences down 87 of the drones."),
    (1, "INDONESIA", "West Java mine toll rises to 13",
     "Thirteen still trapped as rescuers resume the search on Thursday."),
    (2, "SOUTH KOREA", "Seoul raises rates to 3.25%",
     "Bank of Korea resumes tightening; 2026 growth forecast lifted to 3.9%."),
    (17, "RUSSIA", "Drones hit fertilizer plant",
     "30+ explosions at Nevinnomyssk Azot overnight into Thursday."),
    (18, "GAZA", "Nine killed in Gaza overnight",
     "Strikes continue despite the year-old ceasefire."),
    (29, "NFL", "Bears stun Lions 39-35",
     "Williams finds Odunze with three seconds left at Ford Field."),
    (24, "EUROPE", "EU wrestles over \u20ac1.6tn budget",
     "Up to \u20ac100bn for Ukraine on the table at Thursday's summit."),
]

# (number, column header, headline)
LIST_COLS = [
    ("WAR & DIPLOMACY", [
        (20, "Russia hits two grain ships near Odesa"),
        (21, "Ukraine says North Korea pauses military aid to Russia"),
        (22, "Kremlin accuses Ukraine of spreading war to Med, Baltic"),
        (23, "Cologne synagogue bomb plot: two arrested"),
        (25, "Dutch minister warns US chip-curbs bill hurts Europe"),
        (28, "Pakistan, Saudi, Turkey to meet on defence pact"),
        (9, "UK to publish new EU treaties, 10-year exit clause"),
    ]),
    ("MARKETS & CLIMATE", [
        (3, "Asian shares bounce: Nikkei +1.6%, Kospi +1.9%"),
        (4, "Oil rises on supply fears; Brent $94.71, WTI $84.03"),
        (10, "Six straight days 2\u00b0C above pre-industrial levels"),
        (16, "UK Met Office: fewer frosts, more hot days ahead"),
        (27, "Italy asks Germany to act on Henkel plant closure"),
        (7, "US officials split over Chinese spying claims"),
    ]),
    ("EUROPE & AMERICAS", [
        (5, "Nor'easter batters US East Coast on Thanksgiving"),
        (6, "California warns of flooding as king tides peak"),
        (8, "India court orders separate front-of-pack food labels"),
        (26, "London Tube strike: 24-hour RMT walkout from noon"),
        (30, "Eagles edge Cowboys 39-38 on Thanksgiving"),
        (32, "Trump posts grievance-filled Thanksgiving message"),
    ]),
    ("CULTURE & SPORT", [
        (11, "Duran Duran guitarist Andy Taylor dies at 65"),
        (12, "Steelers cut Aaron Rodgers after TV outburst"),
        (13, "Jolie and Pitt settle French winery battle"),
        (14, "Trump accounts traded Nvidia shares 44 times"),
        (15, "BBC appeals ruling on Trump's $10bn lawsuit"),
        (31, "Europa League: all 18 Matchday 5 games final"),
    ]),
]


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 24  # outer margin
    R = W - M

    # ---- top accent rule
    d.rectangle([0, 0, W, 8], fill=RED)

    # ---- masthead
    title = "THE WORLD IN ONE DAY"
    f_title = SERIF_B(50)
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 16), title, font=f_title, fill=INK)
    sub = "ONE DAY  \u2022  ONE PAGE  \u2022  EVERY STORY VERIFIED"
    f_sub = SANS_B(11)
    sw = d.textlength(sub, font=f_sub)
    d.text(((W - sw) / 2, 74), sub, font=f_sub, fill=GREY)

    # ---- date band
    d.rectangle([M, 96, R, 128], fill=BLACK)
    f_band = SANS_B(19)
    d.text((M + 12, 104), "THURSDAY 26 NOVEMBER 2026", font=f_band, fill=WHITE)
    right = "32 STORIES  \u2022  7 REGIONS"
    rw = d.textlength(right, font=f_band)
    d.text((R - 12 - rw, 104), right, font=f_band, fill=WHITE)

    # ---- numbers strip
    y0, y1 = 136, 188
    n = len(STATS)
    bw = (R - M - (n - 1) * 10) / n
    f_val = SANS_B(23)
    f_lab = SANS_B(10)
    for i, (val, lab) in enumerate(STATS):
        x0 = M + i * (bw + 10)
        d.rectangle([x0, y0, x0 + bw, y1], outline=INK, width=1)
        d.rectangle([x0, y0, x0 + bw, y0 + 3], fill=RED)
        vw = d.textlength(val, font=f_val)
        d.text((x0 + (bw - vw) / 2, y0 + 10), val, font=f_val, fill=NAVY)
        lw = d.textlength(lab, font=f_lab)
        d.text((x0 + (bw - lw) / 2, y0 + 38), lab, font=f_lab, fill=GREY)

    # ---- featured section
    fy = 200
    d.text((M, fy), "THE DAY'S SEVEN", font=SANS_B(13), fill=RED)
    rule(d, M, R, fy + 20, fill=INK, width=2)
    fy += 28

    # big feature, left
    bx0, bx1 = M, 500
    num, kick, head, deck = FEATURES[0]
    d.text((bx0, fy), kick, font=SANS_B(11), fill=RED)
    # number badge: top-right of the big feature, aligned with kicker
    d.ellipse([bx1 - 26, fy - 2, bx1, fy + 24], fill=RED)
    _tw = d.textlength(str(num), font=SANS_B(13))
    d.text((bx1 - 13 - _tw / 2, fy + 3), str(num), font=SANS_B(13),
           fill=WHITE)
    y = draw_wrapped(d, (bx0, fy + 18), head, SERIF_B(25),
                     bx1 - bx0, INK, leading=29, max_lines=3)
    y = draw_wrapped(d, (bx0, y + 8), deck, SANS(14),
                     bx1 - bx0, INK, leading=18, max_lines=4)

    # six small features, right: 2 columns x 3 rows
    gx0 = 524
    colw = (R - gx0 - 16) / 2
    f_kick = SANS_B(10)
    f_head = SANS_B(15)
    f_deck = SANS(12)
    for i, (num, kick, head, deck) in enumerate(FEATURES[1:]):
        col = i % 2
        row = i // 2
        x = gx0 + col * (colw + 16)
        yy = fy + row * 88
        d.text((x, yy), kick, font=f_kick, fill=RED)
        # number badge: top-right of the cell, aligned with the kicker
        d.ellipse([x + colw - 20, yy - 2, x + colw + 2, yy + 20], fill=NAVY)
        _tw = d.textlength(str(num), font=SANS_B(11))
        d.text((x + colw - 9 - _tw / 2, yy + 2), str(num), font=SANS_B(11),
               fill=WHITE)
        yy = draw_wrapped(d, (x, yy + 15), head, f_head, colw, INK,
                          leading=18, max_lines=2)
        draw_wrapped(d, (x, yy + 3), deck, f_deck, colw, GREY,
                     leading=15, max_lines=2)

    # ---- map panel
    my0, my1 = 476, 636
    d.rectangle([M, my0, R, my1], fill=MAP_BG)
    d.text((M + 10, my0 + 8), "WHERE IT HAPPENED", font=SANS_B(12), fill=NAVY)
    map_x0, map_y0, map_w, map_h = M + 10, my0 + 30, 620, 118
    for poly in CONTINENTS:
        pts = [project(lon, lat, map_x0, map_y0, map_w, map_h)
               for lon, lat in poly]
        d.polygon(pts, fill=MAP_LAND, outline=MAP_LINE)
    f_num = SANS_B(11)
    for num, lon, lat, _label in MARKERS:
        cx, cy = project(lon, lat, map_x0, map_y0, map_w, map_h)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED,
                  outline=WHITE, width=2)
        tw = d.textlength(str(num), font=f_num)
        d.text((cx - tw / 2, cy - 7), str(num), font=f_num, fill=WHITE)
    # legend, right of map
    lx = 668
    f_leg = SANS(12)
    f_legb = SANS_B(12)
    for i, (num, _lon, _lat, label) in enumerate(MARKERS):
        yy = my0 + 32 + i * 18
        d.ellipse([lx, yy, lx + 15, yy + 15], fill=RED)
        tw = d.textlength(str(num), font=SANS_B(10))
        d.text((lx + (15 - tw) / 2, yy + 2), str(num), font=SANS_B(10),
               fill=WHITE)
        d.text((lx + 22, yy + 1), label, font=f_leg, fill=INK)

    # ---- timeline strip
    ty0, ty1 = 644, 692
    d.text((M, ty0 + 2), "THURSDAY IN UTC", font=SANS_B(12), fill=RED)
    rule(d, M, R, ty0 + 22, fill=INK, width=1)
    seg = (R - M) / len(TIMELINE)
    f_time = SANS_B(13)
    f_tlab = SANS(11)
    for i, (t, label) in enumerate(TIMELINE):
        x = M + i * seg + 4
        d.text((x, ty0 + 28), t, font=f_time, fill=NAVY)
        tw = d.textlength(t, font=f_time)
        draw_wrapped(d, (x + tw + 6, ty0 + 29), label, f_tlab,
                     seg - tw - 14, INK, leading=13, max_lines=1)

    # ---- list section
    ly = 700
    d.text((M, ly), "THE REST OF THE DAY \u2014 STORIES 8\u201332",
           font=SANS_B(13), fill=RED)
    rule(d, M, R, ly + 20, fill=INK, width=2)
    ly += 28
    colw = (R - M - 3 * 14) / 4
    f_col = SANS_B(11)
    f_item = SANS(12)
    f_numb = SANS_B(12)
    for ci, (header, items) in enumerate(LIST_COLS):
        x = M + ci * (colw + 14)
        d.text((x, ly), header, font=f_col, fill=NAVY)
        yy = ly + 18
        for num, head in items:
            d.text((x, yy), f"{num}.", font=f_numb, fill=RED)
            draw_wrapped(d, (x + 24, yy), head, f_item, colw - 24, INK,
                         leading=14, max_lines=2)
            yy += 31

    # ---- date check + footer
    by0 = 978
    rule(d, M, R, by0, fill=INK, width=2)
    d.rectangle([M, by0 + 6, R, by0 + 38], fill=LIGHT)
    check = ("DATE CHECK \u2014 Every story on this page happened on Thursday "
             "26 November 2026. US markets were closed for Thanksgiving; "
             "no Friday news is included.")
    draw_wrapped(d, (M + 10, by0 + 11), check, SANS_B(11), R - M - 20, INK,
                 leading=14, max_lines=2)
    foot = "THE WORLD IN ONE DAY  \u2022  Sources: Reuters, AP, BBC, Guardian, UEFA"
    fw = d.textlength(foot, font=SANS(10))
    d.text(((W - fw) / 2, 1024 - 14), foot, font=SANS(10), fill=GREY)

    return img


def main():
    img = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size, img.mode)


if __name__ == "__main__":
    main()
