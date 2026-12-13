"""Video GrowWith "Dok, apa bahasa Gen Z-nya?" rancangan V4 (ACC Dwi). V4: transisi gelap antar-video, kepala besar host (#1), gambar beku + SFX (#2-#4).
V5: SFX transisi dihapus; #5 rekaman diputar ulang (scratch + rewind + replay zoom), #6 hitam-putih + biola sedih -> ka-ching + zoom ke meja HP.
Per klip: mulai saat host bicara -> jawaban dokter slow motion (SLOW x, suara ikut) + zoom pelan ke wajah dokter -> tawa normal sampai akhir.
Cut langsung, suara asli, warna asli iPhone HDR (HLG). Baris hijau + label nama sejak awal klip (bunyi "pop"), blok kata kunci saat diucapkan,
subtitle selama jawaban, penutup 2 dtk. Pakai: python3 build.py"""
import os, subprocess, sys, json, shutil
from urutan import URUTAN, TUTUP, SLOW, ZOOM, XF, SFX, SFX_TRANSISI, EFEK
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
from PIL import Image, ImageDraw, ImageFilter
m = Image.new('L', (560, 560), 0); ImageDraw.Draw(m).ellipse((40, 40, 520, 520), fill=255); m.filter(ImageFilter.GaussianBlur(22)).save(f'{K}/masker.png')
def lerp(kf, k):  # posisi wajah per waktu (garis lurus antar titik), k = 1 (x) atau 2 (y)
    ex = f"{kf[-1][k]}"
    for (t0, *p0), (t1, *p1) in reversed(list(zip(kf, kf[1:]))):
        v0, v1 = p0[k - 1], p1[k - 1]; ex = f"if(lt(t,{t1}),{v0}+({v1 - v0})*(t-{t0})/{t1 - t0},{ex})"
    return ex
