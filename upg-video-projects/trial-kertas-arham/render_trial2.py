#!/usr/bin/env python3
"""TRIAL v2: footage organik biasa + SATU sisipan kolase kertas (tanpa goyang). Bukan template/aturan resmi.
Masukan: work/seg2-b.mp4 (klip IMG_1379 dtk 3.2-13.1, sudah mosaik). Keluaran: work/visual2.mp4
"""
import math, random, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 9.8
N = int(DUR * FPS)
HERE = os.path.dirname(os.path.abspath(__file__))
F = lambda n, s: ImageFont.truetype(os.path.join(HERE, "work/fonts", n + ".ttf"), s)
OR = (250, 114, 9); DARK = (42, 42, 42)
CROP = (90, 640, 600, 880)
PSC = 1.2; BORDER = 20
T_IN, T_IN_END = 3.70, 4.20     # footage -> foto guntingan
T_OUT, T_OUT_END = 9.00, 9.40   # foto guntingan -> footage

def eo(x):  # easeOutCubic (tanpa memantul)
    x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def eio(x):
    x = min(max(x, 0), 1); return 3 * x * x - 2 * x * x * x
def clamp(x): return min(max(x, 0), 1)

# ---------- latar kertas (statis, grain tidak bergerak) ----------
rng = np.random.default_rng(7)
base = np.ones((H, W, 3)) * np.array([243, 234, 216])
noise = rng.normal(0, 5, (H, W, 1))
fib = Image.fromarray((rng.random((H // 4, W // 4)) * 255).astype(np.uint8)).resize((W, H)).filter(ImageFilter.GaussianBlur(3))
fib = (np.asarray(fib)[..., None] - 128) * 0.035
yy, xx = np.mgrid[0:H, 0:W]
vig = 1 - 0.18 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2.2
BG = Image.fromarray(np.clip((base + noise + fib) * vig[..., None], 0, 255).astype(np.uint8)).convert("RGBA")

def torn_paper(w, h, color=(255, 253, 247), seed=1, edge=10):
    r = random.Random(seed); pad = 40; pts = []
    for x in range(0, w + 1, 14): pts.append((pad + x, pad + r.uniform(0, edge)))
    for y in range(0, h + 1, 14): pts.append((pad + w - r.uniform(0, edge), pad + y))
    for x in range(w, -1, -14): pts.append((pad + x, pad + h - r.uniform(0, edge)))
    for y in range(h, -1, -14): pts.append((pad + r.uniform(0, edge), pad + y))
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    shadow = Image.new("RGBA", im.size, (40, 25, 10, 0)); shadow.putalpha(m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: v * 0.38))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.alpha_composite(shadow, (6, 10))
    pn = np.ones((im.height, im.width, 4)) * np.array(color + (255,), float); pn[..., :3] += rng.normal(0, 4, pn[..., :3].shape)
    paper = Image.fromarray(np.clip(pn, 0, 255).astype(np.uint8)); paper.putalpha(m)
    out.alpha_composite(paper); return out, pad

def tape(w=150, h=46, seed=3):
    r = random.Random(seed); im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    pts = [(0, 0), (w, 0)] + [(w - r.uniform(0, 8), y) for y in range(0, h, 6)] + [(w, h), (0, h)] + [(r.uniform(0, 8), y) for y in range(h, 0, -6)]
    ImageDraw.Draw(im).polygon(pts, fill=(236, 224, 196, 200)); return im

def place(canvas, im, cx, cy, ang=0, alpha=1.0):
    if ang: im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# ---------- elemen sisipan ----------
fh = F("nunito-latin-900-normal", 68)
head_paper, hp = torn_paper(900, 116, seed=11)
ImageDraw.Draw(head_paper).text((hp + 40, hp + 14), "Kenapa terasa bercelah?", font=fh, fill=DARK)

fc = F("courier-prime-latin-700-normal", 44)
LAB1 = "...terangkat karang giginya."
lab1_paper, l1p = torn_paper(780, 90, seed=21, edge=7)
def lab1_img(nchar, hl):
    im = lab1_paper.copy(); d = ImageDraw.Draw(im); x0, y0 = l1p + 28, l1p + 18
    if hl > 0:
        a = d.textlength("...terangkat ", font=fc); b = d.textlength("karang gigi", font=fc)
        h = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(h).rectangle((x0 + a - 6, y0 + 6, x0 + a - 6 + (b + 12) * hl, y0 + 54), fill=OR + (140,))
        im.alpha_composite(h)
    d.text((x0, y0), LAB1[:nchar], font=fc, fill=DARK); return im

note_paper, np_ = torn_paper(600, 150, color=(255, 246, 214), seed=31, edge=6)
dn = ImageDraw.Draw(note_paper)
dn.text((np_ + 30, np_ + 18), "“pasti kita rasa", font=F("caveat-latin-700-normal", 62), fill=DARK)
dn.text((np_ + 30, np_ + 70), "agak bercelah”", font=F("caveat-latin-700-normal", 80), fill=OR)

fn = F("nunito-latin-800-normal", 40)
name_paper, npp = torn_paper(250, 66, seed=41, edge=5)
ImageDraw.Draw(name_paper).text((npp + 22, npp + 8), "drg. Arham", font=fn, fill=DARK)
TAPE1 = tape(160, 48, 4).rotate(-28, expand=True); TAPE2 = tape(160, 48, 9).rotate(24, expand=True)

# ---------- caption per kata (bagian footage) ----------
fcap = F("nunito-latin-900-normal", 76)
CAPS = [  # (dari, sampai, [(kata, mulai)]) — waktu = detik di seg2 (klip - 3.2)
    (0.05, 0.95, [("Jadi", 0.08), ("ini", 0.22)]),
    (0.95, 1.94, [("pasti", 0.98), ("agak", 1.30)]),
    (1.94, 2.30, [("linu-linu", 1.94)]),
    (2.30, 3.60, [("kita", 2.30), ("rasa.", 2.48)]),
]
HL = {"linu-linu"}
def draw_caption(can, t):
    for a, b, words in CAPS:
        if a <= t < b:
            d = ImageDraw.Draw(can); sp = d.textlength(" ", font=fcap)
            vis = [w for w in words if w[1] <= t + 0.02]
            tot = sum(d.textlength(w, font=fcap) for w, _ in words) + sp * (len(words) - 1)
            x = W / 2 - tot / 2; y = 1560
            for w, s in words:
                if s <= t + 0.02:
                    col = OR if w.strip(".,") in HL else (255, 255, 255)
                    d.text((x, y), w, font=fcap, fill=col, stroke_width=7, stroke_fill=(30, 30, 30))
                x += d.textlength(w, font=fcap) + sp

fhook = F("nunito-latin-900-normal", 70)
def draw_hook(can, t):
    if t > 3.6: return
    a = clamp(t / 0.25) * (1 - clamp((t - 3.4) / 0.2))
    if a <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    lines = ["Habis scaling kok gigi", "terasa bercelah?"]
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=fhook); y = 250 + i * 104
        d.rounded_rectangle((W / 2 - tw / 2 - 26, y - 10, W / 2 + tw / 2 + 26, y + 92), 22, fill=(255, 255, 255, 245))
        d.text((W / 2 - tw / 2, y), ln, font=fhook, fill=OR if i == 1 else DARK)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * a)))
    can.alpha_composite(lay)

