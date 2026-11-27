#!/usr/bin/env python3
"""Render THE WORLD IN ONE DAY - Thursday 26 November 2026.
Newspaper front page, 1024x1024, cream + navy + red + gold.
Trio B heroes: Macy's 100th parade postponed / India 26/11 18th
anniversary / Gukesh-Sindarov Game 3 draw. All facts 26 Nov 2026.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (252, 248, 238)
NAVY = (20, 38, 74)
NAVY2 = (36, 58, 104)
RED = (176, 30, 36)
RED_D = (140, 22, 28)
GOLD = (201, 162, 39)
GOLD_L = (232, 203, 120)
INK = (26, 26, 26)
GREY = (90, 86, 76)
TEAL = (31, 110, 110)
SLATE = (84, 96, 120)
BROWN = (122, 84, 48)
OCEAN = (214, 228, 233)
LAND = (217, 185, 138)
LAND_DOT = (186, 148, 96)

FD = "/usr/share/fonts/truetype/dejavu"


def font(sz, bold=False, serif=False):
    name = "DejaVuSerif-Bold.ttf" if (serif and bold) else \
        "DejaVuSerif.ttf" if serif else \
        "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(os.path.join(FD, name), sz)


TITLE_SZ = 64          # biggest text on the page (asserted)
STRIP_SZ = 34          # second biggest: numbers strip


def wrap(d, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=fnt) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def text(d, xy, s, fnt, fill=INK, anchor="la"):
    d.text(xy, s, font=fnt, fill=fill, anchor=anchor)


def centre(d, cx, y, s, fnt, fill=INK):
    d.text((cx, y), s, font=fnt, fill=fill, anchor="ma")


def badge(d, x, y, tag, fill=RED):
    """Literal C / R / CL credibility badge, top-left of a card."""
    f = font(10, bold=True)
    w = int(d.textlength(tag, font=f) + 10)
    d.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=fill)
    d.text((x + w / 2, y + 7), tag, font=f, fill=(255, 255, 255),
           anchor="mm")
    return w


def hline(d, y, x0=16, x1=1008, fill=NAVY, w=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=w)


def num_badge(d, cx, cy, n, r=13):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED,
              outline=(255, 255, 255), width=2)
    d.text((cx, cy), str(n), font=font(12, bold=True),
           fill=(255, 255, 255), anchor="mm")

# ---------------- DATA: all stories are 26 Nov 2026 ----------------
# Credibility: C = confirmed (2+ outlets), R = reported (1 outlet),
# CL = claim (one side, unverified).

HEROES = [
    dict(n=1, region="AMERICAS", tag="C", src="Reuters / CNN",
         scene="balloon",
         big="100TH",
         head="Macy's 100th parade postponed by storm",
         deck="First weather postponement in parade history. "
              "Gusts to 60 mph ground the giant balloons.",
         why="WHY IT MATTERS: Thanksgiving Day itself reshaped; "
             "parade moves to Sat 28 Nov, 08:30 ET.",
         fact="GUSTS 60 MPH"),
    dict(n=2, region="ASIA", tag="C", src="ANI / PTI",
         scene="taj",
         big="18 YRS",
         head="India marks 18 years since 26/11 Mumbai attacks",
         deck="Tributes at the Taj and Gateway of India for the "
              "166 killed in 2008. City on high alert.",
         why="WHY IT MATTERS: Zero-tolerance message as NSG runs "
             "its #NEVEREVER remembrance drive.",
         fact="166 KILLED IN 2008"),
    dict(n=3, region="EUROPE", tag="C", src="Chess.com / FIDE",
         scene="chess",
         big="1.5-1.5",
         head="Gukesh draws Game 3 in 60 moves",
         deck="Rio Variation surprise 5...Be7; Sindarov holds on "
              "with seconds to spare at move 40.",
         why="WHY IT MATTERS: Match level after three draws; "
             "Game 4 on Sat 28 Nov, Gukesh has White.",
         fact="60 MOVES, COLOGNY"),
]

CARDS = [
    dict(n=4, region="MIDDLE EAST", tag="C", src="Reuters",
         scene="gaza",
         head="Gaza strike kills Hamas education official",
         deck="Khaled Abu Nada and his wife killed in Deir "
              "al-Balah; 9 dead overnight.",
         num="9 KILLED"),
    dict(n=5, region="EUROPE", tag="C", src="Reuters",
         scene="kyiv",
         head="Russian missile hits Kyiv mall, 7 hurt",
         deck="Ballistic strike on Desnianskyi district as "
              "113 drones attack overnight.",
         num="113 DRONES"),
    dict(n=6, region="ASIA", tag="C", src="AP",
         scene="mine",
         head="Bogor mine flood: 13 dead, 13 missing",
         deck="Illegal gold mine floods 100 m underground "
              "after heavy rain in Indonesia.",
         num="13 DEAD"),
    dict(n=7, region="MIDDLE EAST", tag="R", src="Al Jazeera",
         scene="court",
         head="Judge urges dropping Netanyahu bribery charge",
         deck="Court recommends prosecutors drop Case 4000, "
              "the only bribery count.",
         num="CASE 4000"),
    dict(n=8, region="ASIA", tag="C", src="KCNA via AP",
         scene="nuke",
         head="Kim tours nuclear plant, urges tactical nukes",
         deck="North Korea's leader pushes wider use of "
              "tactical nuclear weapons.",
         num="TACTICAL"),
    dict(n=9, region="AMERICAS", tag="C", src="NPR / BBC",
         scene="sat",
         head="FCC clears SpaceX 'Starmind' satellites",
         deck="Up to 1 million orbital data centres approved "
              "25 Nov; AI chips in orbit.",
         num="1M SATS"),
    dict(n=10, region="EUROPE", tag="C", src="ONS",
         scene="chartdown",
         head="UK net migration falls to 77,000",
         deck="Lowest since 1997 outside the pandemic, "
              "in the year to June 2026.",
         num="77,000"),
    dict(n=11, region="EUROPE", tag="R", src="Briefing",
         scene="chartup",
         head="Russia approves record military budget",
         deck="Largest post-Soviet defence budget signed "
              "off as the war grinds on.",
         num="RECORD"),
    dict(n=12, region="ASIA", tag="C", src="Civitas Times",
         scene="depot",
         head="Bangkok oil depot blast injures 7",
         deck="Explosion at the depot triggers evacuations; "
              "fire controlled in 30 minutes.",
         num="7 HURT"),
    dict(n=13, region="EUROPE", tag="C", src="Briefing",
         scene="synagogue",
         head="Germany holds 2 over synagogue plot",
         deck="Iraqi suspects arrested in Cologne and "
              "Heidelberg over a March attack plan.",
         num="2 HELD"),
    dict(n=14, region="AMERICAS", tag="C", src="Reuters",
         scene="doc",
         head="Trump demands probe into GDP data",
         deck="President orders an inquiry into the "
              "official growth figures.",
         num="GDP PROBE"),
    dict(n=15, region="MIDDLE EAST", tag="C", src="Reuters",
         scene="jets",
         head="Saudi coalition hits 50 Houthi targets",
         deck="Strikes across Sanaa, Hodeidah and Saada "
              "as the Red Sea war widens.",
         num="50 TARGETS"),
]

ALSO = [
    ("Eisenkot seals first Israel coalition deal", "R"),
    ("Merz warns Russia's aims go beyond Ukraine", "R"),
    ("Norse Atlantic suspends all flights", "C"),
    ("Poundland in administration; 11,000 jobs at risk", "C"),
    ("Malaysia sues Google for $146m", "C"),
    ("Kenya court halts US-backed Ebola facility", "C"),
    ("Kushner calls Putin a 'significant figure'", "R"),
    ("Copernicus: longest stretch above 2C warming", "C"),
    ("Nvidia halts AI-server shipments to 4 states", "C"),
    ("US Bitcoin funds hit record $4.94bn", "C"),
    ("Iraq PM cracks down on two armed factions", "C"),
    ("Australia-Fiji treaties enter into force", "C"),
    ("US and Qatar to help Venezuela clear arrears", "C"),
    ("Schaeffler sells India stake for $330m", "C"),
    ("QBE premiums up 9% in nine months", "C"),
    ("Spain heads to snap election on Sunday", "C"),
    ("OPEC+ meets 29 Nov on 2027 output", "R"),
    ("Wall St shut; S&P futures up 0.5 pct", "C"),
    ("UKMTO: blast near tanker west of Dubai", "C"),
    ("Ukraine drones hit Savasleyka base, 5 jets hit", "C"),
    ("Fadnavis leads tributes at Gateway of India", "C"),
]

UTC_STRIP = [
    ("03:00 UTC", "Kyiv mall hit"),
    ("08:00 UTC", "UK migration out"),
    ("12:00 UTC", "Gaza strike"),
    ("14:00 UTC", "Game 3 begins"),
    ("15:00 UTC", "NYC wind warning"),
    ("19:00 UTC", "Game 3 drawn"),
]

REGIONS = [("EUROPE", 12, NAVY), ("AMERICAS", 8, RED),
           ("MIDDLE EAST", 7, GOLD), ("ASIA", 6, TEAL),
           ("OCEANIA", 2, SLATE), ("AFRICA", 1, BROWN)]

STRIP = [("20%", "TOP TARIFF, CHINA"), ("15%", "EU TARIFF"),
         ("14", "TRADE PARTNERS"), ("9", "KILLED IN GAZA"),
         ("7", "WOUNDED IN KYIV"), ("113", "DRONES AT KYIV")]

DATECHECK = [
    "Cairo tanker blast, 31 killed - 25 Nov",
    "Australia-Solomon Islands pact - 25 Nov",
    "Huawei found guilty - 24 Nov",
    "Belgium general strike - 23 Nov",
    "Nvidia shares -3.91%, Wed close - 25 Nov",
]

# Banned as 26 Nov stories (checked only against story text, never
# against DATE CHECK, which exists to exclude them).
BANNED = ["COP31", "Shenzhou", "NATO AWACS", "Brazil wins WTO",
          "Australia passes new gas law", "drone alert",
          "Estonia decides to close border",
          "Brazil withdraws", "Canary Islands",
          "Belarus offers to fly Zelensky",
          "fashion brands shift", "after Sanchez calls vote",
          "ESA images", "DART", "AI-server halt 25 Nov",
          "Bangchak", "Cartagena", "186", "161", "720"]

# ---------------- WORLD MAP: recognisable continent polygons ---------
NA = [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73),
      (-65, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
      (-90, 21), (-97, 16), (-105, 20), (-115, 28), (-125, 40),
      (-125, 49), (-140, 60), (-155, 58), (-168, 66)]
SA = [(-80, 10), (-60, 8), (-50, 0), (-40, -5), (-35, -10),
      (-40, -20), (-48, -28), (-58, -35), (-65, -40), (-70, -52),
      (-73, -40), (-70, -20), (-77, -12), (-80, 0), (-80, 10)]
AF = [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (30, 31),
      (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -20),
      (32, -29), (25, -34), (18, -35), (15, -20), (12, -5),
      (9, 4), (-8, 5), (-17, 15)]
EU = [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57),
      (10, 59), (18, 56), (21, 55), (24, 58), (28, 60), (30, 62),
      (40, 68), (55, 68), (70, 72), (90, 75), (110, 76), (130, 72),
      (150, 70), (170, 66), (178, 65), (170, 60), (162, 56),
      (158, 52), (142, 50), (140, 40), (135, 35), (130, 33),
      (127, 35), (122, 38), (120, 32), (115, 23), (108, 18),
      (105, 10), (100, 8), (97, 15), (92, 21), (88, 22), (80, 15),
      (76, 10), (72, 20), (66, 25), (60, 25), (57, 26), (52, 28),
      (48, 29), (44, 29), (40, 31), (36, 36), (30, 36), (26, 38),
      (22, 37), (19, 40), (15, 44), (12, 45), (8, 44), (3, 43),
      (-2, 37), (-6, 36), (-10, 36)]
AU = [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
      (135, -35), (140, -38), (145, -38), (150, -37), (153, -32),
      (153, -27), (150, -22), (146, -19), (142, -15), (142, -11),
      (136, -12), (132, -11), (126, -14), (122, -17), (118, -20),
      (113, -22)]
CONTINENTS = [NA, SA, AF, EU, AU]

# Pins: (number, label, lon, lat) - coordinates checked vs the city.
PINS = [(1, "NEW YORK", -74.0, 40.7), (2, "MUMBAI", 72.8, 19.1),
        (3, "GENEVA", 6.1, 46.2), (4, "GAZA", 34.5, 31.5),
        (5, "KYIV", 30.5, 50.5), (6, "BOGOR", 106.8, -6.6),
        (7, "BANGKOK", 100.5, 13.75), (8, "COLOGNE", 7.0, 50.9)]
PIN_CHECK = {  # city -> (lon range, lat range) the pin must sit in
    "NEW YORK": ((-76, -72), (39, 42)),
    "MUMBAI": ((71, 74), (18, 20)),
    "GENEVA": ((5, 7), (45, 47)),
    "GAZA": ((33, 36), (30, 33)),
    "KYIV": ((29, 32), (49, 52)),
    "BOGOR": ((105, 108), (-8, -5)),
    "BANGKOK": ((99, 102), (12, 15)),
    "COLOGNE": ((6, 8), (50, 52)),
}


def draw_map(d, x, y, w, h):
    """Dotted tan world map, clipped to its panel."""
    d.rectangle([x, y, x + w, y + h], fill=OCEAN)
    # land as a mask so dots + pins stay inside the panel
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    for poly in CONTINENTS:
        pts = [(x + (lon + 180) / 360 * w,
                y + (85 - lat) / 145 * h) for lon, lat in poly]
        md.polygon(pts, fill=255)
    land = Image.new("RGB", (W, H), LAND)
    ld = ImageDraw.Draw(land)
    for gx in range(x, x + w, 5):
        for gy in range(y, y + h, 5):
            if mask.getpixel((gx, gy)):
                ld.ellipse([gx - 1, gy - 1, gx + 1, gy + 1],
                           fill=LAND_DOT)
    img = Image.new("RGB", (W, H), CREAM)
    img.paste(land, (0, 0), mask)
    return img, mask


def pin_xy(x, y, w, h, lon, lat):
    return (x + (lon + 180) / 360 * w, y + (85 - lat) / 145 * h)


# ---------------- SCENES: one recognisable picture per story -------
def scene(d, kind, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(223, 232, 236))
    sky = {"balloon": (158, 196, 222), "taj": (238, 196, 130),
           "chess": (232, 222, 200), "gaza": (226, 214, 190),
           "kyiv": (200, 190, 210), "mine": (120, 96, 70),
           "court": (214, 206, 188), "nuke": (190, 200, 190),
           "sat": (24, 34, 64), "chartdown": (240, 236, 222),
           "chartup": (240, 236, 222), "depot": (232, 200, 150),
           "synagogue": (206, 216, 228), "doc": (236, 230, 214),
           "jets": (176, 198, 220)}[kind]
    d.rectangle([x, y, x + w, y + h], fill=sky)
    if kind == "balloon":
        for bx in range(5):
            bx0 = x + 8 + bx * (w // 5)
            d.rectangle([bx0, y + h - 26, bx0 + 22, y + h - 4],
                        fill=NAVY2)
        d.ellipse([x + w * 0.28, y + 4, x + w * 0.72, y + h - 30],
                  fill=RED)
        d.ellipse([x + w * 0.36, y + 10, x + w * 0.55, y + h - 36],
                  fill=(255, 255, 255))
        d.line([(x + w * 0.5, y + h - 30), (x + w * 0.5, y + h - 26)],
               fill=INK, width=2)
    elif kind == "taj":
        d.rectangle([x + 8, y + h - 22, x + w - 8, y + h - 4],
                    fill=(146, 90, 44))
        d.rectangle([x + w * 0.42, y + 6, x + w * 0.58, y + h - 22],
                    fill=(120, 70, 32))
        d.ellipse([x + w * 0.40, y + 0, x + w * 0.60, y + 14],
                  fill=(120, 70, 32))
        # arched doorway so the monument reads as the Gateway of India
        d.rectangle([x + w * 0.46, y + h - 48, x + w * 0.54,
                     y + h - 22], fill=sky)
        d.ellipse([x + w * 0.46, y + h - 56, x + w * 0.54,
                   y + h - 40], fill=sky)
        for cx in (0.2, 0.8):
            d.ellipse([x + w * cx - 3, y + h - 12, x + w * cx + 3,
                       y + h - 6], fill=(255, 214, 90))
    elif kind == "chess":
        s = min(w, h) // 4
        ox, oy = x + (w - 4 * s) // 2, y + (h - 4 * s) // 2
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([ox + c * s, oy + r * s,
                                 ox + (c + 1) * s, oy + (r + 1) * s],
                                fill=(255, 255, 255))
                else:
                    d.rectangle([ox + c * s, oy + r * s,
                                 ox + (c + 1) * s, oy + (r + 1) * s],
                                fill=NAVY)
        d.ellipse([ox + s, oy, ox + 2 * s, oy + s], fill=GOLD)
        d.ellipse([ox + 2 * s, oy + 3 * s, ox + 3 * s, oy + 4 * s],
                  fill=(255, 255, 255), outline=INK)
    elif kind == "gaza":
        d.rectangle([x + 6, y + h - 20, x + w - 6, y + h - 4],
                    fill=(120, 110, 96))
        d.rectangle([x + w * 0.3, y + 10, x + w * 0.7, y + h - 20],
                    fill=(150, 140, 124))
        d.ellipse([x + w * 0.55, y + 2, x + w * 0.75, y + 16],
                  fill=(120, 120, 120))
        d.ellipse([x + w * 0.62, y + 8, x + w * 0.85, y + 26],
                  fill=(90, 90, 90))
    elif kind == "kyiv":
        d.rectangle([x + 6, y + h - 18, x + w - 6, y + h - 4],
                    fill=(96, 96, 110))
        d.polygon([(x + w * 0.55, y + 4), (x + w * 0.62, y + 18),
                   (x + w * 0.48, y + 18)], fill=RED)
        d.line([(x + w * 0.55, y + 18), (x + w * 0.35, y + h - 18)],
               fill=(255, 255, 255), width=2)
        d.ellipse([x + w * 0.2, y + 6, x + w * 0.3, y + 14],
                  fill=(255, 214, 90))
    elif kind == "mine":
        d.rectangle([x, y + h // 2, x + w, y + h], fill=(70, 56, 40))
        d.rectangle([x + w * 0.4, y + 6, x + w * 0.6, y + h],
                    fill=(30, 22, 14))
        d.polygon([(x, y + h // 2), (x + w, y + h // 2),
                   (x + w, y + h // 2 + 8), (x, y + h // 2 + 8)],
                  fill=(60, 130, 190))
        d.ellipse([x + w * 0.15, y + 6, x + w * 0.3, y + 18],
                  fill=(255, 214, 90))
    elif kind == "court":
        for cx in (0.25, 0.5, 0.75):
            d.rectangle([x + w * cx - 4, y + 12, x + w * cx + 4,
                         y + h - 8], fill=(240, 236, 220))
        d.polygon([(x + 4, y + 12), (x + w - 4, y + 12),
                   (x + w / 2, y + 2)], fill=(120, 90, 50))
        d.rectangle([x + 4, y + h - 8, x + w - 4, y + h - 4],
                    fill=(120, 90, 50))
    elif kind == "nuke":
        d.ellipse([x + w / 2 - 10, y + h / 2 - 10, x + w / 2 + 10,
                   y + h / 2 + 10], fill=GOLD, outline=INK, width=2)
        for a in (0, 60, 120):
            import math
            ex = x + w / 2 + 16 * math.cos(math.radians(a))
            ey = y + h / 2 + 16 * math.sin(math.radians(a))
            d.ellipse([ex - 4, ey - 4, ex + 4, ey + 4], fill=RED)
        d.rectangle([x + 6, y + h - 12, x + w - 6, y + h - 6],
                    fill=(110, 120, 110))
    elif kind == "sat":
        d.ellipse([x + w / 2 - 8, y + h / 2 - 8, x + w / 2 + 8,
                   y + h / 2 + 8], fill=GOLD)
        d.rectangle([x + w * 0.1, y + h / 2 - 4, x + w * 0.35,
                     y + h / 2 + 4], fill=(120, 160, 220))
        d.rectangle([x + w * 0.65, y + h / 2 - 4, x + w * 0.9,
                     y + h / 2 + 4], fill=(120, 160, 220))
        for sx, sy in ((0.15, 0.2), (0.85, 0.15), (0.7, 0.85),
                       (0.25, 0.8)):
            d.ellipse([x + w * sx - 1, y + h * sy - 1,
                       x + w * sx + 1, y + h * sy + 1],
                      fill=(255, 255, 255))
    elif kind in ("chartdown", "chartup"):
        pts = [(0.1, 0.3), (0.3, 0.45), (0.5, 0.4), (0.7, 0.6),
               (0.9, 0.75)] if kind == "chartdown" else \
              [(0.1, 0.75), (0.3, 0.6), (0.5, 0.65), (0.7, 0.4),
               (0.9, 0.25)]
        xy = [(x + w * px, y + h * py) for px, py in pts]
        d.line(xy, fill=RED if kind == "chartdown" else (20, 120, 60),
               width=3)
        for px, py in xy:
            d.ellipse([px - 3, py - 3, px + 3, py + 3],
                      fill=NAVY)
    elif kind == "depot":
        for cx in (0.25, 0.55, 0.82):
            d.rectangle([x + w * cx - 10, y + h - 22,
                         x + w * cx + 10, y + h - 4], fill=(180, 170, 150))
        d.polygon([(x + w * 0.55, y + 4), (x + w * 0.68, y + 22),
                   (x + w * 0.42, y + 22)], fill=(255, 140, 20))
        d.ellipse([x + w * 0.5, y + 12, x + w * 0.62, y + 26],
                  fill=(255, 200, 60))
    elif kind == "synagogue":
        d.polygon([(x + w / 2, y + 4), (x + w * 0.68, y + h - 8),
                   (x + w * 0.32, y + h - 8)], fill=(150, 140, 110))
        d.text((x + w / 2, y + h / 2 + 2), "*", font=font(22, bold=True),
               fill=NAVY, anchor="mm")
        d.rectangle([x + 6, y + h - 8, x + w - 6, y + h - 4],
                    fill=(120, 110, 90))
    elif kind == "doc":
        d.rectangle([x + w * 0.3, y + 4, x + w * 0.7, y + h - 4],
                    fill=(255, 255, 255), outline=NAVY, width=2)
        for ly in (0.3, 0.45, 0.6, 0.75):
            d.line([(x + w * 0.36, y + h * ly),
                    (x + w * 0.64, y + h * ly)], fill=GREY, width=2)
        d.ellipse([x + w * 0.72, y + h * 0.7, x + w * 0.86,
                   y + h * 0.86], fill=RED)
    elif kind == "jets":
        for jx in (0.25, 0.6):
            d.polygon([(x + w * jx, y + h * 0.3),
                       (x + w * (jx + 0.18), y + h * 0.5),
                       (x + w * jx, y + h * 0.55)], fill=NAVY2)
            d.line([(x + w * jx, y + h * 0.5),
                    (x + w * (jx - 0.12), y + h * 0.75)],
                   fill=(255, 255, 255), width=2)
        d.ellipse([x + w * 0.8, y + 4, x + w * 0.92, y + 16],
                  fill=(255, 214, 90))

# ---------------- LAYOUT ---------------------------------------------
def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W - 1, H - 1], outline=NAVY, width=4)

    # (1) kicker + (2) giant serif date title (~15% of page height)
    centre(d, W // 2, 12, "THE WORLD IN ONE DAY",
           font(15, bold=True), fill=NAVY)
    centre(d, W // 2, 30, "Thursday", font(TITLE_SZ, bold=True, serif=True),
           fill=NAVY)
    centre(d, W // 2, 96, "26 November 2026",
           font(TITLE_SZ, bold=True, serif=True), fill=RED)
    d.rectangle([W // 2 - 180, 161, W // 2 + 180, 164], fill=GOLD)

    # (3) strip of 6 big numbers
    y0 = 169
    cw = (W - 32) // 6
    for i, (num, lab) in enumerate(STRIP):
        cx = 16 + cw * i + cw // 2
        centre(d, cx, y0, num, font(STRIP_SZ, bold=True),
               fill=RED if i % 2 else NAVY)
        centre(d, cx, y0 + 38, lab, font(9, bold=True), fill=GREY)
        if i:
            d.line([(16 + cw * i, y0 + 4), (16 + cw * i, y0 + 48)],
                   fill=GOLD, width=1)
    hline(d, 222)

    # (4) region bar with counts
    y0 = 228
    x = 16
    tot = sum(c for _, c, _ in REGIONS)
    for name, cnt, col in REGIONS:
        wseg = (W - 32) // 6  # equal widths: proportional widths
        # squeezed OCEANIA/AFRICA labels into each other + off-page
        d.rectangle([x, y0, x + wseg - 2, y0 + 16], fill=col)
        lab = "%s %d" % (name, cnt)
        d.text((x + wseg / 2, y0 + 8), lab, font=font(9, bold=True),
               fill=(255, 255, 255), anchor="mm")
        x += wseg

    # (5) THE DAY IN UTC strip
    y0 = 250
    text(d, (16, y0), "THE DAY IN UTC", font(10, bold=True), fill=NAVY)
    xx = 130
    for t, ev in UTC_STRIP:
        d.text((xx, y0), t, font=font(9, bold=True), fill=RED)
        tw = d.textlength(t, font=font(9, bold=True))
        d.text((xx + tw + 4, y0), ev, font=font(9), fill=INK)
        xx += int(tw + d.textlength(ev, font=font(9)) + 26)
    hline(d, 272)

    # (6) hero trio: 3 equal columns, art on top
    hy, hh = 280, 204
    hw = (W - 32 - 20) // 3
    for i, hs in enumerate(HEROES):
        x = 16 + i * (hw + 10)
        d.rectangle([x, hy, x + hw, hy + hh], outline=NAVY, width=1)
        scene(d, hs["scene"], x + 1, hy + 1, hw - 2, 92)
        num_badge(d, x + 18, hy + 14, hs["n"])
        badge(d, x + hw - 34, hy + 6, hs["tag"])
        d.text((x + hw - 4, hy + 78), hs["big"],
               font=font(13, bold=True), fill=(255, 255, 255),
               anchor="ra", stroke_width=2, stroke_fill=NAVY)
        yy = hy + 98
        for ln in wrap(d, hs["head"], font(15, bold=True), hw - 10):
            d.text((x + 5, yy), ln, font=font(15, bold=True), fill=NAVY)
            yy += 18
        for ln in wrap(d, hs["deck"], font(10), hw - 10)[:2]:
            d.text((x + 5, yy), ln, font=font(10), fill=INK)
            yy += 13
        for ln in wrap(d, hs["why"], font(9), hw - 10)[:2]:
            d.text((x + 5, yy), ln, font=font(9), fill=GREY)
            yy += 12
        d.text((x + 5, hy + hh - 12), "Source: " + hs["src"],
               font=font(8), fill=GREY)
    return img, d

# ---------------- CARDS / MAP / ALSO / DATE CHECK / FOOTER ----------
CARD_H = 88
ART_H = 40            # 45% of card height (asserted >= 40%)


def trunc(d, s, fnt, maxw):
    while s and d.textlength(s + "...", font=fnt) > maxw:
        s = s.rsplit(" ", 1)[0]
    return s + ("..." if s else "")


def draw_rest(img, d):
    # (7) cards: 4 cols x 3 rows, art ~45% of card height
    cw = (W - 32 - 24) // 4
    cy = 492
    for i, c in enumerate(CARDS):
        r, col = divmod(i, 4)
        x = 16 + col * (cw + 8)
        y = cy + r * (CARD_H + 6)
        d.rectangle([x, y, x + cw, y + CARD_H], outline=NAVY, width=1)
        scene(d, c["scene"], x + 1, y + 1, cw - 2, ART_H)
        num_badge(d, x + 16, y + 13, c["n"], r=11)
        badge(d, x + cw - 32, y + 5, c["tag"])
        d.text((x + cw - 4, y + ART_H - 4), c["num"],
               font=font(10, bold=True), fill=(255, 255, 255),
               anchor="rb", stroke_width=2, stroke_fill=NAVY)
        yy = y + ART_H + 3
        for ln in wrap(d, c["head"], font(11, bold=True), cw - 10)[:2]:
            d.text((x + 5, yy), ln, font=font(11, bold=True), fill=NAVY)
            yy += 13
        deck = trunc(d, c["deck"], font(9), cw - 10)
        d.text((x + 5, yy), deck, font=font(9), fill=INK)
        d.text((x + 5, y + CARD_H - 11), "Source: " + c["src"],
               font=font(8), fill=GREY)

    # (8) map + ALSO
    my = 776
    mx, mw, mh = 16, 470, 130
    d.rectangle([mx, my, mx + mw, my + mh], outline=NAVY, width=1)
    centre(d, mx + mw // 2, my + 3, "WHERE IT HAPPENED",
           font(10, bold=True), fill=NAVY)
    mimg, mmask = draw_map(d, mx + 4, my + 17, mw - 8, 92)
    img.paste(mimg, (0, 0), mmask)
    for n, lab, lon, lat in PINS:
        px, py = pin_xy(mx + 4, my + 17, mw - 8, 92, lon, lat)
        if n == 3:  # Geneva sat exactly under Cologne: offset + leader
            d.line([(px, py), (px - 19, py + 14)], fill=NAVY, width=1)
            px, py = px - 19, py + 14
        num_badge(d, px, py, n, r=8)
    centre(d, mx + mw // 2, my + 113,
           "1 NEW YORK - 2 MUMBAI - 3 GENEVA - 4 GAZA - 5 KYIV - "
           "6 BOGOR - 7 BANGKOK - 8 COLOGNE",
           font(8, bold=True), fill=NAVY)

    ax = 498
    d.text((ax, my + 2), "ALSO IN THE NEWS", font=font(11, bold=True),
           fill=NAVY)
    hline(d, my + 18, x0=ax, x1=1008, fill=GOLD, w=1)
    colw = 252
    for i, (item, tag) in enumerate(ALSO):
        col, row = divmod(i, 11)
        ix = ax + col * (colw + 6)
        iy = my + 21 + row * 10  # last row must clear DATE CHECK box
        d.text((ix, iy), "-", font=font(9, bold=True), fill=RED)
        it = trunc(d, item, font(9), colw - 30)
        d.text((ix + 8, iy), it, font=font(9), fill=INK)
        tw = d.textlength(it, font=font(9))
        d.text((ix + 10 + tw, iy), "[" + tag + "]",
               font=font(8, bold=True), fill=RED)

    # (10) DATE CHECK: red-bordered box of excluded stories
    dy = 914
    d.rectangle([16, dy, 656, dy + 76], outline=RED, width=3)
    d.text((24, dy + 4), "DATE CHECK - NOT 26 NOVEMBER",
           font=font(11, bold=True), fill=RED)
    for i, item in enumerate(DATECHECK):
        d.text((24, dy + 20 + i * 11), "x  " + item, font=font(9),
               fill=INK)

    # (11) HOW SURE legend box
    hx = 668
    d.rectangle([hx, dy, 1008, dy + 76], outline=NAVY, width=2)
    d.text((hx + 8, dy + 4), "HOW SURE ARE WE?",
           font=font(11, bold=True), fill=NAVY)
    d.text((hx + 8, dy + 22), "OFFICIAL = authority",
           font=font(9), fill=INK)
    d.text((hx + 8, dy + 36), "CONFIRMED = 2+ outlets",
           font=font(9), fill=INK)
    d.text((hx + 8, dy + 50), "REPORTED = 1 outlet",
           font=font(9), fill=INK)
    d.text((hx + 8, dy + 64), "CLAIM = one side, unverified",
           font=font(9), fill=INK)

    # footer
    centre(d, W // 2, 996,
           "Sources: Reuters, AP, ANI, Chess.com, FIDE, ONS, KCNA, "
           "NPR, BBC, Al Jazeera  |  36 stories - 6 regions  |  "
           "THE WORLD IN ONE DAY - Thursday 26 November 2026",
           font(9), fill=GREY)


def story_text():
    parts = []
    for hs in HEROES:
        parts += [hs["head"], hs["deck"], hs["why"]]
    for c in CARDS:
        parts += [c["head"], c["deck"]]
    for item, _ in ALSO:
        parts.append(item)
    for _, ev in UTC_STRIP:
        parts.append(ev)
    return " ".join(parts)


def main():
    txt = story_text()
    for bad in BANNED:
        assert bad.lower() not in txt.lower(), "banned phrase: " + bad
    for n, lab, lon, lat in PINS:
        (lo0, lo1), (la0, la1) = PIN_CHECK[lab]
        assert lo0 <= lon <= lo1 and la0 <= lat <= la1, "pin off: " + lab
    assert len(HEROES) + len(CARDS) + len(ALSO) == 36, "story count"
    assert TITLE_SZ > STRIP_SZ, "title must be biggest text"
    assert ART_H >= 0.4 * CARD_H, "card art under 40%"
    assert LAND == (217, 185, 138), "map land must be tan, not green"
    assert all(c.get("src") for c in CARDS + HEROES), "source missing"
    assert all(c.get("tag") in ("C", "R", "CL") for c in CARDS + HEROES)
    assert all(t in ("C", "R", "CL") for _, t in ALSO)
    img, d = render()
    draw_rest(img, d)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, optimize=True)
    assert img.size == (1024, 1024), img.size
    assert os.path.getsize(out) <= 1048576, os.path.getsize(out)
    print("entry.png", img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
