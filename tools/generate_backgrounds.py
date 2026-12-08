#!/usr/bin/env python3
"""Generate premium SaaS motion-graphics backgrounds + alpha overlays.
All artwork is procedural (PIL/numpy) — no external/copyrighted material.
"""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
BG_DIR = os.path.join(ROOT, "backgrounds")
OV_DIR = os.path.join(ROOT, "overlays")
W, H = 1920, 1080
os.makedirs(BG_DIR, exist_ok=True)
os.makedirs(OV_DIR, exist_ok=True)

ACCENTS = {
    "indigo": (99, 102, 241),
    "violet": (139, 92, 246),
    "cyan":   (34, 211, 238),
    "green":  (52, 211, 153),
    "orange": (251, 146, 60),
    "blue":   (59, 130, 246),
}

Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
U, V = X / W, Y / H


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def add_noise(arr, rng, strength=1.0):
    """Subtle grain: 2x2-block dither + sparse speckle.
    Keeps PNGs in a sane size range while killing banding."""
    block = rng.normal(0, 0.28 * strength, (H // 2, W // 2, 1)).astype(np.float32)
    block = np.repeat(np.repeat(block, 2, axis=0), 2, axis=1)
    sparse = (rng.normal(0, 2.2 * strength, (H, W, 1)).astype(np.float32)
              * (rng.random((H, W, 1), dtype=np.float32) < 0.02))
    return arr + block + sparse


def save_rgb(arr, path, rng, noise=1.0):
    arr = add_noise(arr.astype(np.float32), rng, noise)
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8), "RGB").save(
        path, "PNG", compress_level=6)
    print(os.path.basename(path), f"{os.path.getsize(path)/1e6:.2f}MB")


def save_rgba(rgba, path):
    Image.fromarray(np.clip(rgba, 0, 255).astype(np.uint8), "RGBA").save(
        path, "PNG", compress_level=6)
    print(os.path.basename(path), f"{os.path.getsize(path)/1e6:.2f}MB")


def blend(base, colour, mask):
    c = np.array(colour, dtype=np.float32)
    m = np.clip(mask, 0, 1)[..., None]
    return base * (1 - m) + c * m


def glow_mask(cx, cy, rx, ry):
    return np.exp(-(((U - cx) / rx) ** 2 + ((V - cy) / ry) ** 2))


def base_world(theme, accent):
    a = np.array(accent, dtype=np.float32)
    diag = (0.65 * U + 0.35 * V)[..., None]
    if theme == "dark":
        lo = np.array([6, 7, 12], np.float32) + a * 0.025
        hi = np.array([15, 17, 27], np.float32) + a * 0.055
    else:
        lo = np.array([248, 249, 252], np.float32)
        hi = np.array([230, 234, 243], np.float32) + a * 0.045
    return lo * (1 - diag) + hi * diag


def grid_mask(spacing=80, fade_cx=0.5, fade_cy=0.45, fade_r=0.85):
    dx = np.abs((X % spacing) - spacing / 2)
    dy = np.abs((Y % spacing) - spacing / 2)
    line = np.exp(-((np.minimum(dx, dy) / 1.1) ** 2))
    fade = np.exp(-(((U - fade_cx) / fade_r) ** 2 + ((V - fade_cy) / (fade_r * 0.75)) ** 2))
    return line * (0.25 + 0.75 * fade)


def dot_mask(spacing=52, radius=2.2, fade_cx=0.5, fade_cy=0.5, fade_r=0.8):
    dx = (X % spacing) - spacing / 2
    dy = (Y % spacing) - spacing / 2
    d = np.sqrt(dx * dx + dy * dy)
    dot = 1 - smoothstep(radius - 0.8, radius + 0.8, d)
    fade = np.exp(-(((U - fade_cx) / fade_r) ** 2 + ((V - fade_cy) / (fade_r * 0.75)) ** 2))
    return dot * (0.2 + 0.8 * fade)


