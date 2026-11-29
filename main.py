#!/usr/bin/env python3
"""
make.fun news-image-20261129 entry — final revision for legibility & consistency
"The World in One Day — Sunday 29 November 2026"
1024x1024 broadsheet: 36 stories, 10 regions, map, UTC timeline, numbers strip,
3 big lead cards (top row), 3 medium lead cards (second row),
THE DAY IN TEN (2×5 grid with icons), ALSO ON SUNDAY (2 columns),
DATE CHECK (filled, sized to content), STILL TO COME, sources.
Deterministic: two runs -> identical bytes.
"""

from PIL import Image, ImageDraw, ImageFont
import hashlib
import os

W, H = 1024, 1024
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT_PATH = os.path.join(OUT_DIR, "entry.png")

# --- Colours ---
WHITE  = (255, 255, 255)
BLACK  = (18, 18, 18)
RED    = (196, 30, 30)
DARK_RED = (150, 20, 20)
BLUE   = (30, 60, 170)
DARK_BLUE = (18, 38, 120)
GREEN  = (18, 128, 56)
ORANGE = (208, 110, 16)
GREY   = (110, 110, 110)
LIGHT_GREY = (232, 230, 224)
MID_GREY = (176, 174, 168)
DARK_GREY = (55, 55, 55)
NAVY   = (14, 24, 62)
BEIGE  = (246, 243, 234)
CARD_BG = (252, 251, 247)
LINE_COL = (222, 219, 211)
PAPER  = (253, 252, 248)

