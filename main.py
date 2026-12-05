from PIL import Image, ImageDraw, ImageFont
import os
W = 1024
H = 1024
F = "/usr/share/fonts/truetype/dejavu/"
SERIF = F + "DejaVuSerif-Bold.ttf"
SANSB = F + "DejaVuSans-Bold.ttf"
SANS = F + "DejaVuSans.ttf"
def ft(p, s):
    return ImageFont.truetype(p, s)
f_mast = ft(SERIF, 54)
f_mast_sub = ft(SANS, 17)
f_lead = ft(SERIF, 26)
f_lead_deck = ft(SANS, 17)
f_head18 = ft(SERIF, 18)
f_head16 = ft(SERIF, 16)
f_head14 = ft(SERIF, 14)
f_deck13 = ft(SANSB, 13)
f_deck11 = ft(SANSB, 11)
f_src = ft(SANS, 10)
f_tag = ft(SANSB, 10)
f_brief = ft(SANS, 11)
f_num = ft(SERIF, 18)
f_lab = ft(SANSB, 9)
f_title = ft(SANSB, 12)
f_small = ft(SANSB, 11)
f_pin = ft(SANSB, 10)
f_why = ft(SANSB, 11)
f_leg = ft(SANSB, 9)
NAVY = (13, 27, 62)
GOLD = (255, 201, 60)
INK = (20, 20, 20)
GREY = (90, 90, 90)
RED = (200, 30, 40)
CAT = {"WORLD": (30, 90, 180), "POLITICS": (140, 40, 120), "MARKETS": (20, 130, 80), "SPORT": (200, 100, 20), "US": (180, 30, 40), "ASIA": (180, 120, 10), "AFRICA": (160, 100, 30)}
def tint(c):
    return tuple((v + 765) // 4 for v in c)
def wrap(d, text, font, width):
    words = text.split()
    lines = []
    cur = ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines
def draw_lines(d, x, y, lines, font, fill, lh, maxlines=2):
    n = 0
    for ln in lines[:maxlines]:
        d.text((x, y + n * lh), ln, font=font, fill=fill)
        n += 1
    return n
def pill(d, x, y, text, fill, font=None, fg=(255, 255, 255), pad=12):
    if font is None:
        font = f_tag
    w = int(d.textlength(text, font=font)) + pad
    h = 16
    d.rounded_rectangle([x, y, x + w, y + h], radius=8, fill=fill)
    d.text((x + pad // 2, y + 3), text, font=font, fill=fg)
    return w
def badge(d, x, y, num, col, r=9, font=None, dy=6):
    if font is None:
        font = f_tag
    d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 255), outline=col, width=2)
    t = str(num)
    tw = d.textlength(t, font=font)
    d.text((x - tw / 2, y - dy), t, font=font, fill=col)
SCENE_BG = {"riot": (255, 220, 180), "vote": (210, 225, 250), "market": (200, 240, 210), "chess": (225, 225, 230), "forum": (225, 210, 240), "parks": (200, 235, 200), "court": (240, 230, 210), "podium": (210, 225, 250), "war": (235, 225, 215), "flame": (60, 40, 30), "flag": (210, 225, 250)}
def scene(d, kind, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    d.rectangle(box, fill=SCENE_BG.get(kind, (230, 230, 230)))
    cx = (x0 + x1) // 2
    cy = (y0 + y1) // 2
    if kind == "vote":
        d.rectangle([cx - 11, cy - 3, cx + 11, cy + 8], fill=(255, 255, 255), outline=(60, 60, 60))
        d.rectangle([cx - 7, cy - 7, cx + 7, cy - 3], fill=(255, 255, 255), outline=(60, 60, 60))
        d.polygon([(cx - 2, cy - 12), (cx + 6, cy - 12), (cx + 2, cy - 7), (cx - 6, cy - 7)], fill=(255, 255, 255), outline=(60, 60, 60))
        d.line([cx - 5, cy + 2, cx - 1, cy + 6, cx + 7, cy - 4], fill=(20, 130, 80), width=2)
    elif kind == "market":
        d.line([cx - 28, y1 - 4, cx - 10, y0 + 10, cx + 6, y0 + 13, cx + 28, y0 + 3], fill=(20, 130, 80), width=2)
        d.polygon([(cx + 28, y0 + 3), (cx + 20, y0 + 3), (cx + 28, y0 + 11)], fill=(20, 130, 80))
        d.rectangle([cx - 24, y1 - 9, cx - 19, y1 - 5], fill=(120, 180, 140))
        d.rectangle([cx - 4, y1 - 12, cx + 1, y1 - 5], fill=(120, 180, 140))
        d.rectangle([cx + 16, y1 - 15, cx + 21, y1 - 5], fill=(20, 130, 80))
    elif kind == "chess":
        for r in range(4):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([cx - 12 + c * 6, cy - 8 + r * 4, cx - 6 + c * 6, cy - 4 + r * 4], fill=(40, 40, 40))
        d.rectangle([cx - 12, cy - 8, cx + 12, cy + 8], outline=(40, 40, 40))
        d.ellipse([cx - 3, cy - 6, cx + 3, cy + 0], fill=(255, 255, 255), outline=(40, 40, 40))
        d.rectangle([cx - 4, cy + 1, cx + 4, cy + 5], fill=(255, 255, 255), outline=(40, 40, 40))
    elif kind == "forum":
        for fx in (cx - 20, cx, cx + 20):
            d.line([fx, cy - 8, fx, cy + 8], fill=(60, 60, 60), width=1)
            d.polygon([(fx, cy - 8), (fx + 8, cy - 5), (fx, cy - 2)], fill=(30, 90, 180))
        d.rectangle([cx - 24, cy + 8, cx + 24, cy + 10], fill=(120, 90, 60))
    elif kind == "parks":
        for tx in (cx - 18, cx + 14):
            d.polygon([(tx, cy - 8), (tx - 7, cy + 4), (tx + 7, cy + 4)], fill=(20, 130, 80))
            d.rectangle([tx - 1, cy + 4, tx + 1, cy + 9], fill=(120, 90, 60))
        d.ellipse([cx - 4, cy - 9, cx + 4, cy - 1], fill=(255, 200, 60))
    elif kind == "court":
        d.polygon([(cx - 24, cy - 6), (cx, cy - 10), (cx + 24, cy - 6)], fill=(160, 130, 90))
        for px in (cx - 18, cx - 2, cx + 14):
            d.rectangle([px, cy - 5, px + 4, cy + 9], fill=(220, 205, 170), outline=(120, 100, 70))
        d.rectangle([cx - 24, cy + 9, cx + 24, cy + 10], fill=(160, 130, 90))
    elif kind == "podium":
        d.polygon([(cx - 10, cy + 9), (cx - 6, cy - 2), (cx + 6, cy - 2), (cx + 10, cy + 9)], fill=(120, 90, 60))
        d.line([cx + 8, cy - 2, cx + 12, cy - 8], fill=(60, 60, 60), width=1)
        d.ellipse([cx + 10, cy - 10, cx + 14, cy - 6], fill=(40, 40, 40))
        d.line([cx - 22, cy - 8, cx - 22, cy + 8], fill=(60, 60, 60), width=1)
        d.polygon([(cx - 22, cy - 8), (cx - 14, cy - 5), (cx - 22, cy - 2)], fill=(200, 30, 40))
    elif kind == "war":
        d.polygon([(cx, cy - 9), (cx + 3, cy - 3), (cx + 9, cy - 3), (cx + 4, cy + 1), (cx + 6, cy + 7), (cx, cy + 3), (cx - 6, cy + 7), (cx - 4, cy + 1), (cx - 9, cy - 3), (cx - 3, cy - 3)], fill=(255, 120, 20))
        d.ellipse([cx - 20, cy - 6, cx - 12, cy + 2], fill=(180, 180, 180))
        d.ellipse([cx + 12, cy - 4, cx + 20, cy + 4], fill=(200, 200, 200))
        d.rectangle([cx - 24, cy + 8, cx + 24, cy + 10], fill=(120, 110, 100))
    elif kind == "flame":
        d.rectangle([cx - 22, cy - 8, cx + 22, cy + 10], fill=(30, 25, 25))
        d.polygon([(cx - 14, cy + 10), (cx - 14, cy - 2), (cx, cy - 8), (cx + 14, cy - 2), (cx + 14, cy + 10)], fill=(20, 20, 20))
        d.polygon([(cx - 6, cy + 10), (cx - 4, cy - 2), (cx, cy - 6), (cx + 4, cy - 2), (cx + 6, cy + 10)], fill=(255, 120, 20))
        d.polygon([(cx - 3, cy + 10), (cx - 1, cy + 0), (cx + 2, cy + 0), (cx + 3, cy + 10)], fill=(255, 200, 60))
    elif kind == "flag":
        d.line([cx - 14, cy - 9, cx - 14, cy + 10], fill=(60, 60, 60), width=2)
        d.rectangle([cx - 14, cy - 9, cx + 10, cy - 1], fill=(200, 30, 40))
        d.rectangle([cx - 14, cy - 1, cx + 10, cy + 1], fill=(255, 255, 255))
        d.rectangle([cx - 14, cy + 1, cx + 10, cy + 3], fill=(200, 30, 40))
        d.polygon([(cx + 16, cy - 6), (cx + 18, cy - 2), (cx + 22, cy - 2), (cx + 19, cy + 1), (cx + 20, cy + 5), (cx + 16, cy + 3), (cx + 12, cy + 5), (cx + 13, cy + 1), (cx + 10, cy - 2), (cx + 14, cy - 2)], fill=(255, 200, 60))
    elif kind == "riot":
        d.rectangle([cx - 24, cy - 6, cx - 8, cy + 10], fill=(60, 45, 45))
        d.rectangle([cx + 8, cy - 8, cx + 24, cy + 10], fill=(55, 40, 40))
        d.ellipse([cx - 20, cy - 12, cx - 8, cy - 4], fill=(200, 200, 200))
        d.ellipse([cx + 10, cy - 12, cx + 22, cy - 4], fill=(180, 180, 180))
        d.polygon([(cx - 4, cy + 10), (cx - 2, cy + 0), (cx, cy + 4), (cx + 2, cy - 2), (cx + 4, cy + 10)], fill=(255, 120, 20))
        d.ellipse([cx - 2, cy - 12, cx + 2, cy - 8], fill=(30, 30, 30))
def scene_riot_lead(d, box):
    x0, y0, x1, y1 = box
    w = x1 - x0
    h = y1 - y0
    d.rectangle([x0, y0, x1, y0 + h * 0.35], fill=(255, 190, 110))
    d.rectangle([x0, y0 + h * 0.35, x1, y0 + h * 0.65], fill=(245, 140, 70))
    d.rectangle([x0, y0 + h * 0.65, x1, y1], fill=(120, 60, 50))
    d.ellipse([x1 - 40, y0 + 6, x1 - 14, y0 + 32], fill=(255, 230, 150))
    d.rectangle([x0 + 6, y0 + h * 0.35, x0 + w * 0.38, y1 - 14], fill=(60, 45, 45))
    d.rectangle([x0 + w * 0.62, y0 + h * 0.28, x1 - 6, y1 - 14], fill=(55, 40, 40))
    for wx in (x0 + 12, x0 + 26, x0 + w * 0.68, x0 + w * 0.80):
        for wy in (y0 + h * 0.42, y0 + h * 0.55):
            d.rectangle([wx, wy, wx + 8, wy + 7], fill=(255, 220, 120))
    for sx in (x0 + w * 0.22, x0 + w * 0.78):
        d.ellipse([sx - 12, y0 + 2, sx + 12, y0 + 18], fill=(200, 200, 200))
        d.ellipse([sx - 9, y0 + 12, sx + 9, y0 + 26], fill=(180, 180, 180))
    d.polygon([(x0 + w * 0.42, y1 - 14), (x0 + w * 0.46, y1 - 34), (x0 + w * 0.50, y1 - 20), (x0 + w * 0.54, y1 - 36), (x0 + w * 0.58, y1 - 14)], fill=(255, 120, 20))
    d.polygon([(x0 + w * 0.46, y1 - 14), (x0 + w * 0.49, y1 - 26), (x0 + w * 0.52, y1 - 14)], fill=(255, 200, 60))
    d.rectangle([x0, y1 - 14, x1, y1], fill=(50, 50, 55))
    d.line([x0, y1 - 7, x1, y1 - 7], fill=(255, 255, 255), width=1)
    for fx in (x0 + w * 0.15, x0 + w * 0.30, x0 + w * 0.85):
        d.ellipse([fx - 3, y1 - 26, fx + 3, y1 - 20], fill=(30, 30, 30))
        d.rectangle([fx - 2, y1 - 20, fx + 2, y1 - 12], fill=(30, 30, 30))
        d.line([fx, y1 - 12, fx - 4, y1 - 6], fill=(30, 30, 30), width=2)
        d.line([fx, y1 - 12, fx + 4, y1 - 6], fill=(30, 30, 30), width=2)
CONTINENTS = [
    [(-168, 66), (-150, 70), (-135, 69), (-125, 71), (-115, 73), (-105, 72), (-95, 80), (-85, 73), (-80, 70), (-75, 62), (-70, 55), (-65, 45), (-70, 40), (-75, 35), (-80, 26), (-84, 30), (-90, 21), (-95, 16), (-97, 16), (-105, 20), (-112, 28), (-120, 35), (-125, 42), (-130, 50), (-140, 60), (-155, 58), (-165, 60), (-168, 66)],
    [(-78, 8), (-70, 10), (-62, 8), (-55, 5), (-50, 0), (-44, -3), (-35, -8), (-38, -15), (-40, -22), (-48, -28), (-55, -35), (-62, -40), (-68, -50), (-70, -55), (-73, -50), (-73, -40), (-73, -30), (-70, -20), (-75, -15), (-80, -5), (-80, 5), (-78, 8)],
    [(-17, 15), (-16, 20), (-12, 27), (-9, 31), (-5, 35), (0, 36), (10, 37), (15, 32), (20, 32), (25, 32), (30, 31), (34, 28), (36, 27), (39, 21), (43, 12), (48, 11), (51, 10), (48, 5), (42, -2), (40, -10), (38, -18), (35, -25), (32, -28), (28, -33), (20, -35), (16, -30), (14, -22), (12, -15), (13, -8), (12, -4), (9, 0), (9, 4), (4, 6), (-2, 5), (-8, 4), (-13, 8), (-17, 15)],
    [(-10, 36), (-9, 38), (-9, 43), (-4, 44), (-2, 47), (-1, 49), (2, 51), (4, 53), (7, 54), (8, 57), (10, 58), (12, 56), (18, 56), (21, 55), (24, 58), (28, 59), (30, 60), (28, 62), (25, 65), (22, 68), (18, 69), (15, 70), (12, 68), (8, 64), (5, 60), (3, 58), (0, 55), (-3, 53), (-5, 50), (-8, 48), (-10, 43), (-10, 36)],
    [(28, 62), (32, 66), (38, 68), (45, 68), (52, 69), (58, 70), (65, 71), (72, 72), (78, 72), (85, 74), (92, 75), (100, 77), (108, 76), (115, 73), (122, 72), (130, 71), (138, 72), (145, 71), (152, 70), (158, 66), (162, 62), (162, 58), (158, 52), (156, 50), (150, 45), (142, 50), (140, 42), (138, 38), (132, 35), (127, 35), (126, 32), (122, 30), (120, 25), (115, 22), (110, 20), (108, 15), (105, 8), (103, 5), (100, 8), (97, 15), (94, 18), (91, 22), (88, 22), (85, 19), (82, 16), (80, 13), (77, 8), (75, 10), (72, 12), (70, 15), (68, 20), (66, 25), (62, 25), (58, 26), (55, 26), (52, 28), (50, 29), (48, 30), (45, 30), (42, 32), (40, 35), (38, 36), (35, 36), (32, 38), (30, 40), (28, 42), (28, 46), (28, 50), (28, 55), (28, 62)],
    [(113, -22), (114, -28), (115, -32), (118, -35), (124, -33), (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27), (150, -22), (146, -19), (142, -11), (140, -14), (136, -12), (132, -11), (128, -14), (124, -15), (120, -19), (116, -20), (113, -22)],
]
PINS = [(1, 138.9, -4.1, 0, 0), (2, 33.4, 35.1, 0, 0), (3, -74.0, 40.7, 0, 0), (4, 6.1, 46.2, 0, 0), (5, 51.5, 25.3, 0, 0), (6, -110.5, 44.6, 0, 0), (7, 121.0, 14.6, 0, 0), (8, -77.0, 38.9, -10, 16), (9, -97.8, 31.1, 0, -12), (10, 104.0, 35.0, 0, 0), (11, 62.0, 29.0, 0, 0), (12, -98.5, 29.4, 0, 13), (13, -16.6, 13.5, 0, 0)]
def lonlat(lon, lat, mx0, my0, mw, mh):
    x = mx0 + (lon + 180.0) / 360.0 * mw
    y = my0 + (75.0 - lat) / 130.0 * mh
    return (x, y)
def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 220, 245))
    for poly in CONTINENTS:
        pts = [lonlat(lon, lat, x, y, w, h) for lon, lat in poly]
        d.polygon(pts, fill=(205, 225, 190), outline=(110, 130, 110))
    d.rectangle([x, y, x + w, y + h], outline=(120, 140, 160))
    for num, lon, lat, dx, dy in PINS:
        px, py = lonlat(lon, lat, x, y, w, h)
        if dx or dy:
            d.line([px, py, px + dx, py + dy], fill=RED, width=1)
            px += dx
            py += dy
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=(255, 255, 255), outline=RED, width=2)
        t = str(num)
        tw = d.textlength(t, font=f_pin)
        d.text((px - tw / 2, py - 6), t, font=f_pin, fill=RED)
