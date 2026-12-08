#!/usr/bin/env python3
"""
Generate fictional SaaS UI-kit + example scene frames for Nimbus.
All artwork is procedural (Pillow + NumPy). No real product, person,
account, metric or private data is depicted — every label/number is invented.
Usage: python3 tools/generate_assets.py
Outputs: assets/ui-kit/*.png , examples/frames/*.png  (+ README.md in each)
"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI = os.path.join(ROOT, "assets", "ui-kit")
FR = os.path.join(ROOT, "examples", "frames")
os.makedirs(UI, exist_ok=True); os.makedirs(FR, exist_ok=True)
random.seed(42); np.random.seed(42)

F = "/usr/share/fonts/truetype/noto/"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
def font(sz, w="Regular"):
    p = {"Regular": F+"NotoSans-Regular.ttf", "Medium": F+"NotoSans-Medium.ttf",
         "SemiBold": F+"NotoSans-SemiBold.ttf", "Bold": F+"NotoSans-Bold.ttf",
         "Mono": MONO}[w]
    return ImageFont.truetype(p, sz)

# ---------- colour / canvas helpers ----------
def hx(s):
    s = s.lstrip("#"); return tuple(int(s[i:i+2], 16) for i in (0, 2, 4))
def mix(a, b, t): return tuple(int(a[i] + (b[i]-a[i])*t) for i in range(3))
def rgba(c, a): return (c[0], c[1], c[2], a)

def gradient(w, h, c1, c2, diag=True):
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (x/w*0.55 + y/h*0.45) if diag else (y/h)
    arr = np.zeros((h, w, 3), np.float32)
    for i in range(3): arr[:, :, i] = c1[i] + (c2[i]-c1[i])*t
    return Image.fromarray(arr.astype(np.uint8), "RGB").convert("RGBA")

def grain(img, amt=5):
    """Subtle film grain — also keeps PNGs from looking flat/vector-clean."""
    a = np.asarray(img.convert("RGB")).astype(np.int16)
    n = np.random.normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a+n, 0, 255).astype(np.uint8)).convert("RGBA")

def glow(img, orbs):
    # Render at 1/4 scale then upscale: same soft glow, ~16x faster than
    # blurring a full 1920x1080 overlay.
    s = 4
    ov = Image.new("RGBA", (img.size[0]//s, img.size[1]//s), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for (x, y, r, c, a) in orbs:
        d.ellipse([(x-r)/s, (y-r)/s, (x+r)/s, (y+r)/s], fill=rgba(c, a))
    ov = ov.filter(ImageFilter.GaussianBlur(110//s)).resize(img.size, Image.BICUBIC)
    img.alpha_composite(ov)
    return img

def rr(d, box, r, fill=None, outline=None, width=1):
    box = [float(v) for v in box]
    r = max(0, min(r, (box[2]-box[0])/2 - 1, (box[3]-box[1])/2 - 1))
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def shadow(img, box, r=24, blur=28, alpha=110, dy=14):
    # Blur only the shadow's bounding region, not the whole canvas.
    m = blur * 2
    x0, y0 = int(box[0]-m), int(box[1]+dy-m)
    x1, y1 = int(box[2]+m), int(box[3]+dy+m)
    ov = Image.new("RGBA", (x1-x0, y1-y0), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.rounded_rectangle([box[0]-x0, box[1]+dy-y0, box[2]-x0, box[3]+dy-y0],
                        radius=r, fill=(0, 0, 0, alpha))
    img.alpha_composite(ov.filter(ImageFilter.GaussianBlur(blur)), (x0, y0))

def txt(d, xy, s, sz=28, w="Regular", fill=(255, 255, 255), anchor="la", spacing=6):
    d.multiline_text(xy, s, font=font(sz, w), fill=fill, anchor=anchor, spacing=spacing)
def tw(d, s, sz=28, w="Regular"): return d.textlength(s, font=font(sz, w))

def logo(d, x, y, s=44, accent=(124, 92, 255), fg=(255, 255, 255)):
    rr(d, [x, y, x+s, y+s], int(s*0.3), fill=accent)
    # cloud-ish mark: three overlapping circles + baseline
    cy = y + s*0.58
    for cx, r in [(x+s*0.36, s*0.17), (x+s*0.55, s*0.23), (x+s*0.72, s*0.15)]:
        d.ellipse([cx-r, cy-r, cx+r, cy+r], fill=fg)
    rr(d, [x+s*0.22, cy, x+s*0.82, cy+s*0.16], int(s*0.08), fill=fg)

def pill(d, x, y, label, bg, fg, dot=None, sz=24, pad=20, h=46, outline=None):
    w = int(tw(d, label, sz, "Medium")) + pad*2 + (22 if dot else 0)
    rr(d, [x, y, x+w, y+h], h//2, fill=bg, outline=outline, width=1)
    tx = x + pad
    if dot:
        d.ellipse([tx, y+h//2-6, tx+12, y+h//2+6], fill=dot); tx += 22
    txt(d, (tx, y+h//2), label, sz, "Medium", fg, anchor="lm")
    return w

def button(d, x, y, label, bg, fg, sz=26, pad=34, h=60, outline=None, arrow=False):
    lab = label + ("  ›" if arrow else "")
    w = int(tw(d, lab, sz, "SemiBold")) + pad*2
    rr(d, [x, y, x+w, y+h], 16, fill=bg, outline=outline, width=1)
    txt(d, (x+w//2, y+h//2), lab, sz, "SemiBold", fg, anchor="mm")
    return w

def avatar(d, x, y, r, initials, bg, fg=(255, 255, 255)):
    d.ellipse([x, y, x+2*r, y+2*r], fill=bg)
    txt(d, (x+r, y+r), initials, int(r*0.85), "SemiBold", fg, anchor="mm")

def check(d, cx, cy, s, color, width=7):
    d.line([(cx-s*0.45, cy), (cx-s*0.12, cy+s*0.38), (cx+s*0.5, cy-s*0.42)],
           fill=color, width=width, joint="curve")

def sheet_label(d, title, sub, fg, muted, accent):
    logo(d, 72, 58, 40, accent)
    txt(d, (128, 62), "NIMBUS  UI KIT", 22, "Bold", fg)
    txt(d, (72, 150), title, 58, "Bold", fg)
    txt(d, (74, 224), sub, 27, "Regular", muted)

# ---------- charts ----------
def chart_bars(d, box, accent, muted, grid, vals=(.45,.62,.5,.78,.66,.92,.84), labels=("Mon","Tue","Wed","Thu","Fri","Sat","Sun")):
    x0, y0, x1, y1 = box
    for i in range(5):
        gy = y1 - (y1-y0)*i/4; d.line([(x0, gy), (x1, gy)], fill=grid, width=1)
    n = len(vals); slot = (x1-x0)/n; bw = slot*0.52
    for i, v in enumerate(vals):
        bx = x0 + slot*i + (slot-bw)/2; by = y1 - (y1-y0-10)*v
        col = accent if i == vals.index(max(vals)) else mix(accent, muted, 0.55)
        rr(d, [bx, by, bx+bw, y1], 9, fill=col)
        if labels: txt(d, (bx+bw/2, y1+16), labels[i], 20, "Regular", muted, anchor="ma")

def chart_line(img, d, box, accent, muted, grid, vals=(.3,.42,.38,.55,.5,.68,.62,.82,.78,.94), fill_alpha=52):
    x0, y0, x1, y1 = box
    for i in range(5):
        gy = y1 - (y1-y0)*i/4; d.line([(x0, gy), (x1, gy)], fill=grid, width=1)
    pts = [(x0+(x1-x0)*i/(len(vals)-1), y1-(y1-y0-14)*v) for i, v in enumerate(vals)]
    ov = Image.new("RGBA", img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    od.polygon(pts + [(x1, y1), (x0, y1)], fill=rgba(accent, fill_alpha))
    img.alpha_composite(ov)
    d.line(pts, fill=accent, width=5, joint="curve")
    for p in pts[::3] + [pts[-1]]:
        d.ellipse([p[0]-8, p[1]-8, p[0]+8, p[1]+8], fill=accent, outline=(255,255,255), width=3)
    return pts

def chart_donut(d, cx, cy, r, parts, track, centre_top, centre_bot, fg, muted):
    d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=track, width=int(r*0.34))
    start = -90
    for frac, col in parts:
        d.arc([cx-r, cy-r, cx+r, cy+r], start, start+360*frac-4, fill=col, width=int(r*0.34))
        start += 360*frac
    txt(d, (cx, cy-28), centre_top, int(r*0.42), "Bold", fg, anchor="mm")
    txt(d, (cx, cy+int(r*0.34)), centre_bot, 21, "Regular", muted, anchor="mm")

def spark(d, box, accent, vals=(.3,.5,.4,.7,.6,.9)):
    x0, y0, x1, y1 = box
    pts = [(x0+(x1-x0)*i/(len(vals)-1), y1-(y1-y0)*v) for i, v in enumerate(vals)]
    d.line(pts, fill=accent, width=4, joint="curve")
    d.ellipse([pts[-1][0]-6, pts[-1][1]-6, pts[-1][0]+6, pts[-1][1]+6], fill=accent)

# ---------- themes ----------
THEMES = {
 "violet": dict(bg1=hx("0B0B18"), bg2=hx("1B1436"), panel=hx("15152A"), card=hx("1E1E38"),
   line=hx("2E2E52"), fg=hx("F4F3FF"), muted=hx("9A97C4"), accent=hx("7C5CFF"),
   accent2=hx("2DD4BF"), warn=hx("FBBF24"), danger=hx("FB7185"), dark=True),
 "light": dict(bg1=hx("EEF0FF"), bg2=hx("F8F7FF"), panel=(255,255,255), card=(255,255,255),
   line=hx("E2E0F2"), fg=hx("17142E"), muted=hx("6B6890"), accent=hx("6D4AFF"),
   accent2=hx("0D9488"), warn=hx("D97706"), danger=hx("E11D48"), dark=False),
 "teal": dict(bg1=hx("04161A"), bg2=hx("0A2E33"), panel=hx("0A2228"), card=hx("0F2F36"),
   line=hx("1C4750"), fg=hx("ECFEFF"), muted=hx("8FB8BE"), accent=hx("2DD4BF"),
   accent2=hx("38BDF8"), warn=hx("FBBF24"), danger=hx("FB7185"), dark=True),
 "amber": dict(bg1=hx("1A1206"), bg2=hx("33200A"), panel=hx("241A0D"), card=hx("2E2112"),
   line=hx("4A371C"), fg=hx("FFF7E8"), muted=hx("C4A97E"), accent=hx("F59E0B"),
   accent2=hx("FB7185"), warn=hx("FBBF24"), danger=hx("F87171"), dark=True),
 "mono": dict(bg1=hx("0A0A0A"), bg2=hx("1C1C1C"), panel=hx("141414"), card=hx("1F1F1F"),
   line=hx("333333"), fg=(250,250,250), muted=hx("A3A3A3"), accent=(250,250,250),
   accent2=hx("A3A3A3"), warn=hx("E5E5E5"), danger=hx("D4D4D4"), dark=True),
}

def base(th, orbs=True):
    img = gradient(1920, 1080, th["bg1"], th["bg2"])
    if orbs:
        img = glow(img, [(1620, 90, 420, th["accent"], 70 if th["dark"] else 42),
                         (180, 1010, 380, th["accent2"], 46 if th["dark"] else 30)])
    return img

def sidebar(d, th, box, active=0):
    x0, y0, x1, y1 = box
    rr(d, box, 28, fill=th["panel"], outline=th["line"], width=1)
    logo(d, x0+34, y0+34, 46, th["accent"], fg=th["bg1"] if th["accent"]==(250,250,250) else (255,255,255))
    txt(d, (x0+94, y0+40), "Nimbus", 30, "Bold", th["fg"])
    txt(d, (x0+95, y0+76), "workspace", 20, "Regular", th["muted"])
    items = ["Overview", "Projects", "Tasks", "Reports", "Automations", "Team", "Settings"]
    y = y0 + 150
    for i, it in enumerate(items):
        if i == active:
            rr(d, [x0+22, y, x1-22, y+58], 15, fill=mix(th["accent"], th["panel"], 0.82) if th["dark"] else mix(th["accent"], (255,255,255), 0.88))
            d.ellipse([x0+44, y+23, x0+56, y+35], fill=th["accent"])
            txt(d, (x0+72, y+29), it, 25, "SemiBold", th["fg"], anchor="lm")
        else:
            d.ellipse([x0+44, y+23, x0+56, y+35], fill=th["line"])
            txt(d, (x0+72, y+29), it, 25, "Regular", th["muted"], anchor="lm")
        y += 70
    # usage card
    cy = y1 - 196
    rr(d, [x0+24, cy, x1-24, y1-28], 20, fill=th["card"], outline=th["line"], width=1)
    txt(d, (x0+48, cy+26), "Usage", 22, "SemiBold", th["fg"])
    txt(d, (x0+48, cy+58), "68% of plan", 20, "Regular", th["muted"])
    rr(d, [x0+48, cy+102, x1-48, cy+116], 7, fill=th["line"])
    rr(d, [x0+48, cy+102, x0+48+(x1-x0-96)*0.68, cy+116], 7, fill=th["accent"])

def topbar(d, th, x0, x1, y, title, sub):
    txt(d, (x0, y), title, 44, "Bold", th["fg"])
    txt(d, (x0+2, y+58), sub, 24, "Regular", th["muted"])
    # search
    sx = x1 - 560
    rr(d, [sx, y+2, sx+330, y+62], 16, fill=th["panel"], outline=th["line"], width=1)
    d.ellipse([sx+22, y+20, sx+44, y+42], outline=th["muted"], width=3)
    d.line([(sx+40, y+38), (sx+52, y+50)], fill=th["muted"], width=3)
    txt(d, (sx+66, y+32), "Search…", 23, "Regular", th["muted"], anchor="lm")
    button(d, sx+352, y+2, "New project", th["accent"],
           th["bg1"] if th["accent"]==(250,250,250) else (255,255,255), sz=23, h=60, pad=26)

def stat_card(img, d, th, box, label, value, delta, up=True):
    shadow(img, box, 24, 24, 70 if th["dark"] else 46, 10)
    rr(d, box, 24, fill=th["card"], outline=th["line"], width=1)
    x0, y0, x1, y1 = box
    txt(d, (x0+30, y0+26), label, 22, "Medium", th["muted"])
    txt(d, (x0+30, y0+58), value, 46, "Bold", th["fg"])
    pill(d, x0+30, y1-62, delta, mix(th["accent2"], th["card"], 0.82), th["accent2"] if th["dark"] else mix(th["accent2"], (0,0,0), .15), sz=20, h=40, pad=16)
    spark(d, [x1-150, y1-74, x1-30, y1-24], th["accent"])

def save(img, folder, name, grain_amt=5):
    # No grain: even sigma=0.6 noise made each 1080p PNG ~1 MB (25 MB kit).
    # Flat UI + soft gradients compress to a few hundred KB per frame.
    path = os.path.join(folder, name)
    img.convert("RGBA").save(path, compress_level=6)
    print(f"{name:52s} {img.size[0]}x{img.size[1]}  {os.path.getsize(path)//1024} KB")
    return path

# ================= UI KIT =================
def dashboard(theme_name, name, title="Overview", sub="Everything your team shipped this week.", active=0, variant="main"):
    th = THEMES[theme_name]; img = base(th); d = ImageDraw.Draw(img)
    sidebar(d, th, [56, 56, 356, 1024], active)
    topbar(d, th, 404, 1864, 70, title, sub)
    stats = [("Active projects", "128", "+12.4%"), ("Tasks done", "3,482", "+8.1%"),
             ("Focus hours", "946 h", "+21.0%"), ("On-time rate", "97.2%", "+1.8%")]
    for i, (l, v, dl) in enumerate(stats):
        x = 404 + i*372
        stat_card(img, d, th, [x, 208, x+340, 400], l, v, dl)
    d = ImageDraw.Draw(img)
    # main chart card
    shadow(img, [404, 436, 1308, 1024], 26, 30, 80 if th["dark"] else 50, 12)
    rr(d, [404, 436, 1308, 1024], 26, fill=th["card"], outline=th["line"], width=1)
    txt(d, (448, 472), "Throughput", 29, "SemiBold", th["fg"])
    txt(d, (448, 512), "Completed work per week", 22, "Regular", th["muted"])
    pill(d, 1080, 468, "Last 10 weeks", th["panel"], th["muted"], dot=th["accent"], sz=21, h=44)
    if variant == "bars":
        chart_bars(d, [470, 610, 1240, 930], th["accent"], th["muted"], th["line"])
    else:
        chart_line(img, d, [470, 610, 1240, 930], th["accent"], th["muted"], th["line"])
        d = ImageDraw.Draw(img)
    # right column: donut + activity
    shadow(img, [1340, 436, 1864, 1024], 26, 30, 80 if th["dark"] else 50, 12)
    rr(d, [1340, 436, 1864, 1024], 26, fill=th["card"], outline=th["line"], width=1)
    txt(d, (1384, 472), "Work mix", 29, "SemiBold", th["fg"])
    chart_donut(d, 1602, 668, 118, [(0.46, th["accent"]), (0.32, th["accent2"]), (0.22, th["warn"])],
                th["line"], "128", "projects", th["fg"], th["muted"])
    rows = [("Design", "46%", th["accent"]), ("Build", "32%", th["accent2"]), ("Review", "22%", th["warn"])]
    y = 830
    for lab, val, col in rows:
        d.ellipse([1396, y+8, 1414, y+26], fill=col)
        txt(d, (1432, y), lab, 24, "Regular", th["fg"])
        txt(d, (1812, y), val, 24, "SemiBold", th["fg"], anchor="ra"); y += 52
    save(img, UI, name)

dashboard("violet", "01-dashboard-dark-violet.png")
dashboard("light",  "02-dashboard-light.png")
dashboard("teal",   "03-dashboard-midnight-teal.png", "Reports", "Live signals across every workspace.", active=3, variant="bars")
dashboard("amber",  "04-dashboard-warm-amber.png", "Projects", "Roadmaps, owners and deadlines in one place.", active=1)
dashboard("mono",   "05-dashboard-mono.png", "Overview", "Black, white, and nothing in the way.", active=0, variant="bars")

# 06 analytics — big chart, KPI strip
def analytics():
    th = THEMES["violet"]; img = base(th); d = ImageDraw.Draw(img)
    sidebar(d, th, [56, 56, 356, 1024], 3)
    topbar(d, th, 404, 1864, 70, "Analytics", "One chart. No spreadsheet archaeology.")
    shadow(img, [404, 208, 1864, 760], 26, 30, 80, 12); d = ImageDraw.Draw(img)
    rr(d, [404, 208, 1864, 760], 26, fill=th["card"], outline=th["line"], width=1)
    txt(d, (448, 244), "Weekly active teams", 30, "SemiBold", th["fg"])
    txt(d, (448, 284), "Fictional demo data", 22, "Regular", th["muted"])
    pill(d, 1500, 240, "+38% vs last quarter", mix(th["accent2"], th["card"], .8), th["accent2"], dot=th["accent2"], sz=22, h=48)
    pts = chart_line(img, d, [480, 380, 1790, 680], th["accent"], th["muted"], th["line"],
                     vals=(.22,.3,.28,.42,.5,.47,.62,.7,.66,.8,.88,.96))
    d = ImageDraw.Draw(img)
    # annotation callout on last point
    px, py = pts[-1]
    rr(d, [px-300, py-128, px-24, py-44], 16, fill=th["fg"])
    txt(d, (px-162, py-86), "Peak: 12,480 teams", 24, "SemiBold", th["bg1"], anchor="mm")
    d.line([(px-60, py-44), (px-8, py-10)], fill=th["fg"], width=3)
    for i, (l, v) in enumerate([("Retention", "84%"), ("Median session", "18 min"), ("Exports", "9,204"), ("Churn risk", "Low")]):
        x = 404 + i*372
        stat_card(img, ImageDraw.Draw(img), th, [x, 792, x+340, 984], l, v, "+4.2%")
    save(img, UI, "06-dashboard-analytics.png")
analytics()

# 07 kanban
def kanban():
    th = THEMES["light"]; img = base(th); d = ImageDraw.Draw(img)
    sidebar(d, th, [56, 56, 356, 1024], 2)
    topbar(d, th, 404, 1864, 70, "Board", "Drag it. Drop it. Done.")
    cols = [("To do", th["muted"], [("Draft launch notes","Design"),("Audit empty states","Product"),("Plan onboarding tour","Growth")]),
            ("In progress", th["accent"], [("Ship command palette","Build"),("Tune chart colours","Design"),("Write help centre","Docs")]),
            ("In review", th["warn"], [("Pricing page copy","Marketing"),("Mobile nav polish","Build")]),
            ("Done", th["accent2"], [("SSO setup guide","Docs"),("Keyboard shortcuts","Build"),("Dark mode pass","Design")])]
    for ci, (name, col, cards) in enumerate(cols):
        x = 404 + ci*372
        pill(d, x, 208, f"{name}  ·  {len(cards)}", (255,255,255), th["fg"], dot=col, sz=22, h=48, outline=th["line"])
        y = 288
        for title, tag in cards:
            shadow(img, [x, y, x+340, y+196], 22, 22, 42, 8); d = ImageDraw.Draw(img)
            rr(d, [x, y, x+340, y+196], 22, fill=(255,255,255), outline=th["line"], width=1)
            rr(d, [x+26, y+26, x+26+int(tw(d,tag,19,"SemiBold"))+32, y+64], 19, fill=mix(col,(255,255,255),.85))
            txt(d, (x+42, y+45), tag, 19, "SemiBold", mix(col,(0,0,0),.25), anchor="lm")
            txt(d, (x+26, y+84), title, 27, "SemiBold", th["fg"])
            avatar(d, x+26, y+138, 19, chr(65+ci)+chr(75+ci), mix(th["accent"], col, .5))
            txt(d, (x+306, y+156), "Fri", 20, "Regular", th["muted"], anchor="rm")
            y += 224
    save(img, UI, "07-dashboard-kanban-light.png")
kanban()

# 08 inbox / list-detail
def inbox():
    th = THEMES["teal"]; img = base(th); d = ImageDraw.Draw(img)
    sidebar(d, th, [56, 56, 356, 1024], 1)
    topbar(d, th, 404, 1864, 70, "Inbox", "Approvals without the reply-all thread.")
    shadow(img, [404, 208, 1010, 1024], 26, 30, 80, 12); d = ImageDraw.Draw(img)
    rr(d, [404, 208, 1010, 1024], 26, fill=th["card"], outline=th["line"], width=1)
    items = [("AR","Ari approved the brief","2 min",True),("JM","Jules mentioned you","18 min",True),
             ("KT","Kai uploaded a file","1 h",False),("NP","Nora changed a deadline","3 h",False),
             ("SL","Sam requested review","Yesterday",False),("RB","Rin closed 4 tasks","Yesterday",False)]
    y = 244
    for ini, t, when, unread in items:
        if unread: rr(d, [432, y-8, 982, y+104], 18, fill=mix(th["accent"], th["card"], .86))
        avatar(d, 456, y+14, 27, ini, th["accent"] if unread else th["line"],
               (255,255,255) if unread else th["muted"])
        txt(d, (532, y+16), t, 25, "SemiBold" if unread else "Regular", th["fg"])
        txt(d, (532, y+54), when, 21, "Regular", th["muted"])
        if unread: d.ellipse([940, y+34, 958, y+52], fill=th["accent"])
        y += 128
    shadow(img, [1042, 208, 1864, 1024], 26, 30, 80, 12); d = ImageDraw.Draw(img)
    rr(d, [1042, 208, 1864, 1024], 26, fill=th["card"], outline=th["line"], width=1)
    avatar(d, 1100, 262, 34, "AR", th["accent"])
    txt(d, (1196, 268), "Ari approved the brief", 32, "SemiBold", th["fg"])
    txt(d, (1196, 312), "Launch plan · 2 min ago", 23, "Regular", th["muted"])
    for i, wfrac in enumerate([.92,.98,.74,.9,.55]):
        rr(d, [1100, 410+i*54, 1100+706*wfrac, 410+i*54+22], 11, fill=th["line"])
    pill(d, 1100, 730, "Approved", mix(th["accent2"], th["card"], .8), th["accent2"], dot=th["accent2"], sz=23, h=50)
    button(d, 1100, 830, "Open project", th["accent"], (255,255,255), arrow=True)
    button(d, 1406, 830, "Reply", th["panel"], th["fg"], outline=th["line"])
    save(img, UI, "08-dashboard-inbox-teal.png")
inbox()

# ---------- element sheets ----------
def sheet(theme, name, title, sub, draw_fn):
    th = THEMES[theme]; img = base(th); d = ImageDraw.Draw(img)
    sheet_label(d, title, sub, th["fg"], th["muted"], th["accent"])
    draw_fn(img, d, th); save(img, UI, name)

def stat_sheet(img, d, th):
    data = [("Revenue (demo)", "$48.2k", "+12.4%"), ("Active users", "12,480", "+8.1%"),
            ("Conversion", "4.9%", "+0.6%"), ("Avg. response", "1.8 h", "-22%"),
            ("Projects", "128", "+12"), ("Tasks done", "3,482", "+8.1%"),
            ("Uptime", "99.99%", "stable"), ("NPS (demo)", "62", "+5")]
    for i, (l, v, dl) in enumerate(data):
        x = 72 + (i % 4)*452; y = 330 + (i//4)*330
        stat_card(img, ImageDraw.Draw(img), th, [x, y, x+420, y+280], l, v, dl)
sheet("violet", "09-cards-stat-sheet.png", "Stat cards", "KPI cards with delta pill + sparkline. Drop-in motion planes.", stat_sheet)

def feature_sheet(img, d, th):
    feats = [("Automations", "Rules that clear\nthe busywork.", th["accent"]),
             ("Reports", "Answers in one\nchart, not ten tabs.", th["accent2"]),
             ("Permissions", "The right people\nsee the right things.", th["warn"]),
             ("Integrations", "Plays nicely with\nthe tools you keep.", th["danger"]),
             ("Search", "Every file, task\nand comment. Instant.", th["accent2"]),
             ("Audit log", "Who changed what,\nand when. Always.", th["accent"])]
    for i, (t, body, col) in enumerate(feats):
        x = 72 + (i % 3)*604; y = 330 + (i//3)*348
        shadow(img, [x, y, x+572, y+316], 28, 28, 80, 12); d = ImageDraw.Draw(img)
        rr(d, [x, y, x+572, y+316], 28, fill=th["card"], outline=th["line"], width=1)
        rr(d, [x+36, y+36, x+112, y+112], 22, fill=mix(col, th["card"], .78))
        d.ellipse([x+58, y+58, x+90, y+90], fill=col)
        txt(d, (x+36, y+142), t, 36, "Bold", th["fg"])
        txt(d, (x+36, y+196), body, 27, "Regular", th["muted"], spacing=10)
sheet("violet", "10-cards-feature-sheet.png", "Feature cards", "Icon tile, title, two-line proof. Six-up grid.", feature_sheet)

def pills_sheet(img, d, th):
    groups = [("Status", [("Live", th["accent2"]), ("In progress", th["accent"]), ("In review", th["warn"]),
                          ("Blocked", th["danger"]), ("Draft", th["muted"]), ("Archived", th["muted"])]),
              ("Priority", [("Urgent", th["danger"]), ("High", th["warn"]), ("Normal", th["accent"]), ("Low", th["muted"])]),
              ("Tags", [("Design", th["accent"]), ("Build", th["accent2"]), ("Docs", th["warn"]),
                        ("Growth", th["danger"]), ("Research", th["accent"]), ("Support", th["accent2"])])]
    y = 322
    for gname, items in groups:
        txt(d, (72, y), gname.upper(), 22, "Bold", th["muted"]); y += 56
        x = 72
        for lab, col in items:
            w = pill(d, x, y, lab, mix(col, th["card"], .82), col if th["dark"] else mix(col,(0,0,0),.2), dot=col, sz=26, h=58, pad=24)
            x += w + 24
        y += 132
    # solid row
    txt(d, (72, y), "SOLID", 22, "Bold", th["muted"]); y += 56; x = 72
    for lab, col in [("New", th["accent"]), ("Pro", th["warn"]), ("Beta", th["accent2"]), ("-20%", th["danger"])]:
        x += pill(d, x, y, lab, col, (255,255,255), sz=26, h=58, pad=28) + 24
sheet("light", "11-pills-badges-sheet.png", "Pills & badges", "Status, priority and tag pills — soft and solid.", pills_sheet)

def buttons_sheet(img, d, th):
    rows = [("Primary", th["accent"], (255,255,255), None), ("Secondary", th["card"], th["fg"], th["line"]),
            ("Success", th["accent2"], (255,255,255), None), ("Danger", th["danger"], (255,255,255), None),
            ("Ghost", th["bg2"], th["muted"], th["line"])]
    y = 360
    for lab, bg, fg, ol in rows:
        txt(d, (72, y+14), lab, 26, "Medium", th["muted"])
        button(d, 340, y, "Get started", bg, fg, outline=ol, arrow=True, h=68, sz=27)
        button(d, 760, y, "Save changes", bg, fg, outline=ol, h=68, sz=27)
        button(d, 1160, y+8, "Small", bg, fg, outline=ol, h=52, sz=23, pad=26)
        y += 118
sheet("violet", "13-buttons-sheet.png", "Buttons", "Primary, secondary, success, danger, ghost — with arrow state.", buttons_sheet)

# chart sheets (standalone large)
def chart_sheet(name, kind):
    th = THEMES["violet"]; img = base(th); d = ImageDraw.Draw(img)
    titles = {"bar": ("Bar chart", "Weekly throughput, peak highlighted."),
              "line": ("Line chart", "Growth curve with area fill and end-point."),
              "donut": ("Donut chart", "Work mix with legend."),
              "stacked": ("Stacked area", "Three series, one story.")}
    sheet_label(d, *titles[kind], th["fg"], th["muted"], th["accent"])
    shadow(img, [72, 320, 1848, 1008], 30, 34, 90, 14); d = ImageDraw.Draw(img)
    rr(d, [72, 320, 1848, 1008], 30, fill=th["card"], outline=th["line"], width=1)
    if kind == "bar":
        chart_bars(d, [180, 430, 1740, 900], th["accent"], th["muted"], th["line"],
                   vals=(.38,.52,.46,.66,.58,.8,.72,.94), labels=("W1","W2","W3","W4","W5","W6","W7","W8"))
    elif kind == "line":
        chart_line(img, d, [180, 440, 1740, 900], th["accent"], th["muted"], th["line"],
                   vals=(.18,.26,.24,.38,.46,.44,.58,.66,.72,.84,.92))
    elif kind == "donut":
        chart_donut(d, 640, 664, 230, [(0.46, th["accent"]), (0.32, th["accent2"]), (0.22, th["warn"])],
                    th["line"], "128", "projects", th["fg"], th["muted"])
        y = 500
        for lab, val, col in [("Design","46%",th["accent"]),("Build","32%",th["accent2"]),("Review","22%",th["warn"])]:
            d.ellipse([1060, y+10, 1086, y+36], fill=col)
            txt(d, (1112, y), lab, 36, "Regular", th["fg"])
            txt(d, (1620, y), val, 36, "Bold", th["fg"], anchor="ra"); y += 110
    else:
        series = [(th["accent"], (.2,.3,.34,.44,.52,.6,.72)), (th["accent2"], (.14,.2,.26,.3,.38,.44,.5)),
                  (th["warn"], (.08,.12,.16,.2,.24,.28,.34))]
        x0, y0, x1, y1 = 180, 440, 1740, 900
        for i in range(5):
            gy = y1-(y1-y0)*i/4; d.line([(x0,gy),(x1,gy)], fill=th["line"], width=1)
        for col, vals in series:
            pts = [(x0+(x1-x0)*i/(len(vals)-1), y1-(y1-y0)*v) for i, v in enumerate(vals)]
            ov = Image.new("RGBA", img.size, (0,0,0,0)); od = ImageDraw.Draw(ov)
            od.polygon(pts+[(x1,y1),(x0,y1)], fill=rgba(col, 90)); img.alpha_composite(ov)
            d = ImageDraw.Draw(img); d.line(pts, fill=col, width=5, joint="curve")
    save(img, UI, name)
chart_sheet("15-chart-bar.png", "bar"); chart_sheet("16-chart-line.png", "line")
chart_sheet("17-chart-donut.png", "donut"); chart_sheet("18-chart-stacked-area.png", "stacked")

# glass panels
def glass(theme, name):
    th = THEMES[theme]
    img = gradient(1920, 1080, hx("312E81") if th["dark"] else hx("C7D2FE"),
                   hx("0F766E") if th["dark"] else hx("FBCFE8"))
    img = glow(img, [(420, 240, 460, hx("7C5CFF"), 120), (1560, 860, 480, hx("2DD4BF"), 110),
                     (1620, 160, 340, hx("FB7185"), 90)])
    # backdrop shapes so blur/translucency reads
    d = ImageDraw.Draw(img)
    for (x, y, r, c) in [(300,760,150,hx("FBBF24")),(1660,300,110,hx("38BDF8")),(960,120,80,hx("FB7185"))]:
        d.ellipse([x-r,y-r,x+r,y+r], fill=rgba(c,200))
    img = img.filter(ImageFilter.GaussianBlur(2)); d = ImageDraw.Draw(img)
    sheet_label(d, "Glass panels", "Frosted cards over colour — for depth planes and overlays.",
                (255,255,255) if th["dark"] else hx("17142E"),
                (230,230,255) if th["dark"] else hx("4B4870"), hx("7C5CFF"))
    panels = [(72, 340, 880, 700, "Overview", "128 active projects"),
              (960, 340, 1848, 700, "Throughput", "+38% this quarter"),
              (72, 740, 1240, 1008, "Team online", "24 of 31 members"),
              (1320, 740, 1848, 1008, "Status", "All systems live")]
    for x0, y0, x1, y1, t, s in panels:
        crop = img.crop((x0, y0, x1, y1)).filter(ImageFilter.GaussianBlur(18))
        tint = Image.new("RGBA", crop.size, (255,255,255, 46 if th["dark"] else 96))
        crop.alpha_composite(tint)
        mask = Image.new("L", crop.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0,0,crop.size[0]-1,crop.size[1]-1], radius=30, fill=255)
        img.paste(crop, (x0, y0), mask); d = ImageDraw.Draw(img)
        rr(d, [x0,y0,x1,y1], 30, outline=(255,255,255,120), width=2)
        fg = (255,255,255) if th["dark"] else hx("17142E")
        txt(d, (x0+44, y0+40), t, 38, "Bold", fg)
        txt(d, (x0+44, y0+96), s, 28, "Regular", fg)
        pill(d, x0+44, y1-92, "Live", (255,255,255,60), fg, dot=hx("2DD4BF"), sz=22, h=48)
    save(img, UI, name)
glass("violet", "19-glass-panels-dark.png"); glass("light", "20-glass-panels-light.png")

# browser frames
def browser(theme, name, url="nimbus.example/app"):
    th = THEMES[theme]; img = base(th); d = ImageDraw.Draw(img)
    shadow(img, [160, 110, 1760, 970], 34, 44, 120, 20); d = ImageDraw.Draw(img)
    rr(d, [160, 110, 1760, 970], 34, fill=th["panel"], outline=th["line"], width=1)
    for i, c in enumerate([hx("FB7185"), hx("FBBF24"), hx("34D399")]):
        d.ellipse([204+i*44, 146, 230+i*44, 172], fill=c)
    rr(d, [560, 138, 1360, 186], 24, fill=th["card"], outline=th["line"], width=1)
    d.ellipse([592, 152, 610, 170], outline=th["muted"], width=3)
    txt(d, (626, 162), url, 23, "Regular", th["muted"], anchor="lm")
    d.line([(160, 214), (1760, 214)], fill=th["line"], width=1)
    # mini dashboard inside
    logo(d, 240, 262, 48, th["accent"]); txt(d, (304, 268), "Nimbus", 32, "Bold", th["fg"])
    pill(d, 1420, 262, "Live demo", mix(th["accent2"], th["panel"], .82), th["accent2"], dot=th["accent2"], sz=22, h=48)
    txt(d, (240, 356), "Ship the work,\nnot the status update.", 62, "Bold", th["fg"], spacing=10)
    button(d, 240, 560, "Start free", th["accent"], (255,255,255), arrow=True, h=68, sz=27)
    button(d, 540, 560, "Watch tour", th["card"], th["fg"], outline=th["line"], h=68, sz=27)
    for i, (l, v) in enumerate([("Projects","128"),("Tasks done","3,482"),("On-time","97.2%")]):
        x = 240 + i*500
        rr(d, [x, 700, x+460, 900], 24, fill=th["card"], outline=th["line"], width=1)
        txt(d, (x+34, 736), l, 24, "Medium", th["muted"]); txt(d, (x+34, 776), v, 52, "Bold", th["fg"])
    save(img, UI, name)
browser("violet", "21-browser-frame-dark.png"); browser("light", "22-browser-frame-light.png")

# phone sheet
def phones():
    th = THEMES["violet"]; img = base(th); d = ImageDraw.Draw(img)
    sheet_label(d, "Phone frames", "Mobile app screens — home, tasks, stats.", th["fg"], th["muted"], th["accent"])
    screens = [("Home", "Good morning", [("128","Projects"),("97%","On-time")]),
               ("Tasks", "Today · 6 left", [("6","Due today"),("42","Done")]),
               ("Stats", "This week", [("+38%","Throughput"),("946 h","Focus")])]
    for i, (t, s, stats) in enumerate(screens):
        x = 300 + i*520; y = 330; w, h = 400, 660
        shadow(img, [x, y, x+w, y+h], 56, 36, 120, 18); d = ImageDraw.Draw(img)
        rr(d, [x, y, x+w, y+h], 56, fill=th["panel"], outline=th["line"], width=2)
        rr(d, [x+140, y+22, x+260, y+52], 15, fill=(0,0,0))
        logo(d, x+36, y+84, 44, th["accent"]); txt(d, (x+94, y+90), t, 30, "Bold", th["fg"])
        txt(d, (x+36, y+156), s, 26, "Regular", th["muted"])
        for j, (v, l) in enumerate(stats):
            cy = y + 224 + j*168
            rr(d, [x+36, cy, x+w-36, cy+140], 24, fill=th["card"], outline=th["line"], width=1)
            txt(d, (x+64, cy+26), v, 46, "Bold", th["fg"]); txt(d, (x+64, cy+88), l, 23, "Regular", th["muted"])
        button(d, x+36, y+h-104, "Open", th["accent"], (255,255,255), h=64, sz=26, pad=120)
    save(img, UI, "24-phone-frames-sheet.png")
phones()

# toasts sheet
def toast_card(img, d, th, box, title, body, col, icon="check"):
    shadow(img, box, 24, 28, 90, 12); d = ImageDraw.Draw(img)
    rr(d, box, 24, fill=th["card"], outline=th["line"], width=1)
    x0, y0, x1, y1 = box
    d.ellipse([x0+32, y0+36, x0+96, y0+100], fill=mix(col, th["card"], .78))
    if icon == "check": check(d, x0+64, y0+68, 34, col, 8)
    elif icon == "bang":
        txt(d, (x0+64, y0+68), "!", 40, "Bold", col, anchor="mm")
    else:
        d.ellipse([x0+52, y0+56, x0+76, y0+80], fill=col)
    txt(d, (x0+124, y0+34), title, 30, "SemiBold", th["fg"])
    txt(d, (x0+124, y0+78), body, 24, "Regular", th["muted"])
    txt(d, (x1-36, y0+40), "×", 34, "Regular", th["muted"], anchor="ma")

def toasts():
    th = THEMES["violet"]; img = base(th); d = ImageDraw.Draw(img)
    sheet_label(d, "Notification toasts", "Success, info, warning, error — stack-ready.", th["fg"], th["muted"], th["accent"])
    items = [("Project shipped", "Launch plan is now live for the team.", th["accent2"], "check"),
             ("New comment", "Jules mentioned you in Roadmap.", th["accent"], "dot"),
             ("Deadline moved", "Review now lands on Friday, 4 pm.", th["warn"], "bang"),
             ("Sync failed", "Check your connection and retry.", th["danger"], "bang")]
    y = 340
    for t, b, c, ic in items:
        toast_card(img, ImageDraw.Draw(img), th, [360, y, 1560, y+144], t, b, c, ic); y += 176
    save(img, UI, "26-notification-toasts-sheet.png")
toasts()

# pricing
def pricing(theme, name):
    th = THEMES[theme]; img = base(th); d = ImageDraw.Draw(img)
    txt(d, (960, 84), "Simple pricing", 64, "Bold", th["fg"], anchor="ma")
    txt(d, (960, 168), "Start free. Upgrade when the team does. (Fictional prices.)", 28, "Regular", th["muted"], anchor="ma")
    plans = [("Starter", "$0", "For trying things out", ["3 projects", "Basic reports", "Community support"], False),
             ("Pro", "$12", "For growing teams", ["Unlimited projects", "Automations", "Advanced reports", "Priority support"], True),
             ("Studio", "$29", "For serious operations", ["Everything in Pro", "SSO & audit log", "Dedicated support"], False)]
    for i, (pname, price, sub, feats, hot) in enumerate(plans):
        x = 210 + i*540; y = 300 if hot else 348; h = 700 if hot else 604
        shadow(img, [x, y, x+480, y+h], 32, 40, 110 if th["dark"] else 60, 18); d = ImageDraw.Draw(img)
        rr(d, [x, y, x+480, y+h], 32, fill=mix(th["accent"], th["card"], .80) if hot else th["card"],
           outline=th["accent"] if hot else th["line"], width=3 if hot else 1)
        if hot: pill(d, x+150, y-26, "Most popular", th["accent"], (255,255,255), sz=23, h=52, pad=28)
        txt(d, (x+48, y+52), pname, 34, "Bold", th["fg"])
        txt(d, (x+48, y+104), sub, 24, "Regular", th["muted"])
        txt(d, (x+48, y+168), price, 76, "Bold", th["fg"])
        txt(d, (x+48+tw(d, price, 76, "Bold")+12, y+216), "/ user / mo", 24, "Regular", th["muted"])
        fy = y + 300
        for f in feats:
            check(d, x+66, fy+16, 26, th["accent2"], 6)
            txt(d, (x+100, fy), f, 27, "Regular", th["fg"]); fy += 58
        button(d, x+48, y+h-108, "Choose " + pname, th["accent"] if hot else th["panel"],
               (255,255,255) if hot else th["fg"], outline=None if hot else th["line"], h=68, sz=27, pad=110)
    save(img, UI, name)
pricing("violet", "28-pricing-cards-dark.png"); pricing("light", "29-pricing-cards-light.png")

# command palette modal
def palette():
    th = THEMES["violet"]; img = base(th)
    # dimmed dashboard hint behind
    d = ImageDraw.Draw(img)
    for i in range(4):
        rr(d, [140+i*430, 760, 140+i*430+380, 980], 26, fill=rgba(th["card"], 150), outline=rgba(th["line"],160), width=1)
    ov = Image.new("RGBA", img.size, (0,0,0,90)); img.alpha_composite(ov); d = ImageDraw.Draw(img)
    shadow(img, [460, 150, 1460, 860], 32, 50, 160, 24); d = ImageDraw.Draw(img)
    rr(d, [460, 150, 1460, 860], 32, fill=th["panel"], outline=th["line"], width=1)
    d.ellipse([516, 196, 548, 228], outline=th["muted"], width=4)
    d.line([(542, 222), (560, 240)], fill=th["muted"], width=4)
    txt(d, (584, 212), "Search projects, tasks, people…", 31, "Regular", th["muted"], anchor="lm")
    pill(d, 1340, 188, "ESC", th["card"], th["muted"], sz=20, h=44, pad=18, outline=th["line"])
    d.line([(460, 272), (1460, 272)], fill=th["line"], width=1)
    rows = [("Open Launch plan", "Project", True), ("Create new task", "Action", False),
            ("Invite teammate", "Action", False), ("Go to Reports", "Page", False),
            ("Toggle dark mode", "Setting", False)]
    y = 306
    for lab, kind, sel in rows:
        if sel: rr(d, [492, y, 1428, y+88], 18, fill=mix(th["accent"], th["panel"], .8))
        d.ellipse([532, y+28, 564, y+60], fill=th["accent"] if sel else th["line"])
        txt(d, (592, y+44), lab, 30, "SemiBold" if sel else "Regular", th["fg"], anchor="lm")
        txt(d, (1396, y+44), kind, 23, "Regular", th["muted"], anchor="rm"); y += 104
    save(img, UI, "31-modal-command-palette.png")
palette()

# table sheet
def table_sheet():
    th = THEMES["light"]; img = base(th); d = ImageDraw.Draw(img)
    sheet_label(d, "Data table", "Rows, status pills and owners — list-plane material.", th["fg"], th["muted"], th["accent"])
    shadow(img, [72, 320, 1848, 1008], 30, 34, 60, 14); d = ImageDraw.Draw(img)
    rr(d, [72, 320, 1848, 1008], 30, fill=(255,255,255), outline=th["line"], width=1)
    cols = [(120, "PROJECT"), (720, "OWNER"), (1020, "STATUS"), (1360, "DUE"), (1620, "PROGRESS")]
    for x, c in cols: txt(d, (x, 366), c, 21, "Bold", th["muted"])
    d.line([(72, 418), (1848, 418)], fill=th["line"], width=1)
    rows = [("Launch plan","AR","Live",th["accent2"],"Jun 12",.92),("Mobile refresh","JM","In progress",th["accent"],"Jun 20",.64),
            ("Help centre","KT","In review",th["warn"],"Jun 24",.81),("Billing cleanup","NP","Blocked",th["danger"],"Jun 27",.33),
            ("Onboarding tour","SL","In progress",th["accent"],"Jul 03",.48),("Brand refresh","RB","Draft",th["muted"],"Jul 10",.15)]
    y = 452
    for name, ini, status, col, due, prog in rows:
        txt(d, (120, y+8), name, 29, "SemiBold", th["fg"])
        avatar(d, 720, y, 24, ini, mix(th["accent"], col, .45))
        pill(d, 1020, y, status, mix(col, (255,255,255), .86), mix(col,(0,0,0),.2), dot=col, sz=22, h=48)
        txt(d, (1360, y+8), due, 27, "Regular", th["muted"])
        rr(d, [1620, y+18, 1780, y+32], 7, fill=th["line"])
        rr(d, [1620, y+18, 1620+160*prog, y+32], 7, fill=th["accent"])
        y += 92
        if y < 990: d.line([(120, y-18), (1800, y-18)], fill=th["line"], width=1)
    save(img, UI, "32-table-sheet-light.png")
table_sheet()

# ---------- transparent elements (alpha, for compositing) ----------
def transparent(name, size, fn):
    img = Image.new("RGBA", size, (0,0,0,0)); fn(img, ImageDraw.Draw(img))
    save(img, UI, name, grain_amt=0)

th = THEMES["violet"]
def _pills(img, d):
    items = [("Live", th["accent2"]), ("In progress", th["accent"]), ("In review", th["warn"]),
             ("Blocked", th["danger"]), ("New", th["accent"]), ("Pro", th["warn"])]
    x, y = 30, 30
    for i, (lab, col) in enumerate(items):
        if i == 3: x, y = 30, 130
        x += pill(d, x, y, lab, col, (255,255,255), dot=(255,255,255), sz=30, h=68, pad=28) + 26
transparent("12-pills-transparent.png", (1200, 240), _pills)

def _buttons(img, d):
    button(d, 30, 30, "Get started", th["accent"], (255,255,255), arrow=True, h=84, sz=34, pad=44)
    button(d, 480, 30, "Save changes", th["card"], th["fg"], outline=th["line"], h=84, sz=34, pad=44)
    button(d, 30, 150, "Upgrade to Pro", th["accent2"], (255,255,255), h=84, sz=34, pad=44)
transparent("14-buttons-transparent.png", (1100, 270), _buttons)

def _browser_empty(img, d):
    shadow(img, [30, 30, 1570, 870], 34, 36, 110, 16); d = ImageDraw.Draw(img)
    rr(d, [30, 30, 1570, 870], 34, fill=th["panel"], outline=th["line"], width=2)
    for i, c in enumerate([hx("FB7185"), hx("FBBF24"), hx("34D399")]):
        d.ellipse([76+i*46, 70, 104+i*46, 98], fill=c)
    rr(d, [430, 62, 1170, 114], 26, fill=th["card"], outline=th["line"], width=1)
    txt(d, (800, 88), "nimbus.example", 26, "Regular", th["muted"], anchor="mm")
    d.line([(30, 144), (1570, 144)], fill=th["line"], width=1)
    # checker hint of empty viewport
    for gx in range(90, 1520, 72):
        for gy in range(200, 820, 72):
            d.ellipse([gx, gy, gx+8, gy+8], fill=th["line"])
transparent("23-browser-frame-empty-transparent.png", (1600, 920), _browser_empty)

def _phone(img, d):
    shadow(img, [40, 40, 560, 1160], 64, 36, 120, 18); d = ImageDraw.Draw(img)
    rr(d, [40, 40, 560, 1160], 64, fill=th["panel"], outline=th["line"], width=2)
    rr(d, [210, 66, 390, 102], 18, fill=(0,0,0))
    logo(d, 88, 150, 52, th["accent"]); txt(d, (158, 158), "Nimbus", 36, "Bold", th["fg"])
    txt(d, (88, 244), "Good morning.\n6 tasks today.", 40, "Bold", th["fg"], spacing=10)
    for j, (v, l) in enumerate([("128","Active projects"),("97.2%","On-time rate"),("+38%","Throughput")]):
        cy = 420 + j*190
        rr(d, [88, cy, 512, cy+160], 28, fill=th["card"], outline=th["line"], width=1)
        txt(d, (122, cy+30), v, 54, "Bold", th["fg"]); txt(d, (122, cy+102), l, 26, "Regular", th["muted"])
    button(d, 88, 1010, "Open workspace", th["accent"], (255,255,255), h=76, sz=30, pad=80)
transparent("25-phone-single-transparent.png", (600, 1200), _phone)

def _toast(img, d):
    toast_card(img, d, th, [30, 30, 970, 214], "Project shipped",
               "Launch plan is now live for the team.", th["accent2"], "check")
transparent("27-toast-success-transparent.png", (1000, 250), _toast)

def _pricing_single(img, d):
    shadow(img, [40, 60, 640, 860], 36, 40, 130, 20); d = ImageDraw.Draw(img)
    rr(d, [40, 60, 640, 860], 36, fill=mix(th["accent"], th["card"], .80), outline=th["accent"], width=3)
    pill(d, 210, 32, "Most popular", th["accent"], (255,255,255), sz=26, h=56, pad=32)
    txt(d, (96, 140), "Pro", 42, "Bold", th["fg"])
    txt(d, (96, 202), "For growing teams", 28, "Regular", th["muted"])
    txt(d, (96, 272), "$12", 92, "Bold", th["fg"])
    txt(d, (96+tw(d,"$12",92,"Bold")+14, 338), "/ user / mo", 27, "Regular", th["muted"])
    fy = 440
    for f in ["Unlimited projects", "Automations", "Advanced reports", "Priority support"]:
        check(d, 118, fy+18, 30, th["accent2"], 7); txt(d, (156, fy), f, 32, "Regular", th["fg"]); fy += 70
    button(d, 96, 740, "Choose Pro", th["accent"], (255,255,255), h=80, sz=32, pad=140)
transparent("30-pricing-pro-transparent.png", (680, 920), _pricing_single)

def _stat_single(img, d):
    stat_card(img, d, th, [30, 30, 630, 360], "Active projects", "128", "+12.4%")
transparent("33-stat-card-transparent.png", (660, 400), _stat_single)

# ================= EXAMPLE FRAMES =================
def frame_base(theme="violet", label=None):
    th = THEMES[theme]; img = base(th); d = ImageDraw.Draw(img)
    if label:
        pill(d, 64, 56, label.upper(), rgba(th["card"], 220), th["muted"], dot=th["accent"], sz=21, h=48, outline=th["line"])
    return img, th

def mini_card(w, h, title, sub, accent, dark=True):
    th = THEMES["violet"] if dark else THEMES["light"]
    c = Image.new("RGBA", (w, h), (0,0,0,0)); d = ImageDraw.Draw(c)
    rr(d, [2, 2, w-3, h-3], 24, fill=th["card"], outline=th["line"], width=1)
    d.ellipse([28, 28, 44, 44], fill=accent)
    txt(d, (28, 62), title, 30, "SemiBold", th["fg"])
    txt(d, (28, 104), sub, 23, "Regular", th["muted"])
    rr(d, [28, h-46, w-90, h-28], 9, fill=th["line"])
    rr(d, [28, h-46, 28+(w-118)*0.62, h-28], 9, fill=accent)
    return c

# 01 chaos pile
def chaos():
    img, th = frame_base(label="Technique · chaos pile")
    items = [("Inbox (214)", "reply-all again…", th["danger"]), ("v9_final_FINAL", "which one is real?", th["warn"]),
             ("Status update", "due yesterday", th["accent"]), ("Screenshot_88.png", "no context", th["accent2"]),
             ("Meeting notes", "47 pages", th["warn"]), ("TODO??", "owner: ???", th["danger"]),
             ("Old roadmap", "last quarter", th["muted"]), ("Ping! Ping!", "any update?", th["accent"])]
    rng = random.Random(7)
    for i, (t, s, col) in enumerate(items):
        card = mini_card(460, 230, t, s, col).rotate(rng.uniform(-16, 16), expand=True, resample=Image.BICUBIC)
        x = rng.randint(60, 1380); y = rng.randint(150, 700)
        img.alpha_composite(card, (x, y))
    d = ImageDraw.Draw(img)
    rr(d, [400, 886, 1520, 976], 45, fill=rgba(th["bg1"], 215))
    txt(d, (960, 930), "Work, everywhere. Progress, nowhere.", 54, "Bold", th["fg"], anchor="mm")
    save(img, FR, "01-chaos-pile.png")
chaos()

# 02 chaos -> order
def chaos_order():
    img, th = frame_base(label="Technique · chaos to order")
    rng = random.Random(11)
    for i, (t, s) in enumerate([("Inbox (214)",""), ("v9_final",""), ("Ping!",""), ("TODO??","")]):
        card = mini_card(400, 200, t, s or "scattered", th["danger"]).rotate(rng.uniform(-18, 18), expand=True, resample=Image.BICUBIC)
        img.alpha_composite(card, (80+rng.randint(0,260), 220+i*170))
    d = ImageDraw.Draw(img)
    # arrow
    d.line([(760, 540), (1020, 540)], fill=th["accent"], width=10)
    d.polygon([(1020, 505), (1090, 540), (1020, 575)], fill=th["accent"])
    for i, (t, s, col) in enumerate([("Launch plan","On track · Fri",th["accent2"]),
                                     ("Mobile refresh","In progress",th["accent"]),
                                     ("Help centre","In review",th["warn"])]):
        y = 250 + i*220
        shadow(img, [1180, y, 1780, y+180], 24, 28, 90, 12); d = ImageDraw.Draw(img)
        rr(d, [1180, y, 1780, y+180], 24, fill=th["card"], outline=th["line"], width=1)
        d.ellipse([1224, y+42, 1246, y+64], fill=col)
        txt(d, (1266, y+34), t, 34, "SemiBold", th["fg"])
        txt(d, (1266, y+88), s, 26, "Regular", th["muted"])
        check(d, 1710, y+90, 44, th["accent2"], 9)
    txt(d, (960, 972), "Same work. One place. In order.", 50, "Bold", th["fg"], anchor="mm")
    save(img, FR, "02-chaos-to-order.png")
chaos_order()

# 03-05 morph stages
def morph(stage, name):
    img, th = frame_base(label=f"Technique · morph {stage}/3")
    d = ImageDraw.Draw(img)
    cx, cy = 960, 500
    if stage == 1:
        shadow(img, [cx-360, cy-80, cx+360, cy+80], 80, 40, 120, 16); d = ImageDraw.Draw(img)
        rr(d, [cx-360, cy-80, cx+360, cy+80], 80, fill=th["accent"])
        txt(d, (cx, cy), "Syncing workspace…", 46, "SemiBold", (255,255,255), anchor="mm")
        cap = "A pill: the action begins."
    elif stage == 2:
        d.ellipse([cx-170, cy-170, cx+170, cy+170], outline=th["line"], width=34)
        d.arc([cx-170, cy-170, cx+170, cy+170], -90, 150, fill=th["accent"], width=34)
        txt(d, (cx, cy), "72%", 84, "Bold", th["fg"], anchor="mm")
        cap = "The pill contracts into a progress ring."
    else:
        d.ellipse([cx-170, cy-170, cx+170, cy+170], fill=th["accent2"])
        check(d, cx, cy, 190, (255,255,255), 30)
        for ang in range(0, 360, 45):
            x = cx + 270*math.cos(math.radians(ang)); y = cy + 270*math.sin(math.radians(ang))
            d.ellipse([x-10, y-10, x+10, y+10], fill=th["accent"])
        cap = "The ring resolves into a check. Morph, don't cut."
    for i in range(3):
        x = cx - 60 + i*60
        d.ellipse([x-11, 812, x+11, 834], fill=th["accent"] if i == stage-1 else th["line"])
    txt(d, (cx, 920), cap, 44, "SemiBold", th["fg"], anchor="mm")
    save(img, FR, name)
morph(1, "03-morph-01-pill.png"); morph(2, "04-morph-02-ring.png"); morph(3, "05-morph-03-check.png")

# 06 lockup
def lockup():
    img, th = frame_base(label="Technique · logo lockup")
    d = ImageDraw.Draw(img)
    logo(d, 760, 380, 150, th["accent"])
    txt(d, (960, 590), "NIMBUS", 110, "Bold", th["fg"], anchor="ma")
    txt(d, (960, 730), "Work, in order.", 40, "Regular", th["muted"], anchor="ma")
    d.line([(820, 820), (1100, 820)], fill=th["accent"], width=5)
    save(img, FR, "06-lockup.png")
lockup()

# 07 tunnel
def tunnel():
    img, th = frame_base(label="Technique · tunnel / depth")
    d = ImageDraw.Draw(img)
    cx, cy = 960, 540
    for i in range(9, 0, -1):
        w, h = i*210, i*118
        col = mix(th["accent"], th["bg1"], i/11)
        rr(d, [cx-w//2, cy-h//2, cx+w//2, cy+h//2], 36, outline=col, width=5)
    shadow(img, [cx-330, cy-190, cx+330, cy+190], 30, 44, 140, 18); d = ImageDraw.Draw(img)
    rr(d, [cx-330, cy-190, cx+330, cy+190], 30, fill=th["card"], outline=th["accent"], width=2)
    logo(d, cx-52, cy-140, 104, th["accent"])
    txt(d, (cx, cy-6), "One workspace", 52, "Bold", th["fg"], anchor="ma")
    txt(d, (cx, cy+66), "every project inside", 30, "Regular", th["muted"], anchor="ma")
    save(img, FR, "07-tunnel-depth.png")
tunnel()

# 08 orbit
def orbit():
    img, th = frame_base(label="Technique · orbit system")
    d = ImageDraw.Draw(img); cx, cy = 960, 560
    for rx, ry in [(760, 300), (540, 215), (320, 130)]:
        d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], outline=th["line"], width=3)
    logo(d, cx-70, cy-70, 140, th["accent"])
    nodes = [("Tasks", 0.15, 760, 300, th["accent"]), ("Docs", 0.55, 760, 300, th["accent2"]),
             ("Reports", 0.85, 540, 215, th["warn"]), ("Chat", 0.35, 540, 215, th["danger"]),
             ("Files", 0.7, 320, 130, th["accent2"])]
    for lab, t, rx, ry, col in nodes:
        ang = t*2*math.pi
        x, y = cx+rx*math.cos(ang), cy+ry*math.sin(ang)
        shadow(img, [x-110, y-52, x+110, y+52], 52, 26, 100, 10); d = ImageDraw.Draw(img)
        rr(d, [x-110, y-52, x+110, y+52], 52, fill=th["card"], outline=th["line"], width=1)
        d.ellipse([x-82, y-11, x-60, y+11], fill=col)
        txt(d, (x-44, y), lab, 30, "SemiBold", th["fg"], anchor="lm")
    txt(d, (cx, 980), "Everything orbits the work.", 46, "SemiBold", th["fg"], anchor="mm")
    save(img, FR, "08-orbit-system.png")
orbit()

# 09-10 kinetic type
def kinetic(variant, name):
    img, th = frame_base(label="Technique · kinetic type")
    d = ImageDraw.Draw(img)
    if variant == 1:
        txt(d, (140, 250), "Stop", 210, "Bold", th["fg"])
        txt(d, (140, 470), "chasing", 210, "Bold", th["muted"])
        txt(d, (140, 690), "status.", 210, "Bold", th["accent"])
        rr(d, [142, 930, 620, 944], 7, fill=th["accent2"])
    else:
        x = 150
        for w, col in [("Ship", th["fg"]), ("the", th["muted"]), ("work.", th["accent"])]:
            txt(d, (x, 400), w, 190, "Bold", col)
            x += int(tw(d, w, 190, "Bold")) + 56
        txt(d, (156, 680), "Not the status update about the work.", 44, "Regular", th["muted"])
        pill(d, 156, 770, "Nimbus", th["accent"], (255,255,255), sz=28, h=64, pad=34)
    save(img, FR, name)
kinetic(1, "09-kinetic-type-01.png"); kinetic(2, "10-kinetic-type-02.png")

# cursor drawing
def cursor(img, x, y, s=90):
    ov = Image.new("RGBA", img.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
    pts = [(x, y), (x, y+s), (x+s*0.28, y+s*0.72), (x+s*0.45, y+s*1.08),
           (x+s*0.62, y+s*1.0), (x+s*0.45, y+s*0.66), (x+s*0.78, y+s*0.66)]
    d.polygon([(p[0]+8, p[1]+10) for p in pts], fill=(0,0,0,130))
    ov = ov.filter(ImageFilter.GaussianBlur(8)); img.alpha_composite(ov)
    d = ImageDraw.Draw(img)
    d.polygon(pts, fill=(255,255,255), outline=(20,20,40), width=4)

def cursor_click():
    img, th = frame_base(label="Technique · cursor demo")
    d = ImageDraw.Draw(img)
    shadow(img, [460, 300, 1460, 780], 32, 44, 120, 18); d = ImageDraw.Draw(img)
    rr(d, [460, 300, 1460, 780], 32, fill=th["card"], outline=th["line"], width=1)
    txt(d, (540, 370), "Launch plan", 48, "Bold", th["fg"])
    txt(d, (540, 436), "Ready for the whole team.", 30, "Regular", th["muted"])
    button(d, 540, 560, "Publish", th["accent"], (255,255,255), h=92, sz=38, pad=70)
    # click rings at button
    for r, a in [(46, 200), (82, 130), (124, 70)]:
        ov = Image.new("RGBA", img.size, (0,0,0,0)); od = ImageDraw.Draw(ov)
        od.ellipse([760-r, 606-r, 760+r, 606+r], outline=rgba(th["accent2"], a), width=6)
        img.alpha_composite(ov)
    cursor(img, 760, 606, 96)
    d = ImageDraw.Draw(img)
    txt(d, (960, 930), "One click. It's live.", 52, "Bold", th["fg"], anchor="mm")
    save(img, FR, "11-cursor-demo-click.png")
cursor_click()

def cursor_drag():
    img, th = frame_base(label="Technique · cursor drag")
    d = ImageDraw.Draw(img)
    for i, (name, col) in enumerate([("To do", th["muted"]), ("In progress", th["accent"]), ("Done", th["accent2"])]):
        x = 220 + i*540
        pill(d, x, 220, name, th["card"], th["fg"], dot=col, sz=26, h=56, outline=th["line"])
        rr(d, [x, 320, x+460, 820], 28, outline=th["line"], width=2)
    # ghost slot + dragged card tilted
    d = ImageDraw.Draw(img)
    rr(d, [760, 360, 1180, 540], 24, outline=th["accent"], width=3)
    card = mini_card(420, 180, "Ship command palette", "Build · Fri", th["accent"]).rotate(-6, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(card, (900, 430))
    cursor(img, 1120, 560, 88)
    d = ImageDraw.Draw(img)
    txt(d, (960, 950), "Drag it to Done. Feel it land.", 50, "Bold", th["fg"], anchor="mm")
    save(img, FR, "12-cursor-demo-drag.png")
cursor_drag()

# 13 status thread
def status_thread():
    img, th = frame_base(label="Technique · status thread")
    d = ImageDraw.Draw(img)
    x = 560
    d.line([(x, 230), (x, 900)], fill=th["line"], width=5)
    steps = [("Brief approved", "Ari · 9:02", "done"), ("Design in progress", "Jules · 10:15", "active"),
             ("Review scheduled", "Friday · 4 pm", "todo"), ("Ship to team", "One click", "todo")]
    y = 240
    for t, s, state in steps:
        if state == "done":
            d.ellipse([x-34, y, x+34, y+68], fill=th["accent2"]); check(d, x, y+34, 40, (255,255,255), 8)
        elif state == "active":
            d.ellipse([x-34, y, x+34, y+68], fill=th["panel"], outline=th["accent"], width=5)
            d.arc([x-34, y, x+34, y+68], -90, 120, fill=th["accent"], width=8)
            d.ellipse([x-8, y+26, x+8, y+42], fill=th["accent"])
        else:
            d.ellipse([x-34, y, x+34, y+68], fill=th["panel"], outline=th["line"], width=4)
            d.ellipse([x-8, y+26, x+8, y+42], fill=th["muted"])
        shadow(img, [x+90, y-14, 1420, y+96], 22, 24, 80, 10); d = ImageDraw.Draw(img)
        rr(d, [x+90, y-14, 1420, y+96], 22, fill=th["card"], outline=th["line"], width=1)
        txt(d, (x+140, y+2), t, 34, "SemiBold", th["fg"])
        txt(d, (x+140, y+50), s, 25, "Regular", th["muted"])
        y += 178
    txt(d, (104, 430), "Progress\nyou can\nactually\nfollow.", 64, "Bold", th["fg"], spacing=14)
    save(img, FR, "13-status-thread.png")
status_thread()

# 14 promise -> proof
def promise_proof():
    img, th = frame_base(label="Technique · promise to proof")
    d = ImageDraw.Draw(img)
    txt(d, (120, 300), "“Reports in\nseconds.”", 96, "Bold", th["fg"], spacing=14)
    pill(d, 124, 620, "The promise", th["card"], th["muted"], dot=th["warn"], sz=25, h=54, outline=th["line"])
    d.line([(820, 540), (980, 540)], fill=th["accent"], width=9)
    d.polygon([(980, 508), (1044, 540), (980, 572)], fill=th["accent"])
    shadow(img, [1100, 250, 1800, 830], 30, 40, 120, 16); d = ImageDraw.Draw(img)
    rr(d, [1100, 250, 1800, 830], 30, fill=th["card"], outline=th["line"], width=1)
    txt(d, (1152, 300), "Weekly report", 36, "SemiBold", th["fg"])
    pill(d, 1520, 296, "Generated · 0.8s", mix(th["accent2"], th["card"], .8), th["accent2"], dot=th["accent2"], sz=21, h=46)
    chart_bars(d, [1170, 440, 1730, 720], th["accent"], th["muted"], th["line"],
               vals=(.4,.58,.5,.74,.66,.92), labels=None)
    pill(d, 1104, 870, "The proof — same frame, real UI", th["accent"], (255,255,255), sz=25, h=56, pad=28)
    save(img, FR, "14-promise-to-proof.png")
promise_proof()

# 15 spike and hold counter
def spike():
    img, th = frame_base(label="Technique · spike & hold")
    d = ImageDraw.Draw(img)
    txt(d, (960, 250), "TASKS COMPLETED THIS WEEK", 30, "Bold", th["muted"], anchor="ma")
    txt(d, (960, 330), "3,482", 300, "Bold", th["fg"], anchor="ma")
    pill(d, 820, 700, "+38% vs last week", th["accent2"], (255,255,255), sz=30, h=68, pad=36)
    spark(d, [660, 840, 1260, 940], th["accent"], vals=(.15,.25,.22,.4,.55,.72,.95))
    txt(d, (960, 990), "Spike the number. Hold it. Let it land.", 36, "Regular", th["muted"], anchor="mm")
    save(img, FR, "15-spike-and-hold.png")
spike()

# ---------- extended UI kit (34+) ----------
def toggle(d, x, y, on, th):
    rr(d, [x, y, x+76, y+42], 21, fill=th["accent"] if on else th["line"])
    cx = x+55 if on else x+21
    d.ellipse([cx-16, y+5, cx+16, y+37], fill=(255,255,255))

def panel(img, th, box, r=28):
    shadow(img, box, r, 30, 80 if th["dark"] else 50, 12)
    d = ImageDraw.Draw(img)
    rr(d, box, r, fill=th["card"], outline=th["line"], width=1)
    return d

def hero(theme, name):
    th = THEMES[theme]; img = base(th); d = ImageDraw.Draw(img)
    logo(d, 120, 84, 52, th["accent"]); txt(d, (188, 92), "Nimbus", 36, "Bold", th["fg"])
    for i, lab in enumerate(["Product", "Pricing", "Docs", "Blog"]):
        txt(d, (1180+i*150, 98), lab, 26, "Regular", th["muted"])
    button(d, 1600, 80, "Start free", th["accent"], (255,255,255), h=62, sz=25, pad=32)
    pill(d, 120, 250, "New · Automations 2.0", mix(th["accent"], th["card"], .82),
         th["accent"] if th["dark"] else mix(th["accent"],(0,0,0),.15), dot=th["accent2"], sz=24, h=52)
    txt(d, (118, 340), "Work, in order.\nTeams, in flow.", 104, "Bold", th["fg"], spacing=14)
    txt(d, (122, 612), "Projects, tasks and reports in one calm workspace —\nso status updates write themselves.", 32, "Regular", th["muted"], spacing=12)
    button(d, 120, 740, "Start free", th["accent"], (255,255,255), arrow=True, h=78, sz=30, pad=44)
    button(d, 470, 740, "Watch 2-min tour", th["card"], th["fg"], outline=th["line"], h=78, sz=30, pad=40)
    txt(d, (122, 856), "Free for small teams · No card required", 24, "Regular", th["muted"])
    # floating mini dashboard right
    d = panel(img, th, [1120, 300, 1820, 880], 30)
    txt(d, (1172, 348), "Throughput", 30, "SemiBold", th["fg"])
    pill(d, 1520, 342, "+38%", mix(th["accent2"], th["card"], .8), th["accent2"], dot=th["accent2"], sz=22, h=46)
    chart_line(img, d, [1180, 470, 1760, 700], th["accent"], th["muted"], th["line"])
    d = ImageDraw.Draw(img)
    for i, (l, v) in enumerate([("Projects","128"),("On-time","97.2%")]):
        x = 1172 + i*330
        rr(d, [x, 740, x+300, 840], 20, fill=th["panel"], outline=th["line"], width=1)
        txt(d, (x+26, 758), l, 21, "Medium", th["muted"]); txt(d, (x+26, 788), v, 36, "Bold", th["fg"])
    save(img, UI, name)
hero("violet", "34-landing-hero-dark.png"); hero("light", "35-landing-hero-light.png")

def bento(img, d, th):
    # big cell
    d = panel(img, th, [72, 330, 1010, 680])
    txt(d, (120, 378), "Reports that answer", 40, "Bold", th["fg"])
    txt(d, (120, 432), "One chart, live data, zero exports.", 27, "Regular", th["muted"])
    chart_bars(d, [140, 500, 940, 640], th["accent"], th["muted"], th["line"], labels=None)
    cells = [(1042, 330, 1848, 680, "Automations", "Rules clear the busywork.", th["accent2"]),
             (72, 712, 640, 1008, "Search", "Everything, instantly.", th["warn"]),
             (672, 712, 1240, 1008, "Permissions", "Right people, right access.", th["danger"]),
             (1272, 712, 1848, 1008, "Audit log", "Who changed what, when.", th["accent"])]
    for x0, y0, x1, y1, t, s, col in cells:
        d = panel(img, th, [x0, y0, x1, y1])
        rr(d, [x0+40, y0+40, x0+116, y0+116], 22, fill=mix(col, th["card"], .78))
        d.ellipse([x0+62, y0+62, x0+94, y0+94], fill=col)
        txt(d, (x0+40, y0+150), t, 38, "Bold", th["fg"])
        txt(d, (x0+40, y0+206), s, 27, "Regular", th["muted"])
sheet("violet", "36-bento-feature-grid.png", "Bento grid", "Mixed-size feature cells — hero chart plus four proofs.", bento)

def forms(img, d, th):
    d = panel(img, th, [300, 320, 1620, 1010], 32)
    txt(d, (372, 368), "Create workspace", 40, "Bold", th["fg"])
    fields = [("Workspace name", "Acme Studio (fictional)", True), ("Work email", "you@example.com", False),
              ("Team size", "11–50 people", False)]
    y = 440
    for lab, val, focus in fields:
        txt(d, (372, y), lab, 24, "SemiBold", th["fg"])
        rr(d, [372, y+42, 1548, y+118], 16, fill=th["panel"],
           outline=th["accent"] if focus else th["line"], width=3 if focus else 1)
        txt(d, (404, y+80), val, 28, "Regular", th["fg"] if focus else th["muted"], anchor="lm")
        if focus: d.line([(404+tw(d,val,28)+14, y+58), (404+tw(d,val,28)+14, y+102)], fill=th["accent"], width=3)
        y += 142
    # checkbox row
    rr(d, [372, y+6, 408, y+42], 9, fill=th["accent"]); check(d, 390, y+24, 26, (255,255,255), 6)
    txt(d, (428, y+8), "Email me product updates", 26, "Regular", th["fg"])
    button(d, 372, y+60, "Create workspace", th["accent"], (255,255,255), arrow=True, h=64, sz=28, pad=40)
    button(d, 820, y+60, "Cancel", th["panel"], th["fg"], outline=th["line"], h=64, sz=28, pad=38)
sheet("light", "37-forms-inputs-sheet.png", "Form inputs", "Focused field, select, checkbox — form-plane material.", forms)

def controls(img, d, th):
    d = panel(img, th, [200, 320, 1720, 1010], 32)
    rows = [("Email notifications", "Daily digest at 9 am", True),
            ("Auto-assign tasks", "Round-robin across the team", True),
            ("Public sharing links", "Anyone with the link can view", False),
            ("Weekly report", "Sent every Monday", True)]
    y = 384
    for t, s, on in rows:
        txt(d, (280, y), t, 32, "SemiBold", th["fg"]); txt(d, (280, y+46), s, 25, "Regular", th["muted"])
        toggle(d, 1540, y+14, on, th); y += 128
        if y < 900: d.line([(280, y-24), (1640, y-24)], fill=th["line"], width=1)
    txt(d, (280, y+6), "Storage used", 28, "SemiBold", th["fg"])
    rr(d, [280, y+58, 1640, y+80], 11, fill=th["line"])
    rr(d, [280, y+58, 280+1360*0.68, y+80], 11, fill=th["accent"])
    d.ellipse([280+1360*0.68-18, y+51, 280+1360*0.68+18, y+87], fill=(255,255,255), outline=th["accent"], width=5)
    txt(d, (1640, y+6), "68%", 28, "Bold", th["fg"], anchor="ra")
sheet("violet", "38-toggles-sliders-progress.png", "Toggles & sliders", "Settings controls with on/off states and a progress slider.", controls)

def calendar(img, d, th):
    d = panel(img, th, [160, 320, 1760, 1010], 32)
    txt(d, (232, 368), "June", 42, "Bold", th["fg"])
    pill(d, 1420, 362, "Today", th["accent"], (255,255,255), sz=24, h=52, pad=30)
    days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
    cw, chh, x0, y0 = 214, 104, 232, 472
    for i, dn in enumerate(days):
        txt(d, (x0+i*cw+16, y0-44), dn, 23, "Bold", th["muted"])
    events = {3: ("Launch", th["accent"]), 9: ("Review", th["warn"]), 12: ("Ship day", th["accent2"]),
              17: ("Planning", th["accent"]), 24: ("Demo", th["danger"])}
    for cell in range(35):
        cx, cy = x0+(cell%7)*cw, y0+(cell//7)*chh
        rr(d, [cx+5, cy+5, cx+cw-5, cy+chh-5], 16,
           fill=mix(th["accent"], th["card"], .86) if cell == 11 else th["panel"],
           outline=th["accent"] if cell == 11 else th["line"], width=2 if cell == 11 else 1)
        txt(d, (cx+20, cy+16), str(cell+1), 24, "SemiBold" if cell == 11 else "Regular", th["fg"])
        if cell in events:
            lab, col = events[cell]
            rr(d, [cx+16, cy+56, cx+cw-16, cy+88], 10, fill=mix(col, th["card"], .72))
            txt(d, (cx+28, cy+72), lab, 20, "SemiBold", th["fg"], anchor="lm")
sheet("light", "39-calendar-sheet.png", "Calendar", "Month grid with event chips and a highlighted today.", calendar)

def settings(th, _unused=None):
    img = base(th); d = ImageDraw.Draw(img)
    sidebar(d, th, [56, 56, 356, 1024], 6)
    topbar(d, th, 404, 1864, 70, "Settings", "Workspace preferences, all in one place.")
    d = panel(img, th, [404, 208, 1864, 1024], 28)
    rows = [("Workspace name", "Acme Studio (fictional)"), ("Default project view", "Board"),
            ("Week starts on", "Monday"), ("Time zone", "UTC+05:30"), ("Language", "English")]
    y = 280
    for lab, val in rows:
        txt(d, (480, y), lab, 30, "SemiBold", th["fg"])
        rr(d, [1180, y-12, 1788, y+62], 16, fill=th["panel"], outline=th["line"], width=1)
        txt(d, (1216, y+25), val, 27, "Regular", th["muted"], anchor="lm")
        txt(d, (1752, y+25), "›", 34, "Regular", th["muted"], anchor="mm")
        y += 128
    button(d, 480, 930, "Save changes", th["accent"], (255,255,255), h=68, sz=27, pad=40)
    save(img, UI, "40-settings-sheet.png")
settings(THEMES["violet"], None)

def team(img, d, th):
    d = panel(img, th, [260, 320, 1660, 1010], 32)
    people = [("AR","Ari Rao","Admin",th["accent"],True),("JM","Jules Meyer","Editor",th["accent2"],True),
              ("KT","Kai Tanaka","Editor",th["warn"],False),("NP","Nora Park","Viewer",th["danger"],True),
              ("SL","Sam Lee","Viewer",th["accent"],False)]
    y = 384
    for ini, name, role, col, online in people:
        avatar(d, 340, y, 34, ini, col)
        if online: d.ellipse([392, y+48, 414, y+70], fill=th["accent2"], outline=th["card"], width=3)
        txt(d, (440, y+6), name, 31, "SemiBold", th["fg"])
        txt(d, (440, y+48), "Online now" if online else "Away", 23, "Regular", th["muted"])
        pill(d, 1280, y+10, role, mix(col, th["card"], .82), th["fg"], sz=23, h=50, pad=26)
        y += 128
        if y < 980: d.line([(340, y-26), (1580, y-26)], fill=th["line"], width=1)
sheet("violet", "41-team-list-sheet.png", "Team list", "Avatar rows with presence dots and role pills. Invented people.", team)

def empty_states(img, d, th):
    states = [("No projects yet", "Create your first project\nto get started.", "New project", th["accent"]),
              ("Inbox zero", "You're all caught up.\nEnjoy the quiet.", "View archive", th["accent2"]),
              ("No results", "Try a different search\nor clear filters.", "Clear filters", th["warn"])]
    for i, (t, s, btn, col) in enumerate(states):
        x = 72 + i*604
        d = panel(img, th, [x, 340, x+572, 1000], 30)
        d.ellipse([x+206, 430, x+366, 590], fill=mix(col, th["card"], .82))
        d.ellipse([x+256, 480, x+316, 540], outline=col, width=8)
        txt(d, (x+286, 660), t, 38, "Bold", th["fg"], anchor="ma")
        txt(d, (x+286, 724), s, 27, "Regular", th["muted"], anchor="ma", spacing=10)
        bw = int(tw(d, btn, 27, "SemiBold")) + 76
        button(d, x+286-bw//2, 856, btn, col, (255,255,255), h=68, sz=27, pad=38)
sheet("light", "42-empty-states-sheet.png", "Empty states", "Zero-data screens that still tell the user what to do next.", empty_states)

def onboarding(img, d, th):
    steps = [("Create workspace", "Name it, invite the team.", True),
             ("Add your first project", "Import or start fresh.", True),
             ("Turn on automations", "Let rules clear busywork.", False)]
    for i, (t, s, done) in enumerate(steps):
        x = 160 + i*560
        if i < 2: d.line([(x+330, 470), (x+560, 470)], fill=th["accent"] if done else th["line"], width=6)
        d = panel(img, th, [x, 380, x+480, 860], 30)
        d.ellipse([x+48, 436, x+140, 528], fill=th["accent2"] if done else th["panel"],
                  outline=None if done else th["line"], width=2)
        if done: check(d, x+94, 482, 52, (255,255,255), 10)
        else: txt(d, (x+94, 482), "3", 44, "Bold", th["muted"], anchor="mm")
        txt(d, (x+48, 576), t, 35, "Bold", th["fg"])
        txt(d, (x+48, 632), s, 27, "Regular", th["muted"])
        pill(d, x+48, 740, "Done" if done else "Up next",
             mix(th["accent2"] if done else th["accent"], th["card"], .8),
             th["accent2"] if done else th["accent"], dot=th["accent2"] if done else th["accent"], sz=23, h=50)
sheet("violet", "43-onboarding-steps.png", "Onboarding steps", "Three-step setup with done / up-next states.", onboarding)

def integrations(img, d, th):
    tiles = [("Mail","M",th["danger"]),("Calendar","C",th["accent"]),("Files","F",th["warn"]),
             ("Chat","Ch",th["accent2"]),("Code","</>",th["fg"]),("CRM","CRM",th["accent"]),
             ("Docs","D",th["accent2"]),("Sheets","S",th["accent2"]),("Video","V",th["danger"]),
             ("Design","De",th["warn"]),("Support","Su",th["accent"]),("Billing","B",th["muted"])]
    for i, (name, ini, col) in enumerate(tiles):
        x = 72 + (i % 4)*452; y = 340 + (i//4)*232
        d = panel(img, th, [x, y, x+420, y+200], 26)
        rr(d, [x+34, y+34, x+118, y+118], 22, fill=mix(col, th["card"], .74))
        txt(d, (x+76, y+76), ini, 34, "Bold", th["fg"], anchor="mm")
        txt(d, (x+146, y+44), name, 32, "SemiBold", th["fg"])
        txt(d, (x+146, y+92), "Connected" if i % 3 else "Connect", 24, "Regular",
            th["accent2"] if i % 3 else th["muted"])
sheet("violet", "44-integrations-tiles.png", "Integration tiles", "Generic tool categories — no real brand logos.", integrations)

def billing(img, d, th):
    d = panel(img, th, [360, 320, 1560, 1010], 32)
    logo(d, 440, 384, 52, th["accent"]); txt(d, (508, 392), "Nimbus", 34, "Bold", th["fg"])
    pill(d, 1280, 384, "Paid", mix(th["accent2"], th["card"], .8), th["accent2"], dot=th["accent2"], sz=24, h=52)
    txt(d, (440, 500), "Invoice #INV-0042 (fictional)", 30, "SemiBold", th["fg"])
    rows = [("Pro plan · 12 seats", "$144.00"), ("Automations add-on", "$24.00"),
            ("Extra storage", "$6.00"), ("Tax (demo)", "$0.00")]
    y = 560
    for lab, amt in rows:
        txt(d, (440, y), lab, 28, "Regular", th["muted"])
        txt(d, (1480, y), amt, 28, "Regular", th["fg"], anchor="ra"); y += 60
        d.line([(440, y-16), (1480, y-16)], fill=th["line"], width=1)
    txt(d, (440, y+16), "Total", 34, "Bold", th["fg"])
    txt(d, (1480, y+16), "$174.00", 40, "Bold", th["fg"], anchor="ra")
    button(d, 440, y+96, "Download PDF", th["accent"], (255,255,255), h=66, sz=27, pad=40)
sheet("light", "45-billing-invoice-sheet.png", "Billing / invoice", "Invoice card with line items and paid status.", billing)

def search_results(img, d, th):
    d = panel(img, th, [320, 320, 1600, 1010], 32)
    rr(d, [400, 384, 1520, 472], 20, fill=th["panel"], outline=th["accent"], width=3)
    d.ellipse([440, 410, 472, 442], outline=th["muted"], width=4)
    d.line([(466, 436), (486, 456)], fill=th["muted"], width=4)
    txt(d, (510, 428), "launch plan", 32, "Regular", th["fg"], anchor="lm")
    results = [("Launch plan — roadmap", "Project · Updated 2 h ago", th["accent"]),
               ("Launch checklist", "Doc · 14 items, 11 done", th["accent2"]),
               ("Launch retro notes", "Doc · Shared with team", th["warn"]),
               ("Q3 launch budget", "Sheet · Fictional figures", th["danger"])]
    y = 536
    for t, s, col in results:
        rr(d, [400, y, 1520, y+104], 18, fill=mix(th["accent"], th["card"], .9) if y == 536 else th["panel"],
           outline=th["line"], width=1)
        d.ellipse([440, y+36, 472, y+68], fill=col)
        txt(d, (504, y+20), t, 30, "SemiBold", th["fg"]); txt(d, (504, y+60), s, 24, "Regular", th["muted"])
        y += 118
sheet("violet", "46-search-results-sheet.png", "Search results", "Focused search field with highlighted top result.", search_results)

def vertical(theme, name):
    th = THEMES[theme]
    img = gradient(1080, 1920, th["bg1"], th["bg2"])
    img = glow(img, [(920, 140, 420, th["accent"], 70 if th["dark"] else 40),
                     (80, 1800, 380, th["accent2"], 46 if th["dark"] else 28)])
    d = ImageDraw.Draw(img)
    logo(d, 72, 84, 60, th["accent"]); txt(d, (150, 94), "Nimbus", 40, "Bold", th["fg"])
    pill(d, 820, 88, "Live", mix(th["accent2"], th["card"], .8), th["accent2"], dot=th["accent2"], sz=25, h=54)
    txt(d, (72, 230), "Overview", 72, "Bold", th["fg"])
    txt(d, (74, 322), "Your week at a glance.", 32, "Regular", th["muted"])
    for i, (l, v, dl) in enumerate([("Active projects","128","+12.4%"),("Tasks done","3,482","+8.1%"),
                                    ("On-time rate","97.2%","+1.8%")]):
        y = 430 + i*300
        stat_card(img, ImageDraw.Draw(img), th, [72, y, 1008, y+264], l, v, dl)
    d = panel(img, th, [72, 1360, 1008, 1820], 30)
    txt(d, (124, 1410), "Throughput", 36, "SemiBold", th["fg"])
    chart_line(img, d, [140, 1520, 940, 1740], th["accent"], th["muted"], th["line"])
    save(img, UI, name)
vertical("violet", "47-dashboard-vertical-dark.png"); vertical("light", "48-dashboard-vertical-light.png")

def square():
    th = THEMES["violet"]
    img = gradient(1080, 1080, th["bg1"], th["bg2"])
    img = glow(img, [(920, 90, 380, th["accent"], 80), (90, 1000, 340, th["accent2"], 52)])
    d = ImageDraw.Draw(img)
    logo(d, 72, 72, 56, th["accent"]); txt(d, (144, 82), "Nimbus", 38, "Bold", th["fg"])
    txt(d, (72, 210), "Work,\nin order.", 96, "Bold", th["fg"], spacing=12)
    for i, (l, v) in enumerate([("Projects","128"),("On-time","97.2%")]):
        x = 72 + i*480
        d = panel(img, th, [x, 560, x+440, 780], 28)
        txt(d, (x+40, 606), l, 27, "Medium", th["muted"]); txt(d, (x+40, 650), v, 64, "Bold", th["fg"])
    button(d, 72, 860, "Start free", th["accent"], (255,255,255), arrow=True, h=84, sz=34, pad=52)
    save(img, UI, "49-dashboard-square-dark.png")
square()

def brand_sheet(img, d, th):
    variants = [(th["panel"], th["fg"], "Primary on dark"), ((255,255,255), hx("17142E"), "On light"),
                (th["accent"], (255,255,255), "On accent"), (hx("0A0A0A"), (250,250,250), "Mono")]
    for i, (bg, fg, lab) in enumerate(variants):
        x = 72 + (i % 2)*904; y = 340 + (i//2)*348
        rr(d, [x, y, x+872, y+316], 30, fill=bg, outline=th["line"], width=1)
        logo(d, x+64, y+96, 110, th["accent"] if bg != th["accent"] else (255,255,255),
             fg=th["accent"] if bg == th["accent"] else (255,255,255))
        txt(d, (x+204, y+112), "NIMBUS", 72, "Bold", fg)
        txt(d, (x+206, y+200), "Work, in order.", 30, "Regular", fg)
        txt(d, (x+64, y+262), lab, 23, "Medium", fg)
sheet("violet", "50-brand-logo-sheet.png", "Brand lockups", "Logo + wordmark on dark, light, accent and mono.", brand_sheet)

def icon_sheet(img, d, th):
    names = ["check","search","bell","chart","folder","user","bolt","shield","clock","star","heart","gear"]
    for i, name in enumerate(names):
        x = 72 + (i % 6)*304; y = 350 + (i//6)*330
        d = panel(img, th, [x, y, x+272, y+298], 28)
        cx, cy, col = x+136, y+118, th["accent"]
        if name == "check": check(d, cx, cy, 92, col, 16)
        elif name == "search":
            d.ellipse([cx-46, cy-46, cx+30, cy+30], outline=col, width=14)
            d.line([(cx+22, cy+22), (cx+58, cy+58)], fill=col, width=16)
        elif name == "bell":
            d.pieslice([cx-48, cy-58, cx+48, cy+38], 180, 360, fill=col)
            rr(d, [cx-56, cy+24, cx+56, cy+44], 10, fill=col)
            d.ellipse([cx-13, cy+52, cx+13, cy+78], fill=col)
        elif name == "chart":
            for j, h in enumerate([44, 76, 58, 102]):
                rr(d, [cx-66+j*38, cy+56-h, cx-38+j*38, cy+56], 7, fill=col if j == 3 else mix(col, th["card"], .45))
        elif name == "folder":
            rr(d, [cx-70, cy-30, cx+70, cy+58], 14, fill=col)
            rr(d, [cx-70, cy-52, cx-6, cy-18], 12, fill=mix(col, th["card"], .35))
        elif name == "user":
            d.ellipse([cx-30, cy-62, cx+30, cy-2], fill=col)
            d.pieslice([cx-58, cy+2, cx+58, cy+118], 180, 360, fill=col)
        elif name == "bolt":
            d.polygon([(cx+18,cy-72),(cx-42,cy+14),(cx-2,cy+14),(cx-18,cy+72),(cx+44,cy-16),(cx+2,cy-16)], fill=th["warn"])
        elif name == "shield":
            d.polygon([(cx,cy-70),(cx+56,cy-44),(cx+56,cy+16),(cx,cy+72),(cx-56,cy+16),(cx-56,cy-44)], fill=col)
            check(d, cx, cy, 56, (255,255,255), 11)
        elif name == "clock":
            d.ellipse([cx-58, cy-58, cx+58, cy+58], outline=col, width=13)
            d.line([(cx,cy),(cx,cy-38)], fill=col, width=11); d.line([(cx,cy),(cx+30,cy+16)], fill=col, width=11)
        elif name == "star":
            pts = [(cx+62*math.cos(math.radians(-90+i*36))*(1 if i%2==0 else .45),
                    cy+62*math.sin(math.radians(-90+i*36))*(1 if i%2==0 else .45)) for i in range(10)]
            d.polygon(pts, fill=th["warn"])
        elif name == "heart":
            d.ellipse([cx-56, cy-44, cx-2, cy+10], fill=th["danger"])
            d.ellipse([cx+2, cy-44, cx+56, cy+10], fill=th["danger"])
            d.polygon([(cx-52,cy-6),(cx+52,cy-6),(cx,cy+64)], fill=th["danger"])
        else:
            for a in range(0, 360, 45):
                x2, y2 = cx+58*math.cos(math.radians(a)), cy+58*math.sin(math.radians(a))
                d.line([(cx,cy),(x2,y2)], fill=col, width=20)
            d.ellipse([cx-42, cy-42, cx+42, cy+42], fill=col)
            d.ellipse([cx-18, cy-18, cx+18, cy+18], fill=th["card"])
        txt(d, (cx, y+238), name, 27, "Medium", th["muted"], anchor="ma")
sheet("violet", "51-icon-set-sheet.png", "Icon set", "Twelve simple glyphs drawn from primitives.", icon_sheet)

def notif_panel(img, d, th):
    d = panel(img, th, [560, 320, 1360, 1010], 32)
    txt(d, (640, 368), "Notifications", 38, "Bold", th["fg"])
    pill(d, 1160, 362, "3 new", th["accent"], (255,255,255), sz=23, h=50, pad=26)
    items = [("AR","Ari approved the brief","2 min ago",th["accent2"]),
             ("JM","Jules mentioned you","18 min ago",th["accent"]),
             ("KT","Kai uploaded a file","1 h ago",th["warn"]),
             ("NP","Nora moved a deadline","3 h ago",th["danger"])]
    y = 476
    for ini, t, when, col in items:
        avatar(d, 640, y, 30, ini, col)
        txt(d, (724, y+2), t, 29, "SemiBold", th["fg"]); txt(d, (724, y+44), when, 24, "Regular", th["muted"])
        y += 126
    button(d, 640, 916, "Mark all read", th["panel"], th["fg"], outline=th["line"], h=64, sz=26, pad=44)
sheet("violet", "52-notifications-panel.png", "Notifications panel", "Dropdown list with unread count.", notif_panel)

def profile_menu(img, d, th):
    d = panel(img, th, [620, 320, 1300, 1010], 32)
    avatar(d, 880, 384, 64, "AR", th["accent"])
    txt(d, (960, 580), "Ari Rao", 40, "Bold", th["fg"], anchor="ma")
    txt(d, (960, 634), "ari@example.com", 26, "Regular", th["muted"], anchor="ma")
    pill(d, 880, 690, "Pro plan", mix(th["warn"], th["card"], .8), th["warn"], dot=th["warn"], sz=24, h=52, pad=30)
    y = 796
    for lab in ["Profile settings", "Billing", "Sign out"]:
        txt(d, (716, y), lab, 30, "Regular", th["danger"] if lab == "Sign out" else th["fg"])
        txt(d, (1204, y), "›", 34, "Regular", th["muted"], anchor="ra"); y += 72
sheet("light", "53-profile-menu-sheet.png", "Profile menu", "Account card with plan pill and menu rows. Invented person.", profile_menu)

def upload(img, d, th):
    # dashed dropzone
    x0, y0, x1, y1 = 260, 340, 1660, 760
    d = panel(img, th, [x0, y0, x1, y1], 32)
    for x in range(x0+40, x1-60, 56):
        d.line([(x, y0+36), (x+30, y0+36)], fill=th["accent"], width=5)
        d.line([(x, y1-36), (x+30, y1-36)], fill=th["accent"], width=5)
    for y in range(y0+40, y1-60, 56):
        d.line([(x0+36, y), (x0+36, y+30)], fill=th["accent"], width=5)
        d.line([(x1-36, y), (x1-36, y+30)], fill=th["accent"], width=5)
    d.line([(960, 620), (960, 500)], fill=th["accent"], width=12)
    d.polygon([(920, 540), (960, 480), (1000, 540)], fill=th["accent"])
    txt(d, (960, 660), "Drop files to upload", 40, "Bold", th["fg"], anchor="ma")
    files = [("roadmap.pdf", "2.4 MB", .82), ("mockup.png", "5.1 MB", .46)]
    y = 800
    for name, size, prog in files:
        d = panel(img, th, [260, y, 1660, y+92], 20)
        txt(d, (320, y+28), name, 28, "SemiBold", th["fg"])
        txt(d, (1600, y+28), size, 25, "Regular", th["muted"], anchor="ra")
        rr(d, [320, y+68, 1600, y+80], 6, fill=th["line"])
        rr(d, [320, y+68, 320+1280*prog, y+80], 6, fill=th["accent2"])
        y += 116
sheet("violet", "54-file-upload-dropzone.png", "File upload", "Dashed dropzone with per-file progress bars.", upload)

def rings(img, d, th):
    data = [("Design", .82, th["accent"]), ("Build", .64, th["accent2"]),
            ("Review", .45, th["warn"]), ("Ship", .97, th["danger"])]
    for i, (lab, frac, col) in enumerate(data):
        x = 130 + i*460; cx, cy, r = x+190, 610, 150
        d = panel(img, th, [x, 360, x+380, 960], 30)
        d.ellipse([cx-r, cy-r, cx+r, cy+r], outline=th["line"], width=30)
        d.arc([cx-r, cy-r, cx+r, cy+r], -90, -90+360*frac, fill=col, width=30)
        txt(d, (cx, cy), f"{int(frac*100)}%", 62, "Bold", th["fg"], anchor="mm")
        txt(d, (cx, 856), lab, 34, "SemiBold", th["fg"], anchor="ma")
sheet("violet", "55-progress-rings-sheet.png", "Progress rings", "Radial progress in four states.", rings)

def roadmap(img, d, th):
    d.line([(160, 660), (1760, 660)], fill=th["line"], width=6)
    stops = [("Q1","Foundations",True,th["accent2"]),("Q2","Automations",True,th["accent2"]),
             ("Q3","Reports 2.0",False,th["accent"]),("Q4","Mobile app",False,th["muted"])]
    for i, (q, t, done, col) in enumerate(stops):
        x = 300 + i*440
        d.ellipse([x-36, 624, x+36, 696], fill=col if done else th["panel"], outline=col, width=5)
        if done: check(d, x, 660, 44, (255,255,255), 9)
        up = i % 2 == 0
        cy = 380 if up else 790
        d.line([(x, 624 if up else 696), (x, cy+150 if up else cy)], fill=th["line"], width=4)
        d = panel(img, th, [x-190, cy, x+190, cy+150], 24)
        txt(d, (x, cy+30), q, 26, "Bold", col, anchor="ma")
        txt(d, (x, cy+72), t, 33, "SemiBold", th["fg"], anchor="ma")
sheet("violet", "56-timeline-roadmap.png", "Timeline / roadmap", "Alternating milestone cards on a spine.", roadmap)

def chat(img, d, th):
    d = panel(img, th, [420, 320, 1500, 1010], 32)
    msgs = [("Ship it Friday?", False), ("Brief's approved, design's in review.", True),
            ("Then Friday it is.", False), ("One click and it's live.", True)]
    y = 400
    for text, mine in msgs:
        w = int(tw(d, text, 29)) + 64
        x = 1420-w if mine else 500
        rr(d, [x, y, x+w, y+84], 26, fill=th["accent"] if mine else th["panel"],
           outline=None if mine else th["line"], width=1)
        txt(d, (x+32, y+42), text, 29, "Regular", (255,255,255) if mine else th["fg"], anchor="lm")
        y += 116
    rr(d, [500, 900, 1280, 972], 36, fill=th["panel"], outline=th["line"], width=1)
    txt(d, (540, 936), "Message the team…", 27, "Regular", th["muted"], anchor="lm")
    d.ellipse([1320, 896, 1420, 976], fill=th["accent"])
    d.polygon([(1352, 916), (1396, 936), (1352, 956)], fill=(255,255,255))
sheet("light", "57-chat-thread-sheet.png", "Chat thread", "Message bubbles with composer and send button.", chat)

def announcement(img, d, th):
    d = panel(img, th, [360, 320, 1560, 1010], 32)
    pill(d, 440, 384, "What's new", mix(th["accent"], th["card"], .82), th["accent"], dot=th["accent2"], sz=24, h=52)
    txt(d, (440, 480), "Automations 2.0\nis here.", 68, "Bold", th["fg"], spacing=12)
    txt(d, (440, 668), "Rules that assign, nudge and close work\nbefore it becomes a status meeting.", 30, "Regular", th["muted"], spacing=12)
    button(d, 440, 820, "See what's new", th["accent"], (255,255,255), arrow=True, h=74, sz=29, pad=44)
    logo(d, 1280, 700, 170, th["accent"])
sheet("violet", "58-announcement-card.png", "Announcement card", "Changelog / launch card with hero mark.", announcement)

def error_page(img, d, th):
    txt(d, (960, 300), "404", 280, "Bold", th["accent"], anchor="ma")
    txt(d, (960, 640), "This page wandered off.", 52, "Bold", th["fg"], anchor="ma")
    txt(d, (960, 720), "The link may be old, or the page moved.", 30, "Regular", th["muted"], anchor="ma")
    button(d, 760, 810, "Back to workspace", th["accent"], (255,255,255), arrow=True, h=76, sz=30, pad=44)
sheet("violet", "59-error-404-sheet.png", "Error page", "404 state with a single recovery action.", error_page)

def comparison(img, d, th):
    cols = [("Starter", ["3 projects", "Basic reports", "—", "—"]),
            ("Pro", ["Unlimited", "Advanced", "Yes", "Priority"]),
            ("Studio", ["Unlimited", "Advanced", "Yes", "Dedicated"])]
    rows = ["Projects", "Reports", "Automations", "Support"]
    d = panel(img, th, [260, 330, 1660, 1000], 32)
    for i, (name, vals) in enumerate(cols):
        x = 820 + i*280
        if name == "Pro":
            rr(d, [x-24, 372, x+232, 952], 24, fill=mix(th["accent"], th["card"], .86))
        txt(d, (x+104, 404), name, 34, "Bold", th["fg"], anchor="ma")
    y = 540
    for r, row in enumerate(rows):
        txt(d, (340, y), row, 30, "SemiBold", th["fg"])
        for i, (name, vals) in enumerate(cols):
            txt(d, (924+i*280, y), vals[r], 29, "Regular", th["fg"] if name == "Pro" else th["muted"], anchor="ma")
        y += 108
        if y < 960: d.line([(340, y-30), (1580, y-30)], fill=th["line"], width=1)
sheet("light", "60-plan-comparison-table.png", "Plan comparison", "Feature matrix with the middle plan highlighted.", comparison)

def combo(img, d, th):
    # browser window left, phone overlapping right
    d = panel(img, th, [120, 360, 1420, 980], 32)
    for i, c in enumerate([hx("FB7185"), hx("FBBF24"), hx("34D399")]):
        d.ellipse([168+i*42, 398, 192+i*42, 422], fill=c)
    rr(d, [520, 390, 1080, 436], 23, fill=th["panel"], outline=th["line"], width=1)
    txt(d, (800, 413), "nimbus.example/app", 22, "Regular", th["muted"], anchor="mm")
    txt(d, (190, 500), "Overview", 44, "Bold", th["fg"])
    chart_line(img, d, [210, 640, 1340, 900], th["accent"], th["muted"], th["line"])
    d = panel(img, th, [1330, 300, 1790, 1010], 52)
    rr(d, [1480, 330, 1640, 362], 16, fill=(0,0,0))
    logo(d, 1396, 404, 48, th["accent"]); txt(d, (1460, 412), "Nimbus", 32, "Bold", th["fg"])
    for j, (v, l) in enumerate([("128","Projects"),("97.2%","On-time"),("+38%","Throughput")]):
        cy = 510 + j*158
        rr(d, [1396, cy, 1724, cy+132], 24, fill=th["panel"], outline=th["line"], width=1)
        txt(d, (1430, cy+24), v, 44, "Bold", th["fg"]); txt(d, (1430, cy+82), l, 23, "Regular", th["muted"])
sheet("violet", "61-browser-phone-combo.png", "Browser + phone", "Desktop plane with a phone overlapping — classic hero combo.", combo)

def regions(img, d, th):
    d = panel(img, th, [120, 330, 1800, 1000], 32)
    # abstract dotted world: continent-ish blobs of dots
    rng = random.Random(3)
    blobs = [(420,560,300,150),(560,780,150,110),(980,520,260,130),(1080,760,170,120),(1420,560,300,160),(1520,820,140,70)]
    for bx, by, rx, ry in blobs:
        for gx in range(bx-rx, bx+rx, 34):
            for gy in range(by-ry, by+ry, 34):
                if ((gx-bx)/rx)**2 + ((gy-by)/ry)**2 < rng.uniform(0.55, 1.0):
                    d.ellipse([gx-5, gy-5, gx+5, gy+5], fill=mix(th["accent"], th["card"], .35))
    for (x, y, lab) in [(480,540,"NA"),(1010,510,"EU"),(1440,560,"APAC")]:
        d.ellipse([x-16, y-16, x+16, y+16], fill=th["accent2"], outline=(255,255,255), width=4)
        pill(d, x+28, y-26, lab, th["panel"], th["fg"], sz=22, h=48, pad=20, outline=th["line"])
    txt(d, (200, 396), "Live in 3 regions", 36, "SemiBold", th["fg"])
    txt(d, (200, 448), "Abstract dot map — illustrative only.", 25, "Regular", th["muted"])
sheet("violet", "62-regions-dot-map.png", "Regions map", "Abstract dotted world map with region pins.", regions)

def code_window(img, d, th):
    d = panel(img, th, [300, 330, 1620, 1000], 32)
    for i, c in enumerate([hx("FB7185"), hx("FBBF24"), hx("34D399")]):
        d.ellipse([352+i*42, 372, 376+i*42, 396], fill=c)
    txt(d, (540, 384), "quickstart.js — fictional API", 24, "Regular", th["muted"], anchor="lm")
    lines = [("// Create a project in one call", th["muted"]),
             ("const project = await nimbus.projects.create({", th["fg"]),
             ('  name: "Launch plan",', th["accent2"]),
             ('  template: "roadmap",', th["accent2"]),
             ("  automations: true,", th["fg"]),
             ("});", th["fg"]),
             ("", th["fg"]),
             ("// -> { id: 'prj_demo', status: 'live' }", th["muted"])]
    y = 470
    for i, (line, col) in enumerate(lines):
        txt(d, (380, y), str(i+1), 26, "Mono", th["muted"], anchor="ra")
        if line: txt(d, (420, y), line, 29, "Mono", col)
        y += 58
sheet("violet", "63-code-window-sheet.png", "Code window", "Fictional API quickstart in a code-editor plane.", code_window)

# ---------- READMEs ----------
def write_readme(folder, title, intro, usage):
    rows = []
    for fn in sorted(os.listdir(folder)):
        if fn.endswith(".png"):
            p = os.path.join(folder, fn)
            with Image.open(p) as im: dims = f"{im.size[0]}×{im.size[1]}"
            rows.append((fn, dims, os.path.getsize(p)))
    total = sum(r[2] for r in rows)
    lines = [f"# {title}", "", intro, "",
             "> **Fictional product:** “Nimbus” is invented for these examples. Every name,",
             "> number and price is made up. All artwork is generated procedurally with",
             "> Pillow (`tools/generate_assets.py`) — no screenshots, no real user data.", "",
             usage, "",
             f"**{len(rows)} PNG files · {total/1024/1024:.1f} MB total**", "",
             "| File | Dimensions | Size |", "|---|---|---|"]
    lines += [f"| `{fn}` | {dims} | {sz/1024:.0f} KB |" for fn, dims, sz in rows]
    lines += ["", "Regenerate everything (deterministic, seeded):", "",
              "```bash", "python3 tools/generate_assets.py", "```", ""]
    with open(os.path.join(folder, "README.md"), "w") as f: f.write("\n".join(lines))
    print(f"README {folder}: {len(rows)} files, {total/1024/1024:.2f} MB")

write_readme(UI, "UI Kit — fictional SaaS mockups (Nimbus)",
    "Generic SaaS UI planes for motion work: dashboards in five themes (plus vertical\n"
    "1080×1920 and square 1080×1080 formats), landing heroes, bento grid, cards, pills,\n"
    "buttons, charts, glass panels, browser/phone frames, toasts, pricing, command\n"
    "palette, data table, forms, toggles, calendar, settings, team list, empty states,\n"
    "onboarding, integrations, billing, search, brand lockups, icons, notifications,\n"
    "profile menu, upload, progress rings, roadmap, chat, announcement, 404, plan\n"
    "comparison, browser+phone combo, regions map and a code window. Full-bleed\n"
    "sheets are 1920×1080 unless noted; files named `*-transparent.png` carry an\n"
    "alpha channel for compositing over other scenes.",
    "## Using these in a film\n\n"
    "- Treat each sheet as a **plane**: scale/translate with easing, don't stretch.\n"
    "- Transparent elements (pills, buttons, toast, phone, pricing card) are made to\n"
    "  fly in, stack, morph or orbit over a dashboard plane.\n"
    "- Keep one accent per scene — the violet theme is the default; teal/amber/mono/\n"
    "  light exist to show how the same layout re-skins.\n"
    "- These are *illustrative* mockups: never present the invented numbers as a real\n"
    "  product's metrics. Swap in your own verified UI before publishing client work.")
write_readme(FR, "Example frames — technique stills (Nimbus)",
    "One still per motion technique, all 1920×1080, using the fictional Nimbus UI.\n"
    "Each frame is labelled top-left with the technique it demonstrates.",
    "## Techniques shown\n\n"
    "| Frame | Technique | What to notice |\n|---|---|---|\n"
    "| 01 | Chaos pile | Rotated, overlapping clutter = the “before” state |\n"
    "| 02 | Chaos → order | Same items, aligned into a calm stack |\n"
    "| 03–05 | Morph stages | Pill → progress ring → check; morph, don't cut |\n"
    "| 06 | Lockup | Logo + wordmark + tagline, centred, held |\n"
    "| 07 | Tunnel / depth | Concentric frames pull the eye to the hero card |\n"
    "| 08 | Orbit system | Satellite features orbit one core product |\n"
    "| 09–10 | Kinetic type | Oversized staggered words, one accent word |\n"
    "| 11–12 | Cursor demo | Click rings / drag ghost sell the interaction |\n"
    "| 13 | Status thread | Vertical thread: done → active → todo |\n"
    "| 14 | Promise → proof | Claim on the left, real UI evidence on the right |\n"
    "| 15 | Spike & hold | One huge number, held long enough to read |")
