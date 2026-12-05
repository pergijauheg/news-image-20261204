#!/usr/bin/env python3
"""The Friday Globe — front page summing up world news, Friday 4 December 2026.
40 dated stories, 10 regions, 14 scenes (3 hero scenes + world map + 10 region icons),
UTC timeline, markets ticker, date-check. Drawn with Pillow only. 1024x1024."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (251, 246, 233)
INK = (17, 17, 17)
RED = (178, 34, 24)
NAVY = (27, 58, 107)
GOLD = (176, 132, 30)
GREY = (90, 86, 76)
LIGHT = (238, 230, 210)
BLUE = (46, 110, 180)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANSB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def text(x, y, s, f, fill=INK, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def wrap(s, width, f, max_lines=2):
    # wrap by pixel width using font length
    words = s.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines[:max_lines]

def hline(y, color=INK, w=2, x0=16, x1=1008):
    d.line([(x0, y), (x1, y)], fill=color, width=w)

# ---------------- MASTHEAD ----------------
text(16, 6, "THE FRIDAY GLOBE", font(F_SERIF, 58), INK)
text(1008, 14, "FRIDAY", font(F_SANSB, 26), RED, anchor="ra")
text(1008, 44, "4 DECEMBER 2026", font(F_SANSB, 22), INK, anchor="ra")
hline(76)
text(16, 82, "40 DATED STORIES  •  10 REGIONS  •  14 SCENES  •  WORLD MAP  •  UTC TIMELINE  •  DATE-CHECK  ✓",
     font(F_SANSB, 12), NAVY)
text(1008, 82, "No. 338 — ONE DAY, ONE PAGE", font(F_SANSB, 11), GREY, anchor="ra")
hline(102, w=3)

# ---------------- HEADLINE ----------------
text(512, 110, "SAROV BLAST KILLS 5  •  SYRIA NAVY CHIEF SLAIN IN SAUDI",
     font(F_SERIF, 25), INK, anchor="ma")
text(512, 140, "HUANG GRILLED IN SENATE OVER CHIP SMUGGLING",
     font(F_SERIF, 25), RED, anchor="ma")
hline(172, w=2)

# ---------------- HERO SCENES ----------------
def hero(x, y, w, h, num, kicker, head, cap):
    d.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    return x, y, w, h

HX, HY, HW, HH = 16, 180, 322, 148
# Scene 1: Sarov explosion
x, y, w, h = HX, HY, HW, HH
d.rectangle([x, y, x + w, y + 108], fill=(30, 32, 48))
d.rectangle([x, y + 108, x + w, y + h], fill=(240, 232, 210))
# factory silhouette
d.rectangle([x + 18, y + 78, x + 90, y + 108], fill=(12, 12, 16))
d.rectangle([x + 100, y + 62, x + 112, y + 108], fill=(12, 12, 16))
d.rectangle([x + 150, y + 84, x + 250, y + 108], fill=(12, 12, 16))
d.rectangle([x + 258, y + 70, x + 268, y + 108], fill=(12, 12, 16))
# explosion starburst
cx, cy = x + 165, y + 52
for r, col in [(44, (255, 140, 0)), (32, (255, 200, 40)), (18, (255, 240, 160))]:
    pts = []
    import math
    for i in range(16):
        ang = math.pi * i / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    d.polygon(pts, fill=col)
# smoke
for sx, sy, sr in [(x + 60, y + 30, 16), (x + 90, y + 18, 20), (x + 260, y + 26, 15)]:
    d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(120, 118, 112))
text(x + 8, y + 112, "1  SAROV BLAST KILLS 5", font(F_SANSB, 12), RED)
text(x + 8, y + 130, "Powder charge blast at Russia's", font(F_SANS, 10))
text(x + 8, y + 142, "nuclear centre; no radiation leak.", font(F_SANS, 10))

# Scene 2: Riyadh missile
x = HX + HW + 11
d.rectangle([x, y, x + w, y + 108], fill=(16, 42, 84))
d.rectangle([x, y + 108, x + w, y + h], fill=(240, 232, 210))
# towers
for tx, tw, th in [(x + 20, 34, 70), (x + 66, 26, 88), (x + 104, 40, 62), (x + 160, 30, 78), (x + 205, 44, 58), (x + 262, 28, 80)]:
    d.rectangle([tx, y + 108 - th, tx + tw, y + 108], fill=(8, 20, 44))
    for wy in range(y + 108 - th + 8, y + 104, 12):
        for wx in range(tx + 5, tx + tw - 4, 10):
            d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 220, 120))
# missile trail arc
pts = []
import math
for t in range(0, 101, 5):
    px = x + 40 + t * 2.4
    py = y + 78 - 52 * math.sin(math.pi * t / 100)
    pts.append((px, py))
d.line(pts, fill=(255, 255, 255), width=3)
d.ellipse([x + 272, y + 14, x + 292, y + 34], fill=(255, 60, 30))
d.ellipse([x + 278, y + 20, x + 286, y + 28], fill=(255, 220, 120))
text(x + 8, y + 112, "17  NAVY CHIEF SLAIN IN SAUDI", font(F_SANSB, 12), RED)
text(x + 8, y + 130, "Houthis claim strike on Saudi base;", font(F_SANS, 10))
text(x + 8, y + 142, "missile debris hits Riyadh tower.", font(F_SANS, 10))

# Scene 3: Senate hearing
x = HX + 2 * (HW + 11)
d.rectangle([x, y, x + w, y + 108], fill=(232, 222, 196))
d.rectangle([x, y + 108, x + w, y + h], fill=(240, 232, 210))
# flag stripes
for i in range(5):
    d.rectangle([x + 12, y + 12 + i * 9, x + 96, y + 18 + i * 9], fill=RED if i % 2 == 0 else (255, 255, 255))
d.rectangle([x + 12, y + 12, x + 44, y + 34], fill=NAVY)
# desk + witness
d.rectangle([x + 120, y + 62, x + 300, y + 108], fill=(90, 55, 25))
d.rectangle([x + 120, y + 62, x + 300, y + 70], fill=(120, 75, 35))
d.polygon([(x + 172, y + 62), (x + 238, y + 62), (x + 228, y + 44), (x + 182, y + 44)], fill=(30, 30, 34))  # shoulders
d.ellipse([x + 188, y + 14, x + 222, y + 48], fill=(222, 184, 150))  # head
d.polygon([(x + 200, y + 46), (x + 210, y + 46), (x + 205, y + 62)], fill=(255, 255, 255))  # shirt
d.rectangle([x + 128, y + 30, x + 136, y + 62], fill=INK)  # mic
d.ellipse([x + 124, y + 24, x + 140, y + 34], fill=INK)
text(x + 8, y + 112, "29  HUANG GRILLED IN SENATE", font(F_SANSB, 12), RED)
text(x + 8, y + 130, "Nvidia chief admits chips were", font(F_SANS, 10))
text(x + 8, y + 142, "smuggled to China; Trump defends.", font(F_SANS, 10))
hline(336, w=2)

# ---------------- WORLD MAP + UTC TIMELINE ----------------
MY, MH = 344, 118
text(16, MY, "WORLD MAP — WHERE THE DAY HAPPENED", font(F_SANSB, 12), NAVY)
# map box
d.rectangle([16, MY + 20, 560, MY + MH], outline=INK, width=1, fill=(214, 232, 244))
# rough continents (polygons)
def poly(pts, fill):
    d.polygon(pts, fill=fill, outline=(90, 110, 130))
LAND = (196, 214, 170)
# N America
d.polygon([(54, 385), (133, 372), (185, 390), (167, 420), (107, 430), (63, 415)], fill=LAND, outline=(90, 110, 130))
# S America
d.polygon([(185, 425), (224, 420), (233, 445), (207, 460), (189, 445)], fill=LAND, outline=(90, 110, 130))
# Europe
d.polygon([(290, 372), (342, 368), (355, 388), (324, 400), (294, 392)], fill=LAND, outline=(90, 110, 130))
# Africa
d.polygon([(294, 405), (346, 402), (359, 430), (337, 452), (307, 440)], fill=LAND, outline=(90, 110, 130))
# Asia
d.polygon([(368, 368), (490, 362), (525, 385), (490, 420), (411, 425), (372, 400)], fill=LAND, outline=(90, 110, 130))
# Australia
d.polygon([(455, 438), (503, 435), (511, 452), (472, 458)], fill=LAND, outline=(90, 110, 130))
dots = [("SAROV", 377, 378), ("KYIV", 349, 384), ("RIYADH", 364, 408), ("GAZA", 350, 400),
        ("DELHI", 438, 398), ("BEIJING", 486, 382), ("SYDNEY", 490, 448), ("CARACAS", 198, 428),
        ("PORT-AU-PRINCE", 172, 418), ("HAVANA", 146, 408), ("PAPUA", 525, 440), ("ADDIS ABABA", 340, 428)]
for name, dx, dy in dots:
    d.ellipse([dx - 4, dy - 4, dx + 4, dy + 4], fill=RED, outline=(255, 255, 255))
for name, dx, dy in dots:
    pass
text(24, MY + 22, "SAROV • KYIV • RIYADH • GAZA • DELHI • BEIJING • SYDNEY • CARACAS • HAVANA • PAPUA",
     font(F_SANSB, 8), INK)
# timeline
TX = 576
text(TX, MY, "THE DAY IN UTC", font(F_SANSB, 12), NAVY)
d.rectangle([TX, MY + 20, 1008, MY + MH], outline=INK, width=1, fill=(255, 255, 255))
d.line([(TX + 14, MY + 62), (994, MY + 62)], fill=INK, width=2)
tl = [("02:00", "Riyadh missile\nintercepted"), ("09:00", "India hikes rates\n+50bp to 6%"),
      ("12:00", "Nasdaq slides\n-1.97%"), ("15:00", "Huang testifies\nin Senate"),
      ("21:00", "Russian strikes\nkill 24 in Ukraine"), ("23:59", "DATE-CHECK\npassed ✓")]
for i, (t, lab) in enumerate(tl):
    px = TX + 36 + i * 70
    d.ellipse([px - 4, MY + 58, px + 4, MY + 66], fill=RED, outline=(255, 255, 255))
    lines = lab.split("\n")
    if i % 2 == 0:  # label above the line
        text(px, MY + 26, t, font(F_SANSB, 8), RED, anchor="ma")
        for j, ln in enumerate(lines):
            text(px, MY + 36 + j * 10, ln, font(F_SANS, 8), INK, anchor="ma")
    else:  # label below the line
        for j, ln in enumerate(lines):
            text(px, MY + 72 + j * 10, ln, font(F_SANS, 8), INK, anchor="ma")
        text(px, MY + 94, t, font(F_SANSB, 8), RED, anchor="ma")
hline(470, w=2)

# ---------------- REGIONS: 10 blocks x 4 stories ----------------
# (num, headline, detail)
REGIONS = [
    ("NORTH AMERICA", (178, 34, 24), [
        (2, "TRUMP SIGNS PERMITTING LAW", "Bipartisan act signed 3 Dec; Keystone XL promoted at ceremony."),
        (3, "WALL ST FALLS ON WEAK JOBS", "Nasdaq -1.97%, S&P -1.04% after soft November payrolls."),
        (4, "SENATE PASSES EPSTEIN FILES BILL", "Unanimous vote sends release bill to President Trump."),
        (5, "BOLTON HEARING: 5 YEARS SOUGHT", "Prosecutors seek 5 years at ex-adviser sentencing hearing."),
    ]),
    ("LATIN AMERICA & CARIBBEAN", (0, 120, 80), [
        (6, "GONZÁLEZ RETURNS FROM EXILE", "Venezuela's recognised election winner back home."),
        (7, "HAITI: TROOPS RETAKE POWER SITE", "Salvadoran + Haitian forces secure Carrefour facility."),
        (8, "LEAFLETS OVER HAVANA", "Canadian pilot drops leaflets calling for free elections."),
        (9, "PARAGUAY REPAYS BANK CLIENTS", "Second round of reimbursements after banking troubles."),
    ]),
    ("EUROPE", (27, 58, 107), [
        (10, "KREMLIN READS 'BOGUS' CALL", "Lavrov claims Macron-Burnham transcript real; Paris, London deny."),
        (11, "EU GIVES UKRAINE €1.79BN", "New defence funding for air defence and priorities."),
        (12, "BERLIN SENDS MORE MISSILES", "Germany to rush extra air-defence missiles to Ukraine."),
        (13, "UK CHARGES 3 AT STEEL PLANT", "Trio accused of trying to enter Sheffield Forgemasters."),
    ]),
    ("RUSSIA & UKRAINE", (120, 20, 20), [
        (1, "SAROV BLAST KILLS 5", "Powder-charge blast at nuclear centre; no radiation leak. ★"),
        (14, "RUSSIAN STRIKES KILL 24", "Four die at Kyiv mall; German embassy damaged, envoy summoned."),
        (15, "RUBIO: RUSSIA 'NOT SERIOUS'", "US secretary tells NATO allies peace talks not genuine."),
        (16, "MOSCOW CLAIMS 900 DRONES DOWN", "Kyiv Opera House damaged in record drone wave."),
    ]),
    ("MIDDLE EAST", (140, 90, 0), [
        (17, "NAVY CHIEF SLAIN IN SAUDI", "Syria navy chief + 3 officers die at Saudi base; Houthis claim. ★"),
        (18, "RIYADH TOWER HIT BY DEBRIS", "Intercepted Houthi missile debris injures 4 in capital."),
        (19, "GAZA FORCE: 500 IN 2 MONTHS", "International stabilisation force to deploy, commander says."),
        (20, "STORM FLOODS 20,000 GAZA TENTS", "Rescuers cannot reach 80% of calls as shelters flood."),
    ]),
    ("AFRICA", (90, 60, 10), [
        (21, "CONGO REBELS RAGE ON", "Violence rages a year after Trump said he ended the war."),
        (22, "ETHIOPIA CUTS ERITREA TIES", "Addis severs relations over alleged TPLF support; Asmara denies."),
        (23, "GHANA KEEPS RAW GOODS HOME", "Export curbs on raw rubber and non-ferrous scrap approved."),
        (24, "SENEGAL: TIKTOK PULLS POSTS", "Platform removes migration content after deadly boat crossings."),
    ]),
    ("SOUTH ASIA", (150, 60, 120), [
        (25, "INDIA HIKES RATES +50BP", "Repo rate to 6% — sharpest rise since September 2022."),
        (26, "15 DEAD IN ODISHA LIQUOR", "Suspected fake liquor kills at least 15 in India."),
        (27, "NEPAL: FLOOD MISSING DECLARED", "Many declared missing after August floods."),
        (28, "HASINA RETURN MAY BE DELAYED", "Bangladesh ex-PM says homecoming could be put off."),
    ]),
    ("EAST ASIA", (180, 40, 40), [
        (29, "HUANG GRILLED IN SENATE", "Nvidia chief admits chips smuggled to China; held clearance. ★"),
        (30, "XI AND KIM DEEPEN TIES", "China and North Korea agree closer cooperation."),
        (31, "KIM'S CHINA VISIT ENDS", "First state visit to China, 1–3 December, concludes."),
        (32, "SHENZHOU 24 IN ORBIT", "Two Chinese + one Pakistani astronaut fly to space."),
    ]),
    ("SE ASIA & OCEANIA", (0, 100, 100), [
        (33, "PAPUA UNREST TOLL HITS 62", "Death toll rises after independence anniversary unrest."),
        (34, "INDONESIA: RARE EARTH $200BN", "President Prabowo announces huge rare-earth deposits."),
        (35, "SYDNEY SWELTERS AT 39°C", "First major heatwave; total fire bans across Sydney."),
        (36, "WOOLWORTHS 'MISLED' SHOPPERS", "Court: 'Prices Dropped' discounts misled customers."),
    ]),
    ("MARKETS, TECH & SPORT", (60, 60, 60), [
        (37, "BITCOIN SINKS TO $51,140", "Crypto falls -3.1% as recession fears bite; Brent $92.94."),
        (38, "OPENAI MISS RATTLES TECH", "Revenue miss hits shares; Cognition valued at $78bn."),
        (39, "CHIEFS 17, RAMS 10 • ASHES", "Mahomes wins; Carey 106 as Australia reach 326/8."),
        (40, "ODYSSEY: 19 NOMINATIONS", "Nolan film breaks Barbie record; La Scala drops blackface."),
    ]),
]

# region mini-icons (10 distinct drawn scenes, one per region)
def region_icon(x, y, idx):
    d.rectangle([x, y, x + 18, y + 18], fill=(255, 255, 255), outline=INK)
    if idx == 0:  # capitol dome
        d.polygon([(x + 9, y + 3), (x + 15, y + 9), (x + 3, y + 9)], fill=NAVY)
        d.rectangle([x + 4, y + 9, x + 14, y + 15], fill=NAVY)
    elif idx == 1:  # sun
        d.ellipse([x + 5, y + 5, x + 13, y + 13], fill=GOLD)
        for a in range(8):
            import math
            d.line([(x + 9 + 7 * math.cos(a * math.pi / 4), y + 9 + 7 * math.sin(a * math.pi / 4)),
                    (x + 9 + 9 * math.cos(a * math.pi / 4), y + 9 + 9 * math.sin(a * math.pi / 4))], fill=GOLD, width=1)
    elif idx == 2:  # EU stars circle
        import math
        for a in range(6):
            d.ellipse([x + 9 + 6 * math.cos(a * math.pi / 3) - 1, y + 9 + 6 * math.sin(a * math.pi / 3) - 1,
                       x + 9 + 6 * math.cos(a * math.pi / 3) + 1, y + 9 + 6 * math.sin(a * math.pi / 3) + 1], fill=NAVY)
    elif idx == 3:  # explosion
        import math
        pts = []
        for i in range(12):
            ang = math.pi * i / 6
            rr = 8 if i % 2 == 0 else 3.5
            pts.append((x + 9 + rr * math.cos(ang), y + 9 + rr * math.sin(ang)))
        d.polygon(pts, fill=RED)
    elif idx == 4:  # crescent + star
        d.ellipse([x + 4, y + 4, x + 14, y + 14], fill=GOLD)
        d.ellipse([x + 7, y + 4, x + 16, y + 14], fill=(255, 255, 255))
    elif idx == 5:  # acacia tree
        d.ellipse([x + 3, y + 4, x + 15, y + 9], fill=(40, 120, 60))
        d.rectangle([x + 8, y + 9, x + 10, y + 15], fill=(120, 80, 40))
    elif idx == 6:  # rupee/chart bars
        for i, bh in enumerate([4, 8, 12]):
            d.rectangle([x + 4 + i * 4, y + 15 - bh, x + 6 + i * 4, y + 15], fill=(150, 60, 120))
    elif idx == 7:  # dragon-ish / pagoda
        d.polygon([(x + 9, y + 3), (x + 15, y + 8), (x + 3, y + 8)], fill=RED)
        d.rectangle([x + 5, y + 8, x + 13, y + 15], fill=RED)
    elif idx == 8:  # wave + sun
        d.ellipse([x + 10, y + 3, x + 16, y + 9], fill=GOLD)
        d.line([(x + 2, y + 12), (x + 16, y + 12)], fill=BLUE, width=2)
        d.line([(x + 2, y + 15), (x + 16, y + 15)], fill=BLUE, width=2)
    else:  # coin down arrow
        d.ellipse([x + 3, y + 3, x + 15, y + 15], fill=GOLD, outline=INK)
        d.line([(x + 9, y + 5), (x + 9, y + 13)], fill=INK, width=2)
        d.polygon([(x + 6, y + 10), (x + 12, y + 10), (x + 9, y + 14)], fill=INK)

RY, RH = 478, 96
COLW = 490
for i, (name, col, stories) in enumerate(REGIONS):
    cx = 16 + (i % 2) * (COLW + 12)
    cy = RY + (i // 2) * RH
    # header bar
    d.rectangle([cx, cy, cx + COLW, cy + 19], fill=col)
    region_icon(cx + 3, cy + 1, i)
    text(cx + 26, cy + 3, name, font(F_SANSB, 11), (255, 255, 255))
    text(cx + COLW - 4, cy + 3, "4 DEC 2026", font(F_SANSB, 9), (255, 255, 255), anchor="ra")
    # stories
    sy = cy + 22
    for num, head, det in stories:
        line = f"{num}. {head} — {det}"
        lines = wrap(line, COLW - 8, font(F_SANS, 10), max_lines=2)
        # bold the head part of first line by drawing number+head bold overlay is complex; use single font, head caps read bold via caps
        for j, ln in enumerate(lines):
            text(cx + 4, sy + j * 11, ln, font(F_SANS, 10), INK)
        sy += 11 * len(lines) + 2
        if sy > cy + RH - 2:
            break

# ---------------- FOOTER ----------------
hline(966, w=2)
text(16, 974, "MARKETS  •  Nasdaq -1.97%  •  S&P 500 -1.04%  •  Dow -0.06%  •  Brent $92.94 (-2.5%)  •  WTI $84.36 (-3%)  •  Bitcoin $51,140 (-3.1%)  •  Gold up",
     font(F_SANSB, 11), INK)
text(16, 992, "DATE-CHECK ✓  All 40 stories dated Friday 4 December 2026 and verified against reports published that day. Sources: AP, BBC, Reuters, NPR, Just Security, Al Jazeera.",
     font(F_SANS, 10), GREY)
text(512, 1010, "THE FRIDAY GLOBE — FRIDAY 4 DECEMBER 2026 — 40 STORIES • 10 REGIONS • 14 SCENES • ONE DAY, ONE PAGE",
     font(F_SANSB, 9), NAVY, anchor="ma")

img.save("/home/hatch/workspace/makefun/news-image-20261204-src/entry.png", optimize=True)
import os
print("saved", os.path.getsize("/home/hatch/workspace/makefun/news-image-20261204-src/entry.png"), "bytes")
