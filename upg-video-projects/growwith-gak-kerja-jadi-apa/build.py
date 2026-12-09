"""Video GrowWith "Kalau nggak kerja di sini, jadi apa?" rancangan V2 (ACC Dwi 9 Des 2026).
Per orang: klip asli sampai kata profesi -> hard cut ke klip AI (kostum) -> alasan. Suara selalu dari klip asli.
Pakai: python3 build.py [v]  -> output/growwith-gak-kerja-jadi-apa-v<v>.mp4"""
import os, subprocess, sys, json, shutil
from urutan import URUTAN
if subprocess.run(['python3', '../../.claude/skills/upg-video/scripts/acc_gate.py', 'check', '.']).returncode: sys.exit('Belum ada ACC')
V = sys.argv[1] if len(sys.argv) > 1 else '1'
SRC = '../../aset-drive/growwith-konten-9des'; K = 'kerja/b'; os.makedirs(K, exist_ok=True); os.makedirs('output', exist_ok=True)
for f in ['layar.html', 'aset/logo-growwith-utama.png', 'kerja/papan/montserrat-latin-700-normal.woff2', 'kerja/papan/montserrat-latin-600-normal.woff2']: shutil.copy(f, K)
VF = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1'
ENC = ['-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30']
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
segs, subs, t = [], [], 0.0
for i, o in enumerate(URUTAN):
    src = f"{SRC}/{o['f']}"; da = o['cut'] - o['a']; db = o['b'] - o['cut']
    run('-ss', f"{o['a']:.3f}", '-t', f'{da:.3f}', '-i', src, '-vf', VF, '-frames:v', str(round(da * 30)), *ENC, '-an', f'{K}/{i}a.mp4')
    ai = f"kerja/ai/{o['n']}.mp4"
    if not os.path.exists(ai): ai_src, ss = src, o['cut']; print('BELUM ADA AI:', o['n'])   # pengganti sementara
    else: ai_src, ss = ai, 0
    run('-ss', f'{ss:.3f}', '-t', f'{db:.3f}', '-i', ai_src, '-vf', VF + (',unsharp=5:5:0.5' if ss == 0 else ''), '-frames:v', str(round(db * 30)), *ENC, '-an', f'{K}/{i}b.mp4')
    run('-ss', f"{o['a']:.3f}", '-t', f"{round(da*30)/30 + round(db*30)/30:.4f}", '-i', src, '-vn', '-ac', '2', '-ar', '48000', f'{K}/{i}.wav')
    dur = round(da * 30) / 30 + round(db * 30) / 30
    ch = o['sub'] + [(o['b'], None)]
    for (s, txt), (e, _) in zip(ch, ch[1:]): subs.append((round(t + s - o['a'], 3), round(t + min(e, o['b']) - o['a'], 3), txt))
    segs += [f'{i}a.mp4', f'{i}b.mp4']; t += dur
TT = 2.5
json.dump([s[2] for s in subs], open(f'{K}/subs.json', 'w'))
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});const D=process.cwd()+'/kerja/b/';await p.goto('file://'+D+'layar.html');
await p.evaluate(()=>document.fonts.ready);await p.addStyleTag({content:'#logo{display:none}'});
const S=JSON.parse(fs.readFileSync(D+'subs.json'));
for(let i=0;i<S.length;i++){await p.evaluate(s=>window.go('klip',{sub:s},1),S[i]);await p.screenshot({path:D+'sub'+i+'.png',omitBackground:true});}
await p.evaluate(()=>window.go('tutup',{},0));await p.screenshot({path:D+'tutup.png'});
await p.addStyleTag({content:'#logo{display:block!important}'});await p.evaluate(()=>window.go('kosong',{},0));await p.screenshot({path:D+'logo.png',omitBackground:true});
await b.close()})();"""
open(f'{K}/shot.js', 'w').write(js); subprocess.run(['node', f'{K}/shot.js'], check=True)
run('-loop', '1', '-t', str(TT), '-i', f'{K}/tutup.png', '-vf', 'fps=30,format=yuv420p', *ENC, f'{K}/tutup.mp4')
open(f'{K}/v.txt', 'w').write(''.join(f"file '{s}'\n" for s in segs + ['tutup.mp4']))
run('-f', 'concat', '-safe', '0', '-i', f'{K}/v.txt', '-c', 'copy', f'{K}/gabung.mp4')
open(f'{K}/a.txt', 'w').write(''.join(f"file '{i}.wav'\n" for i in range(len(URUTAN))))
run('-f', 'concat', '-safe', '0', '-i', f'{K}/a.txt', '-af', f'apad=pad_dur={TT}', f'{K}/suara.wav')
ins, flt, last = ['-i', f'{K}/gabung.mp4', '-i', f'{K}/logo.png'], '', '0:v'
flt += f"[{last}][1:v]overlay=0:0:enable='lt(t,{t:.3f})'[v0];"; last = 'v0'
for j, (s, e, _) in enumerate(subs):
    ins += ['-i', f'{K}/sub{j}.png']; flt += f"[{last}][{j+2}:v]overlay=0:0:enable='between(t,{s:.3f},{e-0.001:.3f})'[v{j+1}];"; last = f'v{j+1}'
open(f'{K}/flt.txt', 'w').write(flt.rstrip(';'))
run(*ins, '-filter_complex_script', f'{K}/flt.txt', '-map', f'[{last}]', *ENC, '-an', f'{K}/gambar.mp4')
json.dump({'durasi_isi': round(t, 3), 'durasi': round(t + TT, 3), 'subs': subs}, open(f'{K}/timeline.json', 'w'), indent=1)
print('durasi', round(t + TT, 2))
