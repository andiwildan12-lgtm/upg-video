"""Papan gambar V1: satu kotak per orang (frame saat punchline, sudah dipotong dada ke atas + teks layar + gambaran efek)."""
import subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageOps
from urutan import URUTAN, KROP, TUTUP, dur
SRC = '../../aset-drive/growwith-hari-pertama'; P = 'kerja/papan/'
def kotak(o):  # potongan dada ke atas di frame 1080x1920 (x0, y0, lebar, tinggi)
    w, h = 1080 / KROP, 1920 / KROP
    return max(0, min(1080 - w, o['fx'] - w / 2)), max(0, min(1920 - h, o['fy'] - 450 / 1)), w, h
subs = []
for i, o in enumerate(URUTAN):
    t = o['ef'] if o['ef'] else (o['a'] + o['end']) / 2
    if o['efek'] == 'tidur': t = 6.6
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', f"{SRC}/{o['f']}", '-frames:v', '1', '-vf', 'scale=1080:1920', f'{P}f{i}.png'], check=True)
    s = [x for x in o['subs'] if x[0] <= t < x[1]] or o['subs'][-1:]
    subs.append(s[0][2] if o['efek'] not in ('sorot',) else 'Introvert?')
json.dump(subs, open(P + 'subs.json', 'w'))
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});const D=process.cwd()+'/kerja/papan/';await p.goto('file://'+D+'layar.html');
await p.evaluate(()=>document.fonts.ready);const S=JSON.parse(fs.readFileSync(D+'subs.json'));
for(let i=0;i<S.length;i++){await p.evaluate(d=>window.go(d),{q:1,sub:S[i]});await p.screenshot({path:D+'o'+i+'.png',omitBackground:true});}
await p.evaluate(()=>window.go({tutup:1}));await p.screenshot({path:D+'tutup.png'});await b.close()})();"""
open(P + 'shot.js', 'w').write(js); subprocess.run(['node', P + 'shot.js'], check=True)
KET = {None: ('Tanpa efek', 'jeda napas, cut langsung'),
       'sorot': ('"Introvert?": sekeliling menggelap,', 'tinggal sorotan di wajah + SFX jangkrik'),
       'jauh': ('"jauh rumahku": gambar mengecil', 'menjauh ke tengah layar + SFX wuuush'),
       'pusing': ('"pusing": gambar berputar goyang', 'seperti pening + SFX pusing kartun'),
       'dramatis': ('"cewek, bingung": zoom hentak 3x', 'ke wajah + SFX dun-dun-DUN'),
       'enjoy': ('"enjoy": cahaya lembut + slow,', 'SFX paduan suara "aaah"'),
       'panik': ('"panik": layar bergetar + kedip', 'merah tipis + SFX alarm'),
       'tidur': ('Jawaban slow + zoom, lalu beku,', 'layar meredup + SFX ngorok')}
def efek(img, e):
    if e == 'sorot':
        m = Image.new('L', img.size, 0); ImageDraw.Draw(m).ellipse((300, 380, 800, 1000), fill=255); m = m.filter(ImageFilter.GaussianBlur(60))
        return Image.composite(img, ImageEnhance.Brightness(img).enhance(0.15), m)
    if e == 'jauh':
        bg = Image.new('RGB', img.size, '#111'); s = img.resize((430, 764)); bg.paste(s, (325, 578)); return bg
    if e == 'pusing': return img.rotate(9, resample=Image.BICUBIC, expand=False, fillcolor='#111').resize(img.size)
    if e == 'dramatis': return img.crop((270, 250, 810, 1210)).resize(img.size)
    if e == 'enjoy': return Image.blend(img, ImageEnhance.Brightness(img.filter(ImageFilter.GaussianBlur(25))).enhance(1.3), 0.35)
    if e == 'panik': r = Image.new('RGB', img.size, '#d00000'); return Image.blend(img.transform(img.size, Image.AFFINE, (1, 0, 18, 0, 1, -12)), r, 0.18)
    if e == 'tidur': return ImageEnhance.Brightness(img).enhance(0.45)
    return img
W, H = 270, 480; kol = 5
im = Image.new('RGB', (30 + kol * (W + 14) + 16, 110 + 2 * (H + 120)), '#F3F4F7'); d = ImageDraw.Draw(im)
fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 14)
tot = sum(dur(o) for o in URUTAN) + TUTUP
d.text((30, 16), f'Papan gambar V1 · GrowWith "Hari pertama kerja, paling panik apa?" · total ±{tot:.0f} dtk · cut langsung', font=fb, fill='#020202')
d.text((30, 44), 'Pertanyaan tampil di atas sepanjang video. Pertanyaan penanya dibuang, "Kenapa?" dipakai. Gambar dipotong dada ke atas. Tanpa label nama.', font=fs, fill='#020202')
d.text((30, 66), 'Tiap orang: jawaban + "Kenapa?" + alasan, lalu satu sentuhan efek di punchline (berbeda tiap orang). Suara asli -14 LUFS, tanpa musik.', font=fs, fill='#020202')
t = 0; tiles = []
for i, o in enumerate(URUTAN):
    x0, y0, w, h = kotak(o); f = Image.open(f'{P}f{i}.png').convert('RGB').crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((1080, 1920))
    f = efek(f, o['efek']).convert('RGBA'); f.alpha_composite(Image.open(f'{P}o{i}.png').convert('RGBA'))
    tiles.append((f.convert('RGB'), f"#{i + 1} {o['f'][4:8]} · {o['tempat']} · {t:.1f}-{t + dur(o):.1f}", *KET[o['efek']])); t += dur(o)
tiles.append((Image.open(P + 'tutup.png').convert('RGB'), f'Penutup · {t:.1f}-{t + TUTUP:.1f}', 'Follow @growwithupgruma', 'buat kenalan sama orang-orangnya'))
for j, (g, a, b, c) in enumerate(tiles):
    x = 30 + (j % kol) * (W + 14); y = 100 + (j // kol) * (H + 120); im.paste(g.resize((W, H)), (x, y))
    for k, s in enumerate((a, b, c)): d.text((x, y + H + 6 + k * 20), s, font=fb if k == 0 else fs, fill='#01AB7A' if k == 0 else '#020202')
im.save('papan-gambar-V1.jpg', quality=88); print(round(tot, 1))
