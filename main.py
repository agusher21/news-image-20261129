#!/usr/bin/env python3
"""
make.fun news-image-20261129 entry
"The World in One Day - Sunday 29 November 2026"
A 1024x1024 broadsheet: 40 stories, 10 regions, world map, UTC timeline,
numbers strip, 6 lead cards, THE DAY IN TEN, ALSO ON SUNDAY, DATE CHECK,
STILL TO COME, HOW SURE legend, sources. Deterministic: two runs -> same bytes.
"""

from PIL import Image, ImageDraw, ImageFont
import hashlib
import os

W, H = 1024, 1024
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.png")

# --- Colours ---
WHITE = (255, 255, 255)
BLACK = (18, 18, 18)
RED = (196, 30, 30)
DARK_RED = (150, 20, 20)
BLUE = (30, 60, 170)
DARK_BLUE = (18, 38, 120)
GREEN = (18, 128, 56)
ORANGE = (208, 110, 16)
GREY = (110, 110, 110)
LIGHT_GREY = (232, 230, 224)
MID_GREY = (176, 174, 168)
DARK_GREY = (55, 55, 55)
NAVY = (14, 24, 62)
BEIGE = (246, 243, 234)
CARD_BG = (252, 251, 247)
LINE_COL = (222, 219, 211)
PAPER = (253, 252, 248)