def rings_mask(cx, cy, period=150):
    d = np.sqrt(((U - cx) * 1.78) ** 2 + (V - cy) ** 2) * H
    band = (0.5 + 0.5 * np.sin(d / period * 2 * np.pi)) ** 6
    thin = np.exp(-(((d % period) - period / 2) / 1.6) ** 2)
    fade = np.exp(-(d / 1050) ** 2)
    return (band * 0.55 + thin * 0.8) * fade


def aurora(arr, accent, secondary, theme, seed, diagonal=False):
    rng = np.random.default_rng(seed)
    strength = 0.5 if theme == "dark" else 0.30
    for i, colour in enumerate([accent, secondary, accent]):
        phase = rng.uniform(0, 6.28)
        freq = rng.uniform(2.2, 3.6)
        centre = 0.22 + 0.20 * i + 0.10 * np.sin(U * freq * np.pi + phase) \
            + 0.05 * np.sin(U * freq * 2.7 * np.pi + phase * 2)
        if diagonal:
            centre = centre + (U - 0.5) * 0.35
        width = 0.10 + 0.035 * i
        mask = np.exp(-(((V - centre) / width) ** 2)) * strength * (0.75 - 0.15 * i)
        # vertical falloff so ribbons melt into the world
        mask *= smoothstep(1.0, 0.35, V) if theme == "dark" else smoothstep(1.0, 0.2, V)
        arr = blend(arr, colour, mask)
    return arr


def mesh(arr, colours, theme, seed):
    """Soft multi-blob mesh gradient via a low-res field upscaled smooth."""
    rng = np.random.default_rng(seed)
    lw, lh = 480, 270
    ly, lx = np.mgrid[0:lh, 0:lw].astype(np.float32)
    lu, lv = lx / lw, ly / lh
    field = np.zeros((lh, lw, 3), np.float32)
    total = np.zeros((lh, lw), np.float32)
    for colour in colours:
        cx, cy = rng.uniform(0.05, 0.95), rng.uniform(0.05, 0.95)
        r = rng.uniform(0.35, 0.65)
        wgt = np.exp(-(((lu - cx) / r) ** 2 + ((lv - cy) / (r * 0.8)) ** 2))
        field += wgt[..., None] * np.array(colour, np.float32)
        total += wgt
    field /= np.maximum(total[..., None], 1e-6)
    img = Image.fromarray(np.clip(field, 0, 255).astype(np.uint8)).resize(
        (W, H), Image.BICUBIC)
    mesh_arr = np.asarray(img).astype(np.float32)
    alpha = 0.42 if theme == "dark" else 0.34
    return arr * (1 - alpha) + mesh_arr * alpha


def perspective_grid(arr, accent):
    horizon = 0.44
    below = smoothstep(horizon, horizon + 0.06, V)
    depth = np.maximum(V - horizon, 1e-4)
    # verticals converging to a vanishing point
    vx = (U - 0.5) / depth
    vline = np.exp(-((np.abs((vx % 0.55) - 0.275) / 0.012) ** 2))
    # horizontals with exponential spacing
    hz = 1.0 / depth
    hline = np.exp(-((np.abs((hz % 2.2) - 1.1) / 0.05) ** 2))
    fade = below * smoothstep(1.0, 0.55, V) * np.exp(-((U - 0.5) / 0.75) ** 2)
    arr = blend(arr, accent, np.maximum(vline, hline) * fade * 0.5)
    arr = blend(arr, accent, np.exp(-(((V - horizon) / 0.012) ** 2)) * 0.55)
    arr = blend(arr, accent, glow_mask(0.5, horizon, 0.55, 0.22) * 0.30)
    return arr


