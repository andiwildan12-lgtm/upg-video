#!/usr/bin/env python3
"""TRIAL v3: halaman kertas PERKENALAN DOKTER setelah hook footage (dipasang di atas potongan c1, mulai 3,0 dtk) 3,5 dtk (tanpa goyang), berakhir tepat di frame penuh klip IMG_1363 dtk 3,6
= awal potongan c0 di edit Remotion. Keluaran: work/intro3.mp4. Bukan template/aturan resmi.
"""
import math, random, subprocess, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 3.6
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


CLIP = os.path.join(HERE, "public/clips/IMG_1363.mp4"); C_IN = 0.0
CROP = (100, 420, 900, 1100); PSC = 0.82; BORDER = 20
pw, ph = int(CROP[2] * PSC), int(CROP[3] * PSC)
PH_CX, PH_CY, PH_ANG = 540, 930, -2.0
T_OUT, T_OUT_END = 2.95, 3.6
TAPE1 = tape(160, 48, 4).rotate(-28, expand=True); TAPE2 = tape(160, 48, 9).rotate(24, expand=True)

fh = F("nunito-latin-900-normal", 80)
HOOK, hp = torn_paper(930, 240, seed=11)
def hook_img(prog):
    im = HOOK.copy(); d = ImageDraw.Draw(im); x0 = hp + 44; y1 = hp + 30; y2 = y1 + 102
    pre = d.textlength("terasa ", font=fh); wbc = d.textlength("bercelah?", font=fh)
    if prog > 0:
        hl = Image.new("RGBA", im.size, (0, 0, 0, 0)); top = y2 + 22; bot = y2 + 94; xe = x0 + pre - 12 + (wbc + 24) * prog
        ImageDraw.Draw(hl).polygon([(x0 + pre - 12, top + 4), (xe, top), (xe + 4, bot - 2), (x0 + pre - 14, bot)], fill=OR + (150,))
        im.alpha_composite(hl)
    d.text((x0, y1), "Habis scaling kok gigi", font=fh, fill=DARK); d.text((x0, y2), "terasa bercelah?", font=fh, fill=DARK)
    return im
note, npd = torn_paper(500, 132, seed=31, edge=6)
_d = ImageDraw.Draw(note); _f = F("courier-prime-latin-700-normal", 80)
_hl = Image.new("RGBA", note.size, (0, 0, 0, 0)); ImageDraw.Draw(_hl).rectangle((npd + 22, npd + 30, npd + 30 + _d.textlength("drg. Arham", font=_f) + 10, npd + 108), fill=OR + (150,))
note.alpha_composite(_hl); _d.text((npd + 30, npd + 22), "drg. Arham", font=_f, fill=DARK)
fcap = F("nunito-latin-900-normal", 64)
CAPS = [(0.05, 1.75, [("Masalahnya", 0.05), ("apa?", 0.4)], "drg. Arham"), (1.82, 3.0, [("Karang", 1.82), ("gigi.", 2.6)], "Pasien")]
def draw_caption(can, t, alpha):
    if alpha <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    ft = F("nunito-latin-900-normal", 32)
    for a, b, words, who in CAPS:
        if a <= t < b:
            tw_ = d.textlength(who, font=ft) + 40; pas = who == "Pasien"
            d.rounded_rectangle((W / 2 - tw_ / 2, 1488, W / 2 + tw_ / 2, 1534), 23, fill=(255, 255, 255) if pas else OR, outline=DARK if pas else None, width=2)
            d.text((W / 2 - tw_ / 2 + 20, 1491), who, font=ft, fill=DARK if pas else (255, 255, 255))
            sp = d.textlength(" ", font=fcap); tot = sum(d.textlength(w, font=fcap) for w, _ in words) + sp * (len(words) - 1)
            x = W / 2 - tot / 2
            for w, s0 in words:
                d.text((x, 1545), w, font=fcap, fill=OR if w.lower().startswith(("karang", "gigi")) else DARK)
                x += d.textlength(w, font=fcap) + sp
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * alpha))); can.alpha_composite(lay)

def photo_card(full, k):
    cx0, cy0, cw0, ch0 = CROP
    sx = cx0 * k; sy = cy0 * k; sw = W + (cw0 - W) * k; sh = H + (ch0 - H) * k
    src = full.crop((int(sx), int(sy), int(sx + sw), int(sy + sh)))
    dw = W + (pw - W) * k; dh = H + (ph - H) * k
    src = src.resize((int(dw), int(dh)), Image.BILINEAR); b = int(BORDER * k)
    card = Image.new("RGBA", (src.width + 2 * b, src.height + 2 * b), (252, 250, 245, 255)); card.paste(src, (b, b))
    if k <= 0: return card
    pad = 40; out = Image.new("RGBA", (card.width + 2 * pad, card.height + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", out.size, 0); m.paste(int(255 * k), (pad, pad, pad + card.width, pad + card.height))
    shd = Image.new("RGBA", out.size, (40, 25, 10, 0)); shd.putalpha(m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: v * 0.45))
    out.alpha_composite(shd, (8, 14)); out.alpha_composite(card, (pad, pad))
    if k > 0.85:
        ta = (k - 0.85) / 0.15
        for tp, xy in ((TAPE1, (pad - 50, pad - 30)), (TAPE2, (out.width - pad - 100, pad - 34))):
            t_ = tp.copy(); t_.putalpha(t_.getchannel("A").point(lambda v: int(v * ta))); out.alpha_composite(t_, xy)
    return out

proc = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(C_IN), "-i", CLIP, "-t", str(DUR + 0.2), "-vf", f"fps={FPS}",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
    "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", os.path.join(HERE, "work/intro3.mp4")], stdin=subprocess.PIPE)
LOGO_POJOK = Image.open(os.path.join(HERE, "work/opsi/logo-pojok-oranye.png")).convert("RGBA")
last = None
for i in range(N):
    t = i / FPS
    raw = proc.stdout.read(W * H * 3)
    if len(raw) == W * H * 3: last = Image.frombytes("RGB", (W, H), raw)
    k_in = eo((t - 0.05) / 0.4)                       # foto masuk dari bawah
    k = 1 - eio((t - T_OUT) / (T_OUT_END - T_OUT))    # foto membesar jadi penuh
    if i == N - 1: k = 0
    if k <= 0.001:
        can = last.convert("RGBA")
    else:
        can = BG.copy()
        card = photo_card(last, k)
        ccx = W / 2 + (PH_CX - W / 2) * k; ccy = H / 2 + (PH_CY - H / 2) * k + (1 - k_in) * 1100
        place(can, card, ccx, ccy, PH_ANG * k)
        fa = 1 - clamp((t - (T_OUT - 0.2)) / 0.2)     # elemen kertas hilang sebelum foto membesar
        if t >= 0.5:
            q = eo((t - 0.5) / 0.3); place(can, note, 330, 1370 + (1 - q) * 40, -3, alpha=q * fa)
        draw_caption(can, t, fa)
    can.alpha_composite(LOGO_POJOK, (40, 140))
    enc.stdin.write(can.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); proc.kill()
print("intro ok", N)
