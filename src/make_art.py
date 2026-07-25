# -*- coding: utf-8 -*-
"""
Atmospheric brand imagery for Art of Liminality.

Generates soft, photographic-feeling artwork in the exact brand palette, matching
the five inspiration frames on the brand board:

    TRANSITION  -> misty layered ridgelines at dawn
    HEALING     -> warm interior light, dried grasses, candle glow
    INTEGRATION -> still water horizon at first light
    PRESENCE    -> balanced stones against soft ground
    BECOMING    -> golden field, shallow depth of field

Everything is built from gradients, fractal noise and blur rather than clip art,
so the results read as atmosphere rather than illustration. Real photography can
replace any of these without touching the layouts.
"""

import math
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

# ---------------------------------------------------------------- brand palette
NAVY = np.array([47, 69, 92], dtype=float)        # #2F455C deep navy
GOLD = np.array([200, 166, 106], dtype=float)     # #C8A66A warm gold
CREAM = np.array([247, 246, 244], dtype=float)    # #F7F6F4 soft cream
WARMGRAY = np.array([168, 173, 179], dtype=float)  # #A8ADB3 warm gray
INK = np.array([26, 36, 51], dtype=float)         # #1A2433 ink navy

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "static", "images")
os.makedirs(OUT, exist_ok=True)

RNG = np.random.default_rng(7)


# ------------------------------------------------------------------- primitives
def vgrad(w, h, stops):
    """Vertical gradient. stops = [(position 0-1, rgb array), ...]."""
    ys = np.linspace(0.0, 1.0, h)
    pos = np.array([s[0] for s in stops])
    cols = np.stack([s[1] for s in stops])
    out = np.zeros((h, 3))
    for c in range(3):
        out[:, c] = np.interp(ys, pos, cols[:, c])
    return np.repeat(out[:, None, :], w, axis=1)


def value_noise(w, h, octaves=5, persistence=0.5, base=4, rng=None):
    """Smooth fractal noise in [0,1], built by upsampling random lattices."""
    rng = rng or RNG
    total = np.zeros((h, w))
    amp, norm = 1.0, 0.0
    for o in range(octaves):
        n = base * (2 ** o)
        lattice = rng.random((max(2, int(n * h / w)) + 1, n + 1))
        img = Image.fromarray((lattice * 255).astype(np.uint8), "L")
        img = img.resize((w, h), Image.BICUBIC)
        total += amp * (np.asarray(img, dtype=float) / 255.0)
        norm += amp
        amp *= persistence
    return total / norm


def ridge_mask(w, h, baseline, amplitude, roughness, seed):
    """Boolean-ish mask (float 0-1) of everything below a noisy ridgeline."""
    rng = np.random.default_rng(seed)
    # 1-D fractal profile
    prof = np.zeros(w)
    amp, freq, norm = 1.0, 2.0, 0.0
    for _ in range(6):
        pts = rng.random(int(freq) + 2)
        xs = np.linspace(0, len(pts) - 1, w)
        prof += amp * np.interp(xs, np.arange(len(pts)), pts)
        norm += amp
        amp *= roughness
        freq *= 2.1
    prof = prof / norm
    prof = (prof - prof.min()) / max(1e-6, (prof.max() - prof.min()))

    ridge_y = baseline * h - prof * amplitude * h
    yy = np.arange(h)[:, None]
    # soft edge of ~1.5px so ridgelines are not aliased
    return np.clip((yy - ridge_y[None, :]) / 1.5 + 0.5, 0.0, 1.0)


def composite(base, color, mask):
    """Alpha-composite a flat colour over base using a float mask."""
    m = mask[:, :, None]
    return base * (1 - m) + color[None, None, :] * m


def grain(arr, amount=4.0, rng=None):
    rng = rng or RNG
    n = rng.normal(0, amount, arr.shape[:2])[:, :, None]
    return np.clip(arr + n, 0, 255)


def vignette(arr, strength=0.30):
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    cx, cy = w / 2, h / 2
    r = np.sqrt(((xx - cx) / cx) ** 2 + ((yy - cy) / cy) ** 2) / math.sqrt(2)
    v = 1 - strength * np.clip(r, 0, 1) ** 2.2
    return arr * v[:, :, None]


