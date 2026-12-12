"""Video GrowWith "Dok, apa bahasa Gen Z-nya?" rancangan V3 (ACC Dwi).
Per klip: mulai saat host bicara -> jawaban dokter slow motion (SLOW x, suara ikut) + zoom pelan ke wajah dokter -> tawa normal sampai akhir.
Cut langsung, suara asli, warna asli iPhone HDR (HLG). Baris hijau + label nama sejak awal klip (bunyi "pop"), blok kata kunci saat diucapkan,
subtitle selama jawaban, penutup 2 dtk. Pakai: python3 build.py"""
import os, subprocess, sys, json, shutil
from urutan import URUTAN, TUTUP, SLOW, ZOOM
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
 await p.evaluate(d=>window.go(d),{t:1,label:U[i].label,cx:U[i].cx});await p.screenshot({path:D+'polos'+i+'.png',omitBackground:true});
 await p.evaluate(d=>window.go(d),{t:1,q:U[i].q,label:U[i].label,cx:U[i].cx});await p.screenshot({path:D+'kunci'+i+'.png',omitBackground:true});
 await p.evaluate(d=>window.go(d),{sub:U[i].sub});await p.screenshot({path:D+'sub'+i+'.png',omitBackground:true});}
await p.evaluate(()=>window.go({tutup:1}));await p.screenshot({path:D+'tutup.png'});await b.close()})();"""
open(f'{K}/shot.js', 'w').write(js); subprocess.run(['node', f'{K}/shot.js'], check=True)
parts, durs = [], []
for i, o in enumerate(URUTAN):
    for nm in ('polos', 'kunci', 'sub'): hlg(f'{K}/{nm}{i}.png', f'{K}/{nm}{i}-h.png')
    dA = o['s1'] - o['a']; dB = (o['e1'] - o['s1']) / SLOW; dC = o['end'] - o['e1']
    n = round((dA + dB + dC) * 30); d = n / 30; NB = round(dB * 30)
    fps = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', f"{SRC}/{o['f']}"], capture_output=True, text=True).stdout.strip()
    nf, df = map(int, fps.split(',')[0].split('/')); halus = 'minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc,' if nf / df < 40 else 'fps=30,'  # klip 30 fps: frame sisipan supaya slow motion halus
    fx, fy = o['fx'] * 2, o['fy'] * 2  # titik zoom di gambar 2160x3840
    e = f"(1-pow(1-min(on/{NB},1),2))"  # pelan di akhir (ease-out)
    sA, sB = f"{dA:.3f}", f"{o['e1'] - o['a']:.3f}"
    flt = (f"[0:v]setsar=1,format=yuv420p10le,split=3[va][vb][vc];"
           f"[va]trim=0:{sA},setpts=PTS-STARTPTS,fps=30,{VF},tpad=stop_mode=clone:stop_duration=0.5,trim=duration={dA:.4f}[A];"
           f"[vb]trim={sA}:{sB},setpts=(PTS-STARTPTS)/{SLOW},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{halus}"
           f"scale=2160:3840,format=yuv420p10le,zoompan=z='1+{ZOOM - 1}*{e}':x='{fx}*(1-1/zoom)':y='{fy}*(1-1/zoom)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p10le,tpad=stop_mode=clone:stop_duration=0.5,trim=duration={dB:.4f}[B];"
           f"[vc]trim={sB},setpts=PTS-STARTPTS,fps=30,{VF},tpad=stop_mode=clone:stop_duration=0.5,trim=duration={dC:.4f}[C];[A][B][C]concat=n=3:v=1:a=0[v];"
           f"[1:v]{RGB2},format=yuva444p10le[g1];[2:v]{RGB2},format=yuva444p10le[g2];[3:v]{RGB2},format=yuva444p10le[g3];"
           f"[v][g1]overlay=0:0:format=yuv420p10:enable='lt(t,{o['k'] - o['a']:.3f})'[x1];"
           f"[x1][g2]overlay=0:0:format=yuv420p10:enable='gte(t,{o['k'] - o['a']:.3f})'[x2];"
           f"[x2][g3]overlay=0:0:format=yuv420p10:enable='between(t,{dA:.3f},{min(dA + dB + 0.3, d):.3f})'[vo];"
           f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=3[aa][ab][ac];"
           f"[aa]atrim=0:{sA},asetpts=PTS-STARTPTS,apad,atrim=0:{dA:.4f}[a1];[ab]atrim={sA}:{sB},asetpts=PTS-STARTPTS,atempo={SLOW},apad,atrim=0:{dB:.4f}[a2];[ac]atrim={sB},asetpts=PTS-STARTPTS[a3];"
           f"[a1][a2][a3]concat=n=3:v=0:a=1[a0];"
           f"[4:a]volume=-10dB,aformat=sample_rates=48000:channel_layouts=stereo,adelay=150|150[pop];"
           f"[a0][pop]amix=inputs=2:duration=first:normalize=0,apad,atrim=0:{d:.4f}[ao]")
    run('-ss', f"{o['a']:.3f}", '-t', f"{o['end'] - o['a']:.4f}", '-i', f"{SRC}/{o['f']}", '-i', f'{K}/polos{i}-h.png', '-i', f'{K}/kunci{i}-h.png', '-i', f'{K}/sub{i}-h.png', '-i', POP,
        '-filter_complex', flt, '-map', '[vo]', '-map', '[ao]', '-frames:v', str(n), *ENC, '-c:a', 'pcm_s16le', f'{K}/p{i}.mov')
    parts.append(f'{K}/p{i}.mov'); durs.append(d); print(o['f'], round(d, 2), flush=True)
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
