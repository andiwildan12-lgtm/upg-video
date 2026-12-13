"""Papan gambar V5: efek baru #5 drg. Izza dan #6 drg. Meuthia (klip lain sama dengan V4, transisi tanpa SFX)."""
from PIL import Image, ImageDraw, ImageFont, ImageOps
from urutan import URUTAN, EFEK, SLOW, ZOOM, XF, TUTUP, dur
P = 'kerja/papan/'
def z(img, x, y, k): w, h = 1080 / k, 1920 / k; a, b = x * (1 - 1 / k), y * (1 - 1 / k); return img.crop((int(a), int(b), int(a + w), int(b + h))).resize((1080, 1920))
def lap(bg, ov): bg = bg.convert('RGBA'); bg.alpha_composite(Image.open(P + ov).convert('RGBA')); return bg.convert('RGB')
im_ = lambda f: Image.open(P + f).convert('RGB')
iz, me = URUTAN[4], URUTAN[5]; ek = EFEK[5]['ekonomi']
t = 0; mulai = []
for i, o in enumerate(URUTAN): mulai.append(t); t += dur(o, i) - XF
tot = t + XF + TUTUP
s5 = mulai[4]; tE5 = s5 + iz['s1'] - iz['a'] + (iz['e1'] - iz['s1']) / SLOW; R = EFEK[4]['ulang']['r']; dP = iz['e1'] - iz['s1']
s6 = mulai[5]; tE6 = s6 + me['s1'] - me['a'] + (me['e1'] - me['s1']) / SLOW; g = ek['warna'] - me['e1']; pz = ek['z_sampai'] - ek['warna']
rew = z(im_('i2.jpg'), iz['fx'], iz['fy'], ZOOM)
row1 = [(lap(z(im_('i1.jpg'), iz['fx'], iz['fy'], ZOOM), 'c41.png'), f'{tE5 - 0.3:.1f} dtk', 'Jawaban slow + zoom selesai', 'SFX: piringan berhenti (scratch)'),
        (lap(rew, 'c42.png'), f'{tE5:.1f}-{tE5 + R:.1f}', 'Diputar mundur cepat (rewind)', 'SFX: kaset rewind'),
        (lap(z(im_('i3.jpg'), iz['fx'], iz['fy'], EFEK[4]['ulang']['z']), 'c41.png'), f'{tE5 + R:.1f}-{tE5 + R + dP:.1f}', 'Diputar ulang, normal, zoom 2x', 'suara asli "Zuzur zanggal"'),
        (lap(im_('i4.jpg'), 'c42.png'), f's.d. {s5 + dur(iz, 4):.1f}', 'Tawa, gambar normal', '')]
row2 = [(lap(z(im_('m1.jpg'), me['fx'], me['fy'], ZOOM), 'c51.png'), f'{tE6 - 0.3:.1f} dtk', 'Jawaban slow + zoom selesai', ''),
        (lap(ImageOps.grayscale(im_('m2.jpg')).convert('RGB'), 'c52.png'), f'{tE6:.1f}-{tE6 + g:.1f}', 'Sunyi jadi hitam-putih', 'SFX: biola sedih'),
        (lap(z(im_('m3.jpg'), ek['zx'], ek['zy'], ek['z']), 'c52.png'), f'{tE6 + g:.1f}-{tE6 + g + pz:.1f}', 'Kamera turun ke meja penuh HP:', 'warna kembali + zoom hentak, "ka-ching"'),
        (lap(im_('m4.jpg'), 'c52.png'), f's.d. {s6 + dur(me, 5):.1f}', 'Tawa, gambar normal', '')]
W, H = 270, 480
im = Image.new('RGB', (30 + 4 * (W + 14) + 16, 120 + 2 * (H + 110)), '#F3F4F7'); d = ImageDraw.Draw(im)
fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
d.text((30, 16), f'Papan gambar V5 · GrowWith "Dok, apa bahasa Gen Z-nya?" · total ±{tot:.1f} dtk', font=fb, fill='#020202')
d.text((30, 44), 'Transisi gelap tetap, TANPA efek suara. Klip #1-#4 sama dengan V4.', font=fs, fill='#020202')
d.text((30, 66), '#5 drg. Izza: "tunggu, barusan dia bilang apa?"  ·  #6 drg. Meuthia: "gak punya duit"... tapi mejanya penuh HP', font=fs, fill='#020202')
for r, row in enumerate((row1, row2)):
    y = 100 + r * (H + 110); d.text((30, y), ('#5 IMG_0578 drg. Izza' if r == 0 else '#6 IMG_0716 drg. Meuthia (PALING AKHIR)'), font=fb, fill='#01AB7A')
    for j, (gimg, a, b, c) in enumerate(row):
        x = 30 + j * (W + 14); im.paste(gimg.resize((W, H)), (x, y + 26))
        for k, s in enumerate((a, b, c)): d.text((x, y + 26 + H + 6 + k * 21), s, font=fb if k == 0 else fs, fill='#020202')
im.save('papan-gambar-V5.jpg', quality=88); print(round(tot, 2))
