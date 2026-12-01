#!/usr/bin/env python3
"""TRIAL gaya kolase kertas (5 dtk), drg. Arham "bercelah". Bukan template/aturan resmi.
Masukan: work/seg-b.mp4 (sudah mosaik latar + mata pasien). Keluaran: out/trial-kertas-5dtk.mp4
"""
import math, random, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 5.2
N = int(DUR * FPS)
HERE = os.path.dirname(os.path.abspath(__file__))
F = lambda n, s: ImageFont.truetype(os.path.join(HERE, "work/fonts", n + ".ttf"), s)
OR = (250, 114, 9); DARK = (42, 42, 42); AMBER = (248, 192, 0)
CROP = (90, 640, 600, 880)          # x, y, w, h di frame klip 1080x1920
PSC = 1.2                            # skala foto
BORDER = 20

def ease(x):  # easeOutBack ringan
    x = min(max(x, 0), 1); c = 1.4
    return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def clamp(x): return min(max(x, 0), 1)

# ---------- latar kertas ----------
rng = np.random.default_rng(7)
base = np.ones((H, W, 3)) * np.array([243, 234, 216])
noise = rng.normal(0, 5, (H, W, 1))
fib = Image.fromarray((rng.random((H // 4, W // 4)) * 255).astype(np.uint8)).resize((W, H)).filter(ImageFilter.GaussianBlur(3))
fib = (np.asarray(fib)[..., None] - 128) * 0.035
yy, xx = np.mgrid[0:H, 0:W]
vig = 1 - 0.18 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2.2
BG = Image.fromarray(np.clip((base + noise + fib) * vig[..., None], 0, 255).astype(np.uint8))

def torn_paper(w, h, color=(255, 253, 247), seed=1, edge=10):
    """kertas sobek: tepi bergerigi + bayangan"""
    r = random.Random(seed); pad = 40
    pts = []
    for x in range(0, w + 1, 14): pts.append((pad + x, pad + r.uniform(0, edge)))
    for y in range(0, h + 1, 14): pts.append((pad + w - r.uniform(0, edge), pad + y))
    for x in range(w, -1, -14): pts.append((pad + x, pad + h - r.uniform(0, edge)))
    for y in range(h, -1, -14): pts.append((pad + r.uniform(0, edge), pad + y))
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    sh = m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: v * 0.38)
    shadow = Image.new("RGBA", im.size, (40, 25, 10, 0)); shadow.putalpha(sh)
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.alpha_composite(shadow, (6, 10))
    paper = Image.new("RGBA", im.size, color + (255,))
    pn = (np.asarray(paper).astype(float)); pn[..., :3] += rng.normal(0, 4, pn[..., :3].shape)
    paper = Image.fromarray(np.clip(pn, 0, 255).astype(np.uint8)); paper.putalpha(m)
    out.alpha_composite(paper)
    return out, pad

def tape(w=150, h=46, seed=3):
    r = random.Random(seed)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    pts = [(0, 0)] + [(w, 0)] + [(w - r.uniform(0, 8), y) for y in range(0, h, 6)] + [(w, h), (0, h)] + [(r.uniform(0, 8), y) for y in range(h, 0, -6)]
    d.polygon(pts, fill=(236, 224, 196, 200))
    return im

def place(canvas, im, cx, cy, ang=0, sc=1.0, alpha=1.0):
    if sc != 1.0: im = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
    if ang: im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    canvas.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def jit(t, k, amp=1.6):
    r = random.Random(int(t * 12) * 97 + k)   # goyang stop-motion 12 fps
    return r.uniform(-amp, amp), r.uniform(-amp, amp), r.uniform(-0.35, 0.35)

# ---------- elemen statis ----------
# 1) strip hook
hook_w, hook_h = 930, 250
HOOK, hp = torn_paper(hook_w, hook_h, seed=11)
fh = F("nunito-latin-900-normal", 82)
l1, l2 = "Habis scaling kok gigi", "terasa bercelah?"
def hook_img(prog_hl):
    im = HOOK.copy(); d = ImageDraw.Draw(im)
    x0 = hp + 44; y1 = hp + 34; y2 = y1 + 104
    # stabilo di "bercelah?"
    pre = d.textlength("terasa ", font=fh); wbc = d.textlength("bercelah?", font=fh)
    if prog_hl > 0:
        hl = Image.new("RGBA", im.size, (0, 0, 0, 0)); hd = ImageDraw.Draw(hl)
        r = random.Random(5); top = y2 + 22; bot = y2 + 96; L = wbc + 24
        xe = x0 + pre - 12 + L * prog_hl
        hd.polygon([(x0 + pre - 12, top + 4), (xe, top), (xe + 4, bot - 2), (x0 + pre - 14, bot)], fill=OR + (150,))
        im.alpha_composite(hl)
    d.text((x0, y1), l1, font=fh, fill=DARK)
    d.text((x0, y2), l2, font=fh, fill=DARK)
    return im

# 2) foto guntingan
pw, ph = int(CROP[2] * PSC), int(CROP[3] * PSC)
def photo_frame(fr):
    card = Image.new("RGBA", (pw + 2 * BORDER, ph + 2 * BORDER), (252, 250, 245, 255))
    card.paste(fr, (BORDER, BORDER))
    pad = 40; out = Image.new("RGBA", (card.width + 2 * pad, card.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", out.size, 0); m.paste(255, (pad, pad, pad + card.width, pad + card.height))
    sh = Image.new("RGBA", out.size, (40, 25, 10, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.45))
    out.alpha_composite(sh, (8, 14)); out.alpha_composite(card, (pad, pad))
    t1 = tape(160, 48, 4).rotate(-28, expand=True); t2 = tape(160, 48, 9).rotate(24, expand=True)
    out.alpha_composite(t1, (pad - 50, pad - 30)); out.alpha_composite(t2, (out.width - pad - 100, pad - 34))
    return out, pad

# 3) label ketik "...terangkat karang giginya."
fc = F("courier-prime-latin-700-normal", 44)
LAB1 = "...terangkat karang giginya."
lab1_paper, l1p = torn_paper(780, 90, seed=21, edge=7)
def lab1_img(nchar, hl):
    im = lab1_paper.copy(); d = ImageDraw.Draw(im)
    x0, y0 = l1p + 28, l1p + 18
    if hl > 0:
        a = d.textlength("...terangkat ", font=fc); b = d.textlength("karang gigi", font=fc)
        h = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(h).rectangle((x0 + a - 6, y0 + 6, x0 + a - 6 + (b + 12) * hl, y0 + 54), fill=OR + (140,))
        im.alpha_composite(h)
    d.text((x0, y0), LAB1[:nchar], font=fc, fill=DARK)
    return im

# 4) catatan tulisan tangan
fk = F("caveat-latin-700-normal", 80)
note_paper, np_ = torn_paper(600, 150, color=(255, 246, 214), seed=31, edge=6)
def note_img():
    im = note_paper.copy(); d = ImageDraw.Draw(im)
    d.text((np_ + 30, np_ + 18), "“pasti kita rasa", font=F("caveat-latin-700-normal", 62), fill=DARK)
    d.text((np_ + 30, np_ + 70), "agak bercelah”", font=fk, fill=OR)
    return im

# 5) name tag kecil
fn = F("nunito-latin-800-normal", 40)
name_paper, npp = torn_paper(250, 66, seed=41, edge=5)
ImageDraw.Draw(name_paper).text((npp + 22, npp + 8), "drg. Arham", font=fn, fill=DARK)

def stroke(d, pts, prog, width=11, col=OR):
    n = max(2, int(len(pts) * prog))
    if prog > 0: d.line(pts[:n], fill=col + (255,), width=width, joint="curve")

# ---------- frame video ----------
cx, cy, cw, ch = CROP
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", os.path.join(HERE, "work/seg-b.mp4"), "-vf",
    f"fps={FPS},crop={cw}:{ch}:{cx}:{cy},scale={pw}:{ph},eq=brightness=0.02:saturation=0.92",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
    "-i", "-", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", os.path.join(HERE, "work/visual.mp4")], stdin=subprocess.PIPE)

PH_CX, PH_CY, PH_ANG = 530, 1000, 2.5
# titik mulut pasien (koordinat frame klip) -> koordinat layar
def mouth_screen(t):
    mx, my = 575, 1360
    lx = (mx - cx) * PSC + BORDER + 40 - (pw + 2 * BORDER + 80) / 2
    ly = (my - cy) * PSC + BORDER + 40 - (ph + 2 * BORDER + 80) / 2
    a = math.radians(-PH_ANG)
    return PH_CX + lx * math.cos(a) - ly * math.sin(a), PH_CY + lx * math.sin(a) + ly * math.cos(a)

last = None
for i in range(N):
    t = i / FPS
    raw = proc.stdout.read(pw * ph * 3)
    if len(raw) == pw * ph * 3: last = Image.frombytes("RGB", (pw, ph), raw)
    fr = last
    # kamera pelan mendekat
    can = BG.copy().convert("RGBA")
    # foto: masuk dari bawah 0.10-0.55
    p = ease((t - 0.10) / 0.45)
    if p > 0:
        ph_img, _ = photo_frame(fr)
        jx, jy, ja = jit(t, 2)
        place(can, ph_img, PH_CX + jx, PH_CY + (1 - p) * 1100 + jy, PH_ANG + (1 - p) * 8 + ja)
        # name tag
        q = ease((t - 0.7) / 0.3)
        if q > 0: place(can, name_paper, 240 + jx, 520 + jy, -4, sc=0.6 + 0.4 * q)
    # hook: jatuh dari atas 0-0.35, stabilo 0.55-0.95
    p = ease(t / 0.35)
    jx, jy, ja = jit(t, 1)
    place(can, hook_img(clamp((t - 0.55) / 0.4)), 540 + jx, 250 - (1 - p) * 500 + jy, -1.5 + ja)
    # label ketik 0.35-1.35, stabilo 1.0-1.4
    if t >= 0.30:
        q = ease((t - 0.30) / 0.25)
        nchar = int(len(LAB1) * clamp((t - 0.40) / 0.95))
        jx, jy, ja = jit(t, 3)
        place(can, lab1_img(nchar, clamp((t - 1.0) / 0.4)), 430 + jx - (1 - q) * 700, 1450 + jy, -3 + ja)
    # catatan tangan 2.1, lingkaran + panah spidol 3.9-4.5
    if t >= 2.05:
        q = ease((t - 2.05) / 0.3)
        jx, jy, ja = jit(t, 4)
        place(can, note_img(), 700 + jx + (1 - q) * 600, 1640 + jy, 3 + ja)
    if t >= 3.85:
        mxs, mys = mouth_screen(t)
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        r = random.Random(77)
        circ = [(mxs + (120 + r.uniform(-6, 6)) * math.cos(a), mys + (85 + r.uniform(-6, 6)) * math.sin(a))
                for a in np.linspace(-2.6, -2.6 + 2 * math.pi * 1.08, 70)]
        stroke(d, circ, clamp((t - 3.85) / 0.4))
        arr = [(985, 1575), (990, 1500), (970, 1440), (930, 1400)]
        pa = clamp((t - 4.25) / 0.25); stroke(d, arr, pa, 10)
        if pa >= 1:
            ex, ey = arr[-1]; d.line([(ex, ey), (ex + 36, ey - 2)], fill=OR + (255,), width=10); d.line([(ex, ey), (ex + 14, ey + 32)], fill=OR + (255,), width=10)
        can.alpha_composite(ov)
    # grain halus di atas semua
    g = rng.normal(0, 5, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)
    arr_ = np.asarray(can.convert("RGB")).astype(np.int16) + g.astype(np.int16)
    enc.stdin.write(np.clip(arr_, 0, 255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); proc.kill()
print("visual ok", N, "frame")
