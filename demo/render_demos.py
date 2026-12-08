#!/usr/bin/env python3
"""Render Nimbus SaaS motion-graphics demos (fictional product, no private data).
PIL frames piped to ffmpeg (libx264 + synthesized sparse SFX, AAC).
Usage: python3 render_demos.py [1|2|3|all]
"""
import math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 60
OUT = os.path.dirname(os.path.abspath(__file__))
FONTDIR = os.path.expanduser("../assets/fonts/inter")
BG = (8, 9, 12); PANEL = (18, 20, 26); PANEL2 = (24, 27, 36)
LINE = (42, 46, 58); TEXT = (245, 247, 250); MUTED = (154, 163, 178)
FAINT = (104, 112, 128); ACCENT = (139, 124, 255); GREEN = (52, 211, 153)

def font(size, weight="SemiBold"):
    name = {"ExtraBold": "Inter-ExtraBold.ttf", "SemiBold": "Inter-SemiBold.ttf",
            "Regular": "Inter-Regular.ttf"}[weight]
    return ImageFont.truetype(os.path.join(FONTDIR, name), size)

# ---------- easing / math ----------
def clamp01(x): return max(0.0, min(1.0, x))
def seg(t, a, b): return clamp01((t - a) / (b - a)) if b > a else float(t >= a)
def ease_out(p): return 1 - (1 - p) ** 3
def ease_inout(p): return 3 * p * p - 2 * p * p * p
def ease_out_back(p, s=1.4):
    p -= 1; return 1 + (s + 1) * p ** 3 + s * p ** 2
def lerp(a, b, p): return a + (b - a) * p
def mix(c1, c2, p): return tuple(int(lerp(a, b, p)) for a, b in zip(c1, c2))
def bez(p0, p1, p2, p3, p):
    q = 1 - p
    return tuple(q**3*a + 3*q*q*p*b + 3*q*p*p*c + p**3*d
                 for a, b, c, d in zip(p0, p1, p2, p3))

# ---------- base background (precomputed) ----------
def make_base():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    img = np.zeros((H, W, 3), np.float32)
    for i, c in enumerate(BG): img[:, :, i] = c
    # soft accent glow upper-centre + faint cool glow lower-left
    for cx, cy, r, col, amp in [(960, 300, 780, ACCENT, 26), (250, 980, 620, (70, 90, 160), 12)]:
        d = np.exp(-(((x - cx) ** 2 + (y - cy) ** 2) / (2 * (r / 2) ** 2)))
        for i in range(3): img[:, :, i] += d * col[i] / 255 * amp
    # vignette
    d = np.sqrt(((x - 960) / 1150) ** 2 + ((y - 540) / 720) ** 2)
    img *= np.clip(1.12 - 0.28 * d, 0.72, 1.0)[:, :, None]
    base = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB").convert("RGBA")
    dr = ImageDraw.Draw(base)
    for gx in range(120, W, 160):
        for gy in range(90, H, 160):
            dr.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=(255, 255, 255, 7))
    return base
BASE = make_base()

# ---------- sprites ----------
_cache = {}
def text_sprite(text, size, color, weight="SemiBold", blur=0, pad=36):
    key = (text, size, color, weight, blur)
    if key in _cache: return _cache[key]
    f = font(size, weight)
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    bb = tmp.textbbox((0, 0), text, font=f)
    w, h = bb[2] - bb[0] + pad * 2, bb[3] - bb[1] + pad * 2
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((pad - bb[0], pad - bb[1]), text, font=f, fill=color + (255,))
    if blur: im = im.filter(ImageFilter.GaussianBlur(blur))
    _cache[key] = im
    return im

