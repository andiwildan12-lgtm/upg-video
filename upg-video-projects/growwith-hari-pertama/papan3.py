"""Papan gambar V3: urutan baru (0580 <-> 0619), 0615 dibuka host bertanya, zoom halus + SFX whoosh."""
from PIL import Image, ImageDraw, ImageFont
from urutan import URUTAN, TUTUP, dur
P = 'kerja/papan/'; LAMA = ['IMG_0566', 'IMG_0576', 'IMG_0561', 'IMG_0619', 'IMG_0615', 'IMG_0610', 'IMG_0580', 'IMG_0597']
q = Image.open(P + 'o0.png').convert('RGBA').crop((0, 0, 1080, 700))
W, H = 150, 267
im = Image.new('RGB', (30 + 9 * (W + 8), 140 + H + 70), '#F3F4F7'); d = ImageDraw.Draw(im)
fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
tot = sum(dur(o) for o in URUTAN) + TUTUP
d.text((30, 14), f'Papan gambar V3 · GrowWith "Hari pertama kerja, paling panik apa?" · total ±{tot:.0f} dtk', font=fb, fill='#020202')
d.text((30, 40), '1) Semua zoom (ke narasumber / ke host) dibuat halus tanpa getar, 0,5 dtk, + SFX whoosh lembut setiap zoom.', font=fs, fill='#020202')
d.text((30, 60), '2) Urutan 0580 dan 0619 ditukar.   3) 0615 dibuka host bertanya (gambar lebar), sama seperti 0566.', font=fs, fill='#020202')
d.text((30, 80), 'Lainnya sama dengan V2: subtitle, efek per orang, penutup, cover, caption.', font=fs, fill='#020202')
t = 0
for i, o in enumerate(URUTAN):
    j = LAMA.index(o['f'][:8]); g = Image.open(P + f"v2_{j}{'a' if o.get('tanya') else 'b'}.png").convert('RGBA'); g.alpha_composite(q)
    x = 30 + i * (W + 8); im.paste(g.convert('RGB').resize((W, H)), (x, 110))
    d.text((x, 110 + H + 4), f"#{i + 1} {o['f'][4:8]}", font=fb, fill='#01AB7A'); d.text((x, 110 + H + 24), f'{t:.1f}-{t + dur(o):.1f}', font=fs, fill='#020202')
    d.text((x, 110 + H + 42), 'host bertanya' if o.get('tanya') else ('ditukar' if o['f'][4:8] in ('0580', '0619') else ''), font=fs, fill='#F28621'); t += dur(o)
x = 30 + 8 * (W + 8); im.paste(Image.open(P + 'tutup.png').convert('RGB').resize((W, H)), (x, 110)); d.text((x, 110 + H + 4), 'Penutup', font=fb, fill='#01AB7A')
im.save('papan-gambar-V3.jpg', quality=88); print(round(tot, 1))