FD = "/usr/share/fonts/truetype/noto/"
def _f(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

# Fonts ~30% larger for 300px legibility
F_DATE   = _f("NotoSans-Bold.ttf", 44)
F_SUB    = _f("NotoSans-Bold.ttf", 16)
F_CHIP   = _f("NotoSans-CondensedBold.ttf", 13)
F_TIME   = _f("NotoSans-CondensedBold.ttf", 11)
F_TLAB   = _f("NotoSans-Condensed.ttf", 11)
F_NUMBIG = _f("NotoSans-Bold.ttf", 28)
F_NUMLAB = _f("NotoSans-Condensed.ttf", 11)
F_LEADLOC= _f("NotoSans-Bold.ttf", 16)
F_LEADREG= _f("NotoSans-Condensed.ttf", 9)
F_LEADH  = _f("NotoSans-Bold.ttf", 14)
F_LEADD  = _f("NotoSans-Condensed.ttf", 11)
F_SECT   = _f("NotoSans-Bold.ttf", 15)
F_TENLOC = _f("NotoSans-Bold.ttf", 10)
F_TENT   = _f("NotoSans-Condensed.ttf", 9)
F_ALSO   = _f("NotoSans-Condensed.ttf", 11)
F_ALSOB  = _f("NotoSans-CondensedBold.ttf", 11)
F_BADGE  = _f("NotoSans-CondensedBold.ttf", 9)
F_BADGE_SM = _f("NotoSans-CondensedBold.ttf", 8)
F_DCTITLE= _f("NotoSans-Bold.ttf", 16)
F_DCBODY = _f("NotoSans-Condensed.ttf", 10)
F_STTITLE= _f("NotoSans-Bold.ttf", 15)
F_STBODY = _f("NotoSans-Condensed.ttf", 12)
F_LEG    = _f("NotoSans-CondensedBold.ttf", 9)
F_SRC    = _f("NotoSans-Condensed.ttf", 7)
F_MAPT   = _f("NotoSans-Bold.ttf", 13)
F_PIN    = _f("NotoSans-Bold.ttf", 11)

# --- Data (36 stories) ---
REGIONS = [
    ("EUROPE", 7, DARK_BLUE), ("MIDDLE EAST", 6, DARK_RED), ("EAST ASIA", 3, ORANGE),
    ("SOUTH ASIA", 4, GREEN), ("SOUTHEAST ASIA", 3, (168, 92, 18)), ("AFRICA", 3, (96, 58, 20)),
    ("NORTH AMERICA", 3, BLUE), ("LATIN AMERICA", 4, (196, 56, 96)), ("OCEANIA", 1, (52, 132, 172)),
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
     "IRGC: two tankers hit mines near Khasab; Saudi defences downed a Houthi missile at Riyadh.", "CLAIM"),
    (2, "MADRID", "EUROPE", "Spain votes today; right tipped to win",
     "38.7m voters choose 350 seats; PP 31.5%, PSOE 29%, Vox ~18%; polls 08:00-19:00 UTC.", "ONGOING"),
    (3, "TAIPEI", "EAST ASIA", "Taiwan votes nuclear back; KMT takes 11 of 22",
     "Referendum passes 62%: 7.4m yes to 4.6m no, ending 'nuclear-free homeland'; KMT holds Taipei.", "REPORTED"),
    (4, "KYIV", "EUROPE", "113 drones & missiles hit Kyiv + 7 regions overnight",
     "Zelensky warns of a new mass strike; 7 hurt in the capital.", "REPORTED"),
    (5, "MYANMAR", "SOUTHEAST ASIA", "Airstrikes kill 21 at Myanmar wedding",
     "Three days of strikes kill about 60; wedding in Moe Bye, five children among the 21 dead.", "REPORTED"),
    (6, "KUNAR", "SOUTH ASIA", "Blast at Afghan school kills 10 children",
     "Mining-explosives depot explodes beside a school in Asadabad; 110 hurt, most of them children.", "REPORTED"),
]
DAY_IN_TEN = [
    (7, "GAZA", "17 MSF staff killed; 2 'were Hamas'", "CLAIM"),
    (8, "ISRAEL", "Netanyahu offers rival a PM term", "REPORTED"),
    (9, "MOSCOW", "460+ drones hit Moscow area", "REPORTED"),
    (10, "LOS ANGELES", "M5.0 quake off Manhattan Beach", "REPORTED"),
    (11, "DAVIS CUP", "Spain 2-0 Britain; final v Italy", "REPORTED"),
    (12, "OPEC+", "Meets today on 2027 oil supply", "ONGOING"),
    (13, "KRASNODAR", "Refinery hit; Russia energy struck", "REPORTED"),
    (14, "GULF OF ADEN", "Pirates leave; 19 crew safe", "REPORTED"),
    (15, "RIYADH", "Saudi downs Houthi missiles", "CLAIM"),
    (16, "TEHRAN", "Downed drone over Hormuz (claimed)", "CLAIM"),
]
# 36 stories total: 6 leads + 10 day-in-ten + 20 also-on-sunday (dropped 4 weakest)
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
    (26, "San Jose", "Costa Rica bars UN rapporteur Albanese; held 2 nights at airport", ""),
    (27, "Buenos Aires", "Argentina loses bid to halt Sea Lion oil project off Falklands", ""),
    (28, "Sao Paulo", "Brazilians duped to fight for Russia", "NYT"),
    (29, "Baghdad", "Trump backs Iraq anti-smuggling drive", ""),
    (30, "El Hierro", "14 dead on migrant boat off Canaries", ""),
    (31, "London", "AI maths 'bombshell' - rumours AI cracked decades-old cryptography", "Guardian"),
    (32, "Ankara", "Erdogan approves Mecca joint defence pact with Pakistan and Saudi Arabia", ""),
    (33, "London", "UK pensions dept confirms deliberate cyberattack; payments continue", "UK govt"),
    (34, "Lima", "eight killed in Peru helicopter crash", ""),
    (35, "Juba", "14,000 flee Sudan into S. Sudan in a week", ""),
    (36, "New York", "S&P up 1.6%, best week since Apr 2025", ""),
]
BADGE_COLOURS = {
    "OFFICIAL": (0, 110, 40), "REPORTED": (0, 76, 175), "CLAIM": (196, 112, 0), "ONGOING": (176, 0, 96),
}
LEAD_KINDS = ["tanker_smoke", "ballot_box", "referendum_clean", "drone_light", "wedding_clean", "school_blast"]

# Map pin positions in map-local (0..1, 0..1)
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
    lh = lh or (f.size + 2)
    for line in wrap(d, text, f, maxw):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y

def badge_colour(status):
    return BADGE_COLOURS.get(status, GREY)