# name, kind, theme, accent, secondary, seed, params
BACKGROUNDS = [
    ("dark-indigo-gradient-glow-top-right",   "glow", "dark", "indigo", "violet", 11, (0.82, 0.12)),
    ("dark-violet-gradient-glow-bottom-left", "glow", "dark", "violet", "indigo", 12, (0.14, 0.88)),
    ("dark-cyan-gradient-glow-top-left",      "glow", "dark", "cyan",   "blue",   13, (0.12, 0.10)),
    ("dark-blue-gradient-glow-bottom-right",  "glow", "dark", "blue",   "cyan",   14, (0.88, 0.90)),
    ("dark-green-gradient-glow-centre",       "glow", "dark", "green",  "cyan",   15, (0.50, 0.42)),
    ("dark-orange-gradient-glow-top-centre",  "glow", "dark", "orange", "violet", 16, (0.50, 0.05)),
    ("dark-indigo-grid-fade-centre",          "grid", "dark", "indigo", "violet", 21, (0.5, 0.45)),
    ("dark-cyan-grid-fade-top",               "grid", "dark", "cyan",   "blue",   22, (0.5, 0.12)),
    ("dark-violet-perspective-grid-horizon",  "persp", "dark", "violet", "indigo", 23, None),
    ("dark-blue-dot-grid-fade",               "dot",  "dark", "blue",   "cyan",   24, (0.5, 0.5)),
    ("dark-green-dot-grid-corner",            "dot",  "dark", "green",  "cyan",   25, (0.9, 0.1)),
    ("dark-orange-dot-grid-centre",           "dot",  "dark", "orange", "violet", 26, (0.5, 0.45)),
    ("dark-violet-aurora-waves",              "aurora", "dark", "violet", "cyan", 31, False),
    ("dark-cyan-aurora-ribbons",              "aurora", "dark", "cyan",   "green", 32, False),
    ("dark-green-aurora-horizon",             "aurora", "dark", "green",  "cyan", 33, False),
    ("dark-indigo-aurora-diagonal",           "aurora", "dark", "indigo", "violet", 34, True),
    ("dark-blue-ghost-rings-right",           "rings", "dark", "blue",   "cyan",  41, (0.86, 0.5)),
    ("dark-violet-ghost-rings-left",          "rings", "dark", "violet", "indigo", 42, (0.12, 0.45)),
    ("dark-orange-ghost-rings-centre",        "rings", "dark", "orange", "violet", 43, (0.5, 0.5)),
    ("dark-indigo-cyan-mesh-gradient",        "mesh", "dark", "indigo", "cyan",  51, None),
    ("dark-violet-orange-mesh-gradient",      "mesh", "dark", "violet", "orange", 52, None),
    ("dark-cyan-blue-mesh-gradient",          "mesh", "dark", "cyan",   "blue",  53, None),
    ("dark-charcoal-minimal-indigo",          "minimal", "dark", "indigo", "blue", 54, None),
    ("dark-blue-horizon-glow",                "horizon", "dark", "blue", "cyan", 55, None),
    ("light-indigo-gradient-glow",            "glow", "light", "indigo", "violet", 61, (0.85, 0.08)),
    ("light-cyan-gradient-glow",              "glow", "light", "cyan",   "blue",   62, (0.10, 0.90)),
    ("light-violet-mesh-gradient",            "mesh", "light", "violet", "cyan",  63, None),
    ("light-orange-gradient-warm",            "glow", "light", "orange", "violet", 64, (0.90, 0.85)),
    ("light-green-gradient-glow",             "glow", "light", "green",  "cyan",   65, (0.15, 0.12)),
    ("light-blue-grid-fade",                  "grid", "light", "blue",   "cyan",   66, (0.5, 0.4)),
    ("light-indigo-dot-grid",                 "dot",  "light", "indigo", "violet", 67, (0.5, 0.5)),
    ("light-violet-ghost-rings",              "rings", "light", "violet", "indigo", 68, (0.85, 0.5)),
    ("light-cyan-aurora-soft",                "aurora", "light", "cyan",  "green", 69, False),
    ("light-neutral-paper-gradient",          "minimal", "light", "blue", "cyan",  70, None),
    ("light-green-grid-fade",                 "grid", "light", "green",  "cyan",   71, (0.5, 0.85)),
    ("light-orange-dot-grid",                 "dot",  "light", "orange", "violet", 72, (0.12, 0.88)),
]