def paste(base, sprite, cx, cy, opacity=1.0, scale=1.0):
    if opacity <= 0.003: return
    sp = sprite
    if abs(scale - 1) > 0.001:
        sp = sp.resize((max(1, int(sp.width * scale)), max(1, int(sp.height * scale))),
                       Image.BILINEAR)
    if opacity < 0.999:
        a = np.asarray(sp).copy()
        a[:, :, 3] = (a[:, :, 3].astype(np.float32) * opacity).astype(np.uint8)
        sp = Image.fromarray(a, "RGBA")
    base.alpha_composite(sp, (int(cx - sp.width / 2), int(cy - sp.height / 2)))

def paste_text(base, text, cx, cy, size, color=TEXT, weight="SemiBold", opacity=1.0, scale=1.0):
    paste(base, text_sprite(text, size, color, weight), cx, cy, opacity, scale)

def rr(dr, box, r, fill=None, outline=None, width=1):
    dr.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def glow_dot(base, cx, cy, r, color=ACCENT, opacity=1.0):
    s = int(r * 6)
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([s/2 - r*2.2, s/2 - r*2.2, s/2 + r*2.2, s/2 + r*2.2], fill=color + (70,))
    im = im.filter(ImageFilter.GaussianBlur(r * 0.9))
    ImageDraw.Draw(im).ellipse([s/2 - r, s/2 - r, s/2 + r, s/2 + r], fill=color + (255,))
    paste(base, im, cx, cy, opacity)

def chrome(base, t, title, captions):
    """Demo annotation: title top-left, technique caption bottom-left."""
    o = seg(t, 0.15, 0.55)
    paste_text(base, title, 96 + text_sprite(title, 26, MUTED).width / 2 - 36, 72,
               26, MUTED, "SemiBold", o * 0.9)
    dr = ImageDraw.Draw(base)
    for a, b, label in captions:
        oo = seg(t, a, a + 0.3) * (1 - seg(t, b - 0.25, b))
        if oo <= 0: continue
        sp = text_sprite(label, 27, (205, 210, 222), "Regular")
        x = 96; y = H - 84
        dr.rounded_rectangle([x, y - 16, x + 4, y + 16], 2,
                             fill=ACCENT + (int(255 * oo),))
        paste(base, sp, x + 24 + sp.width / 2 - 36, y, oo)

def lockup(base, cx, cy, p, tagline=None, scale=1.0):
    """Dot + Nimbus wordmark, p = entrance progress."""
    if p <= 0: return
    e = ease_out(p); y = cy + (1 - e) * 26
    sp = text_sprite("Nimbus", int(92 * scale), TEXT, "ExtraBold")
    total = 34 * scale + 30 * scale + sp.width - 72
    x0 = cx - total / 2
    glow_dot(base, x0 + 17 * scale, y, 17 * scale * (0.6 + 0.4 * e), ACCENT, e)
    paste(base, sp, x0 + 64 * scale + sp.width / 2 - 36, y, e)
    if tagline:
        paste_text(base, tagline, cx, y + 92 * scale, int(34 * scale), MUTED,
                   "Regular", seg(p, 0.45, 1.0))

def word_line(base, words, cx, cy, size, t, start, stagger=0.18, dur=0.55,
              out_start=None, out_dur=0.45):
    """Words: list of (text, color). Stagger in blurred/tinted -> sharp; blur-swap out."""
    sprites = [(text_sprite(w, size, c, "ExtraBold"),
                text_sprite(w, size, mix(c, ACCENT, 0.45), "ExtraBold", blur=13), w)
               for w, c in words]
    space = size * 0.32
    widths = [s[0].width - 72 for s in sprites]
    total = sum(widths) + space * (len(words) - 1)
    x = cx - total / 2
    out_p = seg(t, out_start, out_start + out_dur) if out_start else 0.0
    for i, (sharp, blurred, _) in enumerate(sprites):
        p = seg(t, start + i * stagger, start + i * stagger + dur)
        if p <= 0: x += widths[i] + space; continue
        e = ease_out(p)
        # blur amount: in = 1-e ; out adds back
        blur_amt = clamp01((1 - e) + ease_inout(out_p))
        opacity = e * (1 - ease_inout(out_p))
        y = cy + (1 - e) * 34 - ease_inout(out_p) * 18
        wx = x + widths[i] / 2
        if blur_amt > 0.02:
            paste(base, blurred, wx, y, opacity * min(1, blur_amt * 1.6))
        if blur_amt < 0.98:
            paste(base, sharp, wx, y, opacity * (1 - blur_amt))
        x += widths[i] + space