def draw_card(d, x, y, cw, ch, c, num):
    col = CAT[c["cat"]]
    d.rectangle([x, y, x + cw, y + ch], fill=tint(col), outline=(180, 180, 180))
    bh = 16
    d.rectangle([x, y, x + cw, y + bh], fill=col)
    badge(d, x + 11, y + 9, num, col, r=8, dy=6)
    d.text((x + 24, y + 3), c["cat"], font=f_tag, fill=(255, 255, 255))
    tw = d.textlength(c["tag"], font=f_tag)
    d.text((x + cw - tw - 6, y + 3), c["tag"], font=f_tag, fill=(255, 255, 255))
    scene(d, c["scene"], (x + 4, y + bh + 2, x + cw - 4, y + bh + 22))
    hl = wrap(d, c["head"], f_head14, cw - 16)
    draw_lines(d, x + 8, y + 44, hl, f_head14, INK, 17, maxlines=2)
    dl = wrap(d, c["deck"], f_deck11, cw - 16)
    draw_lines(d, x + 8, y + 84, dl, f_deck11, INK, 14, maxlines=2)
    d.text((x + 8, y + ch - 14), c["src"], font=f_src, fill=GREY)
def draw_hero(d, x, y, cw, ch, c, num):
    col = CAT[c["cat"]]
    d.rectangle([x, y, x + cw, y + ch], fill=tint(col), outline=(180, 180, 180))
    bh = 18
    d.rectangle([x, y, x + cw, y + bh], fill=col)
    badge(d, x + 13, y + 10, num, col, r=10, dy=6)
    d.text((x + 28, y + 4), c["cat"], font=f_tag, fill=(255, 255, 255))
    tw = d.textlength(c["tag"], font=f_tag)
    d.text((x + cw - tw - 8, y + 4), c["tag"], font=f_tag, fill=(255, 255, 255))
    scene(d, c["scene"], (x + 4, y + bh + 2, x + cw - 4, y + bh + 22))
    hl = wrap(d, c["head"], f_head16, cw - 16)
    draw_lines(d, x + 8, y + 44, hl, f_head16, INK, 19, maxlines=2)
    dl = wrap(d, c["deck"], f_deck13, cw - 16)
    draw_lines(d, x + 8, y + 66, dl, f_deck13, INK, 16, maxlines=2)
    d.text((x + 8, y + ch - 12), c["src"], font=f_src, fill=GREY)