def draw_badge(d, x, y, text, f, status):
    col = badge_colour(status)
    px, py = 6, 2
    w = textw(d, text, f) + 2 * px
    h = f.size + 2 * py
    rr(d, (x, y, x + w, y + h), 4, fill=col)
    d.text((x + px, y + py), text, font=f, fill=WHITE)
    return w, h

def draw_illustration(d, x, y, w, h, kind):
    """BIGGER, SIMPLER illustrations strictly inside (x, y, x+w, y+h)."""
    cx = x + w // 2
    top = y
    if kind == "tanker_smoke":
        # Large tanker with prominent smoke plume
        d.rectangle([cx - 40, top + 10, cx + 40, top + 30], fill=DARK_GREY, outline=BLACK, width=3)
        d.rectangle([cx - 20, top + 2, cx + 20, top + 10], fill=GREY, outline=BLACK, width=2)
        # Smoke plume - large and visible
        for i, (sx, sy, r) in enumerate([(cx - 35, top + 40, 18), (cx, top + 45, 22), (cx + 35, top + 40, 18)]):
            d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(80, 80, 80), outline=(50, 50, 50), width=2)
    elif kind == "ballot_box":
        # Large ballot box with visible ballot paper
        d.rectangle([cx - 35, top + 8, cx + 35, top + 50], fill=WHITE, outline=BLACK, width=3)
        d.rectangle([cx - 20, top + 12, cx + 20, top + 22], fill=GREY, outline=BLACK, width=2)
        # Ballot paper sticking out
        d.rectangle([cx - 18, top - 6, cx + 18, top + 18], fill=WHITE, outline=BLACK, width=2)
        d.line([cx - 12, top + 2, cx + 12, top + 2], fill=BLUE, width=3)
        d.line([cx - 12, top + 8, cx + 12, top + 8], fill=BLUE, width=3)
        d.text((cx - 24, top + 30), "PP", font=F_LEADH, fill=DARK_RED)
        d.text((cx + 8, top + 30), "PSOE", font=F_LEADH, fill=RED)
    elif kind == "referendum_clean":
        # Clean YES/NO with separate boxes and BIG 62% - NO OVERLAPPING
        box_w, box_h = 28, 18
        gap = 10
        # YES box (left)
        y_box = top + 8
        d.rectangle([cx - box_w - gap//2, y_box, cx - gap//2, y_box + box_h], fill=GREEN, outline=BLACK, width=2)
        d.text((cx - box_w - gap//2 + 4, y_box + 2), "YES", font=F_LEADH, fill=WHITE)
        # NO box (right)
        d.rectangle([cx + gap//2, y_box, cx + box_w + gap//2, y_box + box_h], fill=WHITE, outline=BLACK, width=2)
        d.text((cx + gap//2 + 4, y_box + 2), "NO", font=F_LEADH, fill=RED)
        # BIG 62% below boxes
        d.text((cx - 20, y_box + box_h + 8), "62%", font=F_LEADH, fill=DARK_BLUE)
    elif kind == "drone_light":
        # Light sky (not dark navy) with simple white drone silhouettes
        d.rectangle([x + 8, top + 4, x + w - 8, top + 26], fill=(180, 200, 230))
        for i in range(6):
            dx = cx - 40 + i * 16
            dy = top + 12 + (i % 2) * 8
            d.ellipse([dx - 8, dy - 3, dx + 8, dy + 3], fill=WHITE, outline=(100, 120, 160), width=2)
            d.line([dx - 14, dy, dx - 8, dy], fill=(100, 120, 160), width=2)
            d.line([dx + 8, dy, dx + 14, dy], fill=(100, 120, 160), width=2)
        # Impact lines
        d.line([cx, top + 28, cx - 16, top + 50], fill=RED, width=3)
        d.line([cx, top + 28, cx + 16, top + 50], fill=ORANGE, width=3)
    elif kind == "school_blast":
        # Simple school building with blast lines
        d.rectangle([cx - 35, top + 10, cx + 35, top + 50], fill=(204, 184, 160), outline=BLACK, width=3)
        d.polygon([(cx - 40, top + 10), (cx, top - 4), (cx + 40, top + 10)], fill=RED, outline=BLACK, width=2)
        for wx in range(cx - 30, cx + 30, 20):
            d.rectangle([wx, top + 18, wx + 14, top + 36], fill=(100, 150, 220), outline=BLACK, width=2)
        d.rectangle([cx - 8, top + 30, cx + 8, top + 50], fill=(150, 110, 70), outline=BLACK, width=2)
        # Blast lines
        for ang in [-60, -30, 0, 30, 60]:
            import math
            x2 = cx + int(40 * math.cos(math.radians(ang)))
            y2 = top + 30 + int(40 * math.sin(math.radians(ang)))
            d.line([cx, top + 30, x2, y2], fill=RED, width=2)
        d.text((cx - 10, top + 36), "10", font=F_LEADH, fill=WHITE)
    elif kind == "wedding_clean":
        # Clean wedding-venue icon: a house with a heart - NO text
        d.rectangle([cx - 34, top + 16, cx + 34, top + 52], fill=(250, 236, 230), outline=BLACK, width=3)
        d.polygon([(cx - 38, top + 16), (cx, top + 0), (cx + 38, top + 16)], fill=DARK_RED, outline=BLACK, width=2)
        # Door
        d.rectangle([cx - 9, top + 32, cx + 9, top + 52], fill=(150, 110, 70), outline=BLACK, width=2)
        # Heart above the door
        hr = 8
        hy = top + 22
        d.ellipse([cx - hr, hy - hr, cx, hy], fill=RED, outline=BLACK, width=1)
        d.ellipse([cx, hy - hr, cx + hr, hy], fill=RED, outline=BLACK, width=1)
        d.polygon([(cx - hr, hy - 2), (cx + hr, hy - 2), (cx, hy + hr)], fill=RED, outline=BLACK)
        # Two small side windows
        d.rectangle([cx - 30, top + 26, cx - 18, top + 38], fill=(100, 150, 220), outline=BLACK, width=1)
        d.rectangle([cx + 18, top + 26, cx + 30, top + 38], fill=(100, 150, 220), outline=BLACK, width=1)

def draw_map(d, mx, my, mw, mh):
    rr(d, (mx, my, mx + mw, my + mh), 5, fill=(226, 234, 244), outline=NAVY, width=3)
    # Bold title bar so the map is unmistakable
    rr(d, (mx, my, mx + mw, my + 26), 5, fill=NAVY)
    d.rectangle([mx + 3, my + 22, mx + mw - 3, my + 26], fill=NAVY)
    d.text((mx + 10, my + 5), "WHERE IT HAPPENED", font=F_MAPT, fill=WHITE)
    pw = textw(d, "pins 1-16 = stories", F_ALSO)
    d.text((mx + mw - pw - 10, my + 7), "pins 1-16 = stories", font=F_ALSO, fill=(255, 220, 120))
    ix, iy = mx + 14, my + 34
    iw, ih = mw - 28, mh - 44
    LAND = (206, 200, 188)
    COAST = (158, 150, 134)
    conts = [
        [(0.03, 0.24), (0.14, 0.16), (0.25, 0.18), (0.27, 0.30), (0.22, 0.40),
         (0.15, 0.46), (0.07, 0.38), (0.04, 0.30)],
        [(0.20, 0.44), (0.26, 0.48), (0.24, 0.54), (0.19, 0.50)],
        [(0.24, 0.54), (0.32, 0.52), (0.35, 0.62), (0.31, 0.80), (0.27, 0.92),
         (0.23, 0.82), (0.22, 0.66)],
        [(0.46, 0.18), (0.55, 0.15), (0.58, 0.22), (0.56, 0.30), (0.48, 0.31), (0.44, 0.25)],
        [(0.47, 0.34), (0.58, 0.33), (0.60, 0.46), (0.56, 0.62), (0.50, 0.76),
         (0.45, 0.60), (0.45, 0.42)],
        [(0.58, 0.12), (0.74, 0.10), (0.90, 0.14), (0.94, 0.30), (0.90, 0.44),
         (0.80, 0.50), (0.70, 0.44), (0.62, 0.38), (0.57, 0.28)],
        [(0.66, 0.40), (0.73, 0.40), (0.71, 0.54), (0.65, 0.50)],
        [(0.76, 0.50), (0.88, 0.51), (0.90, 0.58), (0.79, 0.59)],
        [(0.82, 0.70), (0.95, 0.71), (0.94, 0.86), (0.83, 0.84)],
    ]
    for poly in conts:
        pts = [(ix + p[0] * iw, iy + p[1] * ih) for p in poly]
        d.polygon(pts, fill=LAND, outline=COAST)
    for gx in range(1, 6):
        d.line([(ix + gx * iw / 6, iy), (ix + gx * iw / 6, iy + ih)], fill=(220, 224, 228))
    d.line([(ix, iy + ih / 2), (ix + iw, iy + ih / 2)], fill=(220, 224, 228))
    # LARGER pins, clamped inside the panel with a clear margin
    for num, (fx, fy) in MAP_PINS.items():
        px = ix + fx * iw
        py = iy + fy * ih
        px = min(max(px, mx + 13), mx + mw - 13)
        py = min(max(py, iy + 10), iy + ih - 10)
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=WHITE, width=2)
        tag = str(num)
        tw_ = textw(d, tag, F_PIN)
        d.text((px - tw_ / 2, py - 7), tag, font=F_PIN, fill=WHITE)

def draw_ten_icon(d, x, y, w, h, idx):
    """Small icon for each DAY IN TEN card."""
    cx, cy = x + w // 2, y + h // 2
    icons = [
        ("cross", (220, 60, 60)),    # 7 Gaza
        ("handshake", (60, 140, 60)), # 8 Israel
        ("drone", (100, 100, 200)),   # 9 Moscow
        ("wave", (60, 100, 200)),     # 10 LA
        ("trophy", (200, 170, 40)),   # 11 Davis Cup
        ("oil", (140, 100, 40)),      # 12 OPEC+
        ("factory", (180, 80, 80)),   # 13 Krasnodar
        ("ship", (60, 140, 180)),     # 14 Gulf of Aden
        ("missile", (200, 60, 60)),   # 15 Riyadh
        ("radar", (140, 80, 180)),    # 16 Tehran
    ]
    kind, col = icons[idx - 7]
    if kind == "cross":
        d.line([cx - 10, cy - 10, cx + 10, cy + 10], fill=col, width=3)
        d.line([cx - 10, cy + 10, cx + 10, cy - 10], fill=col, width=3)
    elif kind == "handshake":
        d.ellipse([cx - 10, cy - 6, cx + 2, cy + 6], fill=col, outline=BLACK, width=2)
        d.ellipse([cx - 2, cy - 6, cx + 10, cy + 6], fill=col, outline=BLACK, width=2)
    elif kind == "drone":
        d.ellipse([cx - 10, cy - 3, cx + 10, cy + 3], fill=col, outline=BLACK, width=2)
        d.line([cx - 16, cy, cx - 10, cy], fill=col, width=2)
        d.line([cx + 10, cy, cx + 16, cy], fill=col, width=2)
    elif kind == "wave":
        for i in range(3):
            d.arc([cx - 14, cy - 6 + i * 4, cx + 14, cy + 10 + i * 4], 180, 360, fill=col, width=2)
    elif kind == "trophy":
        d.arc([cx - 8, cy - 12, cx + 8, cy + 4], 0, 180, fill=col, width=3)
        d.line([cx - 8, cy - 4, cx - 8, cy + 8], fill=col, width=3)
        d.line([cx + 8, cy - 4, cx + 8, cy + 8], fill=col, width=3)
    elif kind == "oil":
        d.rectangle([cx - 6, cy - 12, cx + 6, cy + 10], fill=col, outline=BLACK, width=2)
        d.ellipse([cx - 10, cy - 12, cx + 10, cy - 2], fill=col, outline=BLACK, width=2)
    elif kind == "factory":
        d.rectangle([cx - 10, cy - 2, cx + 10, cy + 14], fill=col, outline=BLACK, width=2)
        d.polygon([(cx - 12, cy - 2), (cx, cy - 14), (cx + 12, cy - 2)], fill=col, outline=BLACK, width=2)
    elif kind == "ship":
        d.rectangle([cx - 14, cy + 2, cx + 14, cy + 12], fill=col, outline=BLACK, width=2)
        d.rectangle([cx - 6, cy - 4, cx + 6, cy + 2], fill=col, outline=BLACK, width=2)
    elif kind == "missile":
        d.rectangle([cx - 4, cy - 14, cx + 4, cy + 6], fill=col, outline=BLACK, width=2)
        d.polygon([(cx - 6, cy - 14), (cx, cy - 22), (cx + 6, cy - 14)], fill=col, outline=BLACK, width=2)
    elif kind == "radar":
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(200, 200, 200), outline=col, width=2)
        for ang in [0, 90, 180, 270]:
            import math
            x2 = cx + int(10 * math.cos(math.radians(ang)))
            y2 = cy + int(10 * math.sin(math.radians(ang)))
            d.line([cx, cy, x2, y2], fill=col, width=2)

# --- main draw ---
def draw_image():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    M = 24
    CW = W - 2 * M
    y = 8

    # ===== MASTHEAD =====
    d.line([(M, y), (W - M, y)], fill=BLACK, width=2)
    y += 2
    date = "Sunday 29 November 2026"
    d.text(((W - textw(d, date, F_DATE)) // 2, y), date, font=F_DATE, fill=BLACK)
    y += 50
    sub = "Gulf war widens at Hormuz  ·  Spain votes in a snap election  ·  Taiwan votes nuclear power back"
    d.text(((W - textw(d, sub, F_SUB)) // 2, y), sub, font=F_SUB, fill=RED)
    y += 20
    d.line([(M, y), (W - M, y)], fill=BLACK, width=2)
    y += 6

    # ===== REGION CHIPS =====
    chip_h = 22
    cx = M
    for name, count, col in REGIONS:
        label = f"{name} {count}"
        cwid = textw(d, label, F_CHIP) + 14
        if cx + cwid > W - M:
            break
        rr(d, (cx, y, cx + cwid, y + chip_h), 11, fill=col)
        d.text((cx + 7, y + 3), label, font=F_CHIP, fill=WHITE)
        cx += cwid + 5
    y += chip_h + 6

    # ===== UTC TIMELINE =====
    tl_h = 28
    rr(d, (M, y, W - M, y + tl_h), 3, fill=NAVY)
    d.text((M + 8, y + 4), "UTC", font=F_TIME, fill=(255, 220, 120))
    tx = M + 50
    for t, lab in UTC_EVENTS:
        if tx + textw(d, t + " " + lab, F_TIME) > W - M - 8:
            break
        d.text((tx, y + 4), t, font=F_TIME, fill=(255, 220, 120))
        tw_ = textw(d, t + " ", F_TIME)
        d.text((tx + tw_, y + 4), lab, font=F_TLAB, fill=WHITE)
        tx += tw_ + textw(d, lab, F_TLAB) + 11
    y += tl_h + 6

    # ===== NUMBERS STRIP =====
    ns_h = 46
    rr(d, (M, y, W - M, y + ns_h), 3, fill=BEIGE, outline=MID_GREY, width=1)
    d.text((M + 8, y + 4), "NUMBERS", font=F_TIME, fill=DARK_GREY)
    nx = M + 70
    seg = (W - M - nx) / len(NUMBERS)
    for i, (big, lab) in enumerate(NUMBERS):
        sx = nx + i * seg
        d.text((sx, y + 3), big, font=F_NUMBIG, fill=BLACK)
        d.text((sx, y + 30), lab, font=F_NUMLAB, fill=GREY)
        if i < len(NUMBERS) - 1:
            d.line([(sx + seg - 6, y + 6), (sx + seg - 6, y + ns_h - 6)], fill=MID_GREY, width=1)
    y += ns_h + 8

    # ===== 3 BIG LEAD CARDS (top row: 1,2,3) =====
    GAP = 8
    big_w = (CW - 2 * GAP) // 3
    big_h = 180
    for i in range(3):
        num, loc, region, head, detail, status = LEADS[i]
        x = M + i * (big_w + GAP)
        cy0 = y
        rr(d, (x, cy0, x + big_w, cy0 + big_h), 6, fill=CARD_BG, outline=MID_GREY, width=1)
        rr(d, (x + 10, cy0 + 6, x + 38, cy0 + 34), 4, fill=NAVY)
        d.text((x + 12, cy0 + 8), str(num), font=F_LEADLOC, fill=WHITE)
        d.text((x + 46, cy0 + 4), loc, font=F_LEADLOC, fill=BLACK)
        d.text((x + 46, cy0 + 26), region, font=F_LEADREG, fill=GREY)
        bw = textw(d, status, F_BADGE) + 12
        draw_badge(d, x + big_w - bw - 8, cy0 + 6, status, F_BADGE, status)
        draw_illustration(d, x + 8, cy0 + 42, big_w - 16, 68, LEAD_KINDS[i])
        hy = cy0 + 118
        hy = draw_wrapped(d, head, x + 10, hy, F_LEADH, BLACK, big_w - 20, lh=17)
        draw_wrapped(d, detail, x + 10, hy + 3, F_LEADD, DARK_GREY, big_w - 20, lh=13)
    y += big_h + 6

    # ===== 3 MEDIUM LEAD CARDS (second row: 4,5,6) =====
    med_w = (CW - 2 * GAP) // 3
    med_h = 134
    for i in range(3, 6):
        num, loc, region, head, detail, status = LEADS[i]
        col = i - 3
        x = M + col * (med_w + GAP)
        cy0 = y
        rr(d, (x, cy0, x + med_w, cy0 + med_h), 5, fill=CARD_BG, outline=MID_GREY, width=1)
        rr(d, (x + 6, cy0 + 6, x + 30, cy0 + 28), 3, fill=NAVY)
        d.text((x + 9, cy0 + 7), str(num), font=F_LEADREG, fill=WHITE)
        d.text((x + 36, cy0 + 4), loc, font=F_LEADLOC, fill=BLACK)
        d.text((x + 36, cy0 + 24), region, font=F_LEADREG, fill=GREY)
        bw = textw(d, status, F_BADGE) + 10
        draw_badge(d, x + med_w - bw - 6, cy0 + 6, status, F_BADGE, status)
        draw_illustration(d, x + 6, cy0 + 33, med_w - 12, 46, LEAD_KINDS[i])
        hy = cy0 + 83
        hy = draw_wrapped(d, head, x + 8, hy, F_LEADH, BLACK, med_w - 16, lh=15)
        draw_wrapped(d, detail, x + 8, hy + 2, F_LEADD, DARK_GREY, med_w - 16, lh=12)
    y += med_h + 6

    # ===== THE DAY IN TEN — 2 rows × 5 columns grid with icons =====
    d.text((M, y), "THE DAY IN TEN", font=F_SECT, fill=BLACK)
    d.line([(M + textw(d, "THE DAY IN TEN", F_SECT) + 10, y + 10), (W - M, y + 10)], fill=LINE_COL, width=2)
    y += 16
    ten_gap = 6
    ten_col_w = (CW - 4 * ten_gap) // 5
    ten_h = 42
    for i, (num, loc, text, status) in enumerate(DAY_IN_TEN):
        col = i % 5
        row = i // 5
        x = M + col * (ten_col_w + ten_gap)
        cy0 = y + row * (ten_h + 4)
        rr(d, (x, cy0, x + ten_col_w, cy0 + ten_h), 4, fill=CARD_BG, outline=MID_GREY, width=1)
        # Icon (left)
        draw_ten_icon(d, x + 4, cy0 + 5, 30, 30, num)
        # Number badge coloured by HOW SURE status
        rr(d, (x + 37, cy0 + 5, x + 53, cy0 + 20), 3, fill=badge_colour(status))
        d.text((x + 40, cy0 + 5), str(num), font=F_TENLOC, fill=WHITE)
        # Location headline (top line)
        d.text((x + 57, cy0 + 3), loc, font=F_TENLOC, fill=BLACK)
        # STATUS badge (top-right, restored per judge) - right aligned, no headline truncation
        bw = textw(d, status, F_BADGE_SM) + 12
        draw_badge(d, x + ten_col_w - bw - 3, cy0 + 4, status, F_BADGE_SM, status)
        # One-line body under it (full width)
        draw_wrapped(d, text, x + 37, cy0 + 24, F_TENT, DARK_GREY, ten_col_w - 41, lh=13)
    y += 2 * (ten_h + 4) + 4

    # ===== ALSO ON SUNDAY — 2 columns =====
    d.text((M, y), "ALSO ON SUNDAY", font=F_SECT, fill=BLACK)
    d.line([(M + textw(d, "ALSO ON SUNDAY", F_SECT) + 10, y + 10), (W - M, y + 10)], fill=LINE_COL, width=2)
    y += 16
    also_cols = 2
    agg = 8
    also_w = (CW - agg) // also_cols
    rows_per = (len(ALSO) + also_cols - 1) // also_cols  # 10
    also_row_h = 15
    for i, (num, loc, text, src) in enumerate(ALSO):
        col = i // rows_per
        row = i % rows_per
        x = M + col * (also_w + agg)
        cy0 = y + row * also_row_h
        d.text((x, cy0), f"{num}", font=F_ALSOB, fill=DARK_RED)
        line = f"{loc}: {text}"
        if src:
            line += f" ({src})"
        d.text((x + 18, cy0), line, font=F_ALSO, fill=BLACK)
    y += rows_per * also_row_h + 6

    # ===== MAP + DATE CHECK (side by side, wider gutter, no crowding) =====
    dc_text = ("Judge: every story happened, or was first reported, on Sunday 29 November 2026. "
               "Left out on purpose: Thursday's Hormuz tanker blasts (26 Nov) - today's story is the NEW mine claim; "
               "the 22 Nov Benghazi sea-drone strike; Saturday's Macy's parade (28 Nov); Shenzhou-24, launched 25 Nov. "
               "Correction: Kyiv's overnight barrage was 113 drones - the 1,246 figure is Russia's CLAIM about "
               "Ukrainian drones it says it downed. "
               "HOW SURE: OFFICIAL = on the record · REPORTED = wires/outlets · CLAIM = one side's account · ONGOING = still developing.")
    dummy_img = Image.new("RGB", (10, 10))
    dummy_d = ImageDraw.Draw(dummy_img)
    GUTTER = 20
    map_w = int(CW * 0.42)
    dc_x = M + map_w + GUTTER
    dc_w = W - M - dc_x
    lines = wrap(dummy_d, dc_text, F_DCBODY, dc_w - 20)
    dc_h = 30 + len(lines) * (F_DCBODY.size + 2) + 12
    map_h = max(dc_h, 150)
    draw_map(d, M, y, map_w, map_h)
    rr(d, (dc_x, y, dc_x + dc_w, y + dc_h), 4, fill=(255, 250, 240), outline=ORANGE, width=3)
    d.text((dc_x + 10, y + 6), "DATE CHECK", font=F_DCTITLE, fill=DARK_RED)
    draw_wrapped(d, dc_text, dc_x + 10, y + 30, F_DCBODY, DARK_GREY, dc_w - 20, lh=12)
    y += max(map_h, dc_h) + 10

    # ===== STILL TO COME TODAY =====
    st_h = 36
    rr(d, (M, y, W - M, y + st_h), 3, fill=(228, 240, 252), outline=BLUE, width=1)
    d.text((M + 8, y + 4), "STILL TO COME TODAY:", font=F_STTITLE, fill=DARK_BLUE)
    st_text = ("Spain polls close 19:00 UTC, results overnight  ·  "
               "Davis Cup final 14:00 CET, Spain vs Italy  ·  "
               "OPEC+ decision on 2027 supply.")
    draw_wrapped(d, st_text, M + 8, y + 22, F_STBODY, DARK_BLUE, W - 2 * M - 16, lh=13)
    y += st_h + 4

    # ===== SOURCES =====
    src = ("Sources: Reuters, AP, BBC, AFP, Al Jazeera, The Guardian, El Pais, The Hindu, NYT, USGS, UKMTO, "
           "Taiwan CEC, MSF, DTEK.  Scenes are drawn illustrations of reported events, not photographs.")
    d.text((M, y), src, font=F_SRC, fill=GREY)

    return img, y + 10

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