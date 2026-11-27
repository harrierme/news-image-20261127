# Render "The World in One Page" — Friday 27 November 2026.
# Draws the whole 1024x1024 front page with Pillow and writes entry.png.
# All illustrations are original drawings made here, no photos.

import os
import sys

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stories

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (18, 18, 18)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GOLD = (176, 132, 30)
GREY = (90, 88, 82)
LIGHT = (232, 226, 212)
RULE = (120, 116, 104)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Wrap text to fit width; returns list of lines (no ellipsis ever)."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit_text(draw, text, fnt, width, max_lines):
    """Shrink font until text fits in max_lines; returns (font, lines)."""
    size = fnt.size
    while size > 7:
        f = font(fnt.path, size)
        lines = wrap(draw, text, f, width)
        if len(lines) <= max_lines:
            return f, lines
        size -= 1
    f = font(fnt.path, 7)
    return f, wrap(draw, text, f, width)


def box(d, x, y, w, h, fill=None, outline=None, width=1):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=fill, outline=outline, width=width)


def flag(d, x, y, w, h, stripes):
    """Draw a small flag from horizontal stripe colours."""
    n = len(stripes)
    for i, c in enumerate(stripes):
        d.rectangle([x, y + i * h // n, x + w - 1, y + (i + 1) * h // n - 1], fill=c)
    d.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=1)


def sky(d, x, y, w, h, top, bottom):
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bottom[k] - top[k]) * t) for k in range(3))
        d.line([(x, y + i), (x + w - 1, y + i)], fill=c)


# ---------------------------------------------------------------- scenes
# Each scene draws one recognisable moment inside (x, y, w, h).

