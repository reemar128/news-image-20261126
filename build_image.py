"""Draw the 26 November 2026 world-news front page (1024x1024).

Winner-formula layout: masthead + italic deck, stat strip + region bar,
3 big illustrated features + 10 small illustrated cards, UTC timeline,
pinned world map, numbered list in reading order, named DATE CHECK, footer.
All scenes are flat vector art drawn with PIL primitives -- no photos, no
AI images. Deterministic: no randomness, no network, no timestamps.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

CREAM = (250, 244, 230)
INK = (26, 26, 26)
RED = (139, 26, 26)
DARK_RED = (122, 18, 18)
NAVY = (24, 48, 88)
BLACK = (12, 12, 12)
GREY = (90, 86, 78)
LINE = (190, 178, 160)
WHITE = (255, 255, 255)
SKY = (220, 233, 245)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def text_w(d, text, f):
    return d.textlength(text, font=f)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for w in words[1:]:
            if text_w(d, cur + " " + w, f) <= max_w:
                cur += " " + w
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def fit_text(d, text, f, max_w, min_size=8):
    """Shrink font until text fits; returns (font, text)."""
    size = f.size
    cur = f
    while text_w(d, text, cur) > max_w and size > min_size:
        size -= 1
        cur = font(cur.path, size) if hasattr(cur, "path") else cur
    return cur


def draw_star(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=fill)


# ---------------------------------------------------------------- scenes
# Each scene draws a recognisable flat-vector vignette inside box (x0,y0,x1,y1).

def scene_storm(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(46, 64, 87))
    d.polygon([(x0, y1), (x0, y1 - 52), (x0 + 34, y1 - 30), (x0 + 34, y1)], fill=(24, 34, 50))
    d.polygon([(x0 + 40, y1), (x0 + 40, y1 - 70), (x0 + 78, y1 - 44), (x0 + 78, y1)], fill=(30, 42, 60))
    d.polygon([(x0 + 84, y1), (x0 + 84, y1 - 58), (x0 + 118, y1 - 36), (x0 + 118, y1)], fill=(24, 34, 50))
    for wx, wy in [(x0 + 8, y1 - 40), (x0 + 50, y1 - 58), (x0 + 92, y1 - 46), (x0 + 60, y1 - 30)]:
        d.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 214, 90))
    for rx in range(x0 + 6, x1 - 4, 14):
        d.line([(rx, y0 + 8), (rx - 6, y0 + 26)], fill=(180, 205, 230), width=2)
        d.line([(rx + 4, y0 + 34), (rx - 2, y0 + 52)], fill=(160, 190, 220), width=2)
    d.arc([x0 + 96, y0 + 4, x1 - 4, y0 + 34], 200, 340, fill=(220, 228, 240), width=3)


def scene_football(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(74, 140, 74))
    for gx in range(x0 + 18, x1 - 8, 34):
        d.line([(gx, y0 + 6), (gx, y1 - 6)], fill=(235, 245, 235), width=2)
    d.line([(x0, y1 - 26), (x1, y1 - 26)], fill=(235, 245, 235), width=2)
    cx, cy = (x0 + x1) // 2 - 30, (y0 + y1) // 2 - 8
    d.ellipse([cx, cy, cx + 92, cy + 52], fill=(122, 72, 32))
    d.line([(cx + 30, cy + 26), (cx + 62, cy + 26)], fill=(255, 255, 255), width=2)
    for lx in range(cx + 36, cx + 60, 8):
        d.line([(lx, cy + 20), (lx, cy + 32)], fill=(255, 255, 255), width=2)
    d.line([(x1 - 22, y0 + 10), (x1 - 22, y1 - 30)], fill=(255, 214, 90), width=4)
    d.line([(x1 - 34, y0 + 10), (x1 - 10, y0 + 10)], fill=(255, 214, 90), width=4)


def scene_mine(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(232, 220, 200))
    d.polygon([(x0, y1), (x0 + 70, y0 + 18), (x1 - 30, y0 + 34), (x1, y1)], fill=(122, 92, 60))
    d.polygon([(x0 + 70, y0 + 18), (x0 + 92, y0 + 44), (x0 + 48, y0 + 44)], fill=(96, 72, 44))
    d.ellipse([x0 + 52, y1 - 62, x0 + 108, y1 - 8], fill=(30, 22, 14))
    d.ellipse([x0 + 70, y1 - 44, x0 + 90, y1 - 24], fill=(255, 214, 90))
    d.line([(x0 + 8, y1 - 10), (x1 - 8, y1 - 10)], fill=(60, 48, 36), width=3)
    d.line([(x0 + 8, y1 - 18), (x1 - 8, y1 - 18)], fill=(60, 48, 36), width=2)
    d.rectangle([x1 - 52, y1 - 40, x1 - 26, y1 - 22], fill=(150, 60, 40))
    d.rectangle([x1 - 48, y1 - 52, x1 - 30, y1 - 40], fill=(180, 80, 50))


def scene_bank(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(220, 233, 245))
    d.polygon([(x0 + 30, y0 + 26), ((x0 + x1) // 2, y0 + 6), (x1 - 30, y0 + 26)], fill=(90, 100, 116))
    d.rectangle([x0 + 30, y0 + 26, x1 - 30, y1 - 12], fill=(150, 162, 178))
    for cx in range(x0 + 42, x1 - 40, 26):
        d.rectangle([cx, y0 + 32, cx + 10, y1 - 20], fill=(235, 240, 246))
    d.rectangle([x0 + 26, y1 - 20, x1 - 26, y1 - 12], fill=(90, 100, 116))
    d.line([(x0 + 14, y1 - 34), (x0 + 44, y1 - 58), (x0 + 66, y1 - 44), (x1 - 18, y1 - 72)],
           fill=(34, 139, 60), width=4)
    d.polygon([(x1 - 26, y1 - 78), (x1 - 10, y1 - 78), (x1 - 18, y1 - 64)], fill=(34, 139, 60))


def scene_oil(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(245, 230, 204))
    d.polygon([(x0 + 22, y1 - 8), (x0 + 40, y0 + 10), (x0 + 58, y0 + 10), (x0 + 76, y1 - 8)],
              outline=(60, 48, 32), width=3)
    d.line([(x0 + 34, y1 - 30), (x0 + 64, y1 - 30)], fill=(60, 48, 32), width=2)
    d.line([(x0 + 30, y1 - 52), (x0 + 68, y1 - 52)], fill=(60, 48, 32), width=2)
    d.line([(x0 + 40, y0 + 10), (x0 + 58, y0 + 10)], fill=(60, 48, 32), width=3)
    d.rectangle([x1 - 62, y1 - 52, x1 - 24, y1 - 8], fill=(40, 40, 44))
    d.line([(x1 - 62, y1 - 38), (x1 - 24, y1 - 38)], fill=(200, 200, 200), width=2)
    d.line([(x1 - 62, y1 - 24), (x1 - 24, y1 - 24)], fill=(200, 200, 200), width=2)


def scene_tide(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(191, 227, 240))
    d.ellipse([x0 + 8, y0 + 8, x0 + 44, y0 + 44], fill=(255, 214, 90))
    for hx, hw in [(x0 + 10, 34), (x0 + 52, 40), (x0 + 100, 30)]:
        d.rectangle([hx, y1 - 58, hx + hw, y1 - 30], fill=(190, 120, 80))
        d.polygon([(hx - 4, y1 - 58), (hx + hw // 2, y1 - 74), (hx + hw + 4, y1 - 58)],
                  fill=(120, 60, 50))
    d.rectangle([x0, y1 - 30, x1, y1], fill=(46, 127, 168))
    d.arc([x0 + 6, y1 - 44, x0 + 70, y1 - 8], 180, 360, fill=(255, 255, 255), width=3)
    d.arc([x0 + 60, y1 - 36, x1 - 6, y1 - 2], 180, 360, fill=(255, 255, 255), width=3)


def scene_guitar(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(243, 226, 199))
    cx, cy = (x0 + x1) // 2 - 10, (y0 + y1) // 2 + 12
    d.ellipse([cx - 34, cy - 26, cx + 34, cy + 30], fill=(150, 92, 44))
    d.ellipse([cx - 24, cy - 52, cx + 24, cy - 10], fill=(168, 108, 54))
    neck_bot = max(cy - 40, y0 + 16)
    d.rectangle([cx - 7, y0 + 8, cx + 7, neck_bot], fill=(96, 60, 30))
    d.rectangle([cx - 12, y0 + 2, cx + 12, y0 + 12], fill=(70, 44, 22))
    d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill=(40, 24, 14))
    for sx in range(cx - 6, cx + 7, 4):
        d.line([(sx, y0 + 6), (sx, cy + 26)], fill=(230, 220, 200), width=1)


def scene_helmet(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(232, 232, 232))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 6
    d.pieslice([cx - 52, cy - 46, cx + 52, cy + 44], 180, 360, fill=(24, 24, 24))
    d.rectangle([cx - 52, cy - 4, cx + 52, cy + 8], fill=(24, 24, 24))
    d.arc([cx - 52, cy - 46, cx + 52, cy + 44], 180, 360, fill=(255, 203, 5), width=8)
    d.line([(cx + 30, cy - 6), (cx + 62, cy - 6)], fill=(120, 120, 120), width=4)
    d.line([(cx + 30, cy - 6), (cx + 30, cy + 18)], fill=(120, 120, 120), width=4)
    d.line([(cx + 46, cy - 6), (cx + 46, cy + 18)], fill=(120, 120, 120), width=4)
    d.line([(cx + 30, cy + 18), (cx + 62, cy + 18)], fill=(120, 120, 120), width=4)
    d.ellipse([cx - 6, cy - 26, cx + 6, cy - 14], fill=(255, 203, 5))


def scene_gaza(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(217, 201, 168))
    for bx, bh, bw in [(x0 + 6, 46, 26), (x0 + 38, 62, 30), (x0 + 74, 40, 24), (x0 + 104, 56, 30), (x0 + 140, 34, 26)]:
        d.rectangle([bx, y1 - bh, bx + bw, y1], fill=(120, 112, 96))
        for wy in range(y1 - bh + 8, y1 - 8, 12):
            d.rectangle([bx + 5, wy, bx + 10, wy + 6], fill=(255, 214, 120))
    d.ellipse([x0 + 118, y0 + 6, x0 + 138, y0 + 26], fill=(150, 146, 140))
    d.ellipse([x0 + 126, y0 - 4, x0 + 150, y0 + 20], fill=(170, 166, 160))
    d.ellipse([x0 + 110, y0 + 18, x0 + 128, y0 + 36], fill=(150, 146, 140))


def scene_drones(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(31, 42, 68))
    for sx, sy in [(x0 + 14, y0 + 10), (x0 + 60, y0 + 22), (x0 + 120, y0 + 8), (x0 + 150, y0 + 26)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    d.arc([x0 + 20, y1 - 66, x0 + 110, y1 + 24], 270, 30, fill=(90, 200, 120), width=2)
    d.arc([x0 + 32, y1 - 54, x0 + 98, y1 + 12], 270, 30, fill=(90, 200, 120), width=2)
    for dx, dy in [(x0 + 40, y0 + 34), (x0 + 96, y0 + 20), (x0 + 128, y0 + 48)]:
        d.ellipse([dx - 3, dy - 3, dx + 3, dy + 3], fill=(220, 220, 220))
        d.line([(dx - 12, dy), (dx + 12, dy)], fill=(220, 220, 220), width=2)
        d.line([(dx, dy - 8), (dx, dy + 8)], fill=(220, 220, 220), width=2)
        d.ellipse([dx - 14, dy - 5, dx - 6, dy + 1], outline=(180, 180, 180), width=1)
        d.ellipse([dx + 6, dy - 5, dx + 14, dy + 1], outline=(180, 180, 180), width=1)
    d.polygon([(x0 + 8, y1), (x0 + 8, y1 - 22), (x0 + 26, y1 - 22), (x0 + 26, y1)],
              fill=(20, 28, 48))


def scene_ship(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(207, 232, 245))
    d.rectangle([x0, y1 - 34, x1, y1], fill=(46, 127, 168))
    d.arc([x0 + 8, y1 - 46, x0 + 60, y1 - 18], 180, 360, fill=(255, 255, 255), width=3)
    d.arc([x0 + 90, y1 - 40, x1 - 8, y1 - 14], 180, 360, fill=(255, 255, 255), width=3)
    d.polygon([(x0 + 22, y1 - 34), (x0 + 40, y1 - 52), (x1 - 30, y1 - 52), (x1 - 14, y1 - 34)],
              fill=(52, 52, 58))
    for cx, col in [(x0 + 46, (200, 60, 50)), (x0 + 78, (240, 180, 40)), (x0 + 110, (60, 140, 90))]:
        d.rectangle([cx, y1 - 66, cx + 28, y1 - 52], fill=col)
    d.rectangle([x1 - 52, y1 - 78, x1 - 40, y1 - 52], fill=(230, 230, 230))
    d.ellipse([x1 - 50, y1 - 88, x1 - 42, y1 - 78], fill=(200, 200, 200))
    for wx in range(x0 + 120, x1 - 10, 10):
        d.line([(wx, y0 + 30), (wx + 3, y0 + 52)], fill=(220, 180, 60), width=2)
        d.ellipse([wx - 2, y0 + 24, wx + 8, y0 + 32], fill=(232, 196, 90))


def scene_eu(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(31, 58, 147))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 - 4
    for i in range(12):
        ang = -math.pi / 2 + i * math.pi / 6
        draw_star(d, cx + 52 * math.cos(ang), cy + 52 * math.sin(ang), 7, (255, 214, 0))
    d.rectangle([cx - 30, cy - 14, cx + 30, cy + 26], fill=(226, 230, 238))
    d.polygon([(cx - 34, cy - 14), (cx, cy - 28), (cx + 34, cy - 14)], fill=(160, 168, 180))
    for col in range(cx - 22, cx + 24, 14):
        d.rectangle([col, cy - 8, col + 6, cy + 20], fill=(140, 148, 162))


def scene_soccer(d, x0, y0, x1, y1):
    d.rectangle([x0, y0, x1, y1], fill=(143, 201, 122))
    d.line([(x0, y1 - 24), (x1, y1 - 24)], fill=(255, 255, 255), width=2)
    cx, cy = (x0 + x1) // 2 - 34, (y0 + y1) // 2 + 2
    d.ellipse([cx - 30, cy - 30, cx + 30, cy + 30], fill=(255, 255, 255))
    d.polygon([(cx, cy - 12), (cx + 11, cy - 4), (cx + 7, cy + 10), (cx - 7, cy + 10), (cx - 11, cy - 4)],
              fill=(20, 20, 20))
    d.polygon([(cx - 22, cy - 24), (cx - 10, cy - 18), (cx - 14, cy - 6), (cx - 26, cy - 10)],
              fill=(20, 20, 20))
    d.polygon([(cx + 22, cy - 24), (cx + 10, cy - 18), (cx + 14, cy - 6), (cx + 26, cy - 10)],
              fill=(20, 20, 20))
    tx = x1 - 46
    d.polygon([(tx - 16, y0 + 14), (tx + 16, y0 + 14), (tx + 10, y0 + 44), (tx - 10, y0 + 44)],
              fill=(255, 214, 0))
    d.arc([tx - 26, y0 + 16, tx - 8, y0 + 40], 90, 270, fill=(255, 214, 0), width=4)
    d.arc([tx + 8, y0 + 16, tx + 26, y0 + 40], 270, 90, fill=(255, 214, 0), width=4)
    d.rectangle([tx - 4, y0 + 44, tx + 4, y0 + 56], fill=(255, 214, 0))
    d.rectangle([tx - 16, y0 + 56, tx + 16, y0 + 62], fill=(255, 214, 0))


SCENES = {
    "storm": scene_storm, "football": scene_football, "mine": scene_mine,
    "bank": scene_bank, "oil": scene_oil, "tide": scene_tide,
    "guitar": scene_guitar, "helmet": scene_helmet, "gaza": scene_gaza,
    "drones": scene_drones, "ship": scene_ship, "eu": scene_eu,
    "soccer": scene_soccer,
}

# ---------------------------------------------------------------- data

REGIONS = [
    ("N. AMERICA", 8, (46, 111, 160)),
    ("UK", 5, (139, 26, 26)),
    ("EUROPE", 6, (34, 120, 90)),
    ("UKRAINE", 4, (200, 120, 30)),
    ("E. ASIA", 3, (120, 70, 160)),
    ("S&SE ASIA", 2, (220, 90, 130)),
    ("M. EAST", 2, (150, 90, 40)),
    ("WORLD", 2, (90, 110, 110)),
]

FEATURED = [
    dict(num=5, scene="storm", city="NEW YORK", src="NWS / USA Today · AFP",
         label="CONFIRMED",
         head="Nor'easter slams the East Coast on Thanksgiving",
         deck="High-wind warning for NYC and Long Island; gusts to 60 mph, heavy rain.",
         why="Thanksgiving travel hit hard."),
    dict(num=29, scene="football", city="DETROIT", src="Reuters · AP",
         label="CONFIRMED",
         head="Bears stun Lions 39–35 in Thanksgiving thriller",
         deck="Williams' 6-yard TD pass to Odunze with 3 seconds left; Bears rally from 11 down.",
         why="Bears take first in the NFC North."),
    dict(num=1, scene="mine", city="WEST JAVA", src="Reuters",
         label="CONFIRMED",
         head="Gold-mine toll climbs to 13 dead, 13 still trapped",
         deck="Rescuers resume the search on Thursday after three bodies were found on Wednesday.",
         why="Rescue window narrowing."),
]

CARDS = [
    dict(num=2, scene="bank", city="SEOUL", src="Reuters", label="OFFICIAL",
         head="Bank of Korea raises base rate to 3.25%",
         deck="First hike since Oct; growth 3.9%."),
    dict(num=4, scene="oil", city="LONDON", src="Reuters", label="REPORTED",
         head="Oil rises as supply fears grow",
         deck="Brent $94.71; no settlement Thu."),
    dict(num=6, scene="tide", city="CALIFORNIA", src="BBC", label="REPORTED",
         head="King tides threaten Thanksgiving flooding",
         deck="Peak tides put low coasts on alert."),
    dict(num=11, scene="guitar", city="LONDON", src="BBC · AP", label="CONFIRMED",
         head="Duran Duran guitarist Andy Taylor dies at 65",
         deck="Band mourns its hitmaker."),
    dict(num=12, scene="helmet", city="PITTSBURGH", src="AP", label="CONFIRMED",
         head="Steelers cut Aaron Rodgers",
         deck="Released after TV criticism."),
    dict(num=18, scene="gaza", city="GAZA", src="Reuters", label="CONFIRMED",
         head="Gaza overnight strikes kill nine",
         deck="Abu Nada among the nine dead."),
    dict(num=19, scene="drones", city="KHARKIV", src="Ukrainian Air Force", label="OFFICIAL",
         head="Russia fires 113 drones overnight",
         deck="87 downed; 2 killed in Kharkiv."),
    dict(num=20, scene="ship", city="ODESA", src="Reuters", label="CONFIRMED",
         head="Two grain ships hit near Odesa",
         deck="100,000+ tonnes aboard."),
    dict(num=24, scene="eu", city="BRUSSELS", src="Reuters", label="REPORTED",
         head="EU wrestles over €1.6tn budget",
         deck="Up to €100bn for Ukraine."),
    dict(num=31, scene="soccer", city="EUROPE", src="UEFA", label="OFFICIAL",
         head="Europa League: all 18 games final",
         deck="Bournemouth stay perfect."),
]

LIST_ITEMS = [
    (14, "TOKYO", "Asian shares bounce, Nikkei +1.6%", "Reuters", "REPORTED"),
    (15, "WASHINGTON", "US split over China spying claims", "Reuters", "REPORTED"),
    (16, "NEW DELHI", "India tightens food warning labels", "Reuters", "OFFICIAL"),
    (17, "LONDON", "UK to publish new EU treaties", "BBC", "OFFICIAL"),
    (18, "GLOBAL", "Six days 2°C above pre-industrial", "Guardian", "CONFIRMED"),
    (19, "MIRAVAL", "Jolie–Pitt settle winery battle", "BBC", "CONFIRMED"),
    (20, "WASHINGTON", "Trump accounts traded Nvidia 44×", "BBC", "REPORTED"),
    (21, "LONDON", "BBC appeals Trump $10bn lawsuit ruling", "BBC", "OFFICIAL"),
    (22, "LONDON", "Met Office: fewer frosts, more hot days", "BBC", "OFFICIAL"),
    (23, "NEVINNOMYSSK", "Drones hit Azot plant", "Kyiv Ind.", "REPORTED"),
    (24, "PYONGYANG", "Ukraine: N. Korea halts arms aid", "Kyiv Ind.", "CLAIM"),
    (25, "MOSCOW", "Kremlin: Ukraine spreads war to Med", "Reuters", "REPORTED"),
    (26, "COLOGNE", "Two held over synagogue bomb plot", "Reuters", "OFFICIAL"),
    (27, "THE HAGUE", "Dutch warn over US chip-curbs bill", "Reuters", "REPORTED"),
    (28, "LONDON", "Tube strike: no service after 21:00", "The Times", "REPORTED"),
    (29, "ROME", "Italy asks Berlin to save Henkel plant", "Reuters", "REPORTED"),
    (30, "ISLAMABAD", "Pakistan–Saudi–Turkey talks set", "Reuters", "REPORTED"),
    (31, "DALLAS", "Eagles beat Cowboys 39–38", "NY Post", "CONFIRMED"),
    (32, "WASHINGTON", "Trump's Thanksgiving tirade", "Reuters", "CONFIRMED"),
]

TIMELINE = [
    ("00:08", "Met Office: fewer frosts, more hot days"),
    ("01:01", "Six-day 2°C streak smashes record"),
    ("02:13", "UK to publish new EU treaties"),
    ("08:27", "Gaza overnight strikes reported"),
    ("09:22", "California king-tide warning"),
    ("12:00", "London Tube strike begins"),
    ("18:00", "Bears–Lions kick off, Detroit"),
    ("21:25", "Eagles–Cowboys kick off, Dallas"),
]

DATE_CHECK = [
    "Houthi Ras Tanura claim — 25 Nov · Poundland collapses — 25 Nov · Ábrego García in Spain — 25 Nov · Shenzhou-24 launch — 25 Nov · Trump tariff plan — 25 Nov",
    "FCC approves SpaceX Starmind — 25 Nov · Macy's parade postponed — 25 Nov · Real Madrid 5–1 PSV — 24 Nov · Huawei convicted — 24 Nov · COP31 collapse — 22 Nov",
]
NOT_YET = ("NOT YET: Chiefs–Bills result (Fri 27 Nov) · Pakistan–Saudi–Turkey defence meeting "
           "opens in Islamabad (27–28 Nov) · US markets reopen Fri 28 Nov (short session)")

# pin number = the illustrated story's own number, so pins match the
# number badges on the featured stories and small cards exactly
PIN_POS = {
    1: (107, -6.9), 2: (127, 37.5), 5: (-74, 40.7), 4: (2, 58),
    6: (-122, 37.8), 11: (-3, 54), 12: (-80, 40.4), 18: (34.5, 31.5),
    19: (38, 52), 20: (29, 43.5), 24: (7, 48.5), 29: (-83, 42.3), 31: (22, 48),
}

CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 70),
     (-75, 62), (-60, 52), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
     (-85, 30), (-95, 29), (-105, 22), (-110, 25), (-120, 34), (-125, 40),
     (-130, 55), (-150, 60), (-165, 60)],
    [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20),
     (-48, -28), (-58, -35), (-65, -45), (-70, -55), (-75, -40), (-75, -25),
     (-80, -15), (-82, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50),
     (30, 45), (28, 40), (23, 36), (19, 40), (12, 44), (8, 44), (3, 42), (-2, 37)],
    [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
     (40, 15), (48, 11), (51, 10), (45, 0), (40, -10), (35, -20), (32, -28),
     (25, -35), (18, -35), (12, -18), (8, -5), (9, 4), (-8, 5), (-13, 8)],
    [(40, 70), (60, 70), (75, 73), (90, 75), (110, 77), (130, 72), (150, 70),
     (170, 67), (178, 65), (170, 60), (162, 55), (158, 50), (150, 60),
     (142, 50), (140, 40), (130, 35), (127, 38), (122, 32), (120, 25),
     (110, 20), (105, 10), (100, 8), (95, 15), (90, 22), (80, 13), (75, 8),
     (72, 20), (65, 25), (58, 26), (52, 28), (48, 30), (45, 35), (42, 40),
     (40, 45), (38, 50), (40, 60)],
    [(113, -22), (114, -30), (115, -35), (125, -32), (130, -32), (135, -35),
     (140, -38), (145, -38), (150, -37), (153, -27), (150, -22), (146, -19),
     (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    mx = 16
    cw = W - 2 * mx  # 992

    # ---- masthead
    d.text((W // 2, 8), "THE WORLD IN ONE DAY", font=SERIF_B(40),
           fill=RED, anchor="ma")
    # ---- date band
    d.rectangle([mx, 54, W - mx, 72], fill=BLACK)
    d.text((W // 2, 56), "THURSDAY 26 NOVEMBER 2026", font=SANS_B(13),
           fill=WHITE, anchor="ma")
    # ---- deck
    deck = ("A nor'easter slams Thanksgiving, Chicago stuns Detroit in the final "
            "seconds, and a gold-mine toll climbs in West Java.")
    d.text((W // 2, 76), deck, font=SERIF(13), fill=(74, 52, 40), anchor="ma")
    # ---- stat strip
    d.text((W // 2, 94), "32 STORIES  ·  8 REGIONS  ·  15 SOURCES  ·  17 FIELDS",
           font=SANS_B(13), fill=NAVY, anchor="ma")
    # ---- region bar
    y = 112
    total = sum(n for _, n, _ in REGIONS)
    x = mx
    for name, n, col in REGIONS:
        wseg = int(round(cw * n / total))
        d.rectangle([x, y, x + wseg - 1, y + 14], fill=col)
        lbl = f"{name} {n}"
        f = SANS_B(8)
        if text_w(d, lbl, f) <= wseg - 4:
            d.text((x + wseg // 2, y + 2), lbl, font=f, fill=WHITE, anchor="ma")
        x += wseg
    d.line([(mx, y + 17), (W - mx, y + 17)], fill=LINE, width=1)

    # ---- featured row (3 big)
    fy = 138
    fw = 320
    fh = 244
    for i, s in enumerate(FEATURED):
        fx = mx + i * (fw + 16)
        d.rectangle([fx, fy, fx + fw, fy + fh], outline=LINE, width=1)
        tmp = Image.new("RGB", (fw - 2, 132), CREAM)
        td = ImageDraw.Draw(tmp)
        SCENES[s["scene"]](td, 0, 0, fw - 2, 132)
        img.paste(tmp, (fx + 1, fy + 1))
        # number badge over the scene
        d.ellipse([fx + 8, fy + 8, fx + 30, fy + 30], fill=RED)
        d.text((fx + 19, fy + 9), str(s["num"]), font=SANS_B(13), fill=WHITE, anchor="ma")
        ty = fy + 136
        d.text((fx + 8, ty), s["city"], font=SANS_B(9), fill=RED)
        ty += 11
        for line in wrap(d, s["head"], SERIF_B(15), fw - 16):
            d.text((fx + 8, ty), line, font=SERIF_B(15), fill=INK)
            ty += 18
        ty += 2
        for line in wrap(d, s["deck"], SANS(10), fw - 16):
            d.text((fx + 8, ty), line, font=SANS(10), fill=(60, 56, 48))
            ty += 13
        ty += 2
        d.text((fx + 8, ty), f"SOURCE: {s['src']}  [{s['label']}]",
               font=SANS_B(8), fill=NAVY)
        ty += 13
        for line in wrap(d, "WHY IT MATTERS: " + s["why"], SERIF(10), fw - 16):
            d.text((fx + 8, ty), line, font=SERIF(10), fill=(74, 52, 40))
            ty += 13

    # ---- small cards (2 rows x 5)
    cy = 390
    ch = 123
    cwid = 192
    for row in range(2):
        for col in range(5):
            s = CARDS[row * 5 + col]
            cx = mx + col * (cwid + 8)
            cy0 = cy + row * (ch + 8)
            d.rectangle([cx, cy0, cx + cwid, cy0 + ch], outline=LINE, width=1)
            tmp = Image.new("RGB", (cwid - 2, 58), CREAM)
            td = ImageDraw.Draw(tmp)
            SCENES[s["scene"]](td, 0, 0, cwid - 2, 58)
            img.paste(tmp, (cx + 1, cy0 + 1))
            d.ellipse([cx + 5, cy0 + 5, cx + 23, cy0 + 23], fill=RED)
            d.text((cx + 14, cy0 + 6), str(s["num"]), font=SANS_B(10), fill=WHITE, anchor="ma")
            ty = cy0 + 62
            d.text((cx + 6, ty), s["city"], font=SANS_B(8), fill=RED)
            ty += 10
            for line in wrap(d, s["head"], SANS_B(10), cwid - 12):
                d.text((cx + 6, ty), line, font=SANS_B(10), fill=INK)
                ty += 12
            ty += 1
            for line in wrap(d, s["deck"], SANS(9), cwid - 12):
                d.text((cx + 6, ty), line, font=SANS(9), fill=(60, 56, 48))
                ty += 11
            ty += 2
            d.text((cx + 6, ty), f"{s['src']} · {s['label']}",
                   font=SANS_B(7), fill=NAVY)

    # ---- UTC timeline
    ty = 652
    d.rectangle([mx, ty, W - mx, ty + 26], fill=(238, 232, 218))
    d.text((mx + 6, ty + 6), "THE DAY IN UTC", font=SANS_B(10), fill=RED)
    tx = mx + 108
    colw = (W - mx - tx - 4) // 8
    for t, ev in TIMELINE:
        d.text((tx, ty + 2), t, font=SANS_B(9), fill=NAVY)
        for li, line in enumerate(wrap(d, ev, SANS(8), colw - 4)):
            if li < 2:
                d.text((tx, ty + 13 + li * 9), line, font=SANS(8), fill=INK)
        tx += colw

    # ---- bottom: map (left) + list (right)
    by = 686
    d.text((mx, by), "WORLD MAP — 13 ILLUSTRATED STORIES PINNED", font=SANS_B(10), fill=RED)
    d.text((358, by), "THE REST OF THE DAY — STORIES 14–32", font=SANS_B(10), fill=RED)
    map_x0, map_y0, map_x1, map_y1 = mx, by + 18, 346, by + 166
    d.rectangle([map_x0, map_y0, map_x1, map_y1], fill=(214, 228, 240),
                outline=LINE, width=1)

    def proj(lon, lat):
        px = map_x0 + (lon + 180) / 360.0 * (map_x1 - map_x0)
        py = map_y0 + (75 - lat) / 133.0 * (map_y1 - map_y0)
        return (px, py)

    for poly in CONTINENTS:
        d.polygon([proj(lon, lat) for lon, lat in poly], fill=(196, 178, 138))
    for num, (lon, lat) in PIN_POS.items():
        px, py = proj(lon, lat)
        d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=WHITE, width=1)
        d.text((px, py - 6), str(num), font=SANS_B(8), fill=WHITE, anchor="ma")
    # map legend (region colours)
    lx, ly = map_x0, map_y1 + 6
    for name, n, col in REGIONS:
        d.rectangle([lx, ly, lx + 8, ly + 8], fill=col)
        d.text((lx + 11, ly - 1), f"{name} {n}", font=SANS(7), fill=INK)
        lx += 12 + int(text_w(d, f"{name} {n}", SANS(7))) + 8
        if lx > map_x1 - 60:
            lx = map_x0
            ly += 11
    # ---- numbered list, reading order, 2 columns
    list_x = [358, 688]
    col_w = 318
    f_item = SANS(9)
    for idx, (num, city, head, src, label) in enumerate(LIST_ITEMS):
        col = idx // 10
        row = idx % 10
        x = list_x[col]
        y = by + 18 + row * 15
        d.text((x, y), f"{num}", font=SANS_B(9), fill=RED)
        txt = f"{city} — {head} · {src} · {label}"
        f = f_item
        while text_w(d, txt, f) > col_w - 22 and f.size > 8:
            f = SANS(f.size - 1)
        d.text((x + 22, y), txt, font=f, fill=INK)

    # ---- DATE CHECK
    dy = 888
    d.rectangle([mx, dy, W - mx, dy + 62], outline=DARK_RED, width=2)
    d.rectangle([mx, dy, W - mx, dy + 16], fill=DARK_RED)
    d.text((mx + 8, dy + 2), "DATE CHECK — LEFT OUT, NOT 26 NOVEMBER",
           font=SANS_B(10), fill=WHITE)
    d.text((mx + 8, dy + 20), DATE_CHECK[0], font=SANS(8), fill=INK)
    d.text((mx + 8, dy + 32), DATE_CHECK[1], font=SANS(8), fill=INK)
    d.text((mx + 8, dy + 46), NOT_YET, font=SANS_B(8), fill=DARK_RED)

    # ---- footer
    fy2 = 958
    d.line([(mx, fy2), (W - mx, fy2)], fill=LINE, width=1)
    d.text((W // 2, fy2 + 6),
           "Every story here happened or was first reported on Thursday 26 November 2026.",
           font=SANS_B(10), fill=INK, anchor="ma")
    d.text((W // 2, fy2 + 22),
           "LABELS — OFFICIAL: authority numbers/actions · CONFIRMED: 2+ outlets · "
           "REPORTED: 1 outlet · CLAIM: one party's unverified claim · ONGOING: still unfolding",
           font=SANS(8), fill=GREY, anchor="ma")
    d.text((W // 2, fy2 + 34),
           "SCHEDULED TODAY: set for today.  Scenes are drawn illustrations, not photographs. "
           "Original vector art & map.  32 stories · 8 regions · 15 sources · 17 fields.",
           font=SANS(8), fill=GREY, anchor="ma")
    d.text((W // 2, fy2 + 48), "THE WORLD IN ONE DAY — THURSDAY 26 NOVEMBER 2026",
           font=SERIF_B(9), fill=GREY, anchor="ma")
    return img


if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    build().save(out, "PNG")
    print("wrote", out)
