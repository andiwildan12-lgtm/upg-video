"""Papan gambar V3: per klip 3 gambar (kata kunci muncul · puncak zoom + slow motion jawaban · tawa di akhir) + penutup."""
import subprocess, json, os
from PIL import Image, ImageDraw, ImageFont
from urutan import URUTAN, TUTUP, SLOW, ZOOM, dur
P = 'kerja/papan/'; SRC = '../../aset-drive/growwith-bahasa-genz/'
VF = ('zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,'
      'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920')
cells = []
for i, o in enumerate(URUTAN):
    for j, t in enumerate([o['k'] + 0.35, o['e1'] - 0.05, o['end'] - 0.2]):
        subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', SRC + o['f'], '-vf', VF, '-frames:v', '1', f'{P}g{i}{j}.jpg'], check=True)
        cells.append(dict(bg=f'g{i}{j}.jpg', t=1, q=o['q'], label=o['label'], cx=o['cx'], sub=o['sub'] if j == 1 else None, out=f'c{i}{j}.png',
                          zoom=j == 1, fx=o['fx'], fy=o['fy']))
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});const D=process.cwd()+'/kerja/papan/';await p.goto('file://'+D+'layar.html');
await p.evaluate(()=>document.fonts.ready);const C=JSON.parse(fs.readFileSync(D+'cells.json'));
for(const c of C){await p.evaluate(d=>window.go(d),{t:1,q:c.q,label:c.label,cx:c.cx,sub:c.sub});await p.screenshot({path:D+c.out,omitBackground:true});}
await p.evaluate(()=>window.go({tutup:1}));await p.screenshot({path:D+'c_tutup.png'});await b.close()})();"""
json.dump(cells, open(P + 'cells.json', 'w')); open(P + 'shot3.js', 'w').write(js); subprocess.run(['node', P + 'shot3.js'], check=True)
W, H = 240, 427
im = Image.new('RGB', (30 + 3 * W + 20 + 3 * W + 30, 90 + 3 * (H + 80)), '#F3F4F7'); d = ImageDraw.Draw(im)
fb = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 17); fs = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 15)
d.text((30, 18), 'Papan gambar V3 · GrowWith "Dok, apa bahasa Gen Z-nya?" · total ±41,5 dtk (termasuk penutup follow 2 dtk)\nMulai langsung saat host bicara · kata kunci muncul saat diucapkan · jawaban: slow motion 0,6x + zoom pelan ke drg. · tawa di akhir (normal)',
       font=fb, fill='#020202')
t0 = 0
for i, o in enumerate(URUTAN):
    x0 = 30 + (i % 2) * (3 * W + 20); y0 = 90 + (i // 2) * (H + 80)
    ab = o['s1'] - o['a']; sl = (o['e1'] - o['s1']) / SLOW
    ket = [f"{t0 + o['k'] - o['a']:.1f} dtk: kata kunci", f"{t0 + ab:.1f}-{t0 + ab + sl:.1f}: jawab slow+zoom", f"s.d. {t0 + dur(o):.1f}: tawa (normal)"]
    for j in range(3):
        bg = Image.open(f'{P}g{i}{j}.jpg').convert('RGB')
        if j == 1:
            z = ZOOM; w, h = 1080 / z, 1920 / z; x = o['fx'] * (1 - 1 / z); y = o['fy'] * (1 - 1 / z)
            bg = bg.crop((int(x), int(y), int(x + w), int(y + h))).resize((1080, 1920))
        ov = Image.open(f'{P}c{i}{j}.png').convert('RGBA'); bg = bg.convert('RGBA'); bg.alpha_composite(ov)
        im.paste(bg.convert('RGB').resize((W, H)), (x0 + j * W, y0))
        d.text((x0 + j * W + 4, y0 + H + 6), ket[j], font=fs, fill='#020202')
    d.text((x0 + 4, y0 + H + 30), f"#{i + 1} {o['f'][:-4]}" + ('  HOOK' if i == 0 else '  PALING AKHIR' if i == 5 else ''), font=fb, fill='#01AB7A')
    t0 += dur(o)
im.save('papan-gambar-V3.jpg', quality=88)
tt = Image.open(P + 'c_tutup.png').convert('RGB').resize((W, H)); tt.save(P + 'tutup-kecil.jpg')
print('total', round(t0 + TUTUP, 2))
