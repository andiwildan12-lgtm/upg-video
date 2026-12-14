"""Papan gambar V2: per orang 4 tahap (host bertanya lebar -> zoom narasumber -> "Kenapa?" zoom host -> format V1)."""
import subprocess
from PIL import Image, ImageDraw, ImageFont
from urutan import URUTAN, KROP, TUTUP, dur
SRC = '../../aset-drive/growwith-hari-pertama'; P = 'kerja/papan/'
def kotak(fx, fy):
    w, h = 1080 / KROP, 1920 / KROP
    return max(0, min(1080 - w, fx - w / 2)), max(0, min(1920 - h, fy - 450)), w, h
def frame(o, t, nm):
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', f"{SRC}/{o['f']}", '-frames:v', '1', '-vf', 'scale=1080:1920', P + nm], check=True)
    return Image.open(P + nm).convert('RGB')
def zm(img, fx, fy): x0, y0, w, h = kotak(fx, fy); return img.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((1080, 1920))
q = Image.open(P + 'o0.png').convert('RGBA'); qq = q.crop((0, 0, 1080, 700))  # hanya pertanyaan di atas
def lap(img):
    img = img.convert('RGBA'); img.alpha_composite(qq, (0, 0)); return img.convert('RGB')
W, H = 150, 267; G = 8
im = Image.new('RGB', (30 + 2 * (4 * (W + 6) + 30), 120 + 4 * (H + 52)), '#F3F4F7'); d = ImageDraw.Draw(im)
fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
tot = sum(dur(o) for o in URUTAN) + TUTUP
d.text((30, 14), f'Papan gambar V2 · GrowWith "Hari pertama kerja, paling panik apa?" · total ±{tot:.0f} dtk', font=fb, fill='#020202')
d.text((30, 40), 'Tiap orang: (1) host bertanya, gambar lebar  (2) jawaban, zoom ke narasumber  (3) "Kenapa?", zoom ke host  (4) alasan: format V1 + efek', font=fs, fill='#020202')
d.text((30, 60), 'Jeda diam antara pertanyaan dan jawaban dibuang. Zoom bergerak halus 0,35 dtk. Efek, subtitle, penutup sama dengan V1.', font=fs, fill='#020202')
t = 0
for i, o in enumerate(URUTAN):
    cx = 30 + (i % 2) * (4 * (W + 6) + 30); cy = 90 + (i // 2) * (H + 52)
    d.text((cx, cy), f"#{i + 1} {o['f'][4:8]} · {o['tempat']} · {t:.1f}-{t + dur(o):.1f}", font=fb, fill='#01AB7A'); t += dur(o)
    a = frame(o, (o['q0'] + o['q1']) / 2, f'v2_{i}a.png')
    b = zm(frame(o, (o['a'] + (o['k'] or o['end'])) / 2, f'v2_{i}b.png'), o['fx'], o['fy'])
    tiles = [(lap(a), '1 tanya (lebar)'), (lap(b), '2 jawab (zoom)')]
    if o['k']:
        c = zm(frame(o, o['k'] + 0.3, f'v2_{i}c.png'), o['hx'], o['hy'])
        e = zm(frame(o, (o['b'] + o['end']) / 2, f'v2_{i}d.png'), o['fx'], o['fy'])
        tiles += [(lap(c), '3 "Kenapa?" (host)'), (lap(e), '4 alasan + efek V1')]
    for j, (g, s) in enumerate(tiles):
        x = cx + j * (W + 6); im.paste(g.resize((W, H)), (x, cy + 22)); d.text((x, cy + 22 + H + 3), s, font=fs, fill='#020202')
im.save('papan-gambar-V2.jpg', quality=88); print(round(tot, 1))