parts, durs = [], []
for i, o in enumerate(URUTAN):
    for nm in ('polos', 'kunci', 'sub'): hlg(f'{K}/{nm}{i}.png', f'{K}/{nm}{i}-h.png')
    ef = EFEK.get(i, {}); fz = ef.get('fz', 0)
    dA = o['s1'] - o['a']; dB = (o['e1'] - o['s1']) / SLOW; dC = o['end'] - o['e1']; dP = o['e1'] - o['s1']
    ul = ef.get('ulang'); R = ul['r'] if ul else 0; dU = (R + dP) if ul else 0  # #5: rewind + putar ulang
    n = round((dA + dB + fz + dU + dC) * 30); d = n / 30; NB = round(dB * 30); tE = dA + dB  # tE = jawaban (slow) selesai
    fps = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', f"{SRC}/{o['f']}"], capture_output=True, text=True).stdout.strip()
    nf, df = map(int, fps.split(',')[0].split('/')); halus = 'minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc,' if nf / df < 40 else 'fps=30,'  # klip 30 fps: frame sisipan supaya slow motion halus
    fx, fy = o['fx'] * 2, o['fy'] * 2  # titik zoom di gambar 2160x3840
    e = f"(1-pow(1-min(on/{NB},1),2))"  # pelan di akhir (ease-out)
    sA, sB = f"{dA:.3f}", f"{o['e1'] - o['a']:.3f}"
    def tp(x): return f"tpad=stop_mode=clone:stop_duration=0.5,trim=duration={x:.4f}"
    subon = f"between(t,{dA:.3f},{min(tE + fz + 0.3, d):.3f})"
    if 'bighead' in ef:  # kepala host diperbesar 2x selama tawa, mengikuti posisi wajah
        X, Y = lerp(ef['bighead'], 1), lerp(ef['bighead'], 2)
        cc = (f"{tp(dC)},split[cb][cs];"
              f"[cs]crop=280:280:x='{X}-140':y='{Y}-150',scale=560:560,format=yuva444p10le[hd];[7:v]format=gray10le[mk];[hd][mk]alphamerge[hm];"
              f"[cb][hm]overlay=x='{X}-330':y='{Y}-340':format=yuv420p10[C];")
        subon = f"between(t,{dA:.3f},{tE:.3f})"
    elif 'ekonomi' in ef:  # hitam-putih sampai HP terlihat, lalu warna kembali + zoom hentak ke meja HP
        ek = ef['ekonomi']; g = ek['warna'] - o['e1']; pz = ek['z_sampai'] - ek['warna']; z = ek['z']
        cw, ch = round(1080 / z / 2) * 2, round(1920 / z / 2) * 2; cx0, cy0 = round(ek['zx'] * (1 - 1 / z)), round(ek['zy'] * (1 - 1 / z))
        cc = (f"{tp(dC)},split=3[c1][c2][c3];[c1]trim=0:{g:.3f},setpts=PTS-STARTPTS,lutyuv=u=512:v=512[C1];"
              f"[c2]trim={g:.3f}:{g + pz:.3f},setpts=PTS-STARTPTS,crop={cw}:{ch}:{cx0}:{cy0},scale=1080:1920,setsar=1,format=yuv420p10le[C2];"
              f"[c3]trim={g + pz:.3f},setpts=PTS-STARTPTS[C3];[C1][C2][C3]concat=n=3:v=1:a=0[C];")
    else:
        cc = f"{tp(dC)}[C];"
    zoomB = (f"trim={sA}:{sB},setpts=(PTS-STARTPTS)/{SLOW},scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,{halus}"
             f"scale=2160:3840,format=yuv420p10le,zoompan=z='1+{ZOOM - 1}*{e}':x='{fx}*(1-1/zoom)':y='{fy}*(1-1/zoom)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p10le,{tp(dB)}")
    if ul:  # B -> rewind (B diputar mundur cepat) -> putar ulang jawaban kecepatan normal, zoom 1,6x tetap
        z = ul['z']; cw, ch = round(2160 / z / 2) * 2, round(3840 / z / 2) * 2
        flt = (f"[0:v]setsar=1,format=yuv420p10le,split=4[va][vb][vc][vp];[vb]{zoomB},split[B][bk];"
               f"[bk]reverse,setpts=N*{R / dB:.5f}/30/TB,fps=30,{tp(R)}[R];"
               f"[vp]trim={sA}:{sB},setpts=PTS-STARTPTS,fps=30,scale=2160:3840,crop={cw}:{ch}:{round(fx * (1 - 1 / z))}:{round(fy * (1 - 1 / z))},scale=1080:1920,setsar=1,format=yuv420p10le,{tp(dP)}[P];"
               f"[va]trim=0:{sA},setpts=PTS-STARTPTS,fps=30,{VF},{tp(dA)}[A];[vc]trim={sB},setpts=PTS-STARTPTS,fps=30,{VF},{cc}[A][B][R][P][C]concat=n=5:v=1:a=0[v];")
        subon = f"between(t,{dA:.3f},{tE:.3f})+between(t,{tE + R:.3f},{tE + R + dP + 0.3:.3f})"
        aud = (f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=4[aa][ab][ac][ad];"
               f"[aa]atrim=0:{sA},asetpts=PTS-STARTPTS,apad,atrim=0:{dA:.4f}[a1];[ab]atrim={sA}:{sB},asetpts=PTS-STARTPTS,atempo={SLOW},apad,atrim=0:{dB + R:.4f}[a2];"
               f"[ad]atrim={sA}:{sB},asetpts=PTS-STARTPTS,apad,atrim=0:{dP:.4f}[ap];[ac]atrim={sB},asetpts=PTS-STARTPTS[a3];[a1][a2][ap][a3]concat=n=4:v=0:a=1[a0];")
    else:
        flt = (f"[0:v]setsar=1,format=yuv420p10le,split=3[va][vb][vc];"
               f"[va]trim=0:{sA},setpts=PTS-STARTPTS,fps=30,{VF},{tp(dA)}[A];[vb]{zoomB},tpad=stop_mode=clone:stop_duration={fz}[B];"
               f"[vc]trim={sB},setpts=PTS-STARTPTS,fps=30,{VF},{cc}[A][B][C]concat=n=3:v=1:a=0[v];")
        aud = (f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,asplit=3[aa][ab][ac];"
               f"[aa]atrim=0:{sA},asetpts=PTS-STARTPTS,apad,atrim=0:{dA:.4f}[a1];[ab]atrim={sA}:{sB},asetpts=PTS-STARTPTS,atempo={SLOW},apad,atrim=0:{dB + fz:.4f}[a2];[ac]atrim={sB},asetpts=PTS-STARTPTS[a3];"
               f"[a1][a2][a3]concat=n=3:v=0:a=1[a0];")
    flt += (f"[1:v]{RGB2},format=yuva444p10le[g1];[2:v]{RGB2},format=yuva444p10le[g2];[3:v]{RGB2},format=yuva444p10le[g3];"
            f"[v][g1]overlay=0:0:format=yuv420p10:enable='lt(t,{o['k'] - o['a']:.3f})'[x1];"
            f"[x1][g2]overlay=0:0:format=yuv420p10:enable='gte(t,{o['k'] - o['a']:.3f})'[x2];"
            f"[x2][g3]overlay=0:0:format=yuv420p10:enable='{subon}'[vo];" + aud +
            f"[4:a]volume=-10dB,aformat=sample_rates=48000:channel_layouts=stereo,adelay=150|150[pop];")
    # efek suara: (file, mulai, panjang, volume dB)
    if ul: fxs = [(ef['sfx'], tE, 0.8, -6), (ef['sfx2'], tE + 0.05, R + 0.1, -6)]
    elif 'ekonomi' in ef: fxs = [(ef['sfx'], tE, g + 0.3, -10), (ef['sfx2'], tE + g, 1.6, -5)]
    elif 'sfx' in ef: fxs = [(ef['sfx'], tE, fz + 0.4 if fz else dC, -6)]
    else: fxs = []
    ins = ['-ss', f"{o['a']:.3f}", '-t', f"{o['end'] - o['a']:.4f}", '-i', f"{SRC}/{o['f']}", '-i', f'{K}/polos{i}-h.png', '-i', f'{K}/kunci{i}-h.png', '-i', f'{K}/sub{i}-h.png', '-i', POP]
    for j in range(2):
        if j < len(fxs):
            f_, st, ln, vol = fxs[j]; ms = round(st * 1000); ins += ['-i', SFX + f_]
            flt += f"[{5 + j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol}dB,atrim=0:{ln:.3f},afade=t=out:st={max(ln - 0.35, 0):.3f}:d=0.35,adelay={ms}|{ms}[fx{j}];"
        else:
            ins += ['-f', 'lavfi', '-t', '0.1', '-i', 'anullsrc=r=48000:cl=stereo']
    flt += '[a0][pop]' + ''.join(f'[fx{j}]' for j in range(len(fxs))) + f"amix=inputs={2 + len(fxs)}:duration=first:normalize=0,apad,atrim=0:{d:.4f}[ao]"
    if 'bighead' in ef: ins += ['-loop', '1', '-t', f'{dC + 1:.2f}', '-i', f'{K}/masker.png']
    run(*ins, '-filter_complex', flt, '-map', '[vo]', '-map', '[ao]', '-frames:v', str(n), *ENC, '-c:a', 'pcm_s16le', f'{K}/p{i}.mov')
    parts.append(f'{K}/p{i}.mov'); durs.append(d); print(o['f'], round(d, 2), flush=True)