def make_background(spec):
    name, kind, theme, acc_name, sec_name, seed, params = spec
    accent, secondary = ACCENTS[acc_name], ACCENTS[sec_name]
    rng = np.random.default_rng(seed * 1000)
    arr = base_world(theme, accent)
    dark = theme == "dark"

    if kind == "glow":
        cx, cy = params
        arr = blend(arr, accent, glow_mask(cx, cy, 0.62, 0.72) * (0.52 if dark else 0.34))
        arr = blend(arr, secondary, glow_mask(1 - cx, 1 - cy, 0.55, 0.65) * (0.26 if dark else 0.18))
        arr = blend(arr, accent, glow_mask(cx, cy, 0.24, 0.30) * (0.35 if dark else 0.16))
    elif kind == "grid":
        cx, cy = params
        arr = blend(arr, accent, glow_mask(cx, cy, 0.65, 0.7) * (0.30 if dark else 0.20))
        line_colour = accent if dark else tuple(int(c * 0.75 + 60) for c in accent)
        arr = blend(arr, line_colour, grid_mask(80, cx, cy) * (0.34 if dark else 0.28))
    elif kind == "dot":
        cx, cy = params
        arr = blend(arr, accent, glow_mask(cx, cy, 0.6, 0.68) * (0.28 if dark else 0.18))
        dot_colour = accent if dark else tuple(int(c * 0.7 + 70) for c in accent)
        arr = blend(arr, dot_colour, dot_mask(52, 2.2, cx, cy) * (0.55 if dark else 0.45))
    elif kind == "aurora":
        arr = aurora(arr, accent, secondary, theme, seed, diagonal=bool(params))
        arr = blend(arr, accent, glow_mask(0.5, 0.0, 0.8, 0.45) * (0.22 if dark else 0.12))
    elif kind == "rings":
        cx, cy = params
        arr = blend(arr, accent, glow_mask(cx, cy, 0.5, 0.62) * (0.30 if dark else 0.18))
        ring_colour = accent if dark else tuple(int(c * 0.75 + 55) for c in accent)
        arr = blend(arr, ring_colour, rings_mask(cx, cy) * (0.30 if dark else 0.26))
    elif kind == "mesh":
        arr = mesh(arr, [accent, secondary, accent, secondary], theme, seed)
        if dark:
            arr = blend(arr, (5, 6, 11), smoothstep(0.55, 1.05, V) * 0.55)
    elif kind == "persp":
        arr = blend(arr, accent, glow_mask(0.5, 0.30, 0.7, 0.5) * 0.28)
        arr = perspective_grid(arr, accent)
    elif kind == "horizon":
        arr = blend(arr, accent, np.exp(-(((V - 0.66) / 0.16) ** 2)) * 0.42)
        arr = blend(arr, secondary, np.exp(-(((V - 0.66) / 0.035) ** 2)) * 0.55)
        arr = blend(arr, accent, grid_mask(90, 0.5, 0.8) * smoothstep(0.62, 0.9, V) * 0.22)
        arr = blend(arr, (4, 5, 9), smoothstep(0.45, 0.0, V) * 0.5)
    elif kind == "minimal":
        if dark:
            arr = blend(arr, accent, glow_mask(0.5, 0.38, 0.75, 0.6) * 0.16)
            arr = blend(arr, (3, 3, 6), smoothstep(0.55, 1.1,
                        np.sqrt(((U - .5) * 1.4) ** 2 + (V - .45) ** 2)) * 0.65)
        else:
            warm = np.array([250, 248, 244], np.float32)
            cool = np.array([233, 237, 245], np.float32)
            arr = warm * (1 - diag_global()) + cool * diag_global()
            arr = blend(arr, accent, glow_mask(0.88, 0.05, 0.5, 0.55) * 0.10)

    # gentle vignette to seat UI in the centre
    vig = smoothstep(0.55, 1.15, np.sqrt(((U - .5) * 1.35) ** 2 + (V - .5) ** 2))
    arr = blend(arr, (0, 0, 0) if dark else (210, 216, 230), vig * (0.38 if dark else 0.22))
    save_rgb(arr, os.path.join(BG_DIR, name + ".png"), rng,
             noise=1.0 if dark else 0.85)


def diag_global():
    return (0.65 * U + 0.35 * V)[..., None]