# ---------- Demo 1: kinetic type (8s) ----------
def demo1(t):
    base = BASE.copy()
    word_line(base, [("Scattered", TEXT), ("files", TEXT), ("slow", ACCENT),
                     ("you", TEXT), ("down.", TEXT)],
              960, 520, 104, t, 0.45, out_start=2.75)
    word_line(base, [("Nimbus", ACCENT), ("keeps", TEXT), ("it", TEXT),
                     ("in", TEXT), ("one", TEXT), ("place.", TEXT)],
              960, 520, 104, t, 3.25, out_start=5.55)
    word_line(base, [("Less", TEXT), ("searching.", MUTED)],
              960, 455, 88, t, 6.05, stagger=0.16, out_start=None)
    # second line arrives after, then both yield to lockup via fade handled below
    word_line(base, [("More", TEXT), ("shipping.", ACCENT)],
              960, 575, 88, t, 6.55, stagger=0.16)
    if t > 7.55:  # gentle dim toward end hold (no hard cut)
        dim = Image.new("RGBA", (W, H), BG + (int(120 * seg(t, 7.55, 8.0)),))
        base.alpha_composite(dim)
    chrome(base, t, "01  ·  KINETIC TYPE", [
        (0.45, 2.7, "Word stagger 180 ms · blurred + tinted → settled"),
        (2.75, 3.9, "Blur-swap: old line blurs out, new line resolves"),
        (3.9, 5.5, "Sentence case · one accent keyword"),
        (5.55, 7.9, "Spike-and-hold · claim, then proof line")])
    return base

# ---------- Demo 2: morph (9s) ----------
CHIPS = [("Invoice.pdf", 430, 300, -7), ("Meeting notes", 1420, 270, 6),
         ("Draft v7", 330, 700, 5), ("Screenshot.png", 1500, 720, -6),
         ("Budget.xlsx", 620, 180, 4), ("Tasks", 1300, 860, -4),
         ("Drive link", 560, 880, -5), ("Roadmap", 1470, 470, 7)]
def chip_sprite(label):
    key = ("chip", label)
    if key in _cache: return _cache[key]
    sp = text_sprite(label, 34, (222, 226, 235), "SemiBold")
    w, h = sp.width - 72 + 64, 76
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    rr(d, [20, 20, 20 + w, 20 + h], 38, fill=PANEL2 + (255,), outline=LINE + (255,), width=2)
    d.ellipse([44, 20 + h/2 - 7, 58, 20 + h/2 + 7], fill=ACCENT + (255,))
    im.alpha_composite(sp, (int(20 + w/2 - sp.width/2 + 16), int(20 + h/2 - sp.height/2)))
    _cache[key] = im
    return im

