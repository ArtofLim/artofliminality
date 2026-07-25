# -*- coding: utf-8 -*-
"""Generate the social share image and touch icon in brand colors."""

from PIL import Image, ImageDraw, ImageFont

NAVY = (47, 69, 92)
INK = (26, 36, 51)
GOLD = (200, 166, 106)
CREAM = (247, 246, 244)

M300 = "/tmp/ttf/Montserrat-300.ttf"
M500 = "/tmp/ttf/Montserrat-500.ttf"
PINYON = "/tmp/ttf/Pinyon.ttf"
CORM = "/tmp/ttf/Cormorant-500.ttf"

OUT = "/home/claude/aol/static"


def tracked(draw, xy, text, font, fill, tracking=0, anchor_center=True, W=None):
    """Draw text with letter-spacing; returns width used."""
    widths = [draw.textlength(ch, font=font) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = (W - total) / 2 if anchor_center else xy[0]
    for ch, w in zip(text, widths):
        draw.text((x, xy[1]), ch, font=font, fill=fill)
        x += w + tracking
    return total


def dragonfly(d, cx, cy, scale, color, width=2):
    """Fine-line dragonfly mark: head, tapered body, two swept wing pairs."""
    import math
    s = scale

    def wing(cx0, cy0, rx, ry, ang):
        pts = []
        for t in range(0, 361, 4):
            a = math.radians(t)
            x, y = rx * math.cos(a), ry * math.sin(a)
            ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
            pts.append((cx0 + x * ca - y * sa, cy0 + x * sa + y * ca))
        d.line(pts + [pts[0]], fill=color, width=width, joint="curve")

    # forewings sweep up and out, hindwings shorter and lower
    for sign in (-1, 1):
        wing(cx + sign * 11.5 * s, cy + 4.5 * s, 11.5 * s, 3.2 * s, sign * -9)
        wing(cx + sign * 8.5 * s, cy + 11.5 * s, 8.5 * s, 2.4 * s, sign * 11)

    # head
    d.ellipse([cx - 2.2 * s, cy - 3.0 * s, cx + 2.2 * s, cy + 1.4 * s],
              outline=color, width=width)
    # thorax + tapering abdomen
    d.line([cx, cy + 1.4 * s, cx, cy + 26 * s], fill=color, width=width)
    for dy, half in ((15, 2.1), (19, 1.8), (23, 1.4)):
        d.line([cx - half * s, cy + dy * s, cx + half * s, cy + dy * s],
               fill=color, width=width)
    # antennae
    d.line([cx - 0.6 * s, cy - 3.0 * s, cx - 3.4 * s, cy - 7.5 * s], fill=color, width=width)
    d.line([cx + 0.6 * s, cy - 3.0 * s, cx + 3.4 * s, cy - 7.5 * s], fill=color, width=width)


# ------------------------------------------------------------- OG image 1200x630
# The business-card back, at share-card size: navy ground, gold foil, deboss.
W, H = 1200, 630
SS = 2
NAVY_DEEP = (45, 65, 87)
GRAY = (168, 173, 179)

img = Image.new("RGB", (W * SS, H * SS), NAVY_DEEP)
px = img.load()
# Vertical fall-off toward the ink navy at the top and bottom edges.
for y in range(H * SS):
    t = abs(y / (H * SS) - 0.42) / 0.58
    k = min(1.0, t) ** 1.6 * 0.55
    row = tuple(int(NAVY_DEEP[i] + (INK[i] - NAVY_DEEP[i]) * k) for i in range(3))
    for x in range(W * SS):
        px[x, y] = row
d = ImageDraw.Draw(img)

# Gold foil hairline, inset like a card edge.
inset = 30 * SS
d.rectangle([inset, inset, W * SS - inset, H * SS - inset],
            outline=GOLD, width=int(1.2 * SS))

f_top = ImageFont.truetype(M300, int(34 * SS))
f_script = ImageFont.truetype(PINYON, int(150 * SS))
f_tag = ImageFont.truetype(M300, int(20 * SS))
f_svc = ImageFont.truetype(M500, int(16 * SS))

dragonfly(d, W * SS / 2, 74 * SS, 1.55 * SS, GOLD, width=int(1.5 * SS))

tracked(d, (0, 168 * SS), "ART OF", f_top, CREAM, tracking=14 * SS, W=W * SS)
sw = d.textlength("Liminality", font=f_script)
d.text(((W * SS - sw) / 2, 196 * SS), "Liminality", font=f_script, fill=GOLD)

d.line([W * SS / 2 - 44 * SS, 416 * SS, W * SS / 2 + 44 * SS, 416 * SS],
       fill=GOLD, width=int(1.4 * SS))

tracked(d, (0, 444 * SS), "HONORING THE SPACE BETWEEN", f_tag, CREAM, tracking=8 * SS, W=W * SS)
tracked(d, (0, 482 * SS), "TRAUMA INFORMED YOGA", f_tag, CREAM, tracking=8 * SS, W=W * SS)
tracked(d, (0, 536 * SS), "TRAUMA-INFORMED YOGA  \u2022  SOMATIC WELLNESS  \u2022  INTEGRATIVE COACHING",
        f_svc, GOLD, tracking=5 * SS, W=W * SS)
tracked(d, (0, 578 * SS), "COLORADO SPRINGS, COLORADO",
        ImageFont.truetype(M300, int(14 * SS)), GRAY, tracking=6 * SS, W=W * SS)

img.resize((W, H), Image.LANCZOS).save(OUT + "/og-image.png", "PNG", optimize=True)

# ------------------------------------------------------- apple touch icon 180x180
S = 180 * 4
icon = Image.new("RGB", (S, S), NAVY)
di = ImageDraw.Draw(icon)
fa = ImageFont.truetype(CORM, int(S * 0.28))
aw = di.textlength("A", font=fa)
di.text(((S - aw) / 2, S * 0.04), "A", font=fa, fill=CREAM)
lw = di.textlength("L", font=fa)
di.text(((S - lw) / 2, S * 0.61), "L", font=fa, fill=CREAM)
dragonfly(di, S / 2, S * 0.375, S / 100 * 0.80, GOLD, width=int(S / 120))
icon.resize((180, 180), Image.LANCZOS).save(OUT + "/apple-touch-icon.png", "PNG", optimize=True)

print("wrote og-image.png and apple-touch-icon.png")