def bokeh(arr, count, rmin, rmax, color, alpha_max, seed, blur=14):
    """Soft out-of-focus light discs."""
    h, w = arr.shape[:2]
    rng = np.random.default_rng(seed)
    layer = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(layer)
    for _ in range(count):
        x = rng.random() * w
        y = rng.random() * h
        r = rng.uniform(rmin, rmax)
        a = int(255 * rng.uniform(0.25, 1.0))
        d.ellipse([x - r, y - r, x + r, y + r], fill=a)
    layer = layer.filter(ImageFilter.GaussianBlur(blur))
    m = np.asarray(layer, dtype=float) / 255.0 * alpha_max
    return composite(arr, color, m)


def blur_arr(arr, radius):
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    return np.asarray(img.filter(ImageFilter.GaussianBlur(radius)), dtype=float)


def save(arr, name, size):
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    img = img.resize(size, Image.LANCZOS)
    path = os.path.join(OUT, name)
    img.save(path, "JPEG", quality=86, optimize=True, progressive=True)
    print("  %-26s %5.0f KB  %dx%d" % (name, os.path.getsize(path) / 1024, *size))


# -------------------------------------------------------------------- 1. ridges
def transition(w, h):
    """Misty layered ridgelines at dawn — the 'in-between' frame."""
    a = vgrad(w, h, [
        (0.00, CREAM * 0.99),
        (0.30, np.array([243, 236, 224.0])),
        (0.52, np.array([236, 219, 194.0])),   # warm gold haze at the horizon
        (0.66, np.array([222, 209, 195.0])),
        (1.00, np.array([206, 200, 196.0])),
    ])

    # low warm sun glow just above the far ridge
    yy, xx = np.mgrid[0:h, 0:w]
    g = np.exp(-(((xx - w * 0.52) / (w * 0.30)) ** 2 +
                 ((yy - h * 0.55) / (h * 0.20)) ** 2))
    a = composite(a, GOLD, g * 0.30)

    # receding ridges: far ones pale and hazy, near ones dark and saturated
    layers = [
        (0.66, 0.055, 0.62, 0.14, 11),
        (0.72, 0.070, 0.60, 0.24, 23),
        (0.79, 0.085, 0.58, 0.38, 37),
        (0.88, 0.105, 0.55, 0.56, 51),
        (1.02, 0.130, 0.52, 0.80, 67),
    ]
    for baseline, amp, rough, opacity, seed in layers:
        m = ridge_mask(w, h, baseline, amp, rough, seed)
        col = NAVY * opacity + CREAM * (1 - opacity) * 0.92
        a = composite(a, col, m * (0.55 + 0.45 * opacity))

    # drifting mist in the valleys
    mist = value_noise(w, h, octaves=4, base=3, rng=np.random.default_rng(5))
    band = np.exp(-((np.arange(h) - h * 0.78) / (h * 0.13)) ** 2)[:, None]
    a = composite(a, CREAM, np.clip(mist * band * 0.85, 0, 1) * 0.55)

    return vignette(grain(a, 3.0), 0.22)