def demo2(t):
    base = BASE.copy(); dr = ImageDraw.Draw(base)
    collapse = ease_inout(seg(t, 1.9, 3.3))
    for i, (label, cx, cy, ang) in enumerate(CHIPS):
        inn = ease_out(seg(t, 0.25 + i * 0.09, 0.85 + i * 0.09))
        if inn <= 0: continue
        drift = math.sin(t * 1.3 + i * 1.7) * 7 * (1 - collapse)
        x = lerp(cx, 960, collapse); y = lerp(cy + drift, 500, collapse)
        scale = inn * lerp(1.0, 0.12, collapse)
        op = inn * (1 - seg(collapse, 0.82, 1.0))
        sp = chip_sprite(label).rotate(ang * (1 - collapse), resample=Image.BILINEAR,
                                       expand=False)
        paste(base, sp, x, y, op, scale)
    # centre dot (protagonist)
    dot_p = seg(t, 3.15, 3.55)
    if 0 < dot_p and t < 4.15:
        glow_dot(base, 960, 500, 16 * ease_out_back(dot_p), ACCENT, dot_p)
    # dot -> pill "Organising…"
    pill_p = ease_inout(seg(t, 3.7, 4.35)); pill_out = ease_inout(seg(t, 5.15, 5.75))
    if pill_p > 0 and pill_out < 1:
        pw = lerp(44, 430, pill_p) * lerp(1, 0.28, pill_out)
        ph = lerp(44, 92, pill_p) * lerp(1, 1.35, pill_out)
        rr(dr, [960 - pw/2, 500 - ph/2, 960 + pw/2, 500 + ph/2], ph/2,
           fill=PANEL2 + (255,), outline=ACCENT + (255,), width=3)
        if pill_p > 0.75 and pill_out < 0.3:
            dots = "." * (1 + int(t * 3) % 3)
            paste_text(base, f"Organising{dots}", 960, 500, 40, TEXT, "SemiBold",
                       seg(pill_p, 0.75, 1.0) * (1 - seg(pill_out, 0, 0.3)))
    # pill -> ring (arc draws) -> check
    ring_p = seg(t, 5.45, 6.45); check_p = seg(t, 6.5, 7.05)
    lock_p = seg(t, 7.35, 8.0)
    if ring_p > 0 and lock_p < 1:
        r = 78 * ease_out(seg(t, 5.45, 5.9)) * lerp(1, 0.35, ease_inout(lock_p))
        cy = lerp(500, 430, ease_inout(lock_p))
        col = mix(ACCENT, GREEN, ease_out(check_p))
        dr.arc([960 - r, cy - r, 960 + r, cy + r], -90, -90 + 360 * ease_inout(ring_p),
               fill=col + (int(255 * (1 - lock_p)),), width=10)
        if check_p > 0:
            e = ease_out(check_p)
            pts = [(960 - 36 * r/78, cy + 2), (960 - 12 * r/78, cy + 28 * r/78),
                   (960 + 40 * r/78, cy - 30 * r/78)]
            # draw check progressively (two segments)
            p1 = clamp01(e * 2); p2 = clamp01(e * 2 - 1)
            a = (lerp(pts[0][0], pts[1][0], p1), lerp(pts[0][1], pts[1][1], p1))
            dr.line([pts[0], a], fill=GREEN + (int(255 * (1 - lock_p)),), width=11, joint="curve")
            if p2 > 0:
                b = (lerp(pts[1][0], pts[2][0], p2), lerp(pts[1][1], pts[2][1], p2))
                dr.line([pts[1], b], fill=GREEN + (int(255 * (1 - lock_p)),), width=11, joint="curve")
            for px, py in [pts[0], a]:
                dr.ellipse([px - 5, py - 5, px + 5, py + 5], fill=GREEN + (int(255*(1-lock_p)),))
    lockup(base, 960, 540, lock_p, "One place for every file.")
    chrome(base, t, "02  ·  MORPH TRANSITIONS", [
        (0.25, 1.9, "Chaos state · scattered objects, one world"),
        (1.9, 3.6, "Chips collapse to a single protagonist dot"),
        (3.7, 5.4, "Dot morphs to pill · status, not a cut"),
        (5.45, 7.3, "Pill → ring → check · success in green only"),
        (7.35, 8.95, "Check resolves into the logo lockup · longest hold")])
    return base

# ---------- Demo 3: cursor + UI proof (9s) ----------
ROWS = [("Project Atlas — brief.pdf", "PDF · 2.4 MB"), ("Homepage mockup.fig", "Design · edited 1h ago"),
        ("Launch checklist", "Doc · 12 of 14 done"), ("Budget Q3.xlsx", "Sheet · shared")]