def draw_lead(d, x, y, cw, ch, c, why):
    col = CAT[c["cat"]]
    d.rectangle([x, y, x + cw, y + ch], fill=tint(col), outline=(180, 180, 180))
    d.rectangle([x, y, x + 16, y + ch], fill=col)
    bh = 30
    d.rectangle([x + 16, y, x + cw, y + bh], fill=col)
    badge(d, x + 34, y + 16, 1, col, r=12, font=f_head16, dy=8)
    d.text((x + 54, y + 8), c["cat"], font=f_head16, fill=(255, 255, 255))
    tw = d.textlength(c["tag"], font=f_head16)
    d.text((x + cw - tw - 10, y + 8), c["tag"], font=f_head16, fill=(255, 255, 255))
    sx0 = x + cw - 240
    sy0 = y + 38
    sx1 = x + cw - 10
    sy1 = y + 126
    scene_riot_lead(d, (sx0, sy0, sx1, sy1))
    hl = wrap(d, c["head"], f_lead, sx0 - x - 20)
    draw_lines(d, x + 26, y + 36, hl, f_lead, INK, 30, maxlines=2)
    dl = wrap(d, c["deck"], f_lead_deck, sx0 - x - 20)
    draw_lines(d, x + 26, y + 72, dl, f_lead_deck, INK, 21, maxlines=2)
    d.text((x + 26, y + 116), c["src"], font=f_src, fill=GREY)
    d.rectangle([x + 16, y + ch - 22, x + cw, y + ch], fill=(255, 240, 200), outline=(200, 170, 90))
    d.text((x + 26, y + ch - 18), why, font=f_why, fill=(120, 80, 0))
