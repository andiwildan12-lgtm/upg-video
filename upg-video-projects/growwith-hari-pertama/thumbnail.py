"""Opsi thumbnail/cover (permintaan Dwi 14 Des 2026): satu opsi per pasangan host + narasumber, gaya cover GrowWith
(logo atas, judul blok hijau + orange 6 kata). Foto = frame saat keduanya tersenyum, dipotong dua orang (two-shot)."""
import subprocess
from PIL import Image
from urutan import URUTAN
PILIH = {'0566': 9.75, '0576': 6.25, '0561': 6.95, '0580': 8.93, '0615': 7.95, '0610': 7.95, '0619': 7.45, '0597': 6.29}
html = open('cover.html').read()
LOGO_DINDING = {'0561', '0615', '0619'}
outs = []
for i, o in enumerate(URUTAN):
    n = o['f'][4:8]; src = Image.open(f'kerja/th/{n}_{PILIH[n]}.jpg')
    cx = (o['fx'] + o['hx']) / 2; cy = (o['fy'] + o['hy']) / 2
    z = max(1.0, min(1.4, 1080 / (abs(o['fx'] - o['hx']) + 520))); w, h = 1080 / z, 1920 / z
    x0 = max(0, min(1080 - w, cx - w / 2)); y0 = max(0, min(1920 - h, cy - 1000 / z))
    f = src.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((1080, 1920), Image.LANCZOS)
    if n in LOGO_DINDING:  # tulisan logo di dinding bertabrakan dengan judul: pudarkan bagian atas ke soft white supaya judul terbaca
        g = Image.new('L', (1080, 1920), 0); g.putdata([int(230 * min(1, max(0, (720 - y) / 220))) for y in range(1920) for _ in range(1080)])
        f = Image.composite(Image.new('RGB', (1080, 1920), '#F3F4F7'), f, g)
    f.save(f'kerja/th/foto-{n}.jpg', quality=95)
    open('kerja/th/cv.html', 'w').write(html.replace('src="cv.jpg"', f'src="kerja/th/foto-{n}.jpg"'))
    subprocess.run(['cp', 'kerja/th/cv.html', 'cv-tmp.html'], check=True)
    out = f'thumbnail/opsi-{i + 1}-{n}.png'
    subprocess.run(['node', '-e', f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1920}}}});
await p.goto('file://'+process.cwd()+'/cv-tmp.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({{path:'{out}'}});await b.close()}})()"""], check=True)
    outs.append(out)
subprocess.run(['rm', 'cv-tmp.html'])
W, H = 270, 480
c = Image.new('RGB', (4 * (W + 10) + 10, 2 * (H + 10) + 10), '#F3F4F7')
for k, p in enumerate(outs): c.paste(Image.open(p).convert('RGB').resize((W, H)), (10 + (k % 4) * (W + 10), 10 + (k // 4) * (H + 10)))
c.save('thumbnail/semua-opsi.jpg', quality=88); print(outs)