def cursor(base, x, y, press=0.0, opacity=1.0):
    s = 1 - 0.12 * press
    pts = [(x, y), (x, y + 52 * s), (x + 14 * s, y + 40 * s), (x + 22 * s, y + 60 * s),
           (x + 31 * s, y + 55 * s), (x + 23 * s, y + 36 * s), (x + 40 * s, y + 36 * s)]
    dr = ImageDraw.Draw(base)
    dr.polygon([(px + 3, py + 5) for px, py in pts], fill=(0, 0, 0, int(110 * opacity)))
    dr.polygon(pts, fill=(255, 255, 255, int(255 * opacity)),
               outline=(10, 10, 14, int(255 * opacity)), width=3)

def demo3(t):
    base = BASE.copy(); dr = ImageDraw.Draw(base)
    ui_in = ease_out(seg(t, 0.3, 1.0))
    fade_ui = 1 - ease_inout(seg(t, 7.9, 8.5))
    if ui_in > 0 and fade_ui > 0:
        # camera: slow push-in 1.00 -> 1.035 across the scene
        sc = ui_in * lerp(0.965, 1.0, ui_in) * lerp(1.0, 1.035, seg(t, 1.0, 7.9))
        cx, cy = 960, 540 + (1 - ui_in) * 46
        def X(v): return cx + (v - 960) * sc
        def Y(v): return cy + (v - 540) * sc
        def S(v): return v * sc
        op = int(255 * ui_in * fade_ui)
        # window
        rr(dr, [X(360), Y(190), X(1560), Y(890)], S(28), fill=PANEL + (op,),
           outline=LINE + (op,), width=2)
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            dr.ellipse([X(402 + i * 34), Y(224), X(420 + i * 34), Y(242)],
                       fill=c + (int(op * 0.85),))
        paste_text(base, "Nimbus", X(560), Y(233), int(S(30)), TEXT, "ExtraBold", ui_in * fade_ui)
        paste_text(base, "Project Atlas", X(1050), Y(233), int(S(30)), MUTED, "Regular",
                   ui_in * fade_ui)
        dr.line([X(360), Y(272), X(1560), Y(272)], fill=LINE + (op,), width=2)
        # sidebar
        for i, label in enumerate(["Home", "Files", "Shared", "Trash"]):
            yy = 340 + i * 74
            if label == "Files":
                rr(dr, [X(392), Y(yy - 30), X(640), Y(yy + 30)], S(14),
                   fill=mix(PANEL, ACCENT, 0.22) + (op,))
            paste_text(base, label, X(440) + text_sprite(label, 30, TEXT).width/2 - 36,
                       Y(yy), int(S(30)), TEXT if label == "Files" else MUTED,
                       "SemiBold", ui_in * fade_ui)
        dr.line([X(676), Y(272), X(676), Y(890)], fill=LINE + (op,), width=2)
        # file rows; row 0 selected after click at 3.1s
        sel = ease_out(seg(t, 3.15, 3.55))
        for i, (name, meta) in enumerate(ROWS):
            yy = 360 + i * 108
            if i == 0 and sel > 0:
                rr(dr, [X(716), Y(yy - 44), X(1520), Y(yy + 44)], S(16),
                   fill=mix(PANEL, ACCENT, 0.20 * sel) + (op,),
                   outline=ACCENT + (int(op * sel),), width=2)
            dr.rounded_rectangle([X(744), Y(yy - 26), X(796), Y(yy + 26)], radius=S(10),
                                 fill=PANEL2 + (op,), outline=LINE + (op,), width=2)
            glow_dot(base, X(770), Y(yy), S(7), ACCENT, ui_in * fade_ui)
            paste_text(base, name, X(828) + text_sprite(name, 32, TEXT).width/2 - 36,
                       Y(yy - 16), int(S(32)), TEXT, "SemiBold", ui_in * fade_ui)
            paste_text(base, meta, X(828) + text_sprite(meta, 26, MUTED, "Regular").width/2 - 36,
                       Y(yy + 24), int(S(26)), MUTED, "Regular", ui_in * fade_ui)
        if sel > 0:
            paste_text(base, "Selected", X(1435), Y(344), int(S(26)), ACCENT, "SemiBold",
                       sel * fade_ui)
        # Share button -> Link copied (proof state) after click at 5.6s
        copied = ease_out(seg(t, 5.65, 6.1))
        bx0, by0, bx1, by1 = X(716), Y(796), X(1010), Y(864)
        btn_col = mix(ACCENT, GREEN, copied)
        rr(dr, [bx0, by0, bx1, by1], S(34), fill=btn_col + (op,))
        label = "Link copied  ✓" if copied > 0.5 else "Share project"
        paste_text(base, label, (bx0 + bx1) / 2, (by0 + by1) / 2, int(S(32)),
                   (12, 14, 20) if copied > 0.5 else (255, 255, 255), "SemiBold",
                   ui_in * fade_ui)
        # toast proof
        toast = ease_out(seg(t, 6.0, 6.5))
        if toast > 0:
            ty = Y(796) + (1 - toast) * 18
            rr(dr, [X(1050), ty, X(1520), ty + S(68)], S(16), fill=PANEL2 + (int(op * toast),),
               outline=LINE + (int(op * toast),), width=2)
            paste_text(base, "Anyone with the link can view", X(1285), ty + S(34),
                       int(S(27)), (222, 226, 235), "Regular", toast * fade_ui)
    # cursor path: enter -> row (dwell, click 3.1) -> Share (dwell, click 5.6) -> rest
    if t < 7.9:
        if t < 2.6:
            p = ease_inout(seg(t, 1.1, 2.6))
            x, y = bez((1620, 980), (1450, 640), (1120, 300), (980, 352), p)
        elif t < 4.2:
            x, y = 980 + math.sin(t * 2.1) * 2, 352 + math.cos(t * 1.7) * 2
        elif t < 5.25:
            p = ease_inout(seg(t, 4.2, 5.25))
            x, y = bez((980, 352), (900, 560), (760, 700), (838, 822), p)
        elif t < 6.4:
            x, y = 838, 822
        else:
            p = ease_inout(seg(t, 6.4, 7.3))
            x, y = bez((838, 822), (1050, 900), (1300, 920), (1420, 880), p)
        press = max(seg(t, 3.05, 3.15) * (1 - seg(t, 3.2, 3.35)),
                    seg(t, 5.55, 5.65) * (1 - seg(t, 5.7, 5.85)))
        for ct, (rx, ry) in [(3.12, (980, 352)), (5.62, (838, 822))]:
            rp = seg(t, ct, ct + 0.55)
            if 0 < rp < 1:
                r = 12 + 52 * ease_out(rp)
                dr.ellipse([rx - r, ry - r, rx + r, ry + r],
                           outline=ACCENT + (int(200 * (1 - rp)),), width=3)
        cursor(base, x, y, press, seg(t, 1.1, 1.4))
    lockup(base, 960, 540, seg(t, 8.15, 8.75), "One place for every file.", scale=0.9)
    chrome(base, t, "03  ·  CURSOR + UI PROOF", [
        (0.3, 2.6, "UI plane enters · cursor travels on a bezier"),
        (2.6, 4.2, "Dwell, then click · row selects (state change)"),
        (4.2, 5.6, "Second move · dwell before the click"),
        (5.6, 7.9, "Claim → proof: button + toast confirm the link"),
        (7.9, 8.95, "Morph to lockup · hold")])
    return base