# ------------------------------------------------------------------ 2. interior
def healing(w, h):
    """Warm interior: a vessel of dried stems lit from one side, candle glow."""
    # deeper tonal range than a flat beige wash — the wall falls off to shadow
    a = vgrad(w, h, [
        (0.00, np.array([228, 218, 202.0])),
        (0.38, np.array([236, 226, 209.0])),
        (0.62, np.array([214, 200, 180.0])),
        (0.74, np.array([196, 181, 161.0])),   # table edge
        (1.00, np.array([150, 136, 118.0])),
    ])
    a = blur_arr(a, w / 70)

    yy, xx = np.mgrid[0:h, 0:w]
    # broad warm key light from the upper right
    key = np.exp(-(((xx - w * 0.78) / (w * 0.46)) ** 2 +
                   ((yy - h * 0.24) / (h * 0.40)) ** 2))
    a = composite(a, np.array([250, 236, 210.0]), key * 0.40)
    # opposite corner falls into shadow so the frame has depth
    shadow = np.exp(-(((xx - w * 0.06) / (w * 0.50)) ** 2 +
                      ((yy - h * 0.92) / (h * 0.45)) ** 2))
    a = composite(a, INK, shadow * 0.22)

    TABLE = h * 0.74

    # --- dried stems, drawn dark enough to actually read against the wall
    stems = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(stems)
    rng = np.random.default_rng(19)
    vase_cx, vase_top = w * 0.38, TABLE - h * 0.115
    for i in range(30):
        spread = rng.uniform(-1.0, 1.0)
        top = vase_top - rng.uniform(h * 0.16, h * 0.42)
        x_top = vase_cx + spread * w * 0.30
        pts = []
        for t in np.linspace(0, 1, 26):
            # stems leave the vase near-vertical, then fan outward
            e = t ** 1.5
            pts.append((vase_cx + (x_top - vase_cx) * e,
                        vase_top + (top - vase_top) * t))
        d.line(pts, fill=int(rng.uniform(150, 225)), width=max(1, int(w / 340)))
        hx, hy = pts[-1]
        # feathered pampas head
        for _ in range(60):
            ox = rng.normal(0, w * 0.011)
            oy = rng.normal(0, h * 0.026)
            r = w * 0.0022
            d.ellipse([hx + ox - r, hy + oy - r, hx + ox + r, hy + oy + r],
                      fill=int(rng.uniform(120, 215)))
    stems = stems.filter(ImageFilter.GaussianBlur(w / 420))
    m = np.asarray(stems, dtype=float) / 255.0
    # stems catch the key light on their right side
    lit = 0.55 + 0.45 * np.clip(1 - ((xx - w * 0.72) / (w * 0.60)) ** 2, 0, 1)
    stem_col = np.zeros((h, w, 3))
    base_col = np.array([158, 130, 92.0])
    for c in range(3):
        stem_col[:, :, c] = base_col[c] * lit + 22
    a = a * (1 - (m * 0.80)[:, :, None]) + stem_col * (m * 0.80)[:, :, None]

    # --- vessel
    ves = Image.new("L", (w, h), 0)
    dv = ImageDraw.Draw(ves)
    vw, vh = w * 0.105, h * 0.135
    dv.ellipse([vase_cx - vw, vase_top - vh * 0.30,
                vase_cx + vw, vase_top + vh * 1.55], fill=255)
    dv.rectangle([vase_cx - vw * 0.62, vase_top - vh * 0.34,
                  vase_cx + vw * 0.62, vase_top + vh * 0.30], fill=255)
    ves = ves.filter(ImageFilter.GaussianBlur(w / 500))
    vm = np.asarray(ves, dtype=float) / 255.0
    vshade = 0.52 + 0.55 * np.clip(1 - ((xx - w * 0.44) / (w * 0.17)) ** 2, 0, 1)
    vcol = np.zeros((h, w, 3))
    for c in range(3):
        vcol[:, :, c] = np.clip(np.array([206, 190, 168.0])[c] * vshade, 0, 255)
    a = a * (1 - vm[:, :, None]) + vcol * vm[:, :, None]

    # --- candle, right of the vessel
    cx, ctop = w * 0.70, TABLE - h * 0.075
    cnd = Image.new("L", (w, h), 0)
    dc = ImageDraw.Draw(cnd)
    dc.rectangle([cx - w * 0.045, ctop, cx + w * 0.045, TABLE + h * 0.006], fill=255)
    dc.ellipse([cx - w * 0.045, ctop - h * 0.012,
                cx + w * 0.045, ctop + h * 0.012], fill=255)
    cnd = cnd.filter(ImageFilter.GaussianBlur(w / 600))
    cm = np.asarray(cnd, dtype=float) / 255.0
    cshade = 0.60 + 0.50 * np.clip(1 - ((xx - w * 0.735) / (w * 0.075)) ** 2, 0, 1)
    ccol = np.zeros((h, w, 3))
    for c in range(3):
        ccol[:, :, c] = np.clip(np.array([238, 228, 210.0])[c] * cshade, 0, 255)
    a = a * (1 - cm[:, :, None]) + ccol * cm[:, :, None]

    # flame + its glow
    fl = np.exp(-(((xx - cx) / (w * 0.012)) ** 2 +
                  ((yy - (ctop - h * 0.028)) / (h * 0.020)) ** 2))
    a = composite(a, np.array([255, 250, 232.0]), np.clip(fl, 0, 1) * 0.95)
    halo = np.exp(-(((xx - cx) / (w * 0.20)) ** 2 +
                    ((yy - (ctop - h * 0.02)) / (h * 0.17)) ** 2))
    a = composite(a, GOLD, halo * 0.30)

    # contact shadows on the table
    sh = Image.new("L", (w, h), 0)
    ds = ImageDraw.Draw(sh)
    ds.ellipse([vase_cx - w * 0.19, TABLE - h * 0.012,
                vase_cx - w * 0.02, TABLE + h * 0.022], fill=150)
    ds.ellipse([cx - w * 0.13, TABLE - h * 0.008,
                cx + w * 0.02, TABLE + h * 0.018], fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(w / 55))
    a = composite(a, INK, np.asarray(sh, dtype=float) / 255.0 * 0.34)

    return vignette(grain(a, 3.0), 0.30)