hlg(f'{K}/tutup.png', f'{K}/tutup-h.png')
run('-loop', '1', '-i', f'{K}/tutup-h.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-vf', f'fps=30,{RGB2},format=yuv420p10le',
    '-frames:v', str(round(TUTUP * 30)), '-t', str(TUTUP), *ENC, '-c:a', 'pcm_s16le', f'{K}/tutup.mov')
# sambung: transisi gelap (fade ke hitam) antar-video (V5 tanpa SFX); penutup tetap cut langsung
ins = sum([['-i', p] for p in parts], []) + ['-i', f'{K}/tutup.mov']
flt, lv, la, acc, offs = '', '0:v', '0:a', durs[0], []
for k in range(1, len(parts)):
    off = acc - XF; offs.append(off)
    flt += f"[{lv}][{k}:v]xfade=transition=fadeblack:duration={XF}:offset={off:.3f}[v{k}];[{la}][{k}:a]acrossfade=d={XF}:c1=tri:c2=nofade[a{k}];"
    lv, la, acc = f'v{k}', f'a{k}', off + durs[k]
T = len(parts); flt += f"[{lv}][{la}][{T}:v][{T}:a]concat=n=2:v=1:a=1[vv][aa];"
nk = len(offs) if SFX_TRANSISI else 0
if nk: flt += f"[{T + 1}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume=-6dB,atrim=0:1.1,afade=t=out:st=0.7:d=0.4,asplit={nk}" + ''.join(f'[k{j}]' for j in range(nk)) + ';'
for j, off in enumerate(offs[:nk]): ms = round(off * 1000); flt += f"[k{j}]adelay={ms}|{ms}[kd{j}];"
flt += ('[aa]' + ''.join(f'[kd{j}]' for j in range(nk)) + f"amix=inputs={nk + 1}:duration=first:normalize=0[ao]") if nk else '[aa]anull[ao]'
open(f'{K}/gabung.txt', 'w').write(flt)
run(*ins, *(['-i', SFX + SFX_TRANSISI] if nk else []), '-filter_complex_script', f'{K}/gabung.txt', '-map', '[vv]', '-map', '[ao]', *ENCF, '-c:a', 'pcm_s16le', f'{K}/gabung.mov')
run('-i', f'{K}/gabung.mov', '-c:v', 'copy', '-tag:v', 'hvc1', '-an', f'{K}/gambar.mp4')
run('-i', f'{K}/gabung.mov', '-vn', f'{K}/suara.wav')
json.dump({'transisi': [round(x, 3) for x in offs], 'durasi_klip': durs}, open(f'{K}/timeline.json', 'w'), indent=1)
durs = [acc + TUTUP]
print('durasi', round(sum(durs), 2))