# ---------- synthesized sparse SFX ----------
def synth_wav(path, dur, events):
    sr = 48000; n = int(dur * sr); buf = np.zeros(n, np.float32)
    rng = np.random.default_rng(7)
    for start, kind, gain in events:
        i0 = int(start * sr)
        if kind == "pop":   ln, f0, f1 = int(.14*sr), 540, 190
        elif kind == "tick": ln, f0, f1 = int(.05*sr), 1250, 1250
        elif kind == "land": ln, f0, f1 = int(.45*sr), 72, 55
        elif kind == "chime": ln, f0, f1 = int(.6*sr), 880, 880
        elif kind in ("click", "whoosh"): ln = int((.06 if kind == "click" else .5) * sr)
        else: continue
        tt = np.arange(ln) / sr
        if kind in ("click", "whoosh"):
            sig = rng.standard_normal(ln).astype(np.float32)
            sig = np.convolve(sig, np.ones(24) / 24, mode="same") if kind == "whoosh" \
                else np.diff(np.concatenate([[0], sig]))
            env = np.sin(np.pi * np.arange(ln) / ln) ** 2 if kind == "whoosh" \
                else np.exp(-tt * 90)
        else:
            freq = f0 * (f1 / f0) ** (tt / tt[-1])
            sig = np.sin(2 * np.pi * np.cumsum(freq) / sr).astype(np.float32)
            if kind == "chime":
                sig += 0.5 * np.sin(2 * np.pi * 1318 * tt).astype(np.float32)
            env = np.exp(-tt * (9 if kind in ("land", "chime") else 26))
            env[:240] *= np.linspace(0, 1, 240)
        end = min(n, i0 + ln)
        buf[i0:end] += gain * sig[:end - i0] * env[:end - i0]
    buf = np.tanh(buf * 1.2)
    peak = np.max(np.abs(buf)) or 1
    buf = buf / peak * 0.62  # ~ -4 dBFS peak, sparse by design
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes((buf * 32767).astype(np.int16).tobytes())

