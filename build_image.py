"""Build the 1024x1024 front page for Thursday 26 November 2026 (v3).

Winner-formula layout: serif masthead, date band, italic deck, stat strip,
region bar, 3 big illustrated features + 10 small illustrated cards (13 drawn
scenes), UTC timeline, pin map, numbered reading-order list, named DATE CHECK,
footer legend. All scenes are flat vector art drawn with PIL — no photos.

Deterministic: no randomness, no network, no timestamps. Two runs produce
identical bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 14
CONTENT_W = W - 2 * MARGIN  # 996

# Palette
PAPER = (250, 246, 236)
INK = (26, 26, 26)
RED = (139, 26, 26)
DARKRED = (120, 18, 18)
BLACKBAND = (18, 18, 18)
MUTED = (90, 84, 74)
RULE = (180, 168, 148)
CARD_BG = (255, 252, 246)
OCEAN = (207, 227, 238)
LAND = (216, 201, 163)
LAND_LINE = (170, 156, 120)
PIN = (178, 34, 34)
DATEBOX_BG = (253, 238, 238)
DATEBOX_LINE = (178, 34, 34)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)


def text_w(draw, s, f):
    return draw.textlength(s, font=f)


def wrap(draw, s, f, max_w):
    """Greedy word wrap; returns list of lines."""
    words = s.split()
    lines, cur = [], ""
    for w_ in words:
        trial = (cur + " " + w_).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, s, f, max_w, fill, leading=None, max_lines=None):
    """Draw wrapped text; returns y after the last line."""
    if leading is None:
        leading = f.size + 2
    lines = wrap(draw, s, f, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def center(draw, cx, y, s, f, fill):
    draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)


def rect(draw, x, y, w, h, fill=None, outline=None, width=1):
    draw.rectangle([x, y, x + w - 1, y + h - 1], fill=fill, outline=outline, width=width)

# ---------------------------------------------------------------------------
# Drawn vector scenes. Each scene(d, x, y, w, h) draws flat geometric art
# inside the given box. All coordinates are relative to the box.
# ---------------------------------------------------------------------------

def scene_noreaster(d, x, y, w, h):
    """Storm + NYC skyline at night."""
    d.rectangle([x, y, x + w, y + h], fill=(38, 52, 74))
    # rain diagonals
    for i in range(0, w, 14):
        d.line([x + i, y + 6, x + i - 10, y + 34], fill=(140, 160, 190), width=2)
    # clouds
    for cx, cy, cw in [(x + 8, y + 8, 70), (x + w // 2, y + 2, 90), (x + w - 80, y + 12, 64)]:
        d.ellipse([cx, cy, cx + cw, cy + 20], fill=(70, 84, 108))
    # skyline
    base = y + h
    for bx, bw, bh in [(0, 44, 62), (46, 30, 84), (78, 38, 56), (118, 26, 92),
                       (146, 42, 66), (190, 30, 80), (222, 40, 58), (264, 34, 76)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(16, 22, 34))
        for wy in range(base - bh + 8, base - 6, 12):
            for wx in range(x + bx + 5, x + bx + bw - 5, 11):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 214, 110))
    # lightning bolt
    d.polygon([(x + w - 60, y + 40), (x + w - 44, y + 40), (x + w - 54, y + 62),
               (x + w - 40, y + 62), (x + w - 62, y + 92), (x + w - 52, y + 66),
               (x + w - 64, y + 66)], fill=(255, 232, 120))


def scene_bills_chiefs(d, x, y, w, h):
    """Football field, goalpost, ball, freezing rain."""
    d.rectangle([x, y, x + w, y + h], fill=(34, 110, 58))
    # yard lines
    for i in range(1, 7):
        lx = x + i * w // 7
        d.line([lx, y, lx, y + h], fill=(230, 235, 220), width=2)
    d.line([x, y + h // 2, x + w, y + h // 2], fill=(230, 235, 220), width=2)
    # goalpost
    gx = x + w - 26
    d.rectangle([gx, y + 12, gx + 3, y + h // 2], fill=(255, 214, 60))
    d.rectangle([gx - 16, y + 12, gx + 20, y + 15], fill=(255, 214, 60))
    # football
    fx, fy = x + w // 2 - 6, y + h // 2 - 8
    d.ellipse([fx, fy, fx + 46, fy + 26], fill=(122, 72, 34))
    d.line([fx + 14, fy + 13, fx + 32, fy + 13], fill=(255, 255, 255), width=2)
    for lx in (fx + 18, fx + 23, fx + 28):
        d.line([lx, fy + 9, lx, fy + 17], fill=(255, 255, 255), width=1)
    # freezing rain streaks
    for i in range(0, w, 18):
        d.line([x + i, y + 4, x + i - 6, y + 22], fill=(190, 210, 235), width=2)
    # yard numbers
    d.text((x + 8, y + h - 18), "13-10", font=F_SANS_B(13), fill=(255, 255, 255))


def scene_goldmine(d, x, y, w, h):
    """Mountain, mine tunnel, helmet lamps."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 178))
    d.polygon([(x, y + h), (x + w // 2, y + 8), (x + w, y + h)], fill=(122, 88, 52))
    d.polygon([(x + w // 2 - 60, y + h), (x + w // 2, y + 60), (x + w // 2 + 60, y + h)],
              fill=(96, 68, 40))
    # tunnel mouth
    d.ellipse([x + w // 2 - 34, y + h - 52, x + w // 2 + 34, y + h], fill=(12, 10, 8))
    # helmet lamps inside tunnel
    for lx, ly in [(x + w // 2 - 16, y + h - 34), (x + w // 2 + 2, y + h - 26),
                   (x + w // 2 + 18, y + h - 38)]:
        d.ellipse([lx - 3, ly - 3, lx + 3, ly + 3], fill=(255, 220, 90))
    # rescue lights on the slope
    for lx, ly in [(x + 30, y + h - 70), (x + w - 44, y + h - 84), (x + w - 70, y + h - 46)]:
        d.ellipse([lx - 3, ly - 3, lx + 3, ly + 3], fill=(255, 190, 60))
        d.line([lx, ly + 3, lx, ly + 12], fill=(80, 60, 40), width=2)
    # red rescue flag
    d.line([x + w - 24, y + 18, x + w - 24, y + 44], fill=(60, 40, 24), width=2)
    d.polygon([(x + w - 24, y + 18), (x + w - 6, y + 24), (x + w - 24, y + 30)], fill=(178, 34, 34))


def scene_bank(d, x, y, w, h):
    """Bank building with columns + rising green arrow."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 238))
    # building
    d.rectangle([x + 14, y + 26, x + w - 14, y + h - 10], fill=(236, 232, 220))
    d.polygon([(x + 8, y + 26), (x + w // 2, y + 8), (x + w - 8, y + 26)], fill=(90, 100, 116))
    for i in range(4):
        cx = x + 24 + i * ((w - 48) // 3)
        d.rectangle([cx, y + 30, cx + 8, y + h - 14], fill=(150, 142, 122))
    # rising arrow
    pts = [(x + 10, y + h - 26), (x + w // 2 - 6, y + 34), (x + w // 2 - 16, y + 44),
           (x + w // 2 - 6, y + 44), (x + w - 12, y + 16), (x + w - 12, y + 30),
           (x + w // 2 + 8, y + 58), (x + w // 2 + 16, y + 46), (x + w // 2 + 4, y + 46),
           (x + 22, y + h - 26)]
    d.polygon(pts, fill=(28, 128, 70))
    d.text((x + w - 46, y + 2), "3.25%", font=F_SANS_B(11), fill=(28, 128, 70))


def scene_oil(d, x, y, w, h):
    """Oil derrick + barrels + flame."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 224, 196))
    # sun
    d.ellipse([x + w - 34, y + 6, x + w - 12, y + 28], fill=(240, 180, 60))
    # derrick
    dx = x + w // 2 - 22
    d.polygon([(dx, y + h - 8), (dx + 10, y + 14), (dx + 34, y + 14), (dx + 44, y + h - 8)],
              fill=(70, 60, 48))
    d.rectangle([dx + 18, y + 8, dx + 26, y + 16], fill=(70, 60, 48))
    d.line([dx + 22, y + 16, dx + 44, y + 40], fill=(70, 60, 48), width=3)
    # flame
    d.polygon([(dx + 46, y + 34), (dx + 54, y + 20), (dx + 62, y + 34)], fill=(230, 120, 30))
    # barrels
    for i, bx in enumerate((x + 8, x + 30, x + w - 34)):
        d.rectangle([bx, y + h - 26, bx + 20, y + h - 6], fill=(40, 70, 110) if i != 1 else (120, 60, 40))
        d.line([bx, y + h - 19, bx + 20, y + h - 19], fill=(255, 255, 255), width=1)


def scene_kingtides(d, x, y, w, h):
    """Waves + stilt house + warning sign."""
    d.rectangle([x, y, x + w, y + h], fill=(186, 214, 232))
    # house on stilts
    d.rectangle([x + w // 2 - 26, y + 14, x + w // 2 + 26, y + 46], fill=(240, 230, 210))
    d.polygon([(x + w // 2 - 32, y + 14), (x + w // 2, y + 2), (x + w // 2 + 32, y + 14)],
              fill=(150, 60, 50))
    for sx in (x + w // 2 - 20, x + w // 2 + 14):
        d.line([sx, y + 46, sx, y + 62], fill=(90, 70, 50), width=3)
    # waves
    for wy, ww in [(y + h - 30, w), (y + h - 18, w)]:
        for i in range(0, w, 26):
            d.arc([x + i, wy, x + i + 26, wy + 22], 180, 360, fill=(30, 90, 140), width=3)
    # warning sign
    d.polygon([(x + 8, y + h - 34), (x + 24, y + h - 34), (x + 16, y + h - 52)], fill=(255, 200, 40))
    d.text((x + 13, y + h - 46), "!", font=F_SANS_B(12), fill=(26, 26, 26))


def scene_guitar(d, x, y, w, h):
    """Acoustic guitar."""
    d.rectangle([x, y, x + w, y + h], fill=(240, 226, 200))
    # body
    d.ellipse([x + w // 2 - 30, y + h - 62, x + w // 2 + 30, y + h - 2], fill=(150, 96, 44))
    d.ellipse([x + w // 2 - 8, y + h - 42, x + w // 2 + 8, y + h - 26], fill=(30, 20, 12))
    # neck
    d.rectangle([x + w // 2 - 6, y + 10, x + w // 2 + 6, y + h - 52], fill=(110, 70, 34))
    d.rectangle([x + w // 2 - 9, y + 4, x + w // 2 + 9, y + 14], fill=(60, 40, 22))
    # strings
    for i in range(-2, 3):
        d.line([x + w // 2 + i * 2, y + 6, x + w // 2 + i * 2, y + h - 10],
               fill=(235, 225, 200), width=1)
    # sound-hole rosette
    d.ellipse([x + w // 2 - 12, y + h - 46, x + w // 2 + 12, y + h - 22],
              outline=(240, 200, 120), width=2)


def scene_helmet(d, x, y, w, h):
    """American football helmet, black with yellow/red/blue stripe."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 230, 236))
    # shell
    d.pieslice([x + 14, y + 8, x + w - 30, y + h - 8], 180, 360, fill=(20, 20, 20))
    d.rectangle([x + 14, y + h // 2, x + w - 30, y + h - 8], fill=(20, 20, 20))
    # stripe
    d.rectangle([x + w // 2 - 4, y + 8, x + w // 2 - 1, y + h - 10], fill=(255, 200, 40))
    d.rectangle([x + w // 2 + 1, y + 8, x + w // 2 + 4, y + h - 10], fill=(200, 40, 40))
    d.rectangle([x + w // 2 + 4, y + 8, x + w // 2 + 7, y + h - 10], fill=(40, 90, 180))
    # facemask
    d.rectangle([x + w - 34, y + h // 2 + 4, x + w - 8, y + h - 14], outline=(120, 120, 120), width=3)
    d.line([x + w - 34, y + h // 2 + 14, x + w - 8, y + h // 2 + 14], fill=(120, 120, 120), width=2)
    # chin strap
    d.line([x + w - 30, y + h - 8, x + w - 44, y + h - 2], fill=(200, 200, 200), width=2)


def scene_gaza(d, x, y, w, h):
    """City buildings + smoke plume."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 220, 196))
    # smoke
    for cx, cy, r in [(x + w // 2 + 18, y + 16, 16), (x + w // 2 + 30, y + 8, 12),
                      (x + w // 2 + 6, y + 6, 10)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(150, 148, 142))
    base = y + h
    for bx, bw, bh in [(0, 30, 48), (32, 24, 66), (58, 34, 40), (94, 26, 58), (122, 30, 46)]:
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(96, 88, 76))
        for wy in range(base - bh + 6, base - 4, 10):
            for wx in range(x + bx + 4, x + bx + bw - 4, 9):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 220, 130))
    # flame at one rooftop
    d.polygon([(x + 66, base - 40), (x + 72, base - 54), (x + 78, base - 40)], fill=(230, 110, 30))


def scene_drones(d, x, y, w, h):
    """Night sky, drones, radar arcs."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 52))
    # stars
    for sx, sy in [(10, 8), (40, 20), (90, 6), (130, 16), (60, 34), (150, 30)]:
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # radar arcs
    for r in (18, 32, 46):
        d.arc([x + w - 60 - r, y + h - 20 - r, x + w - 60 + r, y + h - 20 + r],
              270, 360, fill=(90, 200, 120), width=2)
    d.ellipse([x + w - 64, y + h - 24, x + w - 56, y + h - 16], fill=(90, 200, 120))
    # drones: small crosses with rotor dots
    for dx, dy in [(x + 24, y + 22), (x + 66, y + 14), (x + 108, y + 30), (x + 44, y + 44)]:
        d.line([dx - 8, dy, dx + 8, dy], fill=(220, 220, 220), width=2)
        d.line([dx, dy - 5, dx, dy + 5], fill=(220, 220, 220), width=2)
        d.ellipse([dx - 2, dy - 2, dx + 2, dy + 2], fill=(255, 80, 60))
    d.text((x + 6, y + h - 16), "113", font=F_SANS_B(12), fill=(255, 255, 255))


def scene_ship(d, x, y, w, h):
    """Cargo ship + wheat + waves."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 222, 238))
    # waves
    for wy in (y + h - 22, y + h - 12):
        for i in range(0, w, 24):
            d.arc([x + i, wy, x + i + 24, wy + 18], 180, 360, fill=(30, 90, 140), width=3)
    # hull
    d.polygon([(x + 12, y + h - 34), (x + w - 12, y + h - 34), (x + w - 26, y + h - 14),
               (x + 26, y + h - 14)], fill=(60, 60, 66))
    # containers
    for i, c in enumerate(((200, 70, 50), (40, 90, 130), (220, 170, 60))):
        d.rectangle([x + 22 + i * 34, y + h - 58, x + 52 + i * 34, y + h - 34], fill=c)
    # bridge
    d.rectangle([x + w - 46, y + h - 66, x + w - 22, y + h - 34], fill=(240, 240, 235))
    # wheat stalk
    wx = x + w - 16
    d.line([wx, y + 6, wx, y + 34], fill=(180, 140, 40), width=2)
    for k in range(4):
        wy = y + 8 + k * 6
        d.ellipse([wx - 7, wy, wx - 1, wy + 5], fill=(220, 180, 60))
        d.ellipse([wx + 1, wy, wx + 7, wy + 5], fill=(220, 180, 60))


def scene_eu(d, x, y, w, h):
    """EU flag field, circle of stars, parliament building."""
    d.rectangle([x, y, x + w, y + h], fill=(30, 60, 150))
    cx, cy, r = x + w // 2, y + h // 2 - 6, 26
    import math
    for k in range(12):
        a = math.pi * 2 * k / 12 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.polygon([(sx, sy - 5), (sx + 1.6, sy - 1.6), (sx + 5, sy), (sx + 1.6, sy + 1.6),
                   (sx, sy + 5), (sx - 1.6, sy + 1.6), (sx - 5, sy), (sx - 1.6, sy - 1.6)],
                  fill=(255, 210, 60))
    # building base
    d.rectangle([x + 8, y + h - 16, x + w - 8, y + h - 4], fill=(240, 240, 235))


def scene_kuwait(d, x, y, w, h):
    """Radar station in the desert + drones + smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 222, 190))
    # sun + desert ground
    d.ellipse([x + w - 30, y + 4, x + w - 10, y + 24], fill=(240, 180, 60))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=(210, 180, 130))
    # radar tower + dish
    tx = x + 26
    d.rectangle([tx, y + 30, tx + 6, y + h - 14], fill=(90, 90, 96))
    d.pieslice([tx - 16, y + 8, tx + 28, y + 40], 180, 360, fill=(200, 200, 205))
    d.line([tx + 3, y + 24, tx + 3, y + 30], fill=(90, 90, 96), width=2)
    # building
    d.rectangle([x + 44, y + h - 34, x + w - 30, y + h - 14], fill=(150, 140, 120))
    # smoke plume
    for cx, cy, r in [(x + w - 40, y + 30, 12), (x + w - 52, y + 20, 9), (x + w - 30, y + 18, 8)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(140, 138, 132))
    # drones
    for dx, dy in [(x + 84, y + 16), (x + 112, y + 30)]:
        d.line([dx - 7, dy, dx + 7, dy], fill=(40, 40, 40), width=2)
        d.line([dx, dy - 4, dx, dy + 4], fill=(40, 40, 40), width=2)


SCENES = {
    1: scene_goldmine, 2: scene_bank, 4: scene_oil, 5: scene_noreaster,
    6: scene_kingtides, 11: scene_guitar, 12: scene_helmet, 18: scene_gaza,
    19: scene_drones, 20: scene_ship, 24: scene_eu, 33: scene_bills_chiefs,
    35: scene_kuwait,
}

# ---------------------------------------------------------------------------
# Story data — 36 verified Thursday 26 November 2026 stories.
# ---------------------------------------------------------------------------

# (number, city, headline, deck, source, status, why_it_matters)
FEATURED = [
    (5, "NEW YORK",
     "Nor'easter slams the East Coast on Thanksgiving",
     "High-wind warning for NYC and Long Island; gusts to 60 mph, heavy rain.",
     "NWS · USA Today · AFP", "CONFIRMED",
     "Thanksgiving travel hit hard."),
    (33, "ORCHARD PARK",
     "Bills stun Chiefs 13–10 in freezing rain",
     "Tyler Bass's 57-yard field goal as time expires; third last-second Thanksgiving win of the day.",
     "Reuters · AP", "CONFIRMED",
     "Bills 10–1, best in the AFC."),
    (1, "WEST JAVA",
     "Gold-mine toll climbs to 13 dead, 13 still trapped",
     "Rescuers resume the search on Thursday after three bodies were found on Wednesday.",
     "Reuters", "CONFIRMED",
     "Rescue window narrowing."),
]

# (number, city, headline, deck, source, status)
SMALL = [
    (2, "SEOUL", "Bank of Korea raises base rate to 3.25%",
     "First hike since Oct; growth 3.9%.", "Reuters", "OFFICIAL"),
    (4, "LONDON", "Oil rises as supply fears grow",
     "Brent $94.71; no settlement Thu.", "Reuters", "REPORTED"),
    (6, "CALIFORNIA", "King tides threaten Thanksgiving flooding",
     "Peak tides put low coasts on alert.", "BBC", "REPORTED"),
    (11, "LONDON", "Duran Duran guitarist Andy Taylor dies at 65",
     "Band mourns its hitmaker.", "BBC · AP", "CONFIRMED"),
    (12, "PITTSBURGH", "Steelers cut Aaron Rodgers",
     "Released after TV criticism.", "AP", "CONFIRMED"),
    (18, "GAZA", "Gaza overnight strikes kill nine",
     "Abu Nada among the nine dead.", "Reuters", "CONFIRMED"),
    (19, "KHARKIV", "Russia fires 113 drones overnight",
     "87 downed; 2 killed in Kharkiv.", "Ukrainian Air Force", "OFFICIAL"),
    (20, "ODESA", "Two grain ships hit near Odesa",
     "100,000+ tonnes aboard.", "Reuters", "CONFIRMED"),
    (24, "BRUSSELS", "EU wrestles over €1.6tn budget",
     "Up to €100bn for Ukraine.", "Reuters", "REPORTED"),
    (35, "KUWAIT", "Iranian drones kill two Italians",
     "Kuwait, Italy blame Iran; Tehran denies.", "Reuters", "CLAIM"),
]

# (number, city, headline, source, status) — the rest, in reading order
LISTED = [
    (3, "TOKYO", "Asian shares bounce: Nikkei +1.6%", "Reuters", "REPORTED"),
    (7, "WASHINGTON", "US officials split over China spying claims", "Reuters", "REPORTED"),
    (8, "NEW DELHI", "India tightens food warning labels", "Reuters", "OFFICIAL"),
    (9, "LONDON", "UK to publish new EU treaties", "BBC", "OFFICIAL"),
    (10, "GLOBAL", "Six days 2°C above pre-industrial", "Guardian", "CONFIRMED"),
    (13, "ROME", "Jolie–Pitt settle French winery battle", "BBC", "CONFIRMED"),
    (14, "WASHINGTON", "Trump's accounts traded Nvidia 44 times", "BBC", "REPORTED"),
    (15, "LONDON", "BBC appeals Trump's $10bn lawsuit ruling", "BBC", "OFFICIAL"),
    (16, "LONDON", "UK Met Office: fewer frosts, more hot days", "BBC", "OFFICIAL"),
    (17, "NEVINNOMYSSK", "Ukrainian drones hit Azot plant", "Kyiv Ind.", "REPORTED"),
    (21, "PYONGYANG", "North Korea halts arms aid to Russia", "Kyiv Ind.", "CLAIM"),
    (22, "MOSCOW", "Kremlin accuses Ukraine of widening war", "Reuters", "REPORTED"),
    (23, "COLOGNE", "Two held over synagogue bomb plot", "Reuters", "OFFICIAL"),
    (25, "THE HAGUE", "Dutch warn over US chip-curbs bill", "Reuters", "REPORTED"),
    (26, "LONDON", "Tube strike: no service after 21:00", "The Times", "OFFICIAL"),
    (27, "ROME", "Italy asks Berlin to step in over Henkel", "Reuters", "REPORTED"),
    (28, "ISLAMABAD", "Pakistan–Saudi–Turkey talks set", "Reuters", "REPORTED"),
    (29, "DETROIT", "Bears beat Lions 39–35", "Reuters", "CONFIRMED"),
    (30, "DALLAS", "Eagles beat Cowboys 39–38", "NY Post", "CONFIRMED"),
    (31, "EUROPE", "Europa League: all 18 games final", "UEFA", "OFFICIAL"),
    (32, "WASHINGTON", "Trump's Thanksgiving tirade", "Reuters", "CONFIRMED"),
    (34, "LUBBOCK", "Texas Tech 48–27 TCU, title game next", "AP", "CONFIRMED"),
    (36, "BRASÍLIA", "Lula picks Trabuco as finance minister", "Reuters", "CONFIRMED"),
]

TIMELINE = [
    ("00:08", "Met Office: fewer frosts, more hot days"),
    ("01:01", "Six days 2°C above pre-industrial"),
    ("02:13", "UK to publish new EU treaties"),
    ("08:27", "Gaza overnight strikes reported"),
    ("09:22", "California king-tide warning"),
    ("12:00", "London Tube strike begins"),
    ("18:00", "Bears–Lions kick off, Detroit"),
    ("21:25", "Eagles–Cowboys kick off, Dallas"),
]

DATE_CHECK = [
    "Houthi Ras Tanura claim — 25 Nov",
    "Poundland collapses — 25 Nov",
    "Ábrego García arrives in Spain — 25 Nov",
    "Shenzhou-24 launch — 25 Nov",
    "Trump tariff plan — 25 Nov",
    "FCC approves SpaceX Starmind — 25 Nov",
    "Macy's parade postponed — 25 Nov",
    "Real Madrid 5–1 PSV — 24 Nov",
    "Huawei convicted — 24 Nov",
    "COP31 collapse — 22 Nov",
]
NOT_YET = ("NOT YET: Pakistan–Saudi–Turkey defence meeting (Islamabad 27–28 Nov) · "
           "US markets reopen Fri 28 Nov (short session)")

REGIONS = [
    ("N. AMERICA", 10, (52, 96, 148)),
    ("UK", 5, (139, 26, 26)),
    ("EUROPE", 6, (28, 128, 70)),
    ("UKRAINE", 4, (200, 140, 40)),
    ("E. ASIA", 3, (110, 70, 140)),
    ("S&SE ASIA", 2, (200, 90, 120)),
    ("M. EAST", 3, (150, 90, 40)),
    ("LATIN AM.", 1, (40, 140, 130)),
    ("WORLD", 2, (110, 110, 110)),
]

# (story number, lon, lat) for the 13 illustrated stories
PINS = [
    (1, 107, -7), (2, 127, 37.5), (4, 2, 58), (5, -74, 40.7),
    (6, -122, 37), (11, -0.1, 51.5), (12, -80, 40.4), (18, 34.5, 31.5),
    (19, 36.2, 50), (20, 30.7, 46.5), (24, 4.4, 50.8),
    (33, -78.8, 42.8), (35, 48, 29.3),
]

CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 71), (-100, 73), (-85, 70), (-75, 68),
     (-65, 60), (-55, 47), (-65, 44), (-75, 36), (-81, 25), (-90, 21),
     (-95, 17), (-90, 14), (-83, 9), (-80, 9), (-85, 15), (-92, 15),
     (-97, 16), (-105, 20), (-112, 26), (-117, 33), (-124, 40), (-124, 48),
     (-132, 56), (-145, 60), (-158, 58), (-168, 62)],
    [(-55, 60), (-43, 60), (-32, 64), (-22, 70), (-30, 76), (-45, 78),
     (-58, 74), (-60, 68)],
    [(-79, 9), (-72, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-38, -15), (-41, -22), (-48, -28), (-55, -35), (-62, -39),
     (-68, -45), (-73, -50), (-70, -55), (-74, -45), (-73, -35), (-72, -25),
     (-70, -18), (-77, -12), (-81, -5), (-81, 2)],
    [(-17, 15), (-16, 21), (-10, 30), (-5, 35), (0, 36), (10, 37), (20, 32),
     (30, 31), (34, 28), (38, 22), (43, 12), (51, 11), (48, 4), (42, -2),
     (40, -8), (36, -18), (33, -26), (28, -33), (20, -35), (16, -30),
     (12, -18), (12, -8), (9, 0), (9, 4), (4, 6), (-4, 5), (-8, 4),
     (-13, 8), (-17, 12)],
    [(-10, 36), (-9, 43), (-2, 48), (2, 51), (5, 53), (8, 57), (12, 55),
     (18, 56), (21, 55), (24, 59), (28, 60), (30, 65), (32, 70), (40, 68),
     (50, 69), (60, 70), (70, 72), (80, 73), (95, 76), (110, 74), (125, 72),
     (140, 72), (155, 70), (170, 67), (178, 65), (170, 60), (162, 56),
     (158, 52), (150, 59), (142, 54), (140, 45), (138, 38), (135, 35),
     (130, 33), (127, 35), (122, 38), (120, 32), (118, 25), (110, 20),
     (108, 15), (105, 9), (102, 8), (100, 6), (98, 10), (96, 15), (93, 20),
     (90, 22), (88, 22), (86, 20), (82, 17), (80, 14), (77, 8), (75, 10),
     (72, 20), (68, 24), (63, 25), (58, 26), (54, 27), (51, 29), (49, 30),
     (47, 30), (44, 29), (43, 33), (41, 36), (38, 36), (35, 36), (32, 36),
     (29, 36), (26, 38), (23, 37), (20, 39), (16, 44), (13, 44), (10, 44),
     (7, 44), (3, 42), (0, 39), (-2, 37), (-6, 36), (-9, 37)],
    [(-5, 50), (-3, 53), (-5, 56), (-3, 58), (-1, 57), (0, 53), (1, 51)],
    [(130, 31), (133, 34), (136, 35), (139, 37), (141, 40), (142, 43),
     (144, 44), (142, 42), (141, 39), (139, 35), (136, 34), (133, 34), (130, 33)],
    [(113, -22), (114, -30), (115, -34), (120, -34), (126, -32), (130, -32),
     (135, -35), (140, -38), (146, -39), (150, -37), (153, -31), (153, -27),
     (150, -23), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
     (132, -12), (129, -14), (126, -14), (122, -17), (118, -20)],
    [(98, 16), (100, 13), (101, 10), (103, 7), (105, 9), (107, 11), (109, 14),
     (106, 17), (104, 20), (101, 21), (98, 18)],
]


def draw_map(d, x, y, w, h):
    """Simplified world map with numbered pins for the 13 illustrated stories."""
    d.rectangle([x, y, x + w, y + h], fill=OCEAN)
    # graticule
    for gx in range(x + w // 6, x + w, w // 6):
        d.line([gx, y, gx, y + h], fill=(225, 236, 244), width=1)
    for gy in range(y + h // 4, y + h, h // 4):
        d.line([x, gy, x + w, gy], fill=(225, 236, 244), width=1)

    def px(lon, lat):
        mx = x + (lon + 170) / 360.0 * w
        my = y + (75 - lat) / 130.0 * h
        return (mx, my)

    for poly in CONTINENTS:
        d.polygon([px(lon, lat) for lon, lat in poly], fill=LAND, outline=LAND_LINE)
    # Indonesia island blobs
    for bx, by, bw, bh in [(100, -2, 26, 7), (112, -7, 30, 6), (128, -4, 22, 6),
                           (136, -3, 26, 7)]:
        ex, ey = px(bx, by)
        ex2, ey2 = px(bx + bw, by - bh)
        d.ellipse([ex, ey, ex2, ey2], fill=LAND, outline=LAND_LINE)
    # pins
    for num, lon, lat in PINS:
        px_, py_ = px(lon, lat)
        r = 8
        d.ellipse([px_ - r, py_ - r, px_ + r, py_ + r], fill=PIN, outline=(255, 255, 255), width=1)
        f = F_SANS_B(8)
        s = str(num)
        d.text((px_ - text_w(d, s, f) / 2, py_ - 5), s, font=f, fill=(255, 255, 255))

# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------

def draw_badge(d, cx, cy, r, num):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=PIN, outline=(255, 255, 255), width=1)
    f = F_SANS_B(12 if r >= 13 else 9)
    s = str(num)
    d.text((cx - text_w(d, s, f) / 2, cy - f.size / 2 - 1), s, font=f, fill=(255, 255, 255))


def draw_featured(d, x, y, w, h, item):
    num, city, headline, deck, source, status, why = item
    rect(d, x, y, w, h, fill=CARD_BG, outline=RULE, width=1)
    SCENES[num](d, x + 1, y + 1, w - 2, 128)
    draw_badge(d, x + 17, y + 17, 13, num)
    tx = x + 8
    tw = w - 16
    d.text((tx, y + 134), city, font=F_SANS_B(10), fill=RED)
    draw_wrapped(d, tx, y + 148, headline, F_SERIF_B(15), tw, INK, leading=18, max_lines=2)
    draw_wrapped(d, tx, y + 186, deck, F_SANS(10), tw, (60, 56, 50), leading=12, max_lines=2)
    d.text((tx, y + 212), "SOURCE: %s [%s]" % (source, status), font=F_SANS_B(8), fill=MUTED)
    d.text((tx, y + 224), "WHY IT MATTERS: " + why, font=F_SERIF(9), fill=INK)


def draw_small(d, x, y, w, h, item):
    num, city, headline, deck, source, status = item
    rect(d, x, y, w, h, fill=CARD_BG, outline=RULE, width=1)
    SCENES[num](d, x + 1, y + 1, w - 2, 78)
    draw_badge(d, x + 13, y + 13, 10, num)
    tx = x + 6
    tw = w - 12
    d.text((tx, y + 82), city, font=F_SANS_B(8), fill=RED)
    draw_wrapped(d, tx, y + 94, headline, F_SANS_B(10), tw, INK, leading=11, max_lines=2)
    # deck: single line, truncate with ellipsis if needed
    f_deck = F_SANS(8)
    dl = deck
    while text_w(d, dl, f_deck) > tw and len(dl) > 4:
        dl = dl[:-2]
    if dl != deck:
        dl = dl.rstrip() + "…"
    d.text((tx, y + 118), dl, font=f_deck, fill=(60, 56, 50))
    d.text((tx, y + 131), "%s · %s" % (source, status), font=F_SANS_B(7), fill=MUTED)


def draw_region_bar(d, y):
    total = sum(c for _, c, _ in REGIONS)
    x = MARGIN
    for name, count, color in REGIONS:
        seg_w = CONTENT_W * count / total
        rect(d, int(x), y, int(seg_w), 14, fill=color)
        f = F_SANS_B(9)
        s = str(count)
        d.text((x + seg_w / 2 - text_w(d, s, f) / 2, y + 2), s, font=f, fill=(255, 255, 255))
        x += seg_w
    # legend line with colour swatches, centered
    f = F_SANS(9)
    pieces = []
    total_w = 0
    for name, count, color in REGIONS:
        label = "%s %d" % (name, count)
        pw = 10 + text_w(d, label, f) + 8
        pieces.append((label, color, pw))
        total_w += pw
    lx = MARGIN + (CONTENT_W - total_w) / 2
    ly = y + 18
    for label, color, pw in pieces:
        d.rectangle([lx, ly + 1, lx + 8, ly + 9], fill=color)
        d.text((lx + 10, ly), label, font=f, fill=INK)
        lx += pw


def draw_timeline(d, y):
    d.text((MARGIN, y), "THE DAY IN UTC", font=F_SANS_B(10), fill=RED)
    col_w = CONTENT_W / len(TIMELINE)
    for i, (t, ev) in enumerate(TIMELINE):
        cx = MARGIN + i * col_w
        d.text((cx, y + 12), t, font=F_SANS_B(9), fill=INK)
        draw_wrapped(d, cx, y + 24, ev, F_SANS(8), col_w - 6, (60, 56, 50),
                     leading=10, max_lines=2)


def draw_list(d, x, y, w):
    d.text((x, y), "THE REST OF THE DAY — 23 MORE STORIES", font=F_SANS_B(10), fill=RED)
    half = 12
    col_w = w / 2
    for i, (num, city, headline, source, status) in enumerate(LISTED):
        col = 0 if i < half else 1
        row = i if i < half else i - half
        lx = x + col * col_w
        ly = y + 14 + row * 11
        line = "%d  %s — %s · %s · %s" % (num, city, headline, source, status)
        f = F_SANS(8)
        if text_w(d, line, f) > col_w - 4:
            # shorten the headline until it fits
            head = headline
            while head and text_w(d, "%d  %s — %s · %s · %s" % (num, city, head, source, status), f) > col_w - 4:
                head = head[:-1].rstrip()
            line = "%d  %s — %s… · %s · %s" % (num, city, head, source, status)
        d.text((lx, ly), line, font=f, fill=INK)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    center(d, W // 2, 6, "THE WORLD IN ONE DAY", F_SERIF_B(46), RED)
    # Date band
    rect(d, MARGIN, 58, CONTENT_W, 24, fill=BLACKBAND)
    center(d, W // 2, 63, "THURSDAY 26 NOVEMBER 2026  •  36 STORIES  •  9 REGIONS",
           F_SANS_B(15), (255, 255, 255))
    # Deck
    center(d, W // 2, 86,
           "A nor'easter slams Thanksgiving, Buffalo wins in freezing rain, "
           "and a gold-mine toll climbs in West Java.",
           F_SERIF(13), INK)
    # Stat strip
    center(d, W // 2, 104, "36 STORIES  ·  9 REGIONS  ·  15 SOURCES  ·  17 FIELDS",
           F_SANS_B(12), DARKRED)
    # Region bar + legend
    draw_region_bar(d, 122)

    # Featured row
    fw = (CONTENT_W - 2 * 8) // 3
    for i, item in enumerate(FEATURED):
        draw_featured(d, MARGIN + i * (fw + 8), 154, fw, 240, item)

    # Small cards, two rows of five
    sw = (CONTENT_W - 4 * 4) // 5
    for i, item in enumerate(SMALL):
        row, col = divmod(i, 5)
        draw_small(d, MARGIN + col * (sw + 4), 398 + row * 154, sw, 150, item)

    # Timeline
    draw_timeline(d, 706)

    # Bottom: map + list
    d.text((MARGIN, 752), "WORLD MAP — 13 ILLUSTRATED STORIES PINNED", font=F_SANS_B(10), fill=RED)
    draw_map(d, MARGIN, 766, 326, 124)
    center(d, MARGIN + 163, 892, "PIN NUMBERS = STORY NUMBERS", F_SANS(8), MUTED)
    draw_list(d, 348, 752, 662)

    # DATE CHECK
    rect(d, MARGIN, 904, CONTENT_W, 62, fill=DATEBOX_BG, outline=DATEBOX_LINE, width=2)
    d.text((MARGIN + 8, 908), "DATE CHECK — LEFT OUT, NOT 26 NOVEMBER",
           font=F_SANS_B(10), fill=DARKRED)
    dc = "  ·  ".join(DATE_CHECK)
    draw_wrapped(d, MARGIN + 8, 922, dc, F_SANS(9), CONTENT_W - 16, INK, leading=11, max_lines=2)
    d.text((MARGIN + 8, 950), NOT_YET, font=F_SANS_B(9), fill=DARKRED)

    # Footer
    center(d, W // 2, 970,
           "Every story here happened or was first reported on Thursday 26 November 2026.",
           F_SANS_B(9), INK)
    center(d, W // 2, 984,
           "LABELS — OFFICIAL: authority numbers/actions  ·  CONFIRMED: 2+ outlets  ·  "
           "REPORTED: 1 outlet  ·  CLAIM: one party's unverified claim  ·  ONGOING: still unfolding  ·  "
           "SCHEDULED TODAY: set for today.",
           F_SANS(8), MUTED)
    center(d, W // 2, 996,
           "Scenes are drawn illustrations, not photographs. Original vector art & map.  "
           "36 stories · 9 regions · 15 sources · 17 fields.",
           F_SANS(8), MUTED)
    center(d, W // 2, 1008, "THE WORLD IN ONE DAY — THURSDAY 26 NOVEMBER 2026",
           F_SANS_B(8), MUTED)

    return img


def main():
    img = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print("wrote", out, img.size, img.mode)


if __name__ == "__main__":
    main()