# ---------------------------------------------------------------- overlays
def grain(name, rgb, mean, sd, quant, seed):
    rng = np.random.default_rng(seed)
    a = np.clip(rng.normal(mean, sd, (H, W)), 0, 110)
    a = np.round(a / quant) * quant
    rgba = np.zeros((H, W, 4), np.float32)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = rgb
    rgba[..., 3] = a
    save_rgba(rgba, os.path.join(OV_DIR, name + ".png"))


def light_leak(name, colour, cx, cy, seed, streak=True):
    rng = np.random.default_rng(seed)
    mask = glow_mask(cx, cy, 0.55, 0.75)
    if streak:  # horizontal anamorphic streak, low-res noise stretched wide
        n = rng.random((16, 6)).astype(np.float32)
        n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize(
            (W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(24))).astype(np.float32) / 255.0
        mask = mask * (0.78 + 0.38 * n)
    rgba = np.zeros((H, W, 4), np.float32)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = colour
    rgba[..., 3] = np.clip(mask, 0, 1) ** 1.6 * 200
    save_rgba(rgba, os.path.join(OV_DIR, name + ".png"))


def vignette(name, rgb, strength, power, inner):
    d = np.sqrt(((U - .5) * 1.35) ** 2 + (V - .5) ** 2)
    a = smoothstep(inner, 1.05, d) ** power * strength
    rgba = np.zeros((H, W, 4), np.float32)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = rgb
    rgba[..., 3] = a
    save_rgba(rgba, os.path.join(OV_DIR, name + ".png"))


def glow_orb(name, colour, size=1024):
    y, x = np.mgrid[0:size, 0:size].astype(np.float32)
    d = np.sqrt(((x / size - .5) * 2) ** 2 + ((y / size - .5) * 2) ** 2)
    a = np.clip(1 - d, 0, 1) ** 2.4
    core = np.clip(1 - d * 2.6, 0, 1) ** 2
    rgba = np.zeros((size, size, 4), np.float32)
    for i in range(3):
        rgba[..., i] = colour[i] * (1 - core * 0.75) + 255 * core * 0.75
    rgba[..., 3] = a * 235
    save_rgba(rgba, os.path.join(OV_DIR, name + ".png"))


def rings_overlay(name, colour, dashed=False, size=1024):
    y, x = np.mgrid[0:size, 0:size].astype(np.float32)
    dx, dy = x - size / 2, y - size / 2
    d = np.sqrt(dx * dx + dy * dy)
    a = np.zeros((size, size), np.float32)
    for r, wdt, amp in [(150, 2.0, 200), (260, 1.6, 150), (380, 1.4, 105), (480, 1.2, 65)]:
        a += np.exp(-(((d - r) / wdt) ** 2)) * amp
    if dashed:
        ang = (np.arctan2(dy, dx) + np.pi) / (2 * np.pi)
        a *= 0.25 + 0.75 * ((ang * 36) % 1 < 0.55)
    rgba = np.zeros((size, size, 4), np.float32)
    rgba[..., 0], rgba[..., 1], rgba[..., 2] = colour
    rgba[..., 3] = np.clip(a, 0, 255)
    save_rgba(rgba, os.path.join(OV_DIR, name + ".png"))


def particles(name, colour, count, rmin, rmax, alpha, seed, blur=0, warm_mix=None):
    rng = np.random.default_rng(seed)
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dr = ImageDraw.Draw(img)
    for _ in range(count):
        cx, cy = rng.uniform(0, W), rng.uniform(0, H)
        r = rng.uniform(rmin, rmax)
        c = warm_mix if (warm_mix and rng.random() < 0.35) else colour
        a = int(alpha * rng.uniform(0.25, 1.0))
        dr.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(c[0], c[1], c[2], a))
    if blur:
        img = img.filter(ImageFilter.GaussianBlur(blur))
    path = os.path.join(OV_DIR, name + ".png")
    img.save(path, "PNG", compress_level=6)
    print(os.path.basename(path), f"{os.path.getsize(path)/1e6:.2f}MB")


