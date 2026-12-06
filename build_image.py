#!/usr/bin/env python3
"""Draw a newspaper front page summing up world news of Sunday 6 December 2026."""
from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W = H = 1024
PAPER = (250, 246, 236)
INK = (24, 24, 28)
NAVY = (18, 38, 74)
RED = (178, 34, 42)
GRAY = (92, 92, 96)
LIGHT = (236, 230, 214)
SKY = (168, 200, 224)
SEA = (38, 96, 140)

F = "/usr/share/fonts/truetype/dejavu/"
def font(name, size): return ImageFont.truetype(F + name, size)

mast = font("DejaVuSerif-Bold.ttf", 58)
dateline = font("DejaVuSans.ttf", 17)
kicker = font("DejaVuSans-Bold.ttf", 16)
h1 = font("DejaVuSerif-Bold.ttf", 40)
lede = font("DejaVuSerif.ttf", 18)
h2 = font("DejaVuSerif-Bold.ttf", 20)
body = font("DejaVuSans.ttf", 14)
src = font("DejaVuSans.ttf", 12)
cap = font("DejaVuSans.ttf", 12)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def para(x, y, text, fnt, maxw, lh, color=INK):
    for ln in wrap(text, fnt, maxw):
        d.text((x, y), ln, font=fnt, fill=color); y += lh
    return y

def center(y, text, fnt, color=INK):
    w = d.textlength(text, font=fnt)
    d.text(((W - w) / 2, y), text, font=fnt, fill=color)

M = 42
# masthead
center(24, "THE WORLD TODAY", mast, NAVY)
d.rectangle([M, 96, W - M, 100], fill=RED)
center(106, "Sunday, December 6, 2026  •  World News in One Image  •  Front Page", dateline, GRAY)
d.line([M, 132, W - M, 132], fill=INK, width=2)

# headline
y = 144
d.text((M, y), "MIDDLE EAST  •  TOP STORY", font=kicker, fill=RED); y += 24
y = para(M, y, "F-16 Goes Down Over Hormuz; Pilot Rescued by Drone Boat", h1, 580, 48, INK)
y += 4
y = para(M, y, "A U.S. F-16 crashed over the Strait of Hormuz; a drone boat helped rescue the pilot near Oman. Trump said the pilot is in \u201cgreat shape.\u201d The cause is under investigation.", lede, 580, 24)
y += 2
d.text((M, y), "Associated Press via The Manila Times \u2022 Dec 6, 2026", font=src, fill=GRAY)

# illustration panel (right of headline)
x0, y0, x1, y1 = 640, 144, W - M, 392
d.rectangle([x0, y0, x1, y1], fill=SKY, outline=NAVY, width=2)
d.rectangle([x0, 300, x1, y1], fill=SEA)
# sun, jet silhouette, boat
d.ellipse([x0+250, y0+18, x0+292, y0+60], fill=(246, 196, 69))
d.polygon([(x0+40,180),(x0+180,150),(x0+240,180),(x0+180,205),(x0+90,205)], fill=NAVY)
d.polygon([(x0+170,205),(x0+215,240),(x0+150,240)], fill=NAVY)
d.text((x0+52, 168), "F-16", font=font("DejaVuSans-Bold.ttf", 18), fill=(255,255,255))
d.polygon([(x0+120,330),(x0+220,330),(x0+200,352),(x0+140,352)], fill=(255,255,255))
d.rectangle([x0+158, 312, x0+184, 330], fill=RED)
for i in range(4):
    d.arc([x0+20+i*70, 358, x0+80+i*70, 382], 0, 180, fill=(255,255,255), width=2)
d.rectangle([x0, y1-30, x1, y1], fill=(20,20,20))
d.text((x0+10, y1-23), "Strait of Hormuz \u2014 drone-boat rescue (illustration)", font=cap, fill=(255,255,255))

# divider
yy = 414
d.line([M, yy, W-M, yy], fill=INK, width=2)

stories = [
 ("RIYADH", "Coalition Downs Missile Bound for Riyadh",
  "The Saudi-led coalition said it shot down a Houthi ballistic missile launched toward Riyadh.",
  "AFP \u2022 Dec 6, 2026"),
 ("GAZA", "Floods Raise Health Risks in Tent Camps",
  "Heavy rains flooded camps housing some 1.4 million displaced Palestinians; the UN counts about 40,000 shelters damaged or destroyed since November began.",
  "Associated Press \u2022 Dec 6, 2026"),
 ("THE GAMBIA", "Vote Count Begins; Barrow Seeks Third Term",
  "Counting began with 1.1 million registered voters. Barrow faces six rivals, including Ousainou Darboe and Talib Ahmed Bensouda.",
  "AFP \u2022 Dec 6, 2026"),
 ("BRAZIL", "Lula Has Cancerous Skin Lesion Removed",
  "Lula, 81, had a basal cell lesion removed from his right arm \u201cwithout complications\u201d and resumes duties Monday.",
  "AFP \u2022 Dec 6, 2026"),
 ("WASHINGTON", "Trump Defends Foreign Policy at Reagan Library",
  "Trump rejected criticism of the Iran war and tariffs, weeks after Republicans lost the Senate and House in midterms.",
  "Associated Press \u2022 Dec 6, 2026"),
 ("TOKYO", "Japan Eyes Household Support Up to $18.8B a Year",
  "Tokyo weighs income-linked support from 2029: up to 100,000 yen per worker yearly, covering about 34 million workers.",
  "Reuters \u2022 Dec 6, 2026"),
]

col_w = (W - 2*M - 24) // 2
top = yy + 14
row_h = 166
for i, (kick, head, text, source) in enumerate(stories):
    cx = M + (i % 2) * (col_w + 24)
    cy = top + (i // 2) * row_h
    d.rectangle([cx, cy, cx+col_w, cy+row_h-10], fill=(255,255,255), outline=(210,202,182), width=1)
    d.rectangle([cx, cy, cx+6, cy+row_h-10], fill=NAVY if i % 2 == 0 else RED)
    ty = cy + 10
    d.text((cx+16, ty), kick, font=kicker, fill=RED); ty += 20
    ty = para(cx+16, ty, head, h2, col_w-28, 24); ty += 2
    ty = para(cx+16, ty, text, body, col_w-28, 19)
    d.text((cx+16, ty+2), source, font=src, fill=GRAY)

fy = top + 3*row_h + 4
d.line([M, fy, W-M, fy], fill=INK, width=2)
center(fy+8, "Sources: AP, AFP and Reuters reports published Dec 6, 2026 via The Manila Times  •  Illustration is stylized, not a photograph", src, GRAY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