# ---------- geometri foto ----------
pw, ph = int(CROP[2] * PSC), int(CROP[3] * PSC)
PH_CX, PH_CY, PH_ANG = 530, 1000, 2.5
cx0, cy0, cw0, ch0 = CROP
def mouth_screen():
    mx, my = 575, 1375
    lx = (mx - cx0) * PSC + BORDER - (pw + 2 * BORDER) / 2; ly = (my - cy0) * PSC + BORDER - (ph + 2 * BORDER) / 2
    a = math.radians(-PH_ANG)
    return PH_CX + lx * math.cos(a) - ly * math.sin(a), PH_CY + lx * math.sin(a) + ly * math.cos(a)

def photo_card(full, k):
    """k=0: footage penuh layar; k=1: foto guntingan. Interpolasi area sumber + ukuran + bingkai."""
    sx = cx0 * k; sy = cy0 * k; sw = W + (cw0 - W) * k; sh = H + (ch0 - H) * k
    src = full.crop((int(sx), int(sy), int(sx + sw), int(sy + sh)))
    dw = W + (pw - W) * k; dh = H + (ph - H) * k
    src = src.resize((int(dw), int(dh)), Image.BILINEAR)
    b = int(BORDER * k)
    card = Image.new("RGBA", (src.width + 2 * b, src.height + 2 * b), (252, 250, 245, 255)); card.paste(src, (b, b))
    if k > 0:
        pad = 40; out = Image.new("RGBA", (card.width + 2 * pad, card.height + 2 * pad), (0, 0, 0, 0))
        m = Image.new("L", out.size, 0); m.paste(int(255 * k), (pad, pad, pad + card.width, pad + card.height))
        shd = Image.new("RGBA", out.size, (40, 25, 10, 0)); shd.putalpha(m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.45))
        out.alpha_composite(shd, (8, 14)); out.alpha_composite(card, (pad, pad))
        if k > 0.85:
            ta = (k - 0.85) / 0.15
            t1 = TAPE1.copy(); t1.putalpha(t1.getchannel("A").point(lambda v: int(v * ta))); t2 = TAPE2.copy(); t2.putalpha(t2.getchannel("A").point(lambda v: int(v * ta)))
            out.alpha_composite(t1, (pad - 50, pad - 30)); out.alpha_composite(t2, (out.width - pad - 100, pad - 34))
        return out
    return card