def sheen(name, angle_offset, width, strength):
    t = (U * 0.82 + V * 0.57)
    a = np.exp(-(((t - angle_offset) / width) ** 2)) * strength
    rgba = np.zeros((H, W, 4), np.float32)
    rgba[..., 0:3] = 255
    rgba[..., 3] = a
    save_rgba(rgba, os.path.join(OV_DIR, name + ".png"))


def grid_overlay(name, kind):
    mask = grid_mask(80, 0.5, 0.5, 1.1) if kind == "grid" else dot_mask(52, 2.0, 0.5, 0.5, 1.1)
    rgba = np.zeros((H, W, 4), np.float32)
    rgba[..., 0:3] = 255
    rgba[..., 3] = mask * 120
    save_rgba(rgba, os.path.join(OV_DIR, name + ".png"))


def make_overlays():
    grain("film-grain-light-fine",   (255, 255, 255), 14, 26, 8, 101)
    grain("film-grain-light-coarse", (255, 255, 255), 16, 34, 16, 102)
    grain("film-grain-dark-fine",    (0, 0, 0),       14, 26, 8, 103)
    grain("film-grain-dark-coarse",  (0, 0, 0),       16, 34, 16, 104)
    grain("film-grain-neutral-mid",  (128, 128, 128), 18, 30, 12, 105)
    grain("film-grain-heavy",        (255, 255, 255), 26, 44, 16, 106)

    light_leak("light-leak-warm-top-left", (255, 176, 102), 0.02, 0.02, 111)
    light_leak("light-leak-orange-right-edge", (251, 146, 60), 1.02, 0.45, 112)
    light_leak("light-leak-cyan-bottom", (34, 211, 238), 0.5, 1.05, 113)
    light_leak("light-leak-violet-corner", (139, 92, 246), 0.98, 0.0, 114)

    vignette("vignette-soft-dark", (0, 0, 0), 150, 1.4, 0.42)
    vignette("vignette-strong-dark", (0, 0, 0), 225, 1.1, 0.30)
    vignette("vignette-light-edges", (255, 255, 255), 140, 1.4, 0.45)
    vignette("vignette-indigo-tint", (30, 27, 75), 180, 1.3, 0.38)

    for cname, colour in ACCENTS.items():
        glow_orb(f"glow-orb-{cname}", colour)

    rings_overlay("rings-white-concentric", (255, 255, 255))
    rings_overlay("rings-indigo-concentric", ACCENTS["indigo"])
    rings_overlay("rings-cyan-dashed", ACCENTS["cyan"], dashed=True)
    rings_overlay("rings-orange-concentric", ACCENTS["orange"])

    particles("particles-white-dust-sparse", (255, 255, 255), 420, 0.7, 2.2, 170, 121)
    particles("particles-indigo-dust", ACCENTS["indigo"], 650, 0.7, 2.6, 190, 122)
    particles("particles-cyan-bokeh", ACCENTS["cyan"], 90, 6, 30, 90, 123, blur=7)
    particles("particles-warm-sparks", (255, 190, 110), 380, 0.6, 2.0, 210, 124,
              warm_mix=(251, 146, 60))
    particles("particles-dense-starfield", (235, 240, 255), 1600, 0.5, 1.6, 200, 125)

    sheen("glass-sheen-diagonal", 0.72, 0.16, 70)
    sheen("glass-sheen-narrow", 0.45, 0.055, 95)
    grid_overlay("grid-overlay-white-fade", "grid")
    grid_overlay("dot-grid-overlay-white-fade", "dot")


