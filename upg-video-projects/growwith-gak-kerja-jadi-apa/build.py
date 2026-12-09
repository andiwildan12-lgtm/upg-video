"""Video GrowWith "Kalau nggak kerja di sini, jadi apa?" rancangan V3 (transformasi pakai foto).
Per orang: video asli sampai kata profesi -> hard cut FOTO kostum (FOTO_DUR dtk, zoom pelan 3%, blok profesi, bunyi cekrek)
-> hard cut kembali ke video asli ("Kenapa?" + alasan). Pakai: python3 build.py [v]"""
import os, subprocess, sys, json, shutil
from urutan import URUTAN, FOTO_DUR
if subprocess.run(['python3', '../../.claude/skills/upg-video/scripts/acc_gate.py', 'check', '.']).returncode: sys.exit('Belum ada ACC')
V = sys.argv[1] if len(sys.argv) > 1 else '1'
SRC = '../../aset-drive/growwith-konten-9des'; K = 'kerja/b'; os.makedirs(K, exist_ok=True); os.makedirs('output', exist_ok=True)
SFX = '../../.claude/skills/produksi-video-klinik/scripts/sfx/sfx_click.mp3'
for f in ['layar.html', 'aset/logo-growwith-utama.png', 'kerja/papan/montserrat-latin-700-normal.woff2', 'kerja/papan/montserrat-latin-600-normal.woff2']: shutil.copy(f, K)
VF = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1'
ENC = ['-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30']
NF = round(FOTO_DUR * 30)
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
segs, auds, subs, jobs, t = [], [], [], [], 0.0
for i, o in enumerate(URUTAN):
    src = f"{SRC}/{o['f']}"; na = round((o['cut'] - o['a']) * 30); nb = round((o['b'] - o['cut']) * 30)
    run('-ss', f"{o['a']:.3f}", '-i', src, '-vf', VF, '-frames:v', str(na), *ENC, '-an', f'{K}/{i}a.mp4')
    run('-loop', '1', '-i', f"kerja/foto/{o['n']}.jpg", '-vf',
        f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,zoompan=z='1+0.03*on/{NF}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={NF}:s=1080x1920:fps=30,setsar=1",
        '-frames:v', str(NF), *ENC, f'{K}/{i}p.mp4')
    run('-ss', f"{o['cut']:.3f}", '-i', src, '-vf', VF, '-frames:v', str(nb), *ENC, '-an', f'{K}/{i}b.mp4')
    run('-ss', f"{o['a']:.3f}", '-t', f'{na/30:.4f}', '-i', src, '-vn', '-ac', '2', '-ar', '48000', f'{K}/{i}a.wav')
    run('-i', SFX, '-af', f'volume=-6dB,apad,atrim=0:{NF/30:.4f}', '-ac', '2', '-ar', '48000', f'{K}/{i}p.wav')
    run('-ss', f"{o['cut']:.3f}", '-t', f'{nb/30:.4f}', '-i', src, '-vn', '-ac', '2', '-ar', '48000', f'{K}/{i}b.wav')
    ta, tp, tb = t, t + na / 30, t + na / 30 + NF / 30
    ch = o['sub'] + [(o['b'], None)]
    for (s, txt), (e, _) in zip(ch, ch[1:]):
        for lo, hi, off in [(o['a'], o['cut'], ta - o['a']), (o['cut'], o['b'], tb - o['cut'])]:
            s2, e2 = max(s, lo), min(e, hi)
            if e2 - s2 > 0.05: subs.append((round(s2 + off, 3), round(e2 + off, 3), txt))
    jobs.append((round(tp, 3), round(tb, 3), o['job']))
    segs += [f'{i}a.mp4', f'{i}p.mp4', f'{i}b.mp4']; auds += [f'{i}a.wav', f'{i}p.wav', f'{i}b.wav']; t = tb + nb / 30
TT = 2.5
json.dump({'subs': [s[2] for s in subs], 'jobs': [j[2] for j in jobs]}, open(f'{K}/teks.json', 'w'))
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});const D=process.cwd()+'/kerja/b/';await p.goto('file://'+D+'layar.html');
await p.evaluate(()=>document.fonts.ready);await p.addStyleTag({content:'#logo{display:none}'});
const T=JSON.parse(fs.readFileSync(D+'teks.json'));
for(let i=0;i<T.subs.length;i++){await p.evaluate(s=>window.go('klip',{sub:s},1),T.subs[i]);await p.screenshot({path:D+'sub'+i+'.png',omitBackground:true});}
for(let i=0;i<T.jobs.length;i++){await p.evaluate(s=>window.go('job',{job:s},1),T.jobs[i]);await p.screenshot({path:D+'job'+i+'.png',omitBackground:true});}
await p.evaluate(()=>window.go('tutup',{},0));await p.screenshot({path:D+'tutup.png'});
await p.addStyleTag({content:'#logo{display:block!important}'});await p.evaluate(()=>window.go('kosong',{},0));await p.screenshot({path:D+'logo.png',omitBackground:true});
await b.close()})();"""
open(f'{K}/shot.js', 'w').write(js); subprocess.run(['node', f'{K}/shot.js'], check=True)
run('-loop', '1', '-t', str(TT), '-i', f'{K}/tutup.png', '-vf', 'fps=30,format=yuv420p', *ENC, f'{K}/tutup.mp4')
open(f'{K}/v.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs + ['tutup.mp4']))
run('-f', 'concat', '-safe', '0', '-i', f'{K}/v.txt', '-c', 'copy', f'{K}/gabung.mp4')
open(f'{K}/a.txt', 'w').write(''.join(f"file '{s}'\n" for s in auds))
run('-f', 'concat', '-safe', '0', '-i', f'{K}/a.txt', '-af', f'apad=pad_dur={TT}', f'{K}/suara.wav')
ins, flt, last, k = ['-i', f'{K}/gabung.mp4', '-i', f'{K}/logo.png'], '', '0:v', 2
flt += f"[{last}][1:v]overlay=0:0:enable='lt(t,{t:.3f})'[v0];"; last = 'v0'
for nm, lst in [('sub', subs), ('job', jobs)]:
    for j, (s, e, _) in enumerate(lst):
        ins += ['-i', f'{K}/{nm}{j}.png']; flt += f"[{last}][{k}:v]overlay=0:0:enable='between(t,{s:.3f},{e-0.001:.3f})'[x{k}];"; last = f'x{k}'; k += 1
open(f'{K}/flt.txt', 'w').write(flt.rstrip(';'))
run(*ins, '-filter_complex_script', f'{K}/flt.txt', '-map', f'[{last}]', *ENC, '-an', f'{K}/gambar.mp4')
json.dump({'durasi_isi': round(t, 3), 'durasi': round(t + TT, 3), 'foto': jobs, 'subs': subs}, open(f'{K}/timeline.json', 'w'), indent=1)
print('durasi', round(t + TT, 2))
