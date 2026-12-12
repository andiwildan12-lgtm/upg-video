"""Papan gambar V4: hanya bagian yang berubah dari V3 (transisi gelap, kepala besar host #1, gambar beku #2-#4)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from urutan import URUTAN, EFEK, SLOW, ZOOM, XF, TUTUP, dur
P = 'kerja/papan/'
def zoomed(i):
    o = URUTAN[i]; bg = Image.open(f'{P}g{i}1.jpg').convert('RGB'); z = ZOOM; w, h = 1080 / z, 1920 / z
    x, y = o['fx'] * (1 - 1 / z), o['fy'] * (1 - 1 / z); return bg.crop((int(x), int(y), int(x + w), int(y + h))).resize((1080, 1920))
def lap(bg, ov): bg = bg.convert('RGBA'); bg.alpha_composite(Image.open(P + ov).convert('RGBA')); return bg.convert('RGB')
# kepala besar: wajah host diperbesar 2x (posisi dari EFEK[0]['bighead'], t=1,2 dtk)
bh = Image.open(P + 'bh.jpg').convert('RGB'); cx, cy = 880, 1180
head = bh.crop((cx - 140, cy - 150, cx + 140, cy + 130)).resize((560, 560))
m = Image.new('L', (560, 560), 0); ImageDraw.Draw(m).ellipse((40, 40, 520, 520), fill=255); m = m.filter(ImageFilter.GaussianBlur(22))
bh.paste(head, (cx - 330, cy - 340), m); bh = lap(bh, 'c02.png')
hitam = Image.blend(lap(Image.open(P + 'g02.jpg').convert('RGB'), 'c02.png'), Image.new('RGB', (1080, 1920), 'black'), 0.75)
t = 0; mulai = []; tj = []
for i, o in enumerate(URUTAN):
    mulai.append(t); tj.append(t + o['s1'] - o['a'] + (o['e1'] - o['s1']) / SLOW); t += dur(o, i) - XF
sel = [(hitam, f'{mulai[1]:.1f} dtk (dan tiap ganti video)', 'Transisi gelap ke hitam 0,4 dtk', 'SFX: kentut ke mic (echo)'),
       (bh, f'{tj[0]:.1f}-{mulai[1]:.1f} dtk · #1 Firdha', 'Gambar normal lagi; kepala host', 'diperbesar. SFX: seram/telop'),
       (lap(zoomed(1), 'c11.png'), f'{tj[1]:.1f}-{tj[1] + 1:.1f} dtk · #2 Nabila', 'Beku 1 dtk di puncak zoom', 'SFX: pukulan (damage hit)'),
       (lap(zoomed(2), 'c21.png'), f'{tj[2]:.1f}-{tj[2] + 1:.1f} dtk · #3 Adhila', 'Beku 1 dtk di puncak zoom', 'SFX: wow (enchanted)'),
       (lap(zoomed(3), 'c31.png'), f'{tj[3]:.1f}-{tj[3] + 1:.1f} dtk · #4 Ainun', 'Beku 1 dtk di puncak zoom', 'SFX: jingle rock and roll')]
W, H = 288, 512
im = Image.new('RGB', (30 + 5 * (W + 14) + 16, 110 + H + 100), '#F3F4F7'); d = ImageDraw.Draw(im)
fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 18); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
d.text((30, 18), f'Papan gambar V4 · GrowWith "Dok, apa bahasa Gen Z-nya?" · total ±{t + XF + TUTUP:.1f} dtk', font=fb, fill='#020202')
d.text((30, 46), 'Yang lain sama dengan V3 (urutan, kata kunci, slow motion + zoom saat jawaban, tawa, penutup).', font=fs, fill='#020202')
d.text((30, 70), 'Efek suara dibuat dengan ElevenLabs, mirip nama efek CapCut yang diminta.', font=fs, fill='#020202')
for j, (g, a, b, c) in enumerate(sel):
    x = 30 + j * (W + 14); im.paste(g.resize((W, H)), (x, 110))
    for k, s in enumerate((a, b, c)): d.text((x, 110 + H + 8 + k * 24), s, font=fb if k == 0 else fs, fill='#01AB7A' if k == 0 else '#020202')
im.save('papan-gambar-V4.jpg', quality=88); print(round(t + XF + TUTUP, 2), [round(x, 1) for x in mulai], [round(x, 1) for x in tj])
