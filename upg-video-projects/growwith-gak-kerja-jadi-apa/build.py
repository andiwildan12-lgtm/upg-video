"""Video GrowWith "Kalau nggak kerja di sini, jadi apa?" rancangan V3 (transformasi pakai foto).
Per orang: video asli sampai kata profesi -> hard cut FOTO kostum (FOTO_DUR dtk, zoom pelan 3%, blok profesi, bunyi cekrek)
-> hard cut kembali ke video asli ("Kenapa?" + alasan). Pakai: python3 build.py [v]"""
import os, subprocess, sys, json, shutil
from urutan import URUTAN, FOTO_DUR
from hlg import hlg
if subprocess.run(['python3', '../../.claude/skills/upg-video/scripts/acc_gate.py', 'check', '.']).returncode: sys.exit('Belum ada ACC')
V = sys.argv[1] if len(sys.argv) > 1 else '1'
SRC = '../../aset-drive/growwith-konten-9des'; K = 'kerja/b'; os.makedirs(K, exist_ok=True); os.makedirs('output', exist_ok=True)
SFX = '../../.claude/skills/produksi-video-klinik/scripts/sfx/sfx_click.mp3'
for f in ['layar.html', 'aset/logo-growwith-utama.png', 'kerja/papan/montserrat-latin-700-normal.woff2', 'kerja/papan/montserrat-latin-600-normal.woff2']: shutil.copy(f, K)
# Warna = video asli iPhone (HDR HLG BT.2020, 10-bit) dari awal sampai akhir, tanpa konversi nada (revisi Dwi).
# Grafis sRGB (foto, teks, logo, penutup) diubah ke HLG lewat hlg.py supaya nadanya sama.
TAG = ['-color_primaries', 'bt2020', '-color_trc', 'arib-std-b67', '-colorspace', 'bt2020nc', '-color_range', 'tv']
VF = 'scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,setsar=1,format=yuv420p10le'
RGB2 = 'scale=out_color_matrix=bt2020:out_range=tv'  # grafis HLG (RGB) -> YUV BT.2020
ENC = ['-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', *TAG]
ENCF = ['-c:v', 'libx265', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', '-tag:v', 'hvc1', *TAG,
        '-x265-params', 'colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:log-level=error']
NF = round(FOTO_DUR * 30)
def run(*a): subprocess.run(['ffmpeg', '-v', 'error', '-y', *a], check=True)
XF = 0.4  # transisi antar-orang (geser ke kiri + suara silang), revisi Dwi
subs, jobs, clips, durs = [], [], [], []
for i, o in enumerate(URUTAN):
    src = f"{SRC}/{o['f']}"; na = round((o['cut'] - o['a']) * 30); nb = round((o['b'] - o['cut']) * 30)
    run('-ss', f"{o['a']:.3f}", '-i', src, '-vf', VF, '-frames:v', str(na), *ENC, '-an', f'{K}/{i}a.mp4')
    hlg(f"kerja/foto/{o['n']}.jpg", f'{K}/foto{i}.png')
    run('-loop', '1', '-i', f'{K}/foto{i}.png', '-vf',
        f"scale=2160:3840:force_original_aspect_ratio=increase,crop=2160:3840,{RGB2},format=yuv444p10le,zoompan=z='1+{o.get('zoom',0.03)}*on/{NF}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={NF}:s=1080x1920:fps=30,setsar=1,format=yuv420p10le",
        '-frames:v', str(NF), *ENC, f'{K}/{i}p.mp4')
    run('-ss', f"{o['cut']:.3f}", '-i', src, '-vf', VF, '-frames:v', str(nb), *ENC, '-an', f'{K}/{i}b.mp4')
    run('-ss', f"{o['a']:.3f}", '-t', f'{na/30:.4f}', '-i', src, '-vn', '-ac', '2', '-ar', '48000', f'{K}/{i}a.wav')
    run('-i', SFX, '-af', f'volume=-6dB,apad,atrim=0:{NF/30:.4f}', '-ac', '2', '-ar', '48000', f'{K}/{i}p.wav')
    run('-ss', f"{o['cut']:.3f}", '-t', f'{nb/30:.4f}', '-i', src, '-vn', '-ac', '2', '-ar', '48000', f'{K}/{i}b.wav')
    ta, tp, tb = 0.0, na / 30, na / 30 + NF / 30
    ch = o['sub'] + [(o['b'], None)]
    for (s, txt), (e, _) in zip(ch, ch[1:]):
        if not txt: continue
        for lo, hi, off in [(o['a'], o['cut'], ta - o['a']), (o['cut'], o['b'], tb - o['cut'])]:
            s2, e2 = max(s, lo), min(e, hi)
            dur = (na + NF + nb) / 30; s3, e3 = max(s2 + off, XF if i else 0), min(e2 + off, dur - XF)  # teks tidak ikut transisi
            if e3 - s3 > 0.25: subs.append((i, round(s3, 3), round(e3, 3), txt))
    jobs.append((i, round(tp, 3), round(tb, 3), o['job']))
    durs.append((na + NF + nb) / 30); clips.append(i)
TT = 2.5
json.dump({'subs': [s[3] for s in subs], 'jobs': [j[3] for j in jobs]}, open(f'{K}/teks.json', 'w'))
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
for f in [f'sub{j}' for j in range(len(subs))] + [f'job{j}' for j in range(len(jobs))] + ['tutup', 'logo']: hlg(f'{K}/{f}.png', f'{K}/{f}-h.png')
run('-loop', '1', '-t', str(TT + XF), '-i', f'{K}/tutup-h.png', '-f', 'lavfi', '-t', str(TT + XF), '-i', 'anullsrc=r=48000:cl=stereo',
    '-vf', f'fps=30,{RGB2},format=yuv420p10le', *ENC, '-c:a', 'pcm_s16le', '-shortest', f'{K}/tutup.mov')
# klip per orang: video a+foto+b, teks di atasnya (waktu lokal), suara asli + cekrek
for i in clips:
    open(f'{K}/v{i}.txt', 'w').write(''.join(f"file '{i}{x}.mp4'\n" for x in 'apb'))
    open(f'{K}/a{i}.txt', 'w').write(''.join(f"file '{i}{x}.wav'\n" for x in 'apb'))
    ins, flt, last, k = ['-f', 'concat', '-safe', '0', '-i', f'{K}/v{i}.txt', '-f', 'concat', '-safe', '0', '-i', f'{K}/a{i}.txt'], '', '0:v', 2
    for nm, lst in [('sub', subs), ('job', jobs)]:
        for j, (p, s, e, _) in enumerate(lst):
            if p != i: continue
            ins += ['-i', f'{K}/{nm}{j}-h.png']; flt += f"[{k}:v]{RGB2},format=yuva444p10le[g{k}];[{last}][g{k}]overlay=0:0:format=yuv420p10:enable='between(t,{s:.3f},{e-0.001:.3f})'[x{k}];"; last = f'x{k}'; k += 1
    open(f'{K}/f{i}.txt', 'w').write(flt.rstrip(';') or 'null')
    run(*ins, '-filter_complex_script', f'{K}/f{i}.txt', '-map', f'[{last}]', '-map', '1:a', *ENC, '-c:a', 'pcm_s16le', f'{K}/p{i}.mov')
# sambung dengan transisi: geser halus antar-orang, pudar ke kartu penutup
parts = [f'{K}/p{i}.mov' for i in clips] + [f'{K}/tutup.mov']
ld = durs + [TT + XF]
ins = sum([['-i', p] for p in parts], []); flt = ''; lv, la, acc, starts = '0:v', '0:a', ld[0], [0.0]
for n in range(1, len(parts)):
    tr = 'fade' if n == len(parts) - 1 else 'slideleft'
    off = acc - XF; starts.append(off)
    flt += f"[{lv}][{n}:v]xfade=transition={tr}:duration={XF}:offset={off:.3f}[v{n}];[{la}][{n}:a]acrossfade=d={XF}:c1=tri:c2=tri[a{n}];"
    lv, la, acc = f'v{n}', f'a{n}', off + ld[n]
end_isi = starts[-1]
run(*ins, '-i', f'{K}/logo-h.png', '-filter_complex', flt + f"[{len(parts)}:v]{RGB2},format=yuva444p10le[lg];[{lv}][lg]overlay=0:0:format=yuv420p10:enable='lt(t,{end_isi + XF/2:.3f})'[vo]",
    '-map', '[vo]', '-map', f'[{la}]', *ENCF, '-c:a', 'pcm_s16le', f'{K}/gabung.mov')
run('-i', f'{K}/gabung.mov', '-c:v', 'copy', '-tag:v', 'hvc1', '-an', f'{K}/gambar.mp4')
run('-i', f'{K}/gabung.mov', '-vn', f'{K}/suara.wav')
json.dump({'durasi': round(acc, 3), 'mulai_orang': [round(x, 3) for x in starts], 'foto': jobs, 'subs': subs}, open(f'{K}/timeline.json', 'w'), indent=1)
print('durasi', round(acc, 2))