CARDS = [
    {"cat": "WORLD", "tag": "BREAKING", "scene": "riot", "head": "PAPUA RIOTS: 62 DEAD, 11,111 DISPLACED", "deck": "Riots swept Wamena after a hoax claimed 18 students were killed.", "src": "detik | Kompas | 6 Dec 2026"},
    {"cat": "POLITICS", "tag": "VOTING TODAY", "scene": "vote", "head": "NORTH CYPRUS VOTES FOR PARLIAMENT", "deck": "Voters choose a new parliament in the north of Cyprus today.", "src": "AP | 6 Dec 2026"},
    {"cat": "MARKETS", "tag": "STARTS 9PM ET", "scene": "market", "head": "WALL STREET GOES 23-HOUR FROM SUN 6 DEC", "deck": "US exchanges open almost around the clock; first session tonight.", "src": "Forbes | 6 Dec 2026"},
    {"cat": "SPORT", "tag": "GAME 10 TODAY", "scene": "chess", "head": "SINDAROV LEADS GUKESH", "deck": "Sindarov leads the title match; Game 10 today.", "src": "NDTV | Guardian | 6 Dec 2026"},
    {"cat": "WORLD", "tag": "FORUM DAY 2", "scene": "forum", "head": "GAZA, SUDAN, AI AT DOHA", "deck": "Day 2: leaders meet on Gaza, Sudan and AI.", "src": "AP | 6 Dec 2026"},
    {"cat": "US", "tag": "POLICY", "scene": "parks", "head": "HIGHER FEES AT US PARKS", "deck": "From 1 Jan, non-residents pay more at 11 parks.", "src": "AP | 6 Dec 2026"},
    {"cat": "ASIA", "tag": "VOTE SET", "scene": "court", "head": "PHILIPPINES SETS VP VOTE", "deck": "House votes on the Duterte complaint on 17 Dec.", "src": "Manila Times | 6 Dec 2026"},
    {"cat": "US", "tag": "NAMED", "scene": "podium", "head": "TRUMP NAMES WALTZ", "deck": "Named press secretary; announced Fri 4 Dec.", "src": "NBC News | 6 Dec 2026"},
    {"cat": "US", "tag": "EXECUTED", "scene": "flag", "head": "FORT HOOD EXECUTION", "deck": "Army executes Nidal Hasan by firing squad.", "src": "NYT | 6 Dec 2026"},
    {"cat": "ASIA", "tag": "FIRE", "scene": "flame", "head": "TUNNEL FIRE KILLS 26", "deck": "Tunnel fire in China kills 26; cause probed.", "src": "CBS | Xinhua | 6 Dec 2026"},
    {"cat": "ASIA", "tag": "ATTACK", "scene": "war", "head": "GUNMEN KILL 5 IN PAKISTAN", "deck": "Gunmen hit a mine, killing 5, taking hostages.", "src": "NBC News | 6 Dec 2026"},
    {"cat": "US", "tag": "SHOOTING", "scene": "court", "head": "ICE SHOOTS MAN IN SAN ANTONIO", "deck": "A man shot by an immigration agent is critical.", "src": "AP | 6 Dec 2026"},
    {"cat": "AFRICA", "tag": "RESULTS AWAITED", "scene": "vote", "head": "BARROW SEEKS THIRD TERM", "deck": "Gambians voted on 5 Dec; results are awaited today.", "src": "AFP | 6 Dec 2026"},
]
WHY = "WHY IT MATTERS: A hoax about 18 students turned into riots that killed 62 and displaced 11,111."
BRIEFS = [
    "Bitcoin falls below $41,000 as the crypto sell-off deepens. — CNBC",
    "Trump names a California national forest after John Wayne. — PBS",
    "Luigi Mangione writes an apology letter ahead of sentencing. — NPR",
    "Pilot rescued after an F-16 goes down near the Strait of Hormuz. — CBS",
    "British spy chief warns AI could bring catastrophic risks. — AP",
    "OpenAI and Anthropic race to stop attacks on cryptography. — Reuters",
    "Immigrant chef dies after being beaten on the subway. — Gothamist",
    "Violent Night 2 opens with $12.4m at the box office. — The Hollywood Reporter",
    "Apple Wallet IDs now live in 14 states. — MacRumors",
    "Microsoft ships DirectStorage 1.4 for faster game loads. — VideoCardz",
]
NUMBERS = [
    ("62", "KILLED IN PAPUA RIOTS"),
    ("11,111", "DISPLACED IN PAPUA"),
    ("26", "KILLED IN CHINA FIRE"),
    ("$41,000", "BITCOIN BELOW THIS"),
    ("23", "WALL ST TRADING HOURS"),
    ("17 DEC", "PHILIPPINES VP VOTE"),
]
EXC1 = "Russian strikes on Ukraine, 2 Dec — outside the window for today.  •  Lagarde named WEF chair, 4 Dec — before the window for today."
EXC2 = "World Cup draw, 5 Dec — yesterday, not today.  •  Kendari clashes, SE Sulawesi — could not be verified.  •  Sudan attack on a refugee camp — could not be verified."
LEGEND = ["BREAKING", "VOTING TODAY", "STARTS 9PM ET", "GAME 10 TODAY", "FORUM DAY 2", "POLICY", "VOTE SET", "NAMED", "EXECUTED", "FIRE", "ATTACK", "SHOOTING", "RESULTS AWAITED"]
def main():
    img = Image.new("RGB", (W, H), (255, 255, 255))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 80], fill=NAVY)
    d.rectangle([0, 80, W, 84], fill=GOLD)
    title = "TODAY" + chr(39) + "S NEWS IN ONE IMAGE"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, 6), title, font=f_mast, fill=(255, 255, 255))
    sub = "SUNDAY 6 DECEMBER 2026  —  ONE IMAGE. ONE DAY. 23 STORIES."
    tw = d.textlength(sub, font=f_mast_sub)
    d.text(((W - tw) / 2, 58), sub, font=f_mast_sub, fill=(255, 220, 130))
    draw_lead(d, 14, 86, 996, 150, CARDS[0], WHY)
    draw_hero(d, 14, 242, 490, 112, CARDS[1], 2)
    draw_hero(d, 520, 242, 490, 112, CARDS[2], 3)
    d.text((18, 362), "THE WORLD TODAY — NUMBERED PINS MATCH GRID CARD NUMBERS", font=f_small, fill=INK)
    draw_map(d, 14, 378, 996, 106)
    for i, c in enumerate(CARDS[3:]):
        col = i % 5
        row = i // 5
        draw_card(d, 14 + col * 202, 490 + row * 146, 196, 140, c, 4 + i)
    d.text((14, 782), "ALSO TODAY — IN BRIEF", font=f_title, fill=NAVY)
    for i, b in enumerate(BRIEFS):
        col = i // 5
        row = i % 5
        d.text((14 + col * 500, 800 + row * 13), chr(8226) + " " + b, font=f_brief, fill=INK)
    d.rectangle([14, 868, 1010, 904], fill=(255, 248, 220), outline=(220, 190, 120))
    d.rectangle([14, 868, 134, 904], fill=NAVY)
    d.text((22, 874), "THE DAY IN", font=f_lab, fill=(255, 255, 255))
    d.text((22, 887), "NUMBERS", font=f_lab, fill=(255, 220, 130))
    for i, (num, lab) in enumerate(NUMBERS):
        cx = 134 + i * 146
        if i:
            d.line([cx, 872, cx, 900], fill=(220, 190, 120))
        d.text((cx + 8, 870), num, font=f_num, fill=NAVY)
        d.text((cx + 8, 892), lab, font=f_lab, fill=INK)
    d.text((14, 910), "NOT TODAY — EXCLUDED FROM THIS EDITION", font=f_title, fill=NAVY)
    d.text((14, 926), EXC1, font=f_src, fill=GREY)
    d.text((14, 938), EXC2, font=f_src, fill=GREY)
    lx = 14
    d.text((lx, 960), "STATUS LEGEND:", font=f_leg, fill=INK)
    lx += int(d.textlength("STATUS LEGEND:", font=f_leg)) + 8
    for tag in LEGEND:
        w = pill(d, lx, 956, tag, NAVY, font=f_leg, pad=8)
        lx += w + 3
    d.text((14, 982), "All stories are from Sunday 6 December 2026 unless the card states a different date. Sources are named on each card.", font=f_src, fill=GREY)
    d.text((14, 996), "Map: pin 4 is Geneva, host of the chess title match. One image. One day. 23 stories.", font=f_src, fill=GREY)
    os.makedirs("output", exist_ok=True)
    out = "output/todays-news-2026-12-06.png"
    img.save(out)
    print("WROTE", out, img.size, os.path.getsize(out), "bytes (limit 1048576) OK=", os.path.getsize(out) <= 1048576)
if __name__ == "__main__":
    main()