def scene_summit(d, x, y, w, h):
    # Negotiation room: red NO DEAL banner, 3 big flags, 3 seated leaders,
    # long table with name plates and a big euro figure on its front.
    sky(d, x, y, w, h, (36, 52, 96), (70, 88, 130))
    d.rectangle([x, y, x + w, y + 20], fill=RED)
    d.text((x + 8, y + 3), "NO DEAL", font=font(SANS_B, 13), fill=(255, 255, 255))
    d.text((x + w - 52, y + 3), "\u20ac45BN", font=font(SANS_B, 13), fill=(255, 220, 120))
    # 3 big flags on the wall
    flag(d, x + 10, y + 26, 34, 20, [(28, 68, 128), (28, 68, 128)])
    for sx in range(5):
        d.ellipse([x + 16 + sx * 5, y + 32, x + 20 + sx * 5, y + 36], fill=(255, 220, 60))
    flag(d, x + w // 2 - 17, y + 26, 34, 20, [(0, 90, 160), (255, 255, 255), (220, 40, 40)])
    flag(d, x + w - 44, y + 26, 34, 20, [(220, 220, 220), (200, 30, 30)])
    # 3 seated figures behind the table
    for i, (fx, suit, skin) in enumerate(((x + 22, (30, 30, 40), (220, 190, 160)),
                                          (x + w // 2 - 14, (60, 60, 70), (200, 170, 140)),
                                          (x + w - 50, (40, 40, 55), (225, 195, 165)))):
        d.ellipse([fx, y + 52, fx + 26, y + 78], fill=skin)  # head
        d.rectangle([fx - 4, y + 76, fx + 30, y + h - 30], fill=suit)  # shoulders
        d.rectangle([fx + 10, y + 76, fx + 16, y + h - 30], fill=(255, 255, 255))  # shirt
    # long table + name plates + euro figure on the front
    d.rectangle([x, y + h - 34, x + w, y + h - 12], fill=(110, 80, 50))
    d.rectangle([x, y + h - 34, x + w, y + h - 30], fill=(150, 115, 70))
    for px in (x + 16, x + w // 2 - 16, x + w - 48):
        d.rectangle([px, y + h - 28, px + 32, y + h - 18], fill=(240, 235, 220))
        d.line([(px + 5, y + h - 23), (px + 27, y + h - 23)], fill=(120, 120, 120), width=1)
    d.text((x + 8, y + h - 11), "24 BACK IT \u00b7 3 OUTSIDE",
           font=font(SANS_B, 8), fill=(255, 220, 120))


def scene_kuwait(d, x, y, w, h):
    # Night sky over Kuwait: winged drone, interception burst, debris falling
    # onto a military facility, and a tanker in the strait below.
    sky(d, x, y, w, h, (10, 12, 30), (50, 45, 80))
    for sx, sy in ((12, 8), (30, 16), (52, 6), (90, 12), (120, 8), (150, 14)):
        d.ellipse([x + sx, y + sy, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # winged drone, upper left
    dx, dy = x + 28, y + 30
    d.ellipse([dx - 12, dy - 4, dx + 12, dy + 4], fill=(210, 210, 220))
    d.polygon([(dx - 30, dy - 2), (dx - 12, dy - 4), (dx - 12, dy + 2)], fill=(160, 160, 175))
    d.polygon([(dx + 12, dy - 4), (dx + 30, dy - 2), (dx + 12, dy + 2)], fill=(160, 160, 175))
    d.line([(dx - 6, dy + 4), (dx - 6, dy + 12)], fill=(160, 160, 175), width=2)
    # interception burst, centre
    cx, cy = x + w // 2 + 18, y + 34
    for r, c in ((18, (255, 200, 60)), (12, (255, 140, 40)), (6, (255, 240, 180))):
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    for ang in range(0, 360, 45):
        import math
        ex = cx + int(24 * math.cos(math.radians(ang)))
        ey = cy + int(24 * math.sin(math.radians(ang)))
        d.line([(cx, cy), (ex, ey)], fill=(255, 200, 60), width=2)
    # falling debris with trails, onto the facility
    for ddx, ddy in ((x + 62, y + 58), (x + 74, y + 66), (x + 52, y + 70), (x + 84, y + 56)):
        d.line([(ddx + 8, ddy - 10), (ddx, ddy)], fill=(255, 160, 60), width=2)
        d.ellipse([ddx - 2, ddy - 2, ddx + 2, ddy + 2], fill=(255, 120, 40))
    # military facility: low building + watchtower + antenna
    d.rectangle([x + 8, y + h - 34, x + 78, y + h - 14], fill=(90, 85, 75))
    d.rectangle([x + 14, y + h - 44, x + 30, y + h - 34], fill=(110, 105, 95))
    d.line([(x + 60, y + h - 34), (x + 60, y + h - 52)], fill=(70, 70, 70), width=3)
    d.ellipse([x + 57, y + h - 56, x + 63, y + h - 50], fill=(255, 80, 60))
    # strait + tanker, bottom right
    d.rectangle([x + 84, y + h - 16, x + w, y + h], fill=(25, 60, 100))
    d.rectangle([x + 92, y + h - 26, x + w - 6, y + h - 16], fill=(60, 60, 70))
    d.rectangle([x + 104, y + h - 38, x + 122, y + h - 26], fill=(150, 40, 40))
    d.rectangle([x + 126, y + h - 36, x + 142, y + h - 26], fill=(50, 120, 80))
    d.text((x + 8, y + 6), "KUWAIT", font=font(SANS_B, 12), fill=(255, 255, 255))


def scene_cloud(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(16, 22, 38))
    # server racks
    for i in range(4):
        rx = x + 8 + i * ((w - 16) // 4)
        rw = (w - 16) // 4 - 6
        d.rectangle([rx, y + 12, rx + rw, y + h - 12], fill=(40, 52, 74), outline=(90, 110, 140))
        for j in range(5):
            ly = y + 18 + j * 13
            d.rectangle([rx + 4, ly, rx + rw - 4, ly + 7], fill=(24, 34, 54))
            d.ellipse([rx + rw - 10, ly + 1, rx + rw - 5, ly + 6], fill=(0, 200, 120))
    # cracked padlock
    px, py = x + w // 2 - 16, y + h // 2 - 22
    d.arc([px, py, px + 32, py + 26], 180, 360, fill=(255, 200, 60), width=4)
    d.line([(px + 16, py + 4), (px + 24, py + 12)], fill=(255, 200, 60), width=4)
    d.rectangle([px - 4, py + 22, px + 36, py + 48], fill=(220, 170, 40), outline=(120, 90, 0))
    d.ellipse([px + 12, py + 30, px + 20, py + 38], fill=(16, 22, 38))
    d.text((x + 8, y + 4), "CLOUD ONE", font=font(SANS_B, 14), fill=(255, 255, 255))
    d.text((x + 8, y + h - 16), "UNAUTHORISED ACCESS", font=font(SANS_B, 9), fill=(255, 120, 100))


def scene_nzseats(d, x, y, w, h):
    sky(d, x, y, w, h, (150, 190, 220), (220, 230, 235))
    # parliament beehive-ish building, lowered so the seat chart clears it
    d.rectangle([x, y + h - 8, x + w, y + h], fill=(110, 135, 85))  # ground
    d.rectangle([x + 10, y + h - 38, x + w - 10, y + h - 8], fill=(200, 195, 180), outline=INK)
    d.polygon([(x + w // 2 - 30, y + h - 38), (x + w // 2 + 30, y + h - 38),
               (x + w // 2 + 18, y + h - 58), (x + w // 2 - 18, y + h - 58)], fill=(150, 40, 40))
    for i in range(6):
        d.rectangle([x + 16 + i * 22, y + h - 30, x + 28 + i * 22, y + h - 14], fill=(90, 110, 130))
    # seat chart: 130 dots, 65 filled, 1 empty highlighted; kept right of the number
    ox, oy = x + 106, y + 6
    for i in range(130):
        r, c = divmod(i, 10)
        cx = ox + c * 6
        cy = oy + r * 4
        if i == 65:
            d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], outline=RED, width=2)
        elif i < 65:
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=BLUE)
        else:
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(180, 180, 175))
    d.text((x + 8, y + 6), "65 / 130", font=font(SANS_B, 20), fill=INK)
    d.text((x + 8, y + 32), "ONE SHORT", font=font(SANS_B, 11), fill=RED)


def scene_drones(d, x, y, w, h):
    sky(d, x, y, w, h, (12, 16, 34), (60, 50, 90))
    for i in range(9):
        dx = x + 10 + (i % 5) * 34
        dy = y + 8 + (i // 5) * 16
        d.ellipse([dx, dy, dx + 8, dy + 4], fill=(200, 200, 210))
        d.line([(dx - 4, dy + 2), (dx + 12, dy + 2)], fill=(200, 200, 210), width=1)
    # shield intercept
    d.polygon([(x + w - 40, y + 10), (x + w - 8, y + 10), (x + w - 8, y + 34),
               (x + w - 24, y + 48), (x + w - 40, y + 34)], fill=(40, 90, 160), outline=(255, 255, 255))
    d.text((x + 6, y + h - 30), "155 IN", font=font(SANS_B, 15), fill=(255, 255, 255))
    d.text((x + 6, y + h - 14), "110 DOWN", font=font(SANS_B, 11), fill=(120, 220, 140))


def scene_interview(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 40, 70))
    d.rectangle([x + 10, y + 10, x + 58, y + h - 8], fill=(60, 75, 110))  # figure
    d.ellipse([x + 22, y + 16, x + 46, y + 40], fill=(220, 190, 160))
    d.rectangle([x + 70, y + 22, x + 76, y + h - 8], fill=(40, 40, 40))  # mic stand
    d.ellipse([x + 62, y + 10, x + 84, y + 30], fill=(20, 20, 20), outline=(180, 180, 180))
    d.text((x + 92, y + 12), "\u201cTOO FOCUSED", font=font(SANS_B, 12), fill=(255, 255, 255))
    d.text((x + 92, y + 28), "ON MIDDLE EAST\u201d", font=font(SANS_B, 12), fill=(255, 255, 255))
    d.text((x + 92, y + h - 16), "BBC INTERVIEW", font=font(SANS_B, 9), fill=(255, 220, 120))


def scene_phone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 230, 220))
    d.rounded_rectangle([x + w // 2 - 34, y + 4, x + w // 2 + 34, y + h - 4],
                        radius=8, fill=(20, 20, 24), outline=INK)
    d.text((x + w // 2 - 26, y + 12), "TRUTH", font=font(SANS_B, 11), fill=(255, 255, 255))
    d.text((x + w // 2 - 26, y + 26), "SOCIAL", font=font(SANS_B, 11), fill=(255, 255, 255))
    d.text((x + w // 2 - 26, y + 44), "STOP ALL", font=font(SANS_B, 10), fill=(255, 200, 60))
    d.text((x + w // 2 - 26, y + 56), "AGGRESSION", font=font(SANS_B, 10), fill=(255, 200, 60))
    flag(d, x + 10, y + 10, 26, 16, [(28, 68, 128), (255, 255, 255)])
    d.text((x + 8, y + h - 14), "NATO", font=font(SANS_B, 9), fill=INK)


def scene_hunger(d, x, y, w, h):
    sky(d, x, y, w, h, (210, 170, 110), (240, 220, 170))
    for i in range(5):  # wheat stalks
        wx = x + 12 + i * 14
        d.line([(wx, y + h - 6), (wx, y + 18)], fill=(150, 110, 40), width=2)
        for j in range(3):
            d.ellipse([wx - 4, y + 20 + j * 8, wx + 4, y + 28 + j * 8], fill=(190, 145, 50))
    d.text((x + w - 66, y + 6), "16", font=font(SANS_B, 30), fill=RED)
    d.text((x + w - 66, y + 38), "HOTSPOTS", font=font(SANS_B, 10), fill=INK)
    d.text((x + w - 66, y + h - 14), "was 13", font=font(SANS_B, 9), fill=GREY)


def scene_stocks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 40, 26))
    pts = [(x + 6, y + h - 14), (x + 30, y + h - 26), (x + 54, y + h - 20),
           (x + 78, y + h - 34), (x + 102, y + h - 44), (x + w - 8, y + h - 52)]
    d.line(pts, fill=(0, 220, 120), width=3)
    for px, py in pts:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(0, 220, 120))
    d.text((x + 8, y + 6), "+2.3%", font=font(SANS_B, 18), fill=(0, 220, 120))
    d.text((x + 8, y + 28), "NASDAQ 100 FUTURES", font=font(SANS_B, 8), fill=(200, 230, 200))


def scene_outflow(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(60, 20, 20))
    d.rectangle([x + 10, y + h - 26, x + 26, y + h - 8], fill=(0, 160, 90))
    d.text((x + 12, y + h - 24), "$", font=font(SANS_B, 12), fill=(255, 255, 255))
    d.polygon([(x + 34, y + 16), (x + 34, y + 28), (x + w - 30, y + 28),
               (x + w - 30, y + 16), (x + w - 8, y + 34), (x + w - 30, y + 52),
               (x + w - 30, y + 40), (x + 34, y + 40)], fill=(255, 80, 60))
    d.text((x + 8, y + 4), "\u2212$30.57bn", font=font(SANS_B, 13), fill=(255, 255, 255))


def scene_sap(d, x, y, w, h):
    sky(d, x, y, w, h, (200, 210, 225), (235, 235, 230))
    d.rectangle([x + 30, y + 14, x + w - 30, y + h - 8], fill=(30, 90, 160))
    for r in range(3):
        for c in range(4):
            d.rectangle([x + 38 + c * 26, y + 22 + r * 14, x + 56 + c * 26, y + 32 + r * 14],
                        fill=(180, 220, 255))
    d.text((x + 44, y + h - 20), "SAP", font=font(SANS_B, 13), fill=(255, 255, 255))
    d.text((x + w - 62, y + 4), "\u221210,000", font=font(SANS_B, 12), fill=RED)


def scene_trade(d, x, y, w, h):
    sky(d, x, y, w, h, (140, 190, 225), (200, 225, 240))
    d.rectangle([x, y + h - 18, x + w, y + h], fill=(30, 80, 130))
    d.rectangle([x + 12, y + h - 40, x + w - 12, y + h - 18], fill=(90, 90, 100))
    d.rectangle([x + 30, y + h - 56, x + 54, y + h - 40], fill=(160, 60, 50))
    d.rectangle([x + 60, y + h - 56, x + 84, y + h - 40], fill=(50, 120, 80))
    d.line([(x + 66, y + h - 56), (x + 66, y + 10)], fill=(60, 60, 60), width=2)
    flag(d, x + 68, y + 10, 26, 14, [(200, 30, 30), (255, 255, 255)])
    d.text((x + 8, y + 4), "CPTPP +3", font=font(SANS_B, 12), fill=INK)


def scene_storm(d, x, y, w, h):
    sky(d, x, y, w, h, (50, 55, 75), (110, 110, 130))
    d.ellipse([x + 8, y + 6, x + 60, y + 26], fill=(40, 40, 50))
    d.ellipse([x + 40, y + 2, x + 96, y + 24], fill=(30, 30, 42))
    d.line([(x + 60, y + 26), (x + 50, y + 44), (x + 62, y + 44), (x + 48, y + 62)],
           fill=(255, 220, 80), width=3)
    d.line([(x + 10, y + h - 8), (x + 10, y + h - 34)], fill=(30, 30, 30), width=3)
    d.line([(x + 10, y + h - 34), (x + w - 10, y + h - 44)], fill=(30, 30, 30), width=2)
    d.line([(x + w - 40, y + h - 20), (x + w - 10, y + h - 8)], fill=(30, 30, 30), width=2)
    d.text((x + 8, y + h - 16), "~1m NO POWER", font=font(SANS_B, 10), fill=(255, 255, 255))


def scene_cricket(d, x, y, w, h):
    sky(d, x, y, w, h, (120, 200, 120), (200, 235, 180))
    d.ellipse([x + w - 58, y + 6, x + w - 8, y + 26], fill=(255, 235, 150))  # sun
    d.rectangle([x + 20, y + h - 34, x + w - 20, y + h - 8], fill=(150, 110, 60))  # pitch
    for sx in (x + 34, x + w - 40):  # stumps
        for k in range(3):
            d.line([(sx + k * 5, y + h - 52), (sx + k * 5, y + h - 34)], fill=(240, 220, 140), width=2)
    d.line([(x + w // 2 - 16, y + 18), (x + w // 2 + 10, y + 44)], fill=(150, 90, 40), width=5)  # bat
    d.ellipse([x + w // 2 + 6, y + 42, x + w // 2 + 14, y + 50], fill=(200, 40, 40))  # ball
    d.text((x + 6, y + 4), "108 ALL OUT", font=font(SANS_B, 11), fill=INK)
    d.text((x + 6, y + h - 14), "ENG WIN BY 7 WKTS", font=font(SANS_B, 9), fill=(255, 255, 255))


SCENES = {
    "summit": scene_summit, "kuwait": scene_kuwait, "cloud": scene_cloud,
    "nzseats": scene_nzseats, "drones": scene_drones, "interview": scene_interview,
    "phone": scene_phone, "hunger": scene_hunger, "stocks": scene_stocks,
    "outflow": scene_outflow, "sap": scene_sap, "trade": scene_trade,
    "storm": scene_storm, "cricket": scene_cricket,
}


# ---------------------------------------------------------------- world map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 60),
     (-55, 47), (-70, 42), (-80, 32), (-90, 20), (-97, 16), (-105, 20),
     (-115, 28), (-125, 40), (-150, 60)],
    [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20), (-50, -30),
     (-65, -40), (-70, -55), (-75, -40), (-80, -20)],
    [(-10, 36), (0, 44), (-5, 48), (0, 51), (5, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (28, 60), (30, 70), (40, 68), (45, 60), (40, 50),
     (30, 45), (23, 40), (19, 42), (12, 44), (3, 43), (-9, 43)],
    [(-17, 15), (-10, 30), (0, 35), (10, 37), (20, 32), (30, 31), (35, 28),
     (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (32, -29), (25, -34),
     (18, -35), (12, -18), (9, -1), (8, 4), (-8, 5)],
    [(30, 70), (45, 68), (60, 70), (75, 73), (100, 77), (130, 72), (160, 70),
     (178, 65), (165, 60), (160, 55), (145, 45), (140, 38), (128, 38),
     (122, 30), (118, 25), (108, 18), (104, 9), (100, 7), (97, 15), (92, 21),
     (88, 22), (84, 19), (80, 13), (77, 8), (73, 16), (68, 23), (62, 25),
     (57, 26), (52, 27), (48, 29), (44, 29), (40, 36), (36, 36)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (137, -35),
     (140, -38), (147, -39), (150, -37), (153, -32), (153, -27), (146, -19),
     (142, -11), (136, -12), (132, -11), (126, -14), (122, -17)],
    [(167, -45), (174, -41), (178, -38), (175, -37), (168, -44)],
]


def lonlat_to_xy(lon, lat, x, y, w, h):
    px = x + (lon + 170) / 360.0 * w
    py = y + (75 - lat) / 130.0 * h
    return px, py


import math


def _relax(points, x0, y0, w, h, min_d=18, iters=400, max_move=70):
    """Spread map pins apart so every pair is >= min_d px apart.

    Deterministic repulsion: pins start at their true lon/lat spot and are
    pushed apart only as far as needed (<= max_move px), so each pin stays
    near its real place and a leader line joins it back. Runs before any
    drawing, so the result is the same on every render.
    """
    pos = dict(points)
    orig = dict(points)
    m = 10  # keep pins inside the map frame
    for _ in range(iters):
        moved = False
        ns = sorted(pos)
        for i in range(len(ns)):
            for j in range(i + 1, len(ns)):
                a, b = ns[i], ns[j]
                ax, ay = pos[a]
                bx, by = pos[b]
                dx, dy = bx - ax, by - ay
                dd = math.hypot(dx, dy)
                if dd <= 0.01:
                    pos[b] = (bx + 1.0, by)
                    moved = True
                    continue
                if dd < min_d:
                    push = (min_d - dd) / 2.0
                    ux, uy = dx / dd, dy / dd
                    ax, ay = ax - ux * push, ay - uy * push
                    bx, by = bx + ux * push, by + uy * push
                    for key, nx, ny in ((a, ax, ay), (b, bx, by)):
                        ox, oy = orig[key]
                        nx = max(x0 + m, min(x0 + w - m, nx))
                        ny = max(y0 + m, min(y0 + h - m, ny))
                        vx, vy = nx - ox, ny - oy
                        vd = math.hypot(vx, vy)
                        if vd > max_move:
                            nx = ox + vx / vd * max_move
                            ny = oy + vy / vd * max_move
                        pos[key] = (nx, ny)
                    moved = True
        if not moved:
            break
    return pos


def draw_map(d, x, y, w, h):
    box(d, x, y, w, h, fill=(205, 225, 235), outline=RULE)
    for poly in CONTINENTS:
        pts = [lonlat_to_xy(lon, lat, x, y, w, h) for lon, lat in poly]
        d.polygon(pts, fill=(168, 190, 150), outline=(110, 130, 110))
    true_xy = {n: lonlat_to_xy(lon, lat, x, y, w, h) for n, lon, lat in stories.PINS}
    final = _relax(true_xy, x, y, w, h)
    for n, lon, lat in stories.PINS:
        px, py = true_xy[n]
        qx, qy = final[n]
        if math.hypot(qx - px, qy - py) > 2:
            d.line([(px, py), (qx, qy)], fill=(120, 120, 120), width=1)
    for n, lon, lat in stories.PINS:
        px, py = final[n]
        r = 8
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=(255, 255, 255), width=1)
        t = str(n)
        tw = d.textlength(t, font=font(SANS_B, 8))
        d.text((px - tw / 2, py - 4), t, font=font(SANS_B, 8), fill=(255, 255, 255))


# ---------------------------------------------------------------- page build
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 12  # margin

    # ---- masthead
    d.text((M, 6), "THE WORLD ON ONE PAGE", font=font(SANS_B, 11), fill=RED)
    d.text((W - M - d.textlength("40 STORIES \u00b7 7 REGIONS \u00b7 12 FIELDS",
                                 font=font(SANS_B, 11)), 6),
           "40 STORIES \u00b7 7 REGIONS \u00b7 12 FIELDS", font=font(SANS_B, 11), fill=RED)
    d.text((M, 20), "FRIDAY 27 NOVEMBER 2026", font=font(SERIF, 40), fill=INK)
    d.text((M, 62), "EVERY ONE FROM THIS FRIDAY  \u00b7  " + stories.REGION_COUNTS,
           font=font(SANS_B, 10), fill=GREY)
    d.line([(M, 78), (W - M, 78)], fill=INK, width=2)

    # ---- leads: 2x2, image left, text right
    ly, lh, lg = 86, 116, 8
    lw = (W - 2 * M - lg) // 2
    for i, lead in enumerate(stories.LEADS):
        cx = M + (i % 2) * (lw + lg)
        cy = ly + (i // 2) * (lh + lg)
        box(d, cx, cy, lw, lh, fill=(255, 255, 255), outline=RULE)
        iw = 168
        # draw the scene on a temp image so nothing spills into the text
        tmp = Image.new("RGB", (iw, lh), PAPER)
        td = ImageDraw.Draw(tmp)
        SCENES[lead["scene"]](td, 0, 0, iw, lh)
        img.paste(tmp, (cx, cy))
        tx = cx + iw + 8
        tw = lw - iw - 16
        d.text((tx, cy + 4), "%d  %s" % (lead["n"], lead["tag"]),
               font=font(SANS_B, 9), fill=RED)
        f, lines = fit_text(d, lead["head"], font(SANS_B, 15), tw, 2)
        yy = cy + 17
        for ln in lines:
            d.text((tx, yy), ln, font=f, fill=INK)
            yy += f.size + 2
        bf, blines = fit_text(d, lead["body"], font(SANS, 10), tw, 3)
        for ln in blines:
            d.text((tx, yy), ln, font=bf, fill=(40, 40, 40))
            yy += bf.size + 2
        d.text((tx, cy + lh - 13), "%s \u00b7 %s" % (lead["label"], lead["source"]),
               font=font(SANS_B, 8), fill=BLUE)

    # ---- cards: 5 cols x 2 rows
    cy0, ch, cg = 330, 96, 8
    cw = (W - 2 * M - 4 * cg) // 5
    for i, card in enumerate(stories.CARDS):
        cx = M + (i % 5) * (cw + cg)
        cy = cy0 + (i // 5) * (ch + cg)
        box(d, cx, cy, cw, ch, fill=(255, 255, 255), outline=RULE)
        MINI[card["scene"]](d, cx, cy, cw, 38)
        d.text((cx + 4, cy + 40), "%d  %s" % (card["n"], card["tag"]),
               font=font(SANS_B, 7), fill=RED)
        f, lines = fit_text(d, card["head"], font(SANS_B, 9), cw - 8, 2)
        yy = cy + 50
        for ln in lines:
            d.text((cx + 4, yy), ln, font=f, fill=INK)
            yy += f.size
        bf, blines = fit_text(d, card["body"], font(SANS, 8), cw - 8, 2)
        for ln in blines:
            d.text((cx + 4, yy), ln, font=bf, fill=(40, 40, 40))
            yy += bf.size
        # label line pinned to card bottom
        d.text((cx + 4, cy + ch - 10), "%s \u00b7 %s" % (card["label"], card["source"]),
               font=font(SANS_B, 7), fill=BLUE)

    # ---- map (left) + UTC strip (right)
    my, mh = 536, 120
    mw = 560
    d.text((M, my), "WHERE IT HAPPENED", font=font(SANS_B, 12), fill=INK)
    d.text((M, my + 13), "Pins 1\u201336, 38\u201340 match story numbers. 37 is global \u2014 see brief 37.",
           font=font(SANS, 9), fill=GREY)
    d.text((M, my + 23), "HOW TO READ: 1\u20134 leads \u00b7 5\u201314 cards \u00b7 15\u201340 briefs \u00b7 pins = story nos.",
           font=font(SANS_B, 8), fill=RED)
    draw_map(d, M, my + 34, mw, mh - 34)
    ux = M + mw + 12
    uw = W - M - ux
    d.text((ux, my), "THE DAY IN UTC", font=font(SANS_B, 12), fill=INK)
    yy = my + 18
    for t, txt in stories.UTC_SLOTS:
        d.text((ux, yy), t, font=font(SANS_B, 9), fill=RED)
        tf, tlines = fit_text(d, txt, font(SANS, 9), uw - 62, 1)
        d.text((ux + 62, yy), tlines[0], font=tf, fill=INK)
        yy += 15

    # ---- numbers strip
    ny, nh = 664, 58
    d.text((M, ny), "THE DAY IN NUMBERS", font=font(SANS_B, 12), fill=INK)
    nw = (W - 2 * M - 5 * 8) // 6
    for i, (num, lab) in enumerate(stories.NUMBERS):
        cx = M + i * (nw + 8)
        box(d, cx, ny + 16, nw, nh - 16, fill=(255, 255, 255), outline=RULE)
        d.text((cx + 6, ny + 18), num, font=font(SANS_B, 17), fill=RED)
        lf, llines = fit_text(d, lab, font(SANS, 8), nw - 12, 2)
        yy = ny + 38
        for ln in llines:
            d.text((cx + 6, yy), ln, font=lf, fill=INK)
            yy += lf.size + 1

    # ---- briefs 15-40, two columns
    by = 732
    d.text((M, by), "ALSO ON FRIDAY 27 NOVEMBER", font=font(SANS_B, 12), fill=INK)
    d.line([(M, by + 16), (W - M, by + 16)], fill=INK, width=1)
    bw = (W - 2 * M - 16) // 2
    bf = font(SANS, 10)
    row_h = 13
    for i, (n, txt) in enumerate(stories.BRIEFS):
        col = i // 13
        row = i % 13
        bx = M + col * (bw + 16)
        yy = by + 20 + row * row_h
        d.text((bx, yy), "%d." % n, font=font(SANS_B, 10), fill=RED)
        # FAIL LOUDLY: a brief that does not fit one line must be shortened
        # by hand in stories.py, never silently trimmed here.
        assert d.textlength(txt, font=bf) <= bw - 24, \
            "brief %d too long (%d px > %d px): %r" % (n, d.textlength(txt, font=bf), bw - 24, txt)
        d.text((bx + 22, yy), txt, font=bf, fill=INK)

    # ---- date check
    dy = 922
    d.text((M, dy), "DATE CHECK \u2014 LEFT OUT ON PURPOSE (NOT 27 NOVEMBER)",
           font=font(SANS_B, 11), fill=RED)
    box(d, M, dy + 16, W - 2 * M, 62, fill=(255, 255, 255), outline=RULE)
    d.text((M + 6, dy + 20), "NOT THIS DAY:", font=font(SANS_B, 9), fill=INK)
    for i, (what, when) in enumerate(stories.DATE_CHECK_OUT):
        col = i // 4
        row = i % 4
        bx = M + 6 + col * 216
        d.text((bx, dy + 32 + row * 9),
               "\u2022 %s \u2014 %s" % (what, when), font=font(SANS, 8), fill=(40, 40, 40))
    nx = M + 6 + 660
    d.text((nx, dy + 20), "NOT YET:", font=font(SANS_B, 9), fill=INK)
    for i, item in enumerate(stories.DATE_CHECK_NOT_YET):
        d.text((nx, dy + 32 + i * 9),
               "\u2022 %s" % item, font=font(SANS, 8), fill=(40, 40, 40))

    # ---- footer
    fy = 1002
    d.line([(M, fy), (W - M, fy)], fill=INK, width=1)
    d.text((M, fy + 3),
           "All stories first reported Fri 27 Nov 2026. Sources: AP, Reuters, AFP, BBC, CNN, LSEG, "
           "NZ Electoral Commission, FAO/WFP. Original drawings.",
           font=font(SANS, 8), fill=GREY)
    d.text((M, fy + 12),
           "CONFIRMED = 2+ outlets \u00b7 OFFICIAL = official statement \u00b7 REPORTED = 1 trusted outlet "
           "\u00b7 CLAIM = unverified claim \u00b7 FORECAST = projection.",
           font=font(SANS, 8), fill=GREY)
    return img


def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img = build()
    img.save(out, optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")




# ---------------------------------------------------------------- mini scenes
# Small (h=38) scenes for the 10 cards: every coordinate stays inside the box.

def mini_drones(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 34))
    for i in range(5):
        dx = x + 12 + i * 16
        dy = y + 6 + (i % 2) * 6
        d.ellipse([dx, dy, dx + 7, dy + 3], fill=(200, 200, 210))
    d.text((x + 8, y + 16), "155 IN", font=font(SANS_B, 13), fill=(255, 255, 255))
    d.text((x + 8, y + 29), "110 DOWN", font=font(SANS_B, 8), fill=(120, 220, 140))
    d.polygon([(x + w - 34, y + 6), (x + w - 8, y + 6), (x + w - 8, y + 24),
               (x + w - 21, y + 34), (x + w - 34, y + 24)], fill=(40, 90, 160),
              outline=(255, 255, 255))


def mini_interview(d, x, y, w, h):
    # Interview scene: person at a desk, BBC microphone, red BBC backdrop box.
    d.rectangle([x, y, x + w, y + h], fill=(30, 40, 70))
    d.rectangle([x + 140, y + 4, x + 180, y + 20], fill=(178, 34, 34))
    d.text((x + 146, y + 7), "BBC", font=font(SANS_B, 11), fill=(255, 255, 255))
    d.ellipse([x + 14, y + 6, x + 38, y + 30], fill=(220, 190, 160))  # head
    d.rectangle([x + 8, y + 28, x + 44, y + h], fill=(60, 75, 110))  # shoulders
    d.rectangle([x + 52, y + 26, x + w, y + h], fill=(110, 80, 50))  # desk
    d.line([(x + 64, y + 26), (x + 64, y + 8)], fill=(40, 40, 40), width=2)  # mic stand
    d.ellipse([x + 56, y + 2, x + 72, y + 16], fill=(20, 20, 20), outline=(180, 180, 180))
    d.text((x + 78, y + 4), "\u201cTOO", font=font(SANS_B, 10), fill=(255, 255, 255))
    d.text((x + 78, y + 16), "FOCUSED\u201d", font=font(SANS_B, 10), fill=(255, 220, 120))


def mini_phone(d, x, y, w, h):
    # Phone posting to Truth Social, arrow to the NATO headquarters building.
    d.rectangle([x, y, x + w, y + h], fill=(235, 230, 220))
    d.rounded_rectangle([x + 6, y + 3, x + 52, y + h - 3], radius=6, fill=(20, 20, 24))
    d.rectangle([x + 10, y + 7, x + 48, y + 20], fill=(40, 90, 200))
    d.text((x + 14, y + 9), "TRUTH", font=font(SANS_B, 8), fill=(255, 255, 255))
    d.line([(x + 12, y + 25), (x + 46, y + 25)], fill=(255, 255, 255), width=1)
    d.line([(x + 12, y + 29), (x + 40, y + 29)], fill=(180, 180, 180), width=1)
    d.line([(x + 12, y + 33), (x + 44, y + 33)], fill=(180, 180, 180), width=1)
    # arrow phone -> NATO HQ
    d.line([(x + 54, y + 18), (x + 78, y + 18)], fill=RED, width=3)
    d.polygon([(x + 78, y + 12), (x + 88, y + 18), (x + 78, y + 24)], fill=RED)
    # NATO HQ: blue slab + compass-star emblem
    d.rectangle([x + 92, y + 8, x + w - 8, y + h - 4], fill=(28, 68, 128))
    d.ellipse([x + w - 52, y + 10, x + w - 22, y + h - 8], outline=(255, 255, 255), width=2)
    d.polygon([(x + w - 37, y + 12), (x + w - 33, y + 20), (x + w - 37, y + 28),
               (x + w - 41, y + 20)], fill=(255, 255, 255))
    d.line([(x + w - 50, y + 20), (x + w - 24, y + 20)], fill=(255, 255, 255), width=2)


def mini_hunger(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 220, 170))
    for i in range(4):
        wx = x + 10 + i * 12
        d.line([(wx, y + h - 2), (wx, y + 12)], fill=(150, 110, 40), width=2)
        d.ellipse([wx - 3, y + 12, wx + 3, y + 20], fill=(190, 145, 50))
    d.text((x + 62, y + 2), "16", font=font(SANS_B, 24), fill=RED)
    d.text((x + 96, y + 8), "HOTSPOTS", font=font(SANS_B, 10), fill=INK)
    d.text((x + 96, y + 22), "was 13", font=font(SANS_B, 9), fill=GREY)


def mini_stocks(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(18, 40, 26))
    d.text((x + 8, y + 2), "+2.3% NASDAQ", font=font(SANS_B, 12), fill=(0, 220, 120))
    pts = [(x + 6, y + 26), (x + 40, y + 22), (x + 74, y + 18),
           (x + 108, y + 14), (x + 142, y + 10), (x + w - 6, y + 6)]
    d.line(pts, fill=(0, 220, 120), width=3)
    d.text((x + 8, y + 29), "BLACK FRIDAY REBOUND", font=font(SANS_B, 7), fill=(200, 230, 200))


def mini_outflow(d, x, y, w, h):
    # Falling red bars + gold coins rolling out of the frame.
    d.rectangle([x, y, x + w, y + h], fill=(60, 20, 20))
    d.text((x + 8, y + 2), "\u2212$30.57bn", font=font(SANS_B, 12), fill=(255, 255, 255))
    bars = [20, 16, 12, 9, 6]
    for i, bh in enumerate(bars):
        bx = x + 10 + i * 20
        d.rectangle([bx, y + 37 - bh, bx + 14, y + 37], fill=(255, 80, 60))
    for cx, cy in ((x + 130, y + 22), (x + 148, y + 28), (x + 166, y + 18)):
        d.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=(220, 170, 40), outline=(140, 100, 0))
        d.text((cx - 3, cy - 5), "$", font=font(SANS_B, 9), fill=(90, 60, 0))
    d.line([(x + 118, y + 30), (x + 178, y + 34)], fill=(255, 200, 60), width=1)


def mini_sap(d, x, y, w, h):
    # Office block, big cut figure, one employee walking out the door.
    d.rectangle([x, y, x + w, y + h], fill=(200, 210, 225))
    d.rectangle([x + 8, y + 6, x + 96, y + h - 2], fill=(30, 90, 160))
    for r in range(3):
        for c in range(4):
            d.rectangle([x + 14 + c * 20, y + 10 + r * 8, x + 28 + c * 20, y + 16 + r * 8],
                        fill=(180, 220, 255))
    d.rectangle([x + 42, y + h - 12, x + 58, y + h - 2], fill=(60, 45, 30))  # door
    d.text((x + 100, y + 2), "\u221210,000", font=font(SANS_B, 15), fill=RED)
    d.text((x + 100, y + 20), "JOBS CUT", font=font(SANS_B, 9), fill=INK)
    # figure walking out, right, with a box
    fx, fy = x + 168, y + 6
    d.ellipse([fx, fy, fx + 10, fy + 10], fill=(220, 190, 160))
    d.rectangle([fx + 1, fy + 10, fx + 9, fy + 22], fill=(70, 70, 80))
    d.line([(fx + 2, fy + 22), (fx, fy + 32)], fill=(40, 40, 40), width=2)
    d.line([(fx + 8, fy + 22), (fx + 10, fy + 32)], fill=(40, 40, 40), width=2)
    d.rectangle([fx + 12, fy + 12, fx + 22, fy + 20], fill=(150, 110, 60))


def mini_trade(d, x, y, w, h):
    # Asia-Pacific map with 3 accession flags + a signed document.
    d.rectangle([x, y, x + w, y + h], fill=(140, 190, 225))
    d.polygon([(x + 8, y + 8), (x + 30, y + 4), (x + 52, y + 10), (x + 58, y + 22),
               (x + 40, y + 30), (x + 18, y + 28), (x + 6, y + 18)],
              fill=(120, 170, 110))  # SE Asia landmass
    d.ellipse([x + 62, y + 22, x + 88, y + 34], fill=(120, 170, 110))  # Australia
    d.ellipse([x + 40, y + 30, x + 46, y + 36], fill=(120, 170, 110))
    flag(d, x + 96, y + 4, 26, 14, [(200, 30, 30), (0, 120, 60), (255, 255, 255), (0, 0, 0)])
    flag(d, x + 126, y + 4, 26, 14, [(220, 30, 30), (255, 255, 255)])
    flag(d, x + 156, y + 4, 26, 14, [(0, 60, 160), (220, 30, 30)])
    # signed accession document
    d.rectangle([x + 100, y + 22, x + w - 8, y + h - 3], fill=(255, 255, 255), outline=INK)
    d.line([(x + 106, y + 27), (x + w - 14, y + 27)], fill=(120, 120, 120), width=1)
    d.line([(x + 106, y + 31), (x + w - 14, y + 31)], fill=(120, 120, 120), width=1)
    d.text((x + 106, y + 32), "\u2713 CPTPP +3", font=font(SANS_B, 8), fill=(0, 120, 60))


def mini_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(50, 55, 75))
    d.ellipse([x + 8, y + 4, x + 52, y + 18], fill=(40, 40, 50))
    d.ellipse([x + 36, y + 2, x + 80, y + 16], fill=(30, 30, 42))
    d.line([(x + 52, y + 18), (x + 46, y + 28), (x + 54, y + 28), (x + 44, y + 36)],
           fill=(255, 220, 80), width=2)
    d.text((x + 88, y + 6), "~1m", font=font(SANS_B, 14), fill=(255, 255, 255))
    d.text((x + 88, y + 22), "NO POWER", font=font(SANS_B, 9), fill=(255, 220, 120))


def mini_cricket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 200, 120))
    d.rectangle([x + 8, y + 24, x + w - 8, y + h - 2], fill=(150, 110, 60))
    for sx in (x + 16, x + w - 26):
        for k in range(3):
            d.line([(sx + k * 4, y + 12), (sx + k * 4, y + 24)], fill=(240, 220, 140), width=2)
    d.line([(x + w // 2 - 10, y + 4), (x + w // 2 + 8, y + 22)], fill=(150, 90, 40), width=4)
    d.text((x + 8, y + 2), "108 ALL OUT", font=font(SANS_B, 10), fill=INK)
    d.text((x + w - 92, y + 24), "ENG WIN 7 WKTS", font=font(SANS_B, 8), fill=(255, 255, 255))


MINI = {
    "drones": mini_drones, "interview": mini_interview, "phone": mini_phone,
    "hunger": mini_hunger, "stocks": mini_stocks, "outflow": mini_outflow,
    "sap": mini_sap, "trade": mini_trade, "storm": mini_storm, "cricket": mini_cricket,
}

if __name__ == "__main__":
    main()