DEMOS = {
    1: ("01-kinetic-type.mp4", 8.0, demo1,
        [(0.45, "whoosh", .5), (2.75, "whoosh", .45), (3.25, "pop", .5),
         (5.55, "whoosh", .45), (6.55, "pop", .55), (7.55, "land", .6)]),
    2: ("02-morph-transition.mp4", 9.0, demo2,
        [(0.3, "tick", .35), (1.9, "whoosh", .55), (3.3, "pop", .6),
         (4.35, "tick", .4), (5.45, "whoosh", .45), (6.55, "chime", .55),
         (7.6, "land", .65)]),
    3: ("03-cursor-ui-proof.mp4", 9.0, demo3,
        [(0.35, "whoosh", .45), (3.12, "click", .8), (3.3, "tick", .45),
         (5.62, "click", .8), (5.8, "chime", .5), (8.3, "land", .6)]),
}

def render(num):
    name, dur, fn, events = DEMOS[num]
    wav = os.path.join(OUT, f".sfx{num}.wav"); synth_wav(wav, dur, events)
    out = os.path.join(OUT, name)
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium",
           "-crf", "17", "-pix_fmt", "yuv420p", "-profile:v", "high",
           "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-shortest",
           "-movflags", "+faststart", out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    rng = np.random.default_rng(11)
    grain = [rng.normal(0, 2.4, (H, W, 1)).astype(np.int16) for _ in range(12)]
    for i in range(int(dur * FPS)):
        arr = np.asarray(fn(i / FPS).convert("RGB")).astype(np.int16)
        arr = np.clip(arr + grain[i % 12], 0, 255).astype(np.uint8)  # subtle grain / dither
        proc.stdin.write(arr.tobytes())
    proc.stdin.close(); proc.wait(); os.remove(wav)
    print(name, "rc", proc.returncode, round(os.path.getsize(out) / 1e6, 2), "MB", flush=True)
    return proc.returncode

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    nums = [1, 2, 3] if which == "all" else [int(which)]
    sys.exit(max(render(n) for n in nums))
