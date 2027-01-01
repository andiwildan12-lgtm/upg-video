#!/usr/bin/env python3
"""Jalur 5 HALAMAN KERTAS PERKENALAN DOKTER (keputusan Dir 1 Des 2026).

Satu potongan footage dokter (biasanya potongan ke-2, tepat SETELAH hook footage) diganti halaman kolase kertas:
latar kertas bertekstur, footage dokter jadi foto guntingan (bingkai putih, selotip) yang tetap berjalan, label nama
kertas sobek "drg. Nama" berstabilo oranye, subtitle S1 (teks gelap + kata kunci oranye) di bawah foto, logo UPG oranye
kiri atas. TANPA goyang. Di 0,65 dtk terakhir foto membesar halus menjadi footage penuh, jadi menyambung mulus ke potongan
berikutnya (klip yang sama, lanjut dari detik `out`).

edit.json:
  "kertas": {"cut": 1, "nama": "drg. Arham", "crop": [100, 420, 900, 1100]}
    cut  = nomor potongan (0 = pertama) yang dijadikan halaman kertas; durasi halaman = durasi potongan (disarankan 3–4 dtk)
    crop = area footage 1080x1920 yang dijadikan foto (x, y, lebar, tinggi; bawaan [100, 400, 900, 1150]); pilih area
           wajah+badan dokter, hindari area mosaik besar.
  Potongan itu sebaiknya tanpa judul/pill (tertutup halaman kertas) dan dengan suara ucapan asli (vol 1).

Pemakaian (setelah render_edukasi.py final):
  python3 halaman_kertas.py <proyek> buat            -> work/kertas.mp4 + work/kertas-sfx.wav (+ work/kertas-cek.jpg)
  python3 halaman_kertas.py <proyek> gabung <video>  -> <video tanpa .mp4>-kertas.mp4 (tempel + loudnorm -14)
Butuh: Pillow, numpy, fontTools + brotli (mengubah woff2 di public/fonts jadi ttf di work/fonts).
"""
import json, math, os, random, re, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

if len(sys.argv) < 3:
    sys.exit(__doc__)
P = Path(sys.argv[1]).resolve(); MODE = sys.argv[2]
W, H, FPS = 1080, 1920, 30
OR = (250, 114, 9); DARK = (42, 42, 42)
E = json.loads((P / "edit.json").read_text())
K = E.get("kertas") or sys.exit("edit.json belum punya bagian \"kertas\"")
TL = (P / "src" / "timeline.js").read_text()
CUTS = json.loads(re.search(r"export const CUTS = (\[.*?\]);", TL, re.S).group(1))
CAPS = json.loads(re.search(r"export const CAPTIONS = (\[.*?\]);", TL, re.S).group(1))
cut = CUTS[K["cut"]]; T0, DUR = cut["start"], cut["dur"]

if MODE == "gabung":
    src = Path(sys.argv[3]).resolve(); out = src.with_name(src.stem + "-kertas.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-i", str(P / "work/kertas.mp4"), "-i", str(P / "work/kertas-sfx.wav"),
        "-filter_complex", f"[1:v]setpts=PTS-STARTPTS+{T0}/TB[iv];[0:v][iv]overlay=0:0:enable='between(t,{T0},{T0 + DUR - 0.01:.3f})':eof_action=pass[v];"
        f"[2:a]adelay={int(T0 * 1000)}|{int(T0 * 1000)}[s];[0:a][s]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
        "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "20", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart", str(out)], check=True)
    print("->", out); sys.exit()

# ---------- font (woff2 -> ttf) ----------
FD = P / "work" / "fonts"; FD.mkdir(parents=True, exist_ok=True)
def F(name, size):
    ttf = FD / f"{name}.ttf"
    if not ttf.exists():
        from fontTools.ttLib import TTFont
        t = TTFont(str(P / "public" / "fonts" / f"{name}.woff2")); t.flavor = None; t.save(str(ttf))
    return ImageFont.truetype(str(ttf), size)