def stroke(d, pts, prog, width=11):
    n = max(2, int(len(pts) * prog))
    if prog > 0: d.line(pts[:n], fill=OR + (255,), width=width, joint="curve")

proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", os.path.join(HERE, "work/seg2-b.mp4"), "-vf", f"fps={FPS},eq=brightness=0.02:saturation=0.95",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
    "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", os.path.join(HERE, "work/visual2.mp4")], stdin=subprocess.PIPE)

last = None
for i in range(N):
    t = i / FPS
    raw = proc.stdout.read(W * H * 3)
    if len(raw) == W * H * 3: last = Image.frombytes("RGB", (W, H), raw)
    full = last
    k = eio((t - T_IN) / (T_IN_END - T_IN)) * (1 - eio((t - T_OUT) / (T_OUT_END - T_OUT)))
    if k <= 0.001:
        can = full.convert("RGBA")
        draw_hook(can, t); draw_caption(can, t)
    else:
        can = BG.copy()
        card = photo_card(full, k)
        ccx = W / 2 + (PH_CX - W / 2) * k; ccy = H / 2 + (PH_CY - H / 2) * k
        place(can, card, ccx, ccy, PH_ANG * k)
        out_a = 1 - clamp((t - T_OUT) / 0.15)   # elemen kertas hilang cepat sebelum foto membesar
        if t >= 4.0:
            q = eo((t - 4.0) / 0.35); place(can, head_paper, 540, 300 - (1 - q) * 60, -1.5, alpha=q * out_a)
        if t >= 4.15:
            q = eo((t - 4.15) / 0.3); place(can, name_paper, 240, 520, -4, alpha=q * out_a)
        if t >= 4.0:
            q = eo((t - 4.0) / 0.3); nchar = int(len(LAB1) * clamp((t - 4.05) / 0.95))
            place(can, lab1_img(nchar, clamp((t - 4.55) / 0.4)), 430 - (1 - q) * 80, 1450, -3, alpha=q * out_a)
        if t >= 5.65:
            q = eo((t - 5.65) / 0.3); place(can, note_paper, 700 + (1 - q) * 80, 1640, 3, alpha=q * out_a)
        if t >= 7.75 and out_a > 0:
            mxs, mys = mouth_screen()
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); r = random.Random(77)
            circ = [(mxs + (120 + r.uniform(-6, 6)) * math.cos(a), mys + (85 + r.uniform(-6, 6)) * math.sin(a)) for a in np.linspace(-2.6, -2.6 + 2 * math.pi * 1.08, 70)]
            stroke(d, circ, clamp((t - 7.75) / 0.4))
            arr = [(985, 1575), (990, 1500), (970, 1440), (930, 1400)]
            pa = clamp((t - 8.25) / 0.25); stroke(d, arr, pa, 10)
            if pa >= 1:
                ex, ey = arr[-1]; d.line([(ex, ey), (ex + 36, ey - 2)], fill=OR + (255,), width=10); d.line([(ex, ey), (ex + 14, ey + 32)], fill=OR + (255,), width=10)
            if out_a < 1: ov.putalpha(ov.getchannel("A").point(lambda v: int(v * out_a)))
            can.alpha_composite(ov)
    enc.stdin.write(can.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); proc.kill()
print("visual2 ok", N)
