"""Video GrowWith "Dok, apa bahasa Gen Z-nya?" rancangan V2 (ACC Dwi).
Klip utuh berurutan, cut langsung, suara asli, warna asli iPhone HDR (HLG). Teks: pertanyaan + label nama sepanjang klip
(bunyi "pop" kecil saat label muncul), subtitle jawaban di waktu jawaban, penutup 2 dtk. Pakai: python3 build.py"""
import os, subprocess, sys, json, shutil
from urutan import URUTAN, TUTUP
from hlg import hlg
if subprocess.run(['python3', '../../.claude/skills/upg-video/scripts/acc_gate.py', 'check', '.']).returncode: sys.exit('Belum ada ACC')
SRC = '../../aset-drive/growwith-bahasa-genz'; K = 'kerja/b'; os.makedirs(K, exist_ok=True)
POP = '../../.claude/skills/produksi-video-klinik/scripts/sfx/sfx_pop.mp3'
for f in ['layar.html', 'aset/logo-growwith-utama.png', 'kerja/papan/montserrat-latin-700-normal.woff2', 'kerja/papan/montserrat-latin-600-normal.woff2']: shutil.copy(f, K)
TAG = ['-color_primaries', 'bt2020', '-color_trc', 'arib-std-b67', '-colorspace', 'bt2020nc', '-color_range', 'tv']
VF = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,format=yuv420p10le'
RGB2 = 'scale=out_color_matrix=bt2020:out_range=tv'
ENC = ['-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', *TAG]
ENCF = ['-c:v', 'libx265', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', '-tag:v', 'hvc1', *TAG,
        '-x265-params', 'colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:log-level=error']
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
json.dump(URUTAN, open(f'{K}/urutan.json', 'w'))
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});const D=process.cwd()+'/kerja/b/';await p.goto('file://'+D+'layar.html');
await p.evaluate(()=>document.fonts.ready);const U=JSON.parse(fs.readFileSync(D+'urutan.json'));
for(let i=0;i<U.length;i++){
 await p.evaluate(d=>window.go(d),{q:U[i].q,label:U[i].label,cx:U[i].cx});await p.screenshot({path:D+'atas'+i+'.png',omitBackground:true});
 await p.evaluate(d=>window.go(d),{sub:U[i].sub[0][2]});await p.screenshot({path:D+'sub'+i+'.png',omitBackground:true});}
await p.evaluate(()=>window.go({tutup:1}));await p.screenshot({path:D+'tutup.png'});await b.close()})();"""
open(f'{K}/shot.js', 'w').write(js); subprocess.run(['node', f'{K}/shot.js'], check=True)
parts, durs = [], []
for i, o in enumerate(URUTAN):
    for nm in ('atas', 'sub'): hlg(f'{K}/{nm}{i}.png', f'{K}/{nm}{i}-h.png')
    n = round((o['b'] - o['a']) * 30); d = n / 30; s, e, _ = o['sub'][0]
    s, e = s - o['a'], min(e - o['a'], d)
    flt = (f"[0:v]{VF}[v];[1:v]{RGB2},format=yuva444p10le[g1];[2:v]{RGB2},format=yuva444p10le[g2];"
           f"[v][g1]overlay=0:0:format=yuv420p10[x];[x][g2]overlay=0:0:format=yuv420p10:enable='between(t,{s:.3f},{e:.3f})'[vo];"
           f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo[a0];[3:a]volume=-10dB,aformat=sample_rates=48000:channel_layouts=stereo,adelay=150|150[pop];"
           f"[a0][pop]amix=inputs=2:duration=first:normalize=0[ao]")
    run('-ss', f"{o['a']:.3f}", '-t', f'{d:.4f}', '-i', f"{SRC}/{o['f']}", '-i', f'{K}/atas{i}-h.png', '-i', f'{K}/sub{i}-h.png', '-i', POP,
        '-filter_complex', flt, '-map', '[vo]', '-map', '[ao]', '-frames:v', str(n), *ENC, '-c:a', 'pcm_s16le', f'{K}/p{i}.mov')
    parts.append(f'{K}/p{i}.mov'); durs.append(d)
hlg(f'{K}/tutup.png', f'{K}/tutup-h.png')
run('-loop', '1', '-i', f'{K}/tutup-h.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-vf', f'fps=30,{RGB2},format=yuv420p10le',
    '-frames:v', str(round(TUTUP * 30)), '-t', str(TUTUP), *ENC, '-c:a', 'pcm_s16le', f'{K}/tutup.mov')
parts.append(f'{K}/tutup.mov'); durs.append(TUTUP)
ins = sum([['-i', p] for p in parts], [])
flt = ''.join(f'[{n}:v][{n}:a]' for n in range(len(parts))) + f'concat=n={len(parts)}:v=1:a=1[v][a]'
run(*ins, '-filter_complex', flt, '-map', '[v]', '-map', '[a]', *ENCF, '-c:a', 'pcm_s16le', f'{K}/gabung.mov')
run('-i', f'{K}/gabung.mov', '-c:v', 'copy', '-tag:v', 'hvc1', '-an', f'{K}/gambar.mp4')
run('-i', f'{K}/gabung.mov', '-vn', f'{K}/suara.wav')
print('durasi', round(sum(durs), 2))
