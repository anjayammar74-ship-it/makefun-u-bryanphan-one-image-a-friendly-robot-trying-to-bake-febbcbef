#!/usr/bin/env python3
"""One Image: a tiny flour-dusted kitchen robot proudly holding a
hilariously lopsided sourdough loaf overhead. Original procedural PIL
illustration, deterministic, 1024x1024 PNG to /output/entry.png
(fallback ./out/entry.png when /output is not writable)."""
import math
import os
import random
from PIL import Image, ImageDraw, ImageFilter

S = 3  # supersample factor for smooth edges
W = 1024 * S
rng = random.Random(20261217)

img = Image.new("RGB", (W, W), (43, 30, 46))
d = ImageDraw.Draw(img, "RGBA")


def P(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


def ell(x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def rrect(x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=r * S, **kw)


def line(pts, fill, w):
    d.line([P(x, y) for x, y in pts], fill=fill, width=int(w * S), joint="curve")


def poly(pts, **kw):
    d.polygon([P(x, y) for x, y in pts], **kw)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


# ---------------- background: warm dawn kitchen ----------------
for y in range(1024):
    t = y / 1024
    c = lerp((58, 40, 66), (124, 68, 58), t) if t < 0.72 else lerp((124, 68, 58), (74, 44, 40), (t - 0.72) / 0.28)
    d.line([(0, y * S), (W, y * S)], fill=c, width=S)

glow = Image.new("RGBA", (W, W), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
for r in range(560, 60, -20):
    gd.ellipse(box(512 - r, 480 - r, 512 + r, 480 + r),
               fill=(255, 176, 92, int(66 * (1 - r / 560))))
img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# window with sunrise, left
rrect(52, 80, 292, 392, 26, fill=(38, 34, 64), outline=(24, 18, 34), width=6 * S)
for i in range(26):
    d.rectangle(box(66, 94 + i * 11, 278, 106 + i * 11),
                fill=lerp((70, 84, 140), (255, 176, 110), i / 25))
ell(104, 282, 216, 394, fill=(255, 205, 130))
poly([(66, 390), (146, 322), (214, 390)], fill=(52, 44, 78))
poly([(156, 390), (234, 338), (278, 390)], fill=(44, 38, 70))
line([(172, 94), (172, 390)], (24, 18, 34), 9)
line([(66, 242), (278, 242)], (24, 18, 34), 9)
rrect(40, 388, 304, 412, 10, fill=(92, 58, 44), outline=(52, 32, 26), width=4 * S)
rrect(226, 350, 268, 390, 6, fill=(196, 96, 66), outline=(120, 54, 40), width=3 * S)
for ang, ln in ((-50, 44), (-22, 56), (6, 60), (34, 50), (58, 38)):
    ex = 247 + ln * math.sin(math.radians(ang))
    ey = 352 - ln * math.cos(math.radians(ang))
    line([(247, 354), (ex, ey)], (74, 148, 88), 7)
    ell(ex - 13, ey - 13, ex + 13, ey + 13, fill=(96, 176, 104), outline=(56, 116, 66), width=2 * S)

# shelf with jars, right
rrect(716, 238, 972, 262, 8, fill=(92, 58, 44), outline=(52, 32, 26), width=4 * S)
for jx, jc, jh in ((738, (232, 196, 140), 82), (806, (214, 120, 92), 64), (868, (150, 196, 180), 90)):
    rrect(jx, 238 - jh, jx + 54, 238, 12, fill=jc, outline=(60, 40, 34), width=3 * S)
    rrect(jx + 4, 238 - jh - 14, jx + 50, 238 - jh + 4, 6, fill=(120, 78, 54), outline=(60, 40, 34), width=3 * S)
    ell(jx + 10, 238 - jh + 16, jx + 26, 220, fill=(255, 255, 255, 70))

# hanging lamp + bunting
line([(512, 0), (512, 66)], (30, 22, 30), 7)
poly([(456, 128), (568, 128), (532, 64), (492, 64)], fill=(206, 92, 70), outline=(110, 48, 40), width=4 * S)
ell(482, 116, 542, 156, fill=(255, 214, 140))
pts = [(318 + i * 46, 96 + int(24 * math.sin(i / 7 * math.pi))) for i in range(8)]
line(pts, (240, 220, 190), 3)
for i in range(7):
    x, y = pts[i]
    x2, y2 = pts[i + 1]
    poly([(x, y), (x2, y2), ((x + x2) / 2, max(y, y2) + 42)],
         fill=[(232, 120, 96), (246, 196, 110), (140, 196, 170), (150, 170, 230)][i % 4])

# floor
poly([(0, 1024), (0, 812), (1024, 812), (1024, 1024)], fill=(96, 60, 46))
for i in range(9):
    line([(0, 836 + i * 24), (1024, 836 + i * 24)], (72, 44, 34), 3)
for i in range(6):
    line([(60 + i * 180, 812), (20 + i * 180, 1024)], (78, 48, 38), 3)
ell(210, 896, 830, 990, fill=(0, 0, 0, 70))

# oven with fire glow, right
rrect(748, 468, 984, 814, 22, fill=(84, 78, 96), outline=(40, 36, 52), width=6 * S)
rrect(748, 468, 984, 538, 22, fill=(104, 98, 118))
for i, kx in enumerate((788, 848, 908)):
    ell(kx - 17, 484, kx + 17, 518, fill=(52, 48, 66), outline=(200, 190, 180), width=3 * S)
    line([(kx, 501), (kx + (10 if i != 1 else -12), 490)], (255, 190, 110), 5)
rrect(782, 564, 950, 754, 18, fill=(46, 26, 30), outline=(30, 26, 40), width=5 * S)
for i in range(18):
    d.rectangle(box(794, 576 + i * 9, 938, 586 + i * 9),
                fill=lerp((255, 150, 60), (150, 44, 34), i / 17))
ell(800, 664, 932, 748, fill=(255, 196, 96, 130))
line([(782, 550), (950, 550)], (200, 190, 180), 10)

# flour sack + rolling pin, left
poly([(92, 814), (114, 692), (206, 680), (234, 814)], fill=(226, 204, 168), outline=(150, 122, 88), width=4 * S)
poly([(114, 692), (206, 680), (198, 718), (124, 726)], fill=(244, 232, 204))
ell(134, 738, 196, 794, fill=(196, 150, 96))
line([(165, 788), (165, 744)], (140, 100, 60), 4)
for sgn in (-1, 1):
    for k in range(3):
        yy = 754 + k * 12
        line([(165, yy), (165 + sgn * 16, yy - 10)], (140, 100, 60), 4)
line([(252, 814), (324, 702)], (196, 148, 100), 34)
line([(252, 814), (324, 702)], (226, 182, 130), 22)
line([(240, 830), (256, 808)], (150, 104, 66), 13)
line([(320, 706), (338, 684)], (150, 104, 66), 13)

# ---------------- robot: legs, arms, body, head ----------------
for lx in (456, 568):  # stubby legs + big shoes
    rrect(lx - 25, 826, lx + 25, 892, 15, fill=(96, 116, 140), outline=(44, 54, 72), width=5 * S)
    rrect(lx - 60, 872, lx + 64, 936, 30, fill=(206, 92, 70), outline=(110, 48, 40), width=5 * S)
    ell(lx - 52, 876, lx + 30, 906, fill=(232, 128, 100))
    line([(lx - 50, 924), (lx + 54, 924)], (140, 62, 48), 6)

# arms raised overhead, straining under the tray
line([(424, 700), (338, 566), (356, 470)], (120, 142, 168), 46)
line([(424, 700), (338, 566), (356, 470)], (158, 182, 206), 30)
line([(600, 700), (692, 570), (684, 470)], (120, 142, 168), 46)
line([(600, 700), (692, 570), (684, 470)], (158, 182, 206), 30)
for ex, ey in ((424, 700), (600, 700)):
    ell(ex - 29, ey - 29, ex + 29, ey + 29, fill=(240, 176, 92), outline=(140, 92, 44), width=4 * S)
    ell(ex - 11, ey - 11, ex + 11, ey + 11, fill=(110, 70, 36))

# round belly body
ell(398, 648, 626, 868, fill=(244, 234, 214), outline=(84, 74, 66), width=6 * S)
d.pieslice(box(398, 648, 626, 868), start=16, end=116, fill=(226, 210, 182))
ell(436, 682, 556, 766, fill=(255, 252, 240, 100))
# apron with heart + pocket whisk
poly([(452, 720), (572, 720), (594, 852), (430, 852)], fill=(250, 248, 242), outline=(176, 168, 154), width=4 * S)
line([(452, 720), (478, 668)], (250, 248, 242), 15)
line([(572, 720), (546, 668)], (250, 248, 242), 15)
rrect(446, 712, 578, 742, 10, fill=(232, 120, 96), outline=(160, 76, 58), width=3 * S)
hx, hy = 512, 778
poly([(hx, hy + 32), (hx - 32, hy - 2), (hx - 19, hy - 24), (hx, hy - 9),
      (hx + 19, hy - 24), (hx + 32, hy - 2)], fill=(232, 96, 104), outline=(160, 54, 66), width=3 * S)
rrect(548, 786, 590, 840, 9, fill=(240, 236, 226), outline=(176, 168, 154), width=3 * S)
line([(569, 802), (569, 772)], (150, 104, 66), 8)
for dx in (-13, -4, 4, 13):
    d.arc(box(569 + dx - 12, 742, 569 + dx + 12, 778), start=180, end=360,
          fill=(170, 178, 192), width=4 * S)
# chest gauge peeking above apron strap
ell(486, 656, 538, 708, fill=(255, 250, 238), outline=(120, 100, 80), width=4 * S)
line([(512, 682), (530, 666)], (214, 72, 64), 6)
ell(505, 675, 519, 689, fill=(70, 60, 54))

# head: big round, below the tray, face tilted up in adoration
rrect(480, 622, 544, 664, 12, fill=(120, 142, 168), outline=(60, 74, 94), width=4 * S)
ell(382, 470, 642, 680, fill=(244, 234, 214), outline=(84, 74, 66), width=6 * S)
d.pieslice(box(382, 470, 642, 680), start=14, end=104, fill=(228, 212, 186))
ell(414, 496, 528, 566, fill=(255, 252, 240, 110))
# ear dials
for ex in (382, 642):
    ell(ex - 26, 556, ex + 26, 608, fill=(240, 176, 92), outline=(140, 92, 44), width=4 * S)
    ell(ex - 10, 572, ex + 10, 592, fill=(110, 70, 36))
# antenna with a tiny wheat sprig instead of a ball (he is a baker now)
line([(512, 472), (512, 424)], (120, 142, 168), 9)
line([(512, 428), (512, 392)], (196, 150, 80), 6)
for sgn in (-1, 1):
    for k in range(3):
        yy = 402 + k * 11
        ell(512 + sgn * 8 - 11, yy - 9, 512 + sgn * 8 + 11, yy + 9,
            fill=(232, 186, 104), outline=(160, 116, 56), width=2 * S)

# face screen
rrect(424, 512, 600, 644, 52, fill=(38, 44, 66), outline=(84, 74, 66), width=4 * S)
# eyes: big, shiny, pupils up toward the loaf
for ex in (474, 550):
    ell(ex - 30, 534, ex + 30, 596, fill=(255, 252, 244))
    ell(ex - 17, 532, ex + 17, 570, fill=(52, 40, 44))
    ell(ex - 7, 536, ex + 7, 552, fill=(255, 255, 255))
    ell(ex + 6, 556, ex + 15, 566, fill=(255, 255, 255, 200))
# raised proud brows
d.arc(box(440, 512, 508, 552), start=200, end=330, fill=(255, 214, 150), width=7 * S)
d.arc(box(516, 512, 584, 552), start=210, end=340, fill=(255, 214, 150), width=7 * S)
# open delighted mouth
d.pieslice(box(480, 592, 544, 650), start=8, end=172, fill=(146, 52, 58))
d.pieslice(box(494, 612, 530, 646), start=10, end=170, fill=(238, 128, 134))
d.arc(box(476, 588, 548, 640), start=15, end=165, fill=(255, 240, 220), width=6 * S)
# rosy cheeks + flour smudge on the screen edge / nose bridge
ell(432, 596, 478, 628, fill=(244, 150, 140, 170))
ell(546, 596, 592, 628, fill=(244, 150, 140, 170))
ell(496, 576, 528, 600, fill=(255, 250, 240, 235))  # flour blob "nose"
for _ in range(26):  # flour dust on head + shoulders
    a = rng.uniform(math.pi, 2 * math.pi)
    x = 512 + rng.uniform(60, 126) * math.cos(a)
    y = 575 + rng.uniform(52, 102) * math.sin(a)
    s = rng.uniform(3, 9)
    ell(x - s, y - s * 0.6, x + s, y + s * 0.6, fill=(255, 250, 240, rng.randint(70, 170)))

# tilted chef hat, slipping off one side (comic timing)
hat = Image.new("RGBA", (W, W), (0, 0, 0, 0))
hd = ImageDraw.Draw(hat)
hd.ellipse(box(262, 428, 420, 530), fill=(252, 250, 246, 255), outline=(176, 168, 154, 255), width=5 * S)
hd.ellipse(box(288, 390, 404, 482), fill=(252, 250, 246, 255), outline=(176, 168, 154, 255), width=5 * S)
hd.rounded_rectangle(box(276, 498, 412, 550), radius=14 * S,
                     fill=(240, 236, 226, 255), outline=(176, 168, 154, 255), width=5 * S)
for hx2 in (306, 342, 378):
    hd.line([P(hx2, 506), P(hx2, 542)], fill=(196, 188, 172, 255), width=5 * S)
for _ in range(16):  # flour on hat
    x, y = rng.uniform(284, 404), rng.uniform(406, 508)
    s = rng.uniform(3, 8)
    hd.ellipse(box(x - s, y - s * 0.6, x + s, y + s * 0.6), fill=(255, 255, 255, 200))
hat = hat.rotate(20, resample=Image.BICUBIC, center=P(346, 512))
img.paste(Image.alpha_composite(img.convert("RGBA"), hat).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# ---------------- tray + the hilariously lopsided loaf ----------------
poly([(306, 452), (734, 452), (696, 496), (344, 496)], fill=(150, 160, 178), outline=(70, 80, 100), width=5 * S)
poly([(306, 452), (734, 452), (718, 470), (322, 470)], fill=(198, 208, 226))
ell(336, 432, 706, 468, fill=(0, 0, 0, 55))

cx, cy = 548, 316
loaf = []
for i in range(73):
    a = i / 72 * 2 * math.pi
    r = (1.0 + 0.36 * math.exp(-((a - 3.9) ** 2) / 0.55)
         - 0.22 * math.exp(-((a - 0.5) ** 2) / 0.4)
         + 0.09 * math.sin(a * 3 + 0.7))
    loaf.append((cx + 232 * r * math.cos(a) + 24 * math.sin(a),
                 cy + 162 * r * math.sin(a) - 30 * max(0.0, -math.sin(a)) * math.cos(a)))
for dx, dy, col in ((14, 18, (122, 66, 32)), (7, 9, (160, 92, 42))):
    poly([(x + dx, y + dy) for x, y in loaf], fill=col)
poly(loaf, fill=(196, 122, 56), outline=(110, 58, 28), width=6 * S)
dome = []
for i in range(41):
    a = math.pi + i / 40 * math.pi
    r = 1.0 + 0.31 * math.exp(-((a - 3.9) ** 2) / 0.55)
    dome.append((cx + 204 * r * math.cos(a), cy + 134 * r * math.sin(a) + 14))
poly(dome + [(cx + 204, cy + 28), (cx - 204, cy + 28)], fill=(226, 156, 80, 150))
for _ in range(240):  # baked speckle
    a = rng.uniform(0, 2 * math.pi)
    rr = math.sqrt(rng.uniform(0, 1)) * 0.92
    x = cx + 226 * rr * math.cos(a)
    y = cy + 154 * rr * math.sin(a)
    s = rng.uniform(2, 7)
    ell(x - s, y - s * 0.7, x + s, y + s * 0.7,
        fill=rng.choice([(160, 92, 42, 120), (238, 180, 104, 130), (130, 70, 34, 110)]))
for sx, sy, ln, ang in ((424, 244, 104, -24), (516, 206, 112, -16), (612, 232, 90, -6), (682, 292, 62, 12)):
    dx = ln / 2 * math.cos(math.radians(ang))
    dy = ln / 2 * math.sin(math.radians(ang))
    px, py = -math.sin(math.radians(ang)), math.cos(math.radians(ang))
    for wid, col in ((13, (110, 58, 28)), (8, (244, 208, 152))):
        poly([(sx - dx, sy - dy), (sx + px * wid, sy + py * wid),
              (sx + dx, sy + dy), (sx - px * wid, sy - py * wid)], fill=col)
for _ in range(90):  # flour dusting on crust
    a = rng.uniform(math.pi, 2 * math.pi)
    rr = rng.uniform(0.45, 0.97)
    x = cx + 222 * rr * math.cos(a)
    y = cy + 152 * rr * math.sin(a)
    s = rng.uniform(3, 10)
    ell(x - s, y - s * 0.55, x + s, y + s * 0.55, fill=(255, 248, 232, rng.randint(50, 130)))
# one heroic crispy ear flapping up
poly([(446, 192), (506, 122), (542, 204), (486, 232)], fill=(214, 140, 66), outline=(110, 58, 28), width=5 * S)
line([(494, 144), (506, 208)], (248, 220, 170), 9)

# oven mitts gripping the tray edges (over tray + loaf base)
for mx, my, flip in ((344, 452, -1), (696, 452, 1)):
    ell(mx - 44, my - 38, mx + 44, my + 44, fill=(226, 96, 84), outline=(140, 54, 48), width=5 * S)
    ell(mx + flip * 28 - 22, my - 60, mx + flip * 28 + 22, my - 16,
        fill=(226, 96, 84), outline=(140, 54, 48), width=5 * S)
    for k in range(3):
        line([(mx - 26 + k * 26, my - 28), (mx - 26 + k * 26, my + 30)], (255, 220, 200, 150), 5)

# steam curls: drawn on their own layer and blurred so they read as
# soft vapour, not segmented worms
steam = Image.new("RGBA", (W, W), (0, 0, 0, 0))
sd = ImageDraw.Draw(steam)
for sx, ph in ((436, 0.0), (552, 1.6), (664, 3.1)):
    pts = [(sx + 26 * math.sin(t * 4.4 + ph) * (0.4 + t), 156 - t * 88)
           for t in (i / 30 for i in range(31))]
    sd.line([P(x, y) for x, y in pts], fill=(255, 244, 226, 150),
            width=13 * S, joint="curve")
steam = steam.filter(ImageFilter.GaussianBlur(radius=7 * S))
img.paste(Image.alpha_composite(img.convert("RGBA"), steam).convert("RGB"), (0, 0))
d = ImageDraw.Draw(img, "RGBA")

# flour puff clouds at his feet + dust motes in the light
for px, py, pr in ((392, 934, 42), (452, 950, 52), (590, 948, 50), (648, 932, 38)):
    ell(px - pr, py - pr * 0.42, px + pr, py + pr * 0.42, fill=(255, 250, 240, 74))
for _ in range(70):
    x, y = rng.uniform(60, 964), rng.uniform(60, 820)
    s = rng.uniform(1.5, 4.5)
    ell(x - s, y - s, x + s, y + s, fill=(255, 240, 214, rng.randint(36, 110)))

# small cat sitting right, staring up at the loaf (audience of one)
catx, caty = 858, 902
ell(catx - 74, caty - 8, catx + 84, caty + 30, fill=(0, 0, 0, 60))
d.arc(box(catx + 30, caty - 66, catx + 118, caty + 26), start=300, end=110,
      fill=(64, 52, 66), width=17 * S)  # tail curl
ell(catx - 56, caty - 92, catx + 56, caty + 26, fill=(78, 64, 82), outline=(40, 32, 46), width=4 * S)
ell(catx - 44, caty - 158, catx + 44, caty - 72, fill=(86, 70, 90), outline=(40, 32, 46), width=4 * S)
poly([(catx - 40, caty - 138), (catx - 34, caty - 182), (catx - 8, caty - 150)], fill=(86, 70, 90), outline=(40, 32, 46), width=3 * S)
poly([(catx + 40, caty - 138), (catx + 34, caty - 182), (catx + 8, caty - 150)], fill=(86, 70, 90), outline=(40, 32, 46), width=3 * S)
poly([(catx - 34, caty - 146), (catx - 31, caty - 168), (catx - 16, caty - 150)], fill=(240, 160, 160))
poly([(catx + 34, caty - 146), (catx + 31, caty - 168), (catx + 16, caty - 150)], fill=(240, 160, 160))
for ex in (catx - 19, catx + 19):  # eyes up-left toward loaf
    ell(ex - 11, caty - 128, ex + 11, caty - 102, fill=(255, 214, 130))
    ell(ex - 8, caty - 128, ex + 2, caty - 110, fill=(30, 24, 34))
poly([(catx - 6, caty - 98), (catx + 6, caty - 98), (catx, caty - 90)], fill=(240, 150, 150))
for sgn in (-1, 1):
    for k in range(3):
        line([(catx + sgn * 14, caty - 94 + k * 7), (catx + sgn * 52, caty - 100 + k * 9)],
             (230, 222, 214, 170), 3)
ell(catx - 34, caty + 8, catx - 2, caty + 30, fill=(86, 70, 90), outline=(40, 32, 46), width=3 * S)
ell(catx + 4, caty + 8, catx + 36, caty + 30, fill=(86, 70, 90), outline=(40, 32, 46), width=3 * S)

# vignette
vig = Image.new("RGBA", (W, W), (0, 0, 0, 0))
vd = ImageDraw.Draw(vig)
for r in range(760, 520, -24):
    vd.ellipse(box(512 - r, 512 - r, 512 + r, 512 + r), outline=(20, 12, 24, 26), width=24 * S)
img.paste(Image.alpha_composite(img.convert("RGBA"), vig).convert("RGB"), (0, 0))

out = img.resize((1024, 1024), Image.LANCZOS)


def save(path):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    out.save(path, "PNG", optimize=True)
    os.chmod(path, 0o644)


try:
    save("/output/entry.png")
except OSError:
    save(os.path.join("out", "entry.png"))