BG_README = """# Backgrounds

Premium procedural worlds for SaaS motion graphics. Every file is generated
in-house (PIL/numpy) — no stock, no copyrighted material, free to ship in
client and commercial work.

- **Size:** 1920×1080 PNG (16:9). Scale/crop for 9:16 or 1:1; keep the glow
  anchor in frame when cropping.
- **Worlds:** `dark-*` (24) for cinematic product films, `light-*` (12) for
  clean explainer / light-mode UI stories.
- **Accents:** indigo, violet, cyan, green, orange, blue — match the accent
  in the filename to the product's brand colour; one accent per film.
- **Families:** `gradient-glow` (hero/title cards), `grid` / `dot-grid` /
  `perspective-grid` (technical, dashboard, dev-tool stories), `aurora`
  (launch/brand moments), `ghost-rings` (logo resolves, orbit diagrams),
  `mesh-gradient` (soft premium SaaS), `minimal` / `paper` (quiet UI-first
  scenes where the product must dominate).

## Usage

1. Drop the PNG as the bottom layer; animate a slow scale (100% → 104% over
   the scene) or a 20–40px drift so the world never feels frozen.
2. Keep UI cards in the calmer centre — glows are anchored to edges/corners
   on purpose so type stays readable.
3. Add one overlay from `../overlays/` (grain + vignette) on top of the whole
   composite for a finished, non-banding look. The backgrounds already carry
   subtle dither grain to prevent gradient banding in H.264 exports.
4. Dark worlds pair with white type; light worlds pair with near-black type.
   Check contrast on the glow side before locking a title card.

## Inventory

{inventory}
"""

OV_README = """# Overlays

Transparent PNG overlays for finishing SaaS motion graphics. All procedural
(PIL/numpy), no external material.

## Families & suggested use

| Family | Size | Blend / opacity | Use |
|---|---|---|---|
| `film-grain-*` | 1920×1080 | Normal or Overlay, 35–70% | Kill banding, add filmic texture. Animate by swapping 2–3 grain files per second or offsetting position a few px/frame. `light` for dark scenes, `dark` for light scenes, `heavy` for gritty beats only. |
| `light-leak-*` | 1920×1080 | Screen / Add, 40–80% | Warm/cool atmosphere at scene opens and transitions; fade in/out over 8–16 frames. |
| `vignette-*` | 1920×1080 | Normal, 60–100% | Seat the UI in the centre; `strong` for title cards, `soft` for product scenes, `light-edges` on light worlds, `indigo-tint` for brand-coloured falloff. |
| `glow-orb-*` | 1024×1024 | Screen / Add, 50–90% | Place behind logos, cursors, key UI; scale freely, pulse slowly (scale 100↔108%). One accent colour per film. |
| `rings-*` | 1024×1024 | Screen (dark) / Normal (light), 40–80% | Orbit diagrams, logo resolves, radar/pulse moments; rotate `rings-cyan-dashed` slowly. |
| `particles-*` | 1920×1080 | Screen / Add, 40–85% | Ambient depth. Drift upward 10–30px over a scene. `bokeh` = soft foreground blur layer; `dense-starfield` for dark hero shots. |
| `glass-sheen-*` | 1920×1080 | Screen, 50–90% | Sweep across glass cards by animating position diagonally. |
| `grid-overlay-*` / `dot-grid-overlay-*` | 1920×1080 | Screen, 30–60% | Add technical texture over any plain world without swapping the background. |

## Rules of thumb

- Stack order: background → glow orbs / particles → UI → sheen → light leak →
  vignette → grain (grain always last, above everything).
- Never stack two heavy effects at full opacity; grain + vignette is the
  default finish, everything else is a moment.
- Match the overlay accent to the background accent in the filename.

## Inventory

{inventory}
"""


def inventory(folder):
    lines = []
    for f in sorted(os.listdir(folder)):
        if f.endswith(".png"):
            with Image.open(os.path.join(folder, f)) as im:
                lines.append(f"- `{f}` — {im.width}×{im.height} {im.mode}, "
                             f"{os.path.getsize(os.path.join(folder, f))/1e6:.2f} MB")
    return "\n".join(lines)


if __name__ == "__main__":
    for spec in BACKGROUNDS:
        make_background(spec)
    make_overlays()
    with open(os.path.join(BG_DIR, "README.md"), "w") as fh:
        fh.write(BG_README.format(inventory=inventory(BG_DIR)))
    with open(os.path.join(OV_DIR, "README.md"), "w") as fh:
        fh.write(OV_README.format(inventory=inventory(OV_DIR)))
    print("DONE")
