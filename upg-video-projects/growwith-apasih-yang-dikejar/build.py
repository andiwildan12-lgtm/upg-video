"""Video GrowWith "Kerja sekeras ini, apasih yang dikejar?" sesuai rancangan V2 (ACC Dwi, 6 Des 2026).
Per orang 3,4 dtk: menulis dipercepat 1,0 dtk -> membalik papan 0,9 dtk -> kilat + kartu foto 1,5 dtk. Penutup 3,0 dtk.
Pakai: python3 build.py  ->  output/growwith-apasih-yang-dikejar-v1.mp4"""
import os, subprocess, json, shutil, sys
from pillow_heif import register_heif_opener; register_heif_opener()
from PIL import Image, ImageOps
from urutan import URUTAN, HADAP, AKHIR_TULIS
r = subprocess.run(['python3', '../../.claude/skills/upg-video/scripts/acc_gate.py', 'check', '.'])
if r.returncode: sys.exit('Belum ada ACC yang sah')
V = '../../aset-drive/growwith-foto-video/video'; F = '../../aset-drive/growwith-foto-video/foto'
K = 'kerja/v'; os.makedirs(f'{K}/fr', exist_ok=True); os.makedirs('output', exist_ok=True)
for f in ['logo-growwith-utama.png']: shutil.copy(f'aset/{f}', K)
for f in ['montserrat-latin-700-normal.woff2', 'montserrat-latin-600-normal.woff2', '../kartu.html', '../judul.html']:
    shutil.copy(f'kerja/{f}' if not f.startswith('..') else f[3:], K)
FPS = 30; TW, TF, TC, TE = 30, 27, 45, 90   # frame: tulis, balik, kartu, penutup
ENC = ['-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30', '-an']
VF = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1'
def seg(src, s, dur, out_dur, out):
    sp = dur / out_dur
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{s:.3f}', '-t', f'{dur:.3f}', '-i', src,
                    '-vf', f'setpts=PTS/{sp:.4f},{VF}', '-frames:v', str(round(out_dur * FPS)), *ENC, out], check=True)
jobs = []; parts = []; tl = {'kartu': [], 'balik': [], 'tulis': []}
t = 0.0
for i, (fo, vi, _) in enumerate(URUTAN):
    src = f'{V}/{vi}.MOV'; n = f'{i+1:02d}'
    f = next(os.path.join(F, x) for x in os.listdir(F) if x.startswith(fo + '.'))
    ImageOps.exif_transpose(Image.open(f)).convert('RGB').resize((864, 1152), Image.LANCZOS).save(f'{K}/foto{n}.jpg', quality=94)
    h = HADAP[vi]
    if h:   # adegan membalik asli
        fb = h - 1.2; ws = max(0.0, fb - 3.5)
        seg(src, ws, fb - ws, TW / FPS, f'{K}/s{n}a.mp4'); seg(src, fb, 1.2, TF / FPS, f'{K}/s{n}b.mp4')
    else:   # file berakhir sebelum papan dibalik: animasi papan berputar dari frame terakhir
        e = AKHIR_TULIS[vi]; ws = max(0.0, e - 3.5)
        seg(src, ws, e - ws, TW / FPS, f'{K}/s{n}a.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-sseof', '-0.04', '-i', f'{K}/s{n}a.mp4', '-frames:v', '1', '-update', '1', f'{K}/last{n}.png'], check=True)
        jobs += [dict(mode='balik', img=f'last{n}.png', n=TF, pre=f'b{n}')]
    jobs += [dict(mode='kartu', img=f'foto{n}.jpg', rot=-2 if i % 2 == 0 else 2, n=TC, pre=f'k{n}')]
    tl['tulis'].append(round(t, 3)); tl['balik'].append(round(t + TW / FPS, 3)); tl['kartu'].append(round(t + (TW + TF) / FPS, 3))
    parts.append((n, bool(h))); t += (TW + TF + TC) / FPS
jobs.append(dict(mode='tutup', img='', n=TE, pre='tutup')); tl['tutup'] = round(t, 3); tl['durasi'] = round(t + TE / FPS, 3)
json.dump(jobs, open(f'{K}/jobs.json', 'w'))
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});const D=process.cwd()+'/kerja/v/';
for(const o of [['judul.png',''],['logo.png','nottl']]){await p.goto('file://'+D+'judul.html');await p.evaluate(c=>{if(c)document.body.className=c},o[1]);
 await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:D+o[0],omitBackground:true});}
await p.goto('file://'+D+'kartu.html');const J=JSON.parse(fs.readFileSync(D+'jobs.json'));
for(const j of J){for(let f=0;f<j.n;f++){await p.evaluate(([m,d,t])=>window.go(m,d,t),[j.mode,{img:j.img,rot:j.rot},f/30]);
 await p.screenshot({path:D+'fr/'+j.pre+'_'+String(f).padStart(3,'0')+'.png'});}}
await b.close();})();"""
open(f'{K}/shot.js', 'w').write(js)
subprocess.run(['node', f'{K}/shot.js'], check=True)
def seq(pre, out):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', '30', '-i', f'{K}/fr/{pre}_%03d.png', *ENC, out], check=True)
lst = []
for n, real in parts:
    lst.append(f's{n}a.mp4')
    if real: lst.append(f's{n}b.mp4')
    else: seq(f'b{n}', f'{K}/s{n}b.mp4'); lst.append(f's{n}b.mp4')
    seq(f'k{n}', f'{K}/s{n}c.mp4'); lst.append(f's{n}c.mp4')
seq('tutup', f'{K}/tutup.mp4'); lst.append('tutup.mp4')
open(f'{K}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in lst))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{K}/list.txt', '-c', 'copy', f'{K}/base.mp4'], check=True)
T1 = tl['kartu'][0]; TT = tl['tutup']
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{K}/base.mp4', '-i', f'{K}/judul.png', '-i', f'{K}/logo.png', '-filter_complex',
    f"[0][1]overlay=enable='lt(t,{T1})'[a];[a][2]overlay=enable='between(t,{T1},{TT})'[v]", '-map', '[v]', *ENC, f'{K}/video.mp4'], check=True)
json.dump(tl, open(f'{K}/timeline.json', 'w'), indent=1)
print('video ok', tl['durasi'])