def eo(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def eio(x): x = min(max(x, 0), 1); return 3 * x * x - 2 * x * x * x
def clamp(x): return min(max(x, 0), 1)

rng = np.random.default_rng(7)
base = np.ones((H, W, 3)) * np.array([243, 234, 216]); noise = rng.normal(0, 5, (H, W, 1))
fib = Image.fromarray((rng.random((H // 4, W // 4)) * 255).astype(np.uint8)).resize((W, H)).filter(ImageFilter.GaussianBlur(3))
fib = (np.asarray(fib)[..., None] - 128) * 0.035
yy, xx = np.mgrid[0:H, 0:W]; vig = 1 - 0.18 * (((xx - W / 2) / W) ** 2 + ((yy - H / 2) / H) ** 2) * 2.2
BG = Image.fromarray(np.clip((base + noise + fib) * vig[..., None], 0, 255).astype(np.uint8)).convert("RGBA")

def torn_paper(w, h, color=(255, 253, 247), seed=1, edge=8):
    r = random.Random(seed); pad = 40; pts = []
    for x in range(0, w + 1, 14): pts.append((pad + x, pad + r.uniform(0, edge)))
    for y in range(0, h + 1, 14): pts.append((pad + w - r.uniform(0, edge), pad + y))
    for x in range(w, -1, -14): pts.append((pad + x, pad + h - r.uniform(0, edge)))
    for y in range(h, -1, -14): pts.append((pad + r.uniform(0, edge), pad + y))
    im = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255)
    sh = Image.new("RGBA", im.size, (40, 25, 10, 0)); sh.putalpha(m.filter(ImageFilter.GaussianBlur(9)).point(lambda v: v * 0.38))
    out = Image.new("RGBA", im.size, (0, 0, 0, 0)); out.alpha_composite(sh, (6, 10))
    pn = np.ones((im.height, im.width, 4)) * np.array(color + (255,), float); pn[..., :3] += rng.normal(0, 4, pn[..., :3].shape)
    paper = Image.fromarray(np.clip(pn, 0, 255).astype(np.uint8)); paper.putalpha(m); out.alpha_composite(paper); return out, pad

def tape(w, h, seed):
    r = random.Random(seed); im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    pts = [(0, 0), (w, 0)] + [(w - r.uniform(0, 8), y) for y in range(0, h, 6)] + [(w, h), (0, h)] + [(r.uniform(0, 8), y) for y in range(h, 0, -6)]
    ImageDraw.Draw(im).polygon(pts, fill=(236, 224, 196, 200)); return im

def place(can, im, cx, cy, ang=0, alpha=1.0):
    if ang: im = im.rotate(ang, resample=Image.BICUBIC, expand=True)
    if alpha < 1: im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * alpha)))
    can.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

# ---------- elemen ----------
CROP = tuple(K.get("crop", [100, 400, 900, 1150])); PSC = min(740 / CROP[2], 960 / CROP[3]); BORDER = 20
pw, ph = int(CROP[2] * PSC), int(CROP[3] * PSC)
PH_CX, PH_CY, PH_ANG = 540, 930, -2.0
T_OUT = DUR - 0.65
TAPE1 = tape(160, 48, 4).rotate(-28, expand=True); TAPE2 = tape(160, 48, 9).rotate(24, expand=True)
fnm = F("courier-prime-latin-700-normal", 80)
d0 = ImageDraw.Draw(Image.new("RGBA", (1, 1))); nw = int(d0.textlength(K["nama"], font=fnm))
NAME, npd = torn_paper(nw + 70, 132, seed=31, edge=6)
hl = Image.new("RGBA", NAME.size, (0, 0, 0, 0)); ImageDraw.Draw(hl).rectangle((npd + 22, npd + 30, npd + 40 + nw, npd + 108), fill=OR + (150,))
NAME.alpha_composite(hl); ImageDraw.Draw(NAME).text((npd + 30, npd + 22), K["nama"], font=fnm, fill=DARK)
logo = Image.open(P / "public" / "logo-upg-mendatar.png").convert("RGBA"); logo = logo.resize((270, int(logo.height * 270 / logo.width)), Image.LANCZOS)
LOGO = Image.new("RGBA", (logo.width + 40, logo.height + 40), (0, 0, 0, 0)); s_ = Image.new("RGBA", logo.size, (0, 0, 0, 255))
s_.putalpha(logo.getchannel("A").filter(ImageFilter.GaussianBlur(3)).point(lambda v: int(v * 0.4))); LOGO.alpha_composite(s_, (20, 21)); LOGO.alpha_composite(logo, (20, 20))
fcap = F("poppins-latin-800-normal", 62)
caps = [g for g in CAPS if T0 - 0.01 <= g["from"] < T0 + DUR]

def draw_caption(can, t, alpha):
    if alpha <= 0: return
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for g in caps:
        if g["from"] <= T0 + t < g["to"]:
            sp = d.textlength(" ", font=fcap); ws = g["words"]
            rows, cur = [], []
            for w in ws:
                test = cur + [w]
                if sum(d.textlength(x["text"], font=fcap) for x in test) + sp * (len(test) - 1) > 900 and cur: rows.append(cur); cur = [w]
                else: cur = test
            rows.append(cur); y = 1545
            for r in rows:
                tot = sum(d.textlength(x["text"], font=fcap) for x in r) + sp * (len(r) - 1); x = W / 2 - tot / 2
                for w in r:
                    d.text((x, y), w["text"], font=fcap, fill=OR if w.get("hl") else DARK); x += d.textlength(w["text"], font=fcap) + sp
                y += 80
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * alpha))); can.alpha_composite(lay)