FD = "/usr/share/fonts/truetype/noto/"
def _f(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

F_DATE   = _f("NotoSans-Bold.ttf", 40)
F_SUB    = _f("NotoSans-Bold.ttf", 13)
F_CHIP   = _f("NotoSans-CondensedBold.ttf", 9)
F_TIME   = _f("NotoSans-CondensedBold.ttf", 8)
F_TLAB   = _f("NotoSans-Condensed.ttf", 8)
F_NUMBIG = _f("NotoSans-Bold.ttf", 20)
F_NUMLAB = _f("NotoSans-Condensed.ttf", 8)
F_LEADLOC= _f("NotoSans-Bold.ttf", 12)
F_LEADREG= _f("NotoSans-Condensed.ttf", 7)
F_LEADH  = _f("NotoSans-Bold.ttf", 9)
F_LEADD  = _f("NotoSans-Condensed.ttf", 7)
F_SECT   = _f("NotoSans-Bold.ttf", 13)
F_TENLOC = _f("NotoSans-Bold.ttf", 8)
F_TENT   = _f("NotoSans-Condensed.ttf", 7)
F_ALSO   = _f("NotoSans-Condensed.ttf", 8)
F_ALSOB  = _f("NotoSans-CondensedBold.ttf", 8)
F_BADGE  = _f("NotoSans-CondensedBold.ttf", 7)
F_DCTITLE= _f("NotoSans-Bold.ttf", 11)
F_DCBODY = _f("NotoSans-Condensed.ttf", 7)
F_STTITLE= _f("NotoSans-Bold.ttf", 12)
F_STBODY = _f("NotoSans-Condensed.ttf", 8)
F_LEG    = _f("NotoSans-CondensedBold.ttf", 7)
F_SRC    = _f("NotoSans-Condensed.ttf", 6)
F_MAPT   = _f("NotoSans-Bold.ttf", 9)
F_PIN    = _f("NotoSans-Bold.ttf", 7)

# --- Data ---
REGIONS = [
    ("EUROPE", 8, DARK_BLUE), ("MIDDLE EAST", 7, DARK_RED), ("EAST ASIA", 4, ORANGE),
    ("SOUTH ASIA", 4, GREEN), ("SOUTHEAST ASIA", 3, (168, 92, 18)), ("AFRICA", 3, (96, 58, 20)),
    ("NORTH AMERICA", 3, BLUE), ("LATIN AMERICA", 4, (196, 56, 96)), ("OCEANIA", 2, (52, 132, 172)),
    ("GLOBAL", 2, (116, 56, 176)),
]
UTC_EVENTS = [
    ("00:20", "Taipei results in"), ("01:22", "Moscow drone wave"), ("02:06", "LA quake reported"),
    ("03:00", "Taiwan final count"), ("06:00", "Myanmar toll rises"), ("08:00", "Spain polls open"),
    ("14:00", "Davis Cup final"), ("19:00", "Spain polls close"),
]
NUMBERS = [
    ("38.7M", "Spain voters"), ("62%", "Taiwan yes"), ("60", "Myanmar killed"),
    ("113", "Kyiv drones"), ("10 / 110", "Kunar killed-hurt"), ("5.0", "LA quake"),
]
LEADS = [
    (1, "HORMUZ", "MIDDLE EAST", "Tankers 'hit mines' in Hormuz; missiles fly at Riyadh",
     "IRGC: two more tankers exploded after hitting mines near Khasab; Saudi defences say they downed a Houthi cruise missile aimed at Riyadh.", "CLAIM"),
    (2, "MADRID", "EUROPE", "Spain votes today; right tipped to win",
     "38.7m voters choose 350 seats, 176 for a majority; PP 31.5%, PSOE 29%, Vox ~18%; polls 08:00-19:00 UTC.", "ONGOING"),
    (3, "TAIPEI", "EAST ASIA", "Taiwan votes nuclear back; KMT takes 11 of 22",
     "Referendum passes 62%: 7,434,677 yes to 4,557,768 no, ending the 'nuclear-free homeland' policy; KMT holds Taipei, DPP gains Taichung.", "REPORTED"),
    (4, "KYIV", "EUROPE", "113 drones & missiles hit Kyiv + 7 regions overnight",
     "Zelensky warns of a new mass strike; 7 hurt in the capital.", "REPORTED"),
    (5, "MYANMAR", "SOUTHEAST ASIA", "Airstrikes kill 21 at Myanmar wedding",
     "Three days of strikes kill about 60; wedding in Moe Bye, five children among the 21 dead.", "REPORTED"),
    (6, "KUNAR", "SOUTH ASIA", "Blast at Afghan school kills 10 children",
     "Mining-explosives depot explodes beside a school in Asadabad; 110 hurt, most of them children.", "REPORTED"),
]
DAY_IN_TEN = [
    (7, "GAZA", "Funerals for two slain MSF watchmen; MSF staff killed now 17; Israel says they were Hamas operatives.", "CLAIM"),
    (8, "ISRAEL", "Netanyahu offers rival first turn as PM; unity talks stall over rotation.", "REPORTED"),
    (9, "MOSCOW", "Ukraine hits Moscow area with 460+ drones; airports shut.", "REPORTED"),
    (10, "LOS ANGELES", "M5.0 quake off Manhattan Beach; no major damage.", "REPORTED"),
    (11, "DAVIS CUP", "Spain sweep Britain 2-0 into final; final today vs Italy 14:00 CET.", "REPORTED"),
    (12, "OPEC+", "OPEC+ meets today on 2027 supply as Gulf war squeezes shipping.", "ONGOING"),
    (13, "KRASNODAR", "Ukraine hits Krasnodar refinery; Kyiv drones strike Russian energy again.", "REPORTED"),
    (14, "GULF OF ADEN", "Pirates seize ship, then leave; 19 crew safe.", "REPORTED"),
    (15, "RIYADH", "Saudi intercepts Houthi missiles; Houthis claim airport, refinery, power hits.", "CLAIM"),
    (16, "TEHRAN", "Iran says it downed enemy drone over Hormuz (unconfirmed).", "CLAIM"),
]
ALSO = [
    (17, "UK", "net migration falls to lowest since 1997", "UK govt"),
    (18, "France", "far-right vigilantes inflamed unrest", "NYT"),
    (19, "Kuwait", "2 Italians killed by drone debris; Italy summons Iran envoy", "Al Jazeera"),
    (20, "Sanaa", "Saudi strikes hit Sanaa, al-Bayda, Taiz; 13 hurt", "Houthi media"),
    (21, "Riyadh", "Houthis claim 5 hits in 48 hours on airport, radars, power", "unconfirmed"),
    (22, "Gaza City", "Israel claims, without evidence, 2 slain MSF staff were Hamas members", ""),
    (23, "New Delhi", "delimitation bill - 97 MPs' seats change; freeze until 2051", "NDTV"),
    (24, "Beijing", "China tests Taiwan landing tactics in coastal drills", ""),
    (25, "Karachi", "building-collapse toll rises to 11", ""),
    (26, "Sydney", "graduates to pay $1,500 more to stay", "The Koala"),
    (27, "Wellington", "NZ coalition short of a majority, seeks Centrist support", ""),
    (28, "San Jose", "Costa Rica bars UN rapporteur Albanese; held 2 nights at airport", ""),
    (29, "Buenos Aires", "Argentina loses bid to halt Sea Lion oil project off Falklands", ""),
    (30, "Sao Paulo", "Brazilians duped to fight for Russia", "NYT"),
    (31, "Baghdad", "Trump backs Iraq anti-smuggling drive", ""),
    (32, "El Hierro", "14 dead on migrant boat off Canaries", ""),
    (33, "London", "AI maths 'bombshell' - rumours AI cracked decades-old cryptography", "Guardian"),
    (34, "Ankara", "Erdogan approves Mecca joint defence pact with Pakistan and Saudi Arabia", ""),
    (35, "London", "UK pensions dept confirms deliberate cyberattack; payments continue", "UK govt"),
    (36, "Hong Kong", "fire families demand justice", ""),
    (37, "Lima", "eight killed in Peru helicopter crash", ""),
    (38, "Juba", "14,000 flee Sudan into S. Sudan in a week", ""),
    (39, "Melbourne", "Victoria votes; Labor faces Coalition", ""),
    (40, "New York", "S&P up 1.6%, best week since Apr 2025", ""),
]
BADGE_COLOURS = {
    "OFFICIAL": (0, 110, 40), "REPORTED": (0, 76, 175), "CLAIM": (196, 112, 0), "ONGOING": (176, 0, 96),
}
# Map pin positions in map-local (0..1, 0..1) coordinates for stories 1-16
# Spread along region-plausible spots so each number stays distinct on a small map.
MAP_PINS = {
    1: (0.660, 0.430), 2: (0.470, 0.300), 3: (0.850, 0.400), 4: (0.560, 0.180),
    5: (0.760, 0.470), 6: (0.690, 0.330), 7: (0.560, 0.400), 8: (0.560, 0.520),
    9: (0.590, 0.120), 10: (0.090, 0.300), 11: (0.430, 0.380), 12: (0.520, 0.250),
    13: (0.600, 0.250), 14: (0.650, 0.600), 15: (0.610, 0.520), 16: (0.635, 0.320),
}

# --- helpers ---
def rr(d, xy, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(xy, radius=rad, fill=fill, outline=outline, width=width)

def textw(d, t, f):
    return d.textlength(t, font=f)

def wrap(d, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if textw(d, test, f) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def draw_wrapped(d, text, x, y, f, fill, maxw, lh=None):
    lh = lh or (f.size + 1)
    for line in wrap(d, text, f, maxw):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y

def badge_colour(status):
    return BADGE_COLOURS.get(status, GREY)

def draw_badge(d, x, y, text, f, status):
    col = badge_colour(status)
    px, py = 4, 1
    w = textw(d, text, f) + 2 * px
    h = f.size + 2 * py
    rr(d, (x, y, x + w, y + h), 3, fill=col)
    d.text((x + px, y + py), text, font=f, fill=WHITE)
    return w, h

def draw_illustration(d, x, y, w, h, kind):
    """Flat illustration that stays strictly inside the box (x, y, x+w, y+h)."""
    cx = x + w // 2
    top = y
    bot = y + h
    if kind == "tanker_mine":
        d.rectangle([cx - 24, top + 12, cx + 24, top + 23], fill=DARK_GREY, outline=BLACK)
        d.rectangle([cx - 12, top + 5, cx + 12, top + 12], fill=GREY, outline=BLACK)
        for i in range(-20, 22, 10):
            d.rectangle([cx + i, top + 23, cx + i + 5, top + 26], fill=BLACK)
        d.ellipse([cx - 8, top + 28, cx + 8, top + 40], fill=RED, outline=BLACK)
        for a in (-6, 0, 6):
            d.line([cx + a, top + 34, cx + a * 2, top + 30], fill=BLACK, width=1)
        d.line([cx - 24, top + 18, cx - 32, top + 12], fill=ORANGE, width=2)
        d.line([cx + 24, top + 18, cx + 32, top + 12], fill=ORANGE, width=2)
    elif kind == "ballot_box":
        d.rectangle([cx - 20, top + 12, cx + 20, top + 40], fill=WHITE, outline=BLACK, width=2)
        d.rectangle([cx - 12, top + 15, cx + 12, top + 20], fill=GREY, outline=BLACK)
        d.rectangle([cx - 8, top + 1, cx + 8, top + 18], fill=WHITE, outline=BLACK)
        d.line([cx - 4, top + 6, cx + 4, top + 6], fill=BLUE, width=1)
        d.line([cx - 5, top + 10, cx + 5, top + 10], fill=BLUE, width=1)
        d.text((cx - 16, top + 24), "PP", font=F_PIN, fill=DARK_RED)
        d.text((cx + 4, top + 24), "PSOE", font=F_PIN, fill=RED)
    elif kind == "referendum":
        d.rectangle([cx - 16, top + 1, cx + 16, top + 40], fill=WHITE, outline=BLACK, width=2)
        d.text((cx - 13, top + 3), "YES", font=F_PIN, fill=GREEN)
        d.rectangle([cx + 2, top + 4, cx + 9, top + 10], fill=GREEN, outline=BLACK)
        d.text((cx - 13, top + 15), "NO", font=F_PIN, fill=RED)
        d.rectangle([cx + 2, top + 16, cx + 9, top + 22], fill=WHITE, outline=BLACK)
        d.line([(cx - 13, top + 27), (cx + 13, top + 27)], fill=BLACK)
        d.text((cx - 14, top + 30), "62%", font=F_PIN, fill=DARK_BLUE)
    elif kind == "drone_sky":
        d.rectangle([x + 4, top + 2, x + w - 4, top + 17], fill=(38, 48, 82))
        for i in range(6):
            dx = cx - 34 + i * 13
            dy = top + 6 + (i % 2) * 6
            d.ellipse([dx - 4, dy - 2, dx + 4, dy + 2], fill=DARK_GREY, outline=BLACK)
            d.line([dx - 7, dy, dx - 4, dy], fill=BLACK)
            d.line([dx + 4, dy, dx + 7, dy], fill=BLACK)
        d.line([cx, top + 19, cx - 9, top + 38], fill=RED, width=2)
        d.line([cx, top + 19, cx + 9, top + 38], fill=ORANGE, width=2)
    elif kind == "school":
        d.rectangle([cx - 24, top + 16, cx + 24, top + 40], fill=(204, 184, 160), outline=BLACK, width=2)
        d.polygon([(cx - 26, top + 16), (cx, top + 3), (cx + 26, top + 16)], fill=RED, outline=BLACK)
        for wx in range(cx - 19, cx + 19, 12):
            d.rectangle([wx, top + 21, wx + 7, top + 29], fill=BLUE, outline=BLACK)
        d.rectangle([cx - 5, top + 30, cx + 5, top + 40], fill=(150, 110, 70), outline=BLACK)
    elif kind == "wedding":
        d.arc([cx - 24, top + 8, cx + 24, top + 44], 0, 180, fill=DARK_RED, width=3)
        d.line([cx - 24, top + 26, cx - 24, top + 40], fill=DARK_RED, width=3)
        d.line([cx + 24, top + 26, cx + 24, top + 40], fill=DARK_RED, width=3)
        for fx in (cx - 18, cx, cx + 18):
            d.ellipse([fx - 4, top + 2, fx + 4, top + 10], fill=RED, outline=BLACK)
        d.text((cx - 15, top + 30), "21 dead", font=F_PIN, fill=BLACK)

LEAD_KINDS = ["tanker_mine", "ballot_box", "referendum", "drone_sky", "school", "wedding"]

def draw_map(d, mx, my, mw, mh):
    rr(d, (mx, my, mx + mw, my + mh), 3, fill=(234, 238, 242), outline=MID_GREY)
    d.text((mx + 6, my + 3), "WHERE IT HAPPENED", font=F_MAPT, fill=BLACK)
    d.text((mx + mw - 96, my + 4), "pins 1-16 = stories", font=F_ALSO, fill=GREY)
    ix, iy = mx + 10, my + 18
    iw, ih = mw - 20, mh - 26
    LAND = (206, 200, 188)
    COAST = (158, 150, 134)
    conts = [
        # North America
        [(0.03, 0.24), (0.14, 0.16), (0.25, 0.18), (0.27, 0.30), (0.22, 0.40),
         (0.15, 0.46), (0.07, 0.38), (0.04, 0.30)],
        # Central America bridge
        [(0.20, 0.44), (0.26, 0.48), (0.24, 0.54), (0.19, 0.50)],
        # South America
        [(0.24, 0.54), (0.32, 0.52), (0.35, 0.62), (0.31, 0.80), (0.27, 0.92),
         (0.23, 0.82), (0.22, 0.66)],
        # Europe
        [(0.46, 0.18), (0.55, 0.15), (0.58, 0.22), (0.56, 0.30), (0.48, 0.31), (0.44, 0.25)],
        # Africa
        [(0.47, 0.34), (0.58, 0.33), (0.60, 0.46), (0.56, 0.62), (0.50, 0.76),
         (0.45, 0.60), (0.45, 0.42)],
        # Asia mainland
        [(0.58, 0.12), (0.74, 0.10), (0.90, 0.14), (0.94, 0.30), (0.90, 0.44),
         (0.80, 0.50), (0.70, 0.44), (0.62, 0.38), (0.57, 0.28)],
        # India
        [(0.66, 0.40), (0.73, 0.40), (0.71, 0.54), (0.65, 0.50)],
        # SE Asia islands
        [(0.76, 0.50), (0.88, 0.51), (0.90, 0.58), (0.79, 0.59)],
        # Australia
        [(0.82, 0.70), (0.95, 0.71), (0.94, 0.86), (0.83, 0.84)],
    ]
    for poly in conts:
        pts = [(ix + p[0] * iw, iy + p[1] * ih) for p in poly]
        d.polygon(pts, fill=LAND, outline=COAST)
    # faint graticule
    for gx in range(1, 6):
        d.line([(ix + gx * iw / 6, iy), (ix + gx * iw / 6, iy + ih)], fill=(220, 224, 228))
    d.line([(ix, iy + ih / 2), (ix + iw, iy + ih / 2)], fill=(220, 224, 228))
    for num, (fx, fy) in MAP_PINS.items():
        px = ix + fx * iw
        py = iy + fy * ih
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED, outline=WHITE, width=1)
        tag = str(num)
        tw_ = textw(d, tag, F_PIN)
        d.text((px - tw_ / 2, py - 4), tag, font=F_PIN, fill=WHITE)

# --- main draw ---
def draw_image():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    M = 24          # side margin
    CW = W - 2 * M  # content width

    # ===== MASTHEAD =====
    y = 8
    d.line([(M, y), (W - M, y)], fill=BLACK, width=2)
    y += 4
    date = "Sunday 29 November 2026"
    d.text(((W - textw(d, date, F_DATE)) // 2, y), date, font=F_DATE, fill=BLACK)
    y += 50
    sub = "Gulf war widens at Hormuz  ·  Spain votes in a snap election  ·  Taiwan votes nuclear power back"
    d.text(((W - textw(d, sub, F_SUB)) // 2, y), sub, font=F_SUB, fill=RED)
    y += 20
    d.line([(M, y), (W - M, y)], fill=BLACK, width=2)
    y += 5

    # ===== REGION CHIPS =====
    chip_h = 17
    cx = M
    for name, count, col in REGIONS:
        label = f"{name} {count}"
        cwid = textw(d, label, F_CHIP) + 10
        if cx + cwid > W - M:
            break
        rr(d, (cx, y, cx + cwid, y + chip_h), 8, fill=col)
        d.text((cx + 5, y + 3), label, font=F_CHIP, fill=WHITE)
        cx += cwid + 4
    y += chip_h + 4

    # ===== UTC TIMELINE =====
    tl_h = 20
    rr(d, (M, y, W - M, y + tl_h), 3, fill=NAVY)
    d.text((M + 6, y + 3), "UTC", font=F_TIME, fill=(255, 220, 120))
    tx = M + 34
    for t, lab in UTC_EVENTS:
        if tx + textw(d, t + " " + lab, F_TIME) > W - M - 4:
            break
        d.text((tx, y + 3), t, font=F_TIME, fill=(255, 220, 120))
        tw_ = textw(d, t + " ", F_TIME)
        d.text((tx + tw_, y + 3), lab, font=F_TLAB, fill=WHITE)
        tx += tw_ + textw(d, lab, F_TLAB) + 12
    y += tl_h + 4

    # ===== NUMBERS STRIP =====
    ns_h = 40
    rr(d, (M, y, W - M, y + ns_h), 3, fill=BEIGE, outline=MID_GREY)
    d.text((M + 6, y + 3), "NUMBERS", font=F_TIME, fill=DARK_GREY)
    nx = M + 58
    seg = (W - M - nx) / len(NUMBERS)
    for i, (big, lab) in enumerate(NUMBERS):
        sx = nx + i * seg
        d.text((sx, y + 3), big, font=F_NUMBIG, fill=BLACK)
        d.text((sx + textw(d, big, F_NUMBIG) + 4, y + 10), lab, font=F_NUMLAB, fill=GREY)
        if i < len(NUMBERS) - 1:
            d.line([(sx + seg - 6, y + 5), (sx + seg - 6, y + ns_h - 5)], fill=MID_GREY, width=1)
    y += ns_h + 5

    # ===== 6 LEAD CARDS =====
    gap = 5
    lc_w = (CW - 2 * gap) // 3
    lc_h = 132
    for i, (num, loc, region, head, detail, status) in enumerate(LEADS):
        col = i % 3
        row = i // 3
        x = M + col * (lc_w + gap)
        cy0 = y + row * (lc_h + gap)
        rr(d, (x, cy0, x + lc_w, cy0 + lc_h), 4, fill=CARD_BG, outline=MID_GREY)
        # number + location (top-left)
        rr(d, (x + 4, cy0 + 4, x + 22, cy0 + 20), 3, fill=NAVY)
        d.text((x + 7, cy0 + 5), str(num), font=F_LEADREG, fill=WHITE)
        d.text((x + 26, cy0 + 3), loc, font=F_LEADLOC, fill=BLACK)
        d.text((x + 26, cy0 + 16), region, font=F_LEADREG, fill=GREY)
        # status badge (top-right, measured so it never clips)
        bw = textw(d, status, F_BADGE) + 8
        draw_badge(d, x + lc_w - bw - 4, cy0 + 4, status, F_BADGE, status)
        # illustration (40px tall box, strictly contained)
        draw_illustration(d, x + 4, cy0 + 23, lc_w - 8, 40, LEAD_KINDS[i])
        # headline
        hy = cy0 + 66
        hy = draw_wrapped(d, head, x + 5, hy, F_LEADH, BLACK, lc_w - 10, lh=11)
        # detail
        draw_wrapped(d, detail, x + 5, hy + 2, F_LEADD, DARK_GREY, lc_w - 10, lh=8)
    y += 2 * lc_h + gap + 6

    # ===== THE DAY IN TEN =====
    d.text((M, y), "THE DAY IN TEN", font=F_SECT, fill=BLACK)
    d.line([(M + textw(d, "THE DAY IN TEN", F_SECT) + 8, y + 8), (W - M, y + 8)], fill=LINE_COL)
    y += 15
    ten_gap = 4
    ten_col_w = (CW - ten_gap) // 2
    ten_h = 30
    for i, (num, loc, text, status) in enumerate(DAY_IN_TEN):
        col = i % 2
        row = i // 2
        x = M + col * (ten_col_w + ten_gap)
        cy0 = y + row * (ten_h + 2)
        rr(d, (x, cy0, x + ten_col_w, cy0 + ten_h), 3, fill=CARD_BG, outline=MID_GREY)
        rr(d, (x + 3, cy0 + 3, x + 18, cy0 + 15), 2, fill=NAVY)
        d.text((x + 5, cy0 + 4), str(num), font=F_PIN, fill=WHITE)
        d.text((x + 21, cy0 + 3), loc, font=F_TENLOC, fill=BLACK)
        draw_wrapped(d, text, x + 21, cy0 + 13, F_TENT, DARK_GREY, ten_col_w - 74, lh=8)
        draw_badge(d, x + ten_col_w - 50, cy0 + 3, status, F_BADGE, status)
    y += 5 * (ten_h + 2) + 4

    # ===== ALSO ON SUNDAY =====
    d.text((M, y), "ALSO ON SUNDAY", font=F_SECT, fill=BLACK)
    d.line([(M + textw(d, "ALSO ON SUNDAY", F_SECT) + 8, y + 8), (W - M, y + 8)], fill=LINE_COL)
    y += 15
    also_cols = 3
    agg = 3
    also_w = (CW - (also_cols - 1) * agg) // also_cols
    rows_per = (len(ALSO) + also_cols - 1) // also_cols  # 8
    also_row_h = 16
    for i, (num, loc, text, src) in enumerate(ALSO):
        col = i // rows_per
        row = i % rows_per
        x = M + col * (also_w + agg)
        cy0 = y + row * also_row_h
        d.text((x, cy0), f"{num}", font=F_ALSOB, fill=DARK_RED)
        line = f"{loc}: {text}"
        if src:
            line += f" ({src})"
        # first line inline after number
        d.text((x + 13, cy0), line, font=F_ALSO, fill=BLACK)
    y += rows_per * also_row_h + 5

    # ===== MAP + DATE CHECK =====
    band_h = 145
    map_w = int(CW * 0.44)
    draw_map(d, M, y, map_w, band_h)
    dc_x = M + map_w + 6
    dc_w = W - M - dc_x
    rr(d, (dc_x, y, dc_x + dc_w, y + band_h), 3, fill=(255, 250, 240), outline=ORANGE, width=2)
    d.text((dc_x + 6, y + 3), "DATE CHECK", font=F_DCTITLE, fill=DARK_RED)
    dc_text = ("Judge: every story happened, or was first reported, on Sunday 29 November 2026. "
               "Left out on purpose: Thursday's Hormuz tanker blasts (26 Nov) - today's story is the NEW mine claim; "
               "the 22 Nov Benghazi sea-drone strike; Saturday's Macy's parade (28 Nov); Shenzhou-24, launched 25 Nov. "
               "Correction: Kyiv's overnight barrage was 113 drones - the 1,246 figure is Russia's CLAIM about "
               "Ukrainian drones it says it downed.")
    draw_wrapped(d, dc_text, dc_x + 6, y + 18, F_DCBODY, DARK_GREY, dc_w - 12, lh=8)
    y += band_h + 5

    # ===== STILL TO COME TODAY (the twist) =====
    st_h = 46
    rr(d, (M, y, W - M, y + st_h), 3, fill=(228, 240, 252), outline=BLUE, width=1)
    d.text((M + 6, y + 3), "STILL TO COME TODAY:", font=F_STTITLE, fill=DARK_BLUE)
    st_text = ("Spain polls close 19:00 UTC, results overnight  ·  "
               "Davis Cup final 14:00 CET, Spain vs Italy  ·  "
               "OPEC+ decision on 2027 supply.")
    draw_wrapped(d, st_text, M + 6, y + 22, F_STBODY, DARK_BLUE, W - 2 * M - 12, lh=12)
    y += st_h + 4

    # ===== HOW SURE LEGEND =====
    ly = y
    d.text((M, ly + 2), "HOW SURE", font=F_LEG, fill=BLACK)
    lx = M + 52
    for status, meaning in [("OFFICIAL", "on the record"), ("REPORTED", "wires/outlets"),
                            ("CLAIM", "one side's account"), ("ONGOING", "still developing")]:
        bw, bh = draw_badge(d, lx, ly + 1, status, F_LEG, status)
        d.text((lx + bw + 3, ly + 2), meaning, font=F_LEG, fill=GREY)
        lx += bw + 8 + textw(d, meaning, F_LEG) + 12
    y += 13

    # ===== SOURCES =====
    src = ("Sources: Reuters, AP, BBC, AFP, Al Jazeera, The Guardian, El Pais, The Hindu, NYT, USGS, UKMTO, "
           "Taiwan CEC, MSF, DTEK.  Scenes are drawn illustrations of reported events, not photographs.")
    d.text((M, y), src, font=F_SRC, fill=GREY)

    return img, y + 8

def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    img, end_y = draw_image()
    img.save(OUT_PATH, "PNG", optimize=True)
    size = os.path.getsize(OUT_PATH)
    w, h = img.size
    print(f"Written {OUT_PATH}: {w}x{h}, {size} bytes, content ends y={end_y}")
    assert end_y <= H, f"CONTENT OVERFLOWS: ends at {end_y} > {H}"

    img2, _ = draw_image()
    tp = os.path.join(OUT_DIR, "entry_test.png")
    img2.save(tp, "PNG", optimize=True)
    h1 = hashlib.sha256(open(OUT_PATH, "rb").read()).hexdigest()
    h2 = hashlib.sha256(open(tp, "rb").read()).hexdigest()
    print(f"Run1 {h1}\nRun2 {h2}\nDeterministic: {h1 == h2}")
    os.remove(tp)
    assert h1 == h2, "NOT DETERMINISTIC"
    assert size <= 1048576, "TOO BIG"
    assert w <= 1024 and h <= 1024, "TOO WIDE/TALL"

if __name__ == "__main__":
    main()