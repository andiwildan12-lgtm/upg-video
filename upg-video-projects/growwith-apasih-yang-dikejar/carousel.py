"""Carousel GrowWith 'Kerja sekeras ini, apasih yang dikejar?' (konten Dwi, 6 Des 2026).
17 slide 1080x1350 (4:5), satu foto per slide, urutan CAROUSEL di urutan.py. Slide 1 = cover (logo + judul) foto Jibri;
foto Jibri diulang di slide 16 (revisi Dwi 6 Des 2026).
Pakai: python3 carousel.py  ->  output/carousel/slide-01.jpg ... slide-16.jpg"""
import os, subprocess, json
from pillow_heif import register_heif_opener; register_heif_opener()
from PIL import Image, ImageOps
from urutan import URUTAN, CAROUSEL
SRC = '../../aset-drive/growwith-foto-video/foto'
K = 'kerja/car'; OUT = 'output/carousel'
os.makedirs(K, exist_ok=True); os.makedirs(OUT, exist_ok=True)
# geser potong vertikal (0 = atas, 0.5 = tengah, 1 = bawah); 3:4 -> 4:5 hanya memotong ±6% tinggi
GESER = {'IMG_1817': 0.0, 'IMG_1823': 0.2, 'IMG_0367': 0.7}
def foto(n):
    f = next(os.path.join(SRC, x) for x in os.listdir(SRC) if x.startswith(n + '.'))
    im = ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    w, h = im.size; nh = round(w * 5 / 4); y = round((h - nh) * GESER.get(n, 0.5))
    im = im.crop((0, y, w, y + nh)).resize((1080, 1350), Image.LANCZOS)
    im.save(f'{K}/{n}.jpg', quality=93); return f'{n}.jpg'
html = open('carousel.html').read()
for i, fo in enumerate(CAROUSEL, 1):
    src = foto(fo)
    page = html.replace('{{IMG}}', src).replace('{{COVER}}', 'cover' if i == 1 else '')
    open(f'{K}/s{i:02d}.html', 'w').write(page)
subprocess.run(['cp', 'aset/logo-growwith-utama.png', 'kerja/montserrat-latin-700-normal.woff2', K], check=True)
js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1350}}}});
for(let i=1;i<={len(CAROUSEL)};i++){{const n=String(i).padStart(2,'0');await p.goto('file://'+process.cwd()+'/{K}/s'+n+'.html');await p.waitForTimeout(250);
await p.screenshot({{path:'{OUT}/slide-'+n+'.png'}});}}await b.close();}})();"""
open(f'{K}/shot.js', 'w').write(js)
subprocess.run(['node', f'{K}/shot.js'], check=True)
for i in range(1, len(CAROUSEL) + 1):
    p = f'{OUT}/slide-{i:02d}.png'; Image.open(p).convert('RGB').save(p[:-4] + '.jpg', quality=92); os.remove(p)
print('ok')