def photo_card(full, k):
    cx0, cy0, cw0, ch0 = CROP
    sx, sy = cx0 * k, cy0 * k; sw, sh = W + (cw0 - W) * k, H + (ch0 - H) * k
    src = full.crop((int(sx), int(sy), int(sx + sw), int(sy + sh))).resize((int(W + (pw - W) * k), int(H + (ph - H) * k)), Image.BILINEAR)
    b = int(BORDER * k); card = Image.new("RGBA", (src.width + 2 * b, src.height + 2 * b), (252, 250, 245, 255)); card.paste(src, (b, b))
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

clip = P / "public" / "clips" / f"{cut['clip']}.mp4"
N = int(round(DUR * FPS))
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(cut["in"]), "-i", str(clip), "-t", str(DUR + 0.2), "-vf", f"fps={FPS}",
    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", str(P / "work/kertas.mp4")], stdin=subprocess.PIPE)
last = None; cek = None
for i in range(N):
    t = i / FPS; raw = proc.stdout.read(W * H * 3)
    if len(raw) == W * H * 3: last = Image.frombytes("RGB", (W, H), raw)
    k_in = eo((t - 0.05) / 0.4); k = 1 - eio((t - T_OUT) / 0.65)
    if i == N - 1: k = 0
    if k <= 0.001:
        can = last.convert("RGBA")
    else:
        can = BG.copy()
        place(can, photo_card(last, k), W / 2 + (PH_CX - W / 2) * k, H / 2 + (PH_CY - H / 2) * k + (1 - k_in) * 1100, PH_ANG * k)
        fa = 1 - clamp((t - (T_OUT - 0.2)) / 0.2)
        if t >= 0.5:
            q = eo((t - 0.5) / 0.3); place(can, NAME, 60 + NAME.width / 2, 1370 + (1 - q) * 40, -3, alpha=q * fa)
        draw_caption(can, t, fa)
    can.alpha_composite(LOGO, (40, 140))
    if abs(t - min(2.0, DUR / 2)) < 0.5 / FPS: cek = can.convert("RGB")
    enc.stdin.write(can.convert("RGB").tobytes())
enc.stdin.close(); enc.wait(); proc.kill()
if cek: cek.resize((540, 960)).save(P / "work/kertas-cek.jpg", quality=88)
# SFX kertas: swish masuk, klik label nama, whoosh saat membesar (suara ucapan tetap dari render Remotion)
X = P / "public" / "sfx"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(X / "swish.mp3"), "-i", str(X / "click.mp3"), "-i", str(X / "whoosh.mp3"), "-filter_complex",
    f"[0:a]volume=0.30[a1];[1:a]adelay=500|500,volume=0.25[a2];[2:a]adelay={int(T_OUT * 1000)}|{int(T_OUT * 1000)},volume=0.28[a3];"
    f"[a1][a2][a3]amix=inputs=3:normalize=0,apad=whole_dur={DUR},aresample=48000[a]", "-map", "[a]", "-t", str(DUR), "-ac", "2",
    str(P / "work/kertas-sfx.wav")], check=True)
print(f"halaman kertas: potongan c{K['cut']} ({cut['clip']}), mulai {T0} dtk, {DUR} dtk -> work/kertas.mp4, cek: work/kertas-cek.jpg")