# ---------------------------------------------------------------- 3. water edge
def integration(w, h):
    """Still water at first light — horizon, reflection, quiet."""
    a = vgrad(w, h, [
        (0.00, np.array([228, 231, 234.0])),
        (0.28, np.array([236, 232, 224.0])),
        (0.47, np.array([240, 226, 203.0])),   # gold band at the horizon
        (0.50, np.array([232, 219, 199.0])),
        (0.62, np.array([196, 199, 203.0])),
        (1.00, np.array([150, 160, 172.0])),
    ])

    yy, xx = np.mgrid[0:h, 0:w]
    sun = np.exp(-(((xx - w * 0.50) / (w * 0.13)) ** 2 +
                   ((yy - h * 0.47) / (h * 0.055)) ** 2))
    a = composite(a, np.array([252, 238, 210.0]), sun * 0.62)

    # sun path on the water: horizontal ripples widening toward the viewer
    horizon = int(h * 0.50)
    water = np.zeros((h, w))
    rng = np.random.default_rng(23)
    for y in range(horizon, h):
        t = (y - horizon) / max(1, h - horizon)
        width = w * (0.045 + 0.32 * t)
        strength = (1 - t * 0.55) * (0.55 + 0.45 * rng.random())
        water[y] = np.exp(-((np.arange(w) - w * 0.50) / width) ** 2) * strength
    water = np.asarray(
        Image.fromarray(np.clip(water * 255, 0, 255).astype(np.uint8), "L")
        .filter(ImageFilter.GaussianBlur(w / 500)), dtype=float) / 255.0
    a = composite(a, np.array([250, 235, 205.0]), np.clip(water, 0, 1) * 0.55)

    # horizontal wave texture
    tex = value_noise(w, h, octaves=4, base=2, rng=np.random.default_rng(29))
    tex = np.asarray(Image.fromarray((tex * 255).astype(np.uint8), "L")
                     .resize((w, max(2, h // 14)), Image.BILINEAR)
                     .resize((w, h), Image.BILINEAR), dtype=float) / 255.0
    below = np.clip((np.arange(h) - horizon) / (h * 0.10), 0, 1)[:, None]
    a = composite(a, NAVY, (tex - 0.5).clip(0) * below * 0.22)

    # far headland
    m = ridge_mask(w, h, 0.505, 0.018, 0.5, 71)
    a = composite(a, NAVY * 0.30 + CREAM * 0.70, m * (1 - below * 0.85) * 0.55)

    return vignette(grain(a, 2.6), 0.24)


# ------------------------------------------------------------------- 4. cairn
def presence(w, h):
    """Balanced stones — stillness, weight, care."""
    a = vgrad(w, h, [
        (0.00, np.array([236, 234, 230.0])),
        (0.40, np.array([230, 226, 219.0])),
        (0.70, np.array([214, 209, 201.0])),
        (1.00, np.array([186, 182, 176.0])),
    ])
    a = blur_arr(a, w / 90)

    yy, xx = np.mgrid[0:h, 0:w]
    glow = np.exp(-(((xx - w * 0.50) / (w * 0.42)) ** 2 +
                    ((yy - h * 0.34) / (h * 0.32)) ** 2))
    a = composite(a, GOLD, glow * 0.16)

    # Stack of five stones. Each is an ellipse pushed out of round by low-frequency
    # noise on its radius, so they read as river rock rather than as clip art.
    cx = w * 0.50
    stones = [
        (h * 0.862, w * 0.158, h * 0.056, 0.62, 101),
        (h * 0.757, w * 0.126, h * 0.046, 0.70, 103),
        (h * 0.668, w * 0.100, h * 0.039, 0.78, 107),
        (h * 0.592, w * 0.076, h * 0.031, 0.86, 109),
        (h * 0.531, w * 0.054, h * 0.024, 0.94, 113),
    ]
    tex = value_noise(w, h, octaves=6, base=8, rng=np.random.default_rng(127))

    for i, (cy, rx, ry, tone, seed) in enumerate(stones):
        srng = np.random.default_rng(seed)
        ox = cx + (-1) ** i * w * 0.013
        # irregular outline
        ctrl = srng.uniform(0.86, 1.14, 9)
        ctrl[-1] = ctrl[0]
        angs = np.linspace(0, 2 * math.pi, 220)
        rad = np.interp(angs, np.linspace(0, 2 * math.pi, 9), ctrl)
        pts = [(ox + rx * rad[k] * math.cos(angs[k]),
                cy + ry * rad[k] * math.sin(angs[k])) for k in range(len(angs))]
        simg = Image.new("L", (w, h), 0)
        ImageDraw.Draw(simg).polygon(pts, fill=255)
        simg = simg.filter(ImageFilter.GaussianBlur(w / 900))
        m = np.asarray(simg, dtype=float) / 255.0

        # form shading: light from upper left, terminator across the stone
        nx = (xx - ox) / max(1.0, rx)
        ny = (yy - cy) / max(1.0, ry)
        lam = np.clip(0.55 - 0.42 * nx - 0.55 * ny, 0.05, 1.35)
        # cool bounce light on the shadow side keeps it from going muddy
        body = np.zeros((h, w, 3))
        base = WARMGRAY * 0.66 + NAVY * 0.34
        for c in range(3):
            body[:, :, c] = np.clip(
                base[c] * (0.42 + 0.78 * lam) * tone
                + GOLD[c] * 0.16 * np.clip(lam - 0.55, 0, 1)     # warm highlight
                + NAVY[c] * 0.10 * np.clip(0.45 - lam, 0, 1),     # cool shadow
                0, 255)
        # granular surface texture
        body += ((tex - 0.5) * 26)[:, :, None]
        a = a * (1 - m[:, :, None]) + np.clip(body, 0, 255) * m[:, :, None]

        # occlusion shadow cast by this stone onto the one beneath it
        if i > 0:
            occ = Image.new("L", (w, h), 0)
            ImageDraw.Draw(occ).ellipse(
                [ox - rx * 1.05, cy + ry * 0.55, ox + rx * 1.05, cy + ry * 2.9],
                fill=120)
            occ = occ.filter(ImageFilter.GaussianBlur(w / 120))
            a = composite(a, INK, np.asarray(occ, dtype=float) / 255.0 * 0.22)

    # contact shadow
    sh = Image.new("L", (w, h), 0)
    ds = ImageDraw.Draw(sh)
    ds.ellipse([cx - w * 0.22, h * 0.885, cx + w * 0.22, h * 0.945], fill=120)
    sh = sh.filter(ImageFilter.GaussianBlur(w / 40))
    a = composite(a, INK, np.asarray(sh, dtype=float) / 255.0 * 0.30)

    return vignette(grain(a, 3.0), 0.30)


# ------------------------------------------------------------------- 5. field
def becoming(w, h):
    """Golden field at low sun, shallow depth of field."""
    a = vgrad(w, h, [
        (0.00, np.array([234, 226, 210.0])),
        (0.32, np.array([230, 214, 184.0])),
        (0.60, np.array([214, 190, 152.0])),
        (1.00, np.array([182, 158, 124.0])),
    ])

    yy, xx = np.mgrid[0:h, 0:w]
    sun = np.exp(-(((xx - w * 0.30) / (w * 0.34)) ** 2 +
                   ((yy - h * 0.26) / (h * 0.30)) ** 2))
    a = composite(a, np.array([252, 236, 202.0]), sun * 0.50)

    # Seed heads in three depth planes. The far plane is blurred to a wash, the
    # near plane is nearly sharp and dark enough to actually register as grass.
    for layer_i, (count, blur_r, alpha, ytop, wid, dark) in enumerate([
        (320, w / 130, 0.50, 0.24, 2.0, 0.30),
        (190, w / 330, 0.72, 0.38, 3.0, 0.52),
        (95,  w / 900, 0.92, 0.50, 4.2, 0.74),
    ]):
        img = Image.new("L", (w, h), 0)
        d = ImageDraw.Draw(img)
        rng = np.random.default_rng(41 + layer_i)
        for _ in range(count):
            x0 = rng.uniform(-w * 0.06, w * 1.06)
            top = rng.uniform(h * ytop, h * (ytop + 0.30))
            sway = rng.normal(0, w * 0.020)
            pts = [(x0 + sway * (t ** 2), h * 1.03 + (top - h * 1.03) * t)
                   for t in np.linspace(0, 1, 18)]
            d.line(pts, fill=int(rng.uniform(170, 255)), width=int(wid))
            hx, hy = pts[-1]
            # oat-like head: a few overlapping teardrops
            for k in range(4):
                oy = hy + k * wid * 2.4
                rr = wid * (1.5 - 0.18 * k)
                d.ellipse([hx - rr, oy - rr * 2.3, hx + rr, oy + rr * 1.1],
                          fill=int(rng.uniform(190, 255)))
        img = img.filter(ImageFilter.GaussianBlur(max(0.6, blur_r)))
        m = np.asarray(img, dtype=float) / 255.0 * alpha
        # near planes are browner and darker; far planes dissolve into the light
        col = GOLD * (1.0 - dark * 0.55) + INK * (dark * 0.85)
        a = composite(a, np.clip(col, 0, 255), m)

    # a darker base so the field has ground rather than floating in haze
    floor = np.clip((yy - h * 0.80) / (h * 0.22), 0, 1)
    a = composite(a, INK * 0.55 + GOLD * 0.45, floor * 0.30)

    a = bokeh(a, 30, w * 0.008, w * 0.030, np.array([255, 246, 224.0]), 0.34, 57,
              blur=int(w / 90))
    return vignette(grain(a, 3.4), 0.28)


# ------------------------------------------------------------- navy brand plate
def navy_texture(w, h):
    """Subtle navy ground with gold dust — for full-bleed navy sections."""
    a = vgrad(w, h, [
        (0.00, NAVY * 1.04),
        (0.55, NAVY),
        (1.00, INK * 1.10),
    ])
    n = value_noise(w, h, octaves=5, base=3, rng=np.random.default_rng(83))
    a = composite(a, CREAM, (n - 0.5).clip(0) * 0.10)
    a = bokeh(a, 14, w * 0.03, w * 0.11, GOLD, 0.07, 91, blur=int(w / 40))
    return vignette(grain(a, 2.2), 0.34)


if __name__ == "__main__":
    SS = 2  # render at 2x, downsample for clean edges
    jobs = [
        ("transition.jpg",  transition,  (1600, 1000)),
        ("healing.jpg",     healing,     (1200, 1500)),
        ("integration.jpg", integration, (1200, 1500)),
        ("presence.jpg",    presence,    (1200, 1500)),
        ("becoming.jpg",    becoming,    (1600, 1000)),
        ("hero.jpg",        transition,  (2000, 1250)),
        ("navy-plate.jpg",  navy_texture, (1600, 900)),
    ]
    print("Rendering brand imagery ->", OUT)
    for name, fn, size in jobs:
        arr = fn(size[0] * SS // 2 * 2, size[1] * SS // 2 * 2)
        save(arr, name, size)
    print("done")
