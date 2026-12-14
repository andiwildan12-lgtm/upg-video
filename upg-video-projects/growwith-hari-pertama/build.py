"""Video GrowWith "Hari pertama kerja, paling panik apa?" rancangan V2 opsi B (ACC Dwi 14 Des 2026).
V3: zoom halus (scale+crop, 0,5 dtk) + SFX whoosh tiap zoom; urutan 0580/0619 ditukar; 0615 juga dibuka host bertanya.
V2: orang #1 dibuka host bertanya (gambar lebar); tiap orang: jawaban zoom ke narasumber, "Kenapa?" zoom ke host, alasan = format V1.
V1:
Per orang: jawaban (pertanyaan penanya dibuang) dipotong dada ke atas, subtitle per kalimat, pertanyaan di atas sepanjang video,
lalu satu efek di punchline (beda tiap orang) + SFX ElevenLabs. Cut langsung, suara asli, warna asli iPhone HDR (HLG). Pakai: python3 build.py"""
import os, subprocess, sys, json, shutil
from urutan import URUTAN, KROP, TUTUP
from hlg import hlg
if subprocess.run(['python3', '../../.claude/skills/upg-video/scripts/acc_gate.py', 'check', '.']).returncode: sys.exit('Belum ada ACC')
SRC = '../../aset-drive/growwith-hari-pertama'; K = 'kerja/b'; SFX = 'aset/sfx/'; os.makedirs(K, exist_ok=True)
for f in ['layar.html', 'aset/logo-growwith-utama.png', 'kerja/papan/montserrat-latin-700-normal.woff2', 'kerja/papan/montserrat-latin-600-normal.woff2']: shutil.copy(f, K)
TAG = ['-color_primaries', 'bt2020', '-color_trc', 'arib-std-b67', '-colorspace', 'bt2020nc', '-color_range', 'tv']
RGB2 = 'scale=out_color_matrix=bt2020:out_range=tv'
NORM = 'scale=1080:1920,setsar=1,format=yuv420p10le'
ENC = ['-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', *TAG]
ENCF = ['-c:v', 'libx265', '-crf', '17', '-preset', 'medium', '-pix_fmt', 'yuv420p10le', '-r', '30', '-tag:v', 'hvc1', *TAG,
        '-x265-params', 'colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited:log-level=error']
def run(*a): subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', *a], check=True)
def tp(d): return f"tpad=stop_mode=clone:stop_duration=1,trim=duration={d:.4f},setpts=PTS-STARTPTS"
GERAK = 0.5  # lama gerak zoom (detik)
AF = 'aformat=sample_rates=48000:channel_layouts=stereo'
# --- teks layar (Playwright) ---
json.dump([[s[2] for s in o['subs']] for o in URUTAN], open(f'{K}/subs.json', 'w'))
js = """const {chromium}=require('playwright');const fs=require('fs');(async()=>{const b=await chromium.launch();
const p=await b.newPage({viewport:{width:1080,height:1920}});const D=process.cwd()+'/kerja/b/';await p.goto('file://'+D+'layar.html');
await p.evaluate(()=>document.fonts.ready);const S=JSON.parse(fs.readFileSync(D+'subs.json'));
await p.evaluate(d=>window.go(d),{q:1});await p.screenshot({path:D+'q.png',omitBackground:true});
for(let i=0;i<S.length;i++)for(let j=0;j<S[i].length;j++){await p.evaluate(d=>window.go(d),{sub:S[i][j]});await p.screenshot({path:D+'s'+i+'_'+j+'.png',omitBackground:true});}
await p.evaluate(()=>window.go({tutup:1}));await p.screenshot({path:D+'tutup.png'});await b.close()})();"""
open(f'{K}/shot.js', 'w').write(js); subprocess.run(['node', f'{K}/shot.js'], check=True)
from PIL import Image, ImageDraw, ImageFilter
hlg(f'{K}/q.png', f'{K}/q-h.png')
Image.new('RGBA', (1080, 1920), (220, 0, 0, 56)).save(f'{K}/merah.png'); hlg(f'{K}/merah.png', f'{K}/merah-h.png')
# --- efek per orang: potongan (jenis, mulai, selesai/lama, opsi) dalam detik klip asli ---
# N = normal, F = gambar beku, S = diperlambat; zoom = (z0, z1) ke wajah; glow = cahaya lembut
P = {
 'sorot':    lambda o: [('N', o['b'], o['end']), ('F', o['end'] - 0.03, 1.2)],
 None:       lambda o: [],
 'jauh':     lambda o: [('N', o['b'], o['end']), ('F', o['end'] - 0.03, 0.9)],
 'pusing':   lambda o: [('N', o['b'], o['end']), ('F', o['end'] - 0.03, 0.8)],
 'dramatis': lambda o: [('N', o['b'], o['ef']), ('F', o['ef'], 1.25, dict(langkah=[1.25, 1.55, 1.9]))],
 'enjoy':    lambda o: [('N', o['b'], 6.35), ('S', 6.35, o['end'], dict(cepat=0.75, glow=1))],
 'panik':    lambda o: [('N', o['b'], o['end'])],
 'tidur':    lambda o: [('N', o['b'], o['ef']), ('S', o['ef'], 7.00, dict(cepat=0.6, zoom=(1, 1.4))), ('S', 7.00, o['end'], dict(cepat=1, zoom=(1.4, 1.4))),
                        ('F', o['end'] - 0.03, 1.6, dict(zoom=(1.4, 1.4)))],
}
def peta(pot):  # detik klip asli -> detik di video klip ini
    def M(t):
        o = 0
        for j, (k, s0, x, *op) in enumerate(pot):
            if k == 'F': o += x; continue
            c = (op[0].get('cepat', 1) if op else 1)
            if t <= x + 1e-6 and t >= s0 - 1e-6: return o + (t - s0) / c
            o += (x - s0) / c
        return o
    return M
def lama(k, s0, x, *op): return x if k == 'F' else (x - s0) / (op[0].get('cepat', 1) if op else 1)
parts, durs = [], []
for i, o in enumerate(URUTAN):
    src = f"{SRC}/{o['f']}"
    W, H = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',')[:2])
    sk = max(W, H) / 1920; fps = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',')[0]
    n_, d_ = map(int, fps.split('/')); f30 = n_ / d_ < 40
    w, h = 1080 / KROP, 1920 / KROP; x0 = max(0, min(1080 - w, o['fx'] - w / 2)); y0 = max(0, min(1920 - h, o['fy'] - 450))
    ev = lambda v: int(round(v * sk / 2) * 2)
    HI = f"crop={ev(w)}:{ev(h)}:{ev(x0)}:{ev(y0)}"; hw, hh = ev(w), ev(h)
    px, py = (o['fx'] - x0) * sk, (o['fy'] - y0) * sk  # wajah di gambar HI
    # V2: potongan kamera (C) sebelum format V1: [pertanyaan host lebar] + [jawaban -> zoom narasumber, "Kenapa?" -> zoom host]
    hx0 = max(0, min(1080 - w, o['hx'] - w / 2)); hy0 = max(0, min(1920 - h, o['hy'] - 450))
    BING = {'lebar': (1, 0, 0), 'nara': (KROP, x0, y0), 'host': (KROP, hx0, hy0)}  # (zoom, kiri, atas) di koordinat 1080x1920; zooms = saat zoom mulai
    kam = [('C', o['a'], o['b'] or o['end'], dict(jalur=[(0, 'lebar'), (0, 'nara')] + ([(o['k'] - o['a'], 'host')] if o['k'] else [])))]
    if o.get('tanya'): kam = [('C', o['q0'], o['q1'], dict(jalur=[(0, 'lebar')]))] + kam
    pot = [p for p in kam + P[o['efek']](o) if p[0] == 'F' or p[2] - p[1] > 0.02]; M = peta(pot); a0 = o['q0'] if o.get('tanya') else o['a']
    D = sum(lama(*p) for p in pot); n = round(D * 30); D = n / 30
    flt = f"[0:v]setsar=1,format=yuv420p10le,split={len(pot)}" + ''.join(f'[v{j}]' for j in range(len(pot))) + ';'
    flt += f"[0:a]{AF},asplit={len(pot)}" + ''.join(f'[a{j}]' for j in range(len(pot))) + ';'
    zooms = []
    for j, (k, s0, x, *op) in enumerate(pot):
        op = op[0] if op else {}; L = lama(k, s0, x, op); r0 = s0 - a0
        zp = lambda z0, z1, nf: (f"zoompan=z='{z0}+{z1 - z0}*(1-pow(1-min(on/{max(nf, 1)},1),2))':x='{px:.1f}*(1-1/zoom)':y='{py:.1f}*(1-1/zoom)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p10le")
        if k == 'C':  # V3: kamera halus = gambar diperbesar (scale per frame) lalu dipotong 1080x1920; gerak 0,5 dtk smoothstep
            jl = op['jalur']; ex = []
            for c_ in range(3):
                v0 = BING[jl[0][1]][c_]; e = f"{v0:.4f}"
                for (t1, b1), (_, b0) in zip(jl[1:], jl[:-1]):
                    dv = BING[b1][c_] - BING[b0][c_]
                    if abs(dv) > 1e-6: e += f"+({dv:.4f})*(clip((t-{t1:.3f})/{GERAK},0,1)*clip((t-{t1:.3f})/{GERAK},0,1)*(3-2*clip((t-{t1:.3f})/{GERAK},0,1)))"
                ex.append(f"({e})")
            Z, X, Y = ex
            flt += (f"[v{j}]trim={r0:.3f}:{x - a0:.3f},setpts=PTS-STARTPTS,fps=30,scale=w='2*trunc(540*{Z})':h='2*trunc(960*{Z})':eval=frame,"
                    f"crop=1080:1920:x='{X}*{Z}':y='{Y}*{Z}',setsar=1,format=yuv420p10le,{tp(L)}[p{j}];")
            flt += f"[a{j}]atrim={r0:.3f}:{x - a0:.3f},asetpts=PTS-STARTPTS,apad,atrim=0:{L:.4f}[q{j}];"
            for (t1, b1), (_, b0) in zip(jl[1:], jl[:-1]):
                if b1 != b0: zooms.append(M(s0) + t1)
        elif k == 'N':
            flt += f"[v{j}]trim={r0:.3f}:{x - a0:.3f},setpts=PTS-STARTPTS,fps=30,{HI},{NORM},{tp(L)}[p{j}];"
            flt += f"[a{j}]atrim={r0:.3f}:{x - a0:.3f},asetpts=PTS-STARTPTS,apad,atrim=0:{L:.4f}[q{j}];"
        elif k == 'S':
            c = op['cepat']; hal = (f"{HI},{NORM},minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc" if (f30 and c < 1) else f"fps=30,{HI}")
            v = f"[v{j}]trim={r0:.3f}:{x - a0:.3f},setpts=(PTS-STARTPTS)/{c},{hal}"
            if 'zoom' in op: v += ',' + zp(*op['zoom'], round(L * 30))
            elif not (f30 and c < 1): v += ',' + NORM
            if op.get('glow'): v += f",split[g1{j}][g2{j}];[g2{j}]gblur=sigma=28[g3{j}];[g1{j}][g3{j}]blend=c0_mode=screen:c0_opacity=0.45:c1_opacity=0:c2_opacity=0,format=yuv420p10le"
            flt += v + f",{tp(L)}[p{j}];"
            flt += f"[a{j}]atrim={r0:.3f}:{x - a0:.3f},asetpts=PTS-STARTPTS" + (f",atempo={c}" if c != 1 else '') + f",apad,atrim=0:{L:.4f}[q{j}];"
        else:  # F: gambar beku
            v = f"[v{j}]trim=start={r0:.3f},setpts=PTS-STARTPTS,fps=30,trim=end_frame=1,{tp(L)},{HI}"
            if 'langkah' in op:
                z = op['langkah']; v += f",zoompan=z='if(lt(on,12),{z[0]},if(lt(on,24),{z[1]},{z[2]}))':x='{px:.1f}*(1-1/zoom)':y='{py:.1f}*(1-1/zoom)':d=1:s=1080x1920:fps=30,setsar=1,format=yuv420p10le"
            elif 'zoom' in op: v += ',' + zp(*op['zoom'], 1)
            else: v += ',' + NORM
            flt += v + f",{tp(L)}[p{j}];"
            flt += f"[a{j}]atrim=0:0.01,volume=0,apad,atrim=0:{L:.4f}[q{j}];"
    flt += ''.join(f'[p{j}]' for j in range(len(pot))) + f"concat=n={len(pot)}:v=1:a=0[cv];"
    flt += ''.join(f'[q{j}]' for j in range(len(pot))) + f"concat=n={len(pot)}:v=0:a=1[ca];"
    ins = ['-ss', f'{a0:.3f}', '-t', f"{o['end'] - a0 + 0.2:.3f}", '-i', src, '-i', f'{K}/q-h.png']
    E = M(o['ef']) if o['ef'] else 0; ef = o['efek']; ni = 2; sfx = []
    # efek gambar (sebelum teks)
    if ef == 'sorot':
        fx_, fy_ = (o['fx'] - x0) * KROP, (o['fy'] - y0) * KROP
        m = Image.new('L', (1080, 1920), 255); ImageDraw.Draw(m).ellipse((fx_ - 300, fy_ - 380, fx_ + 300, fy_ + 420), fill=0)
        g = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); g.putalpha(m.filter(ImageFilter.GaussianBlur(70)).point(lambda v: int(v * 0.88))); g.save(f'{K}/gelap.png')
        ins += ['-loop', '1', '-t', f'{D:.3f}', '-i', f'{K}/gelap.png']
        flt += f"[{ni}:v]format=rgba,fade=t=in:st={E:.3f}:d=0.5:alpha=1,{RGB2},format=yuva444p10le[gl];[cv][gl]overlay=0:0:format=yuv420p10[cw];"; ni += 1
        sfx.append(('jangkrik.mp3', M(9.30), -9, 2.0))
    elif ef == 'jauh':
        T = E; s = f"if(lt(t,{T:.3f}),1,max(0.05,1-pow(min((t-{T:.3f})/1.0,1),2)*0.95))"
        flt += f"[cv]scale=w='2*trunc(540*{s})':h='2*trunc(960*{s})':eval=frame,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=black:eval=frame,setsar=1,format=yuv420p10le[cw];"
        sfx.append(('wuush.mp3', T - 0.05, -2, 1.1))
    elif ef == 'pusing':
        T = E; flt += (f"[cv]split[c1][c2];[c1]trim=end={T:.3f}[c3];[c2]trim=start={T:.3f},setpts=PTS-STARTPTS,scale=1296:2304,"
                       f"rotate=a='0.12*sin(2*PI*1.6*t)*min(t/0.25,1)':ow=1296:oh=2304:c=black,crop=1080:1920,setsar=1,format=yuv420p10le[c4];[c3][c4]concat=n=2:v=1:a=0[cw];")
        sfx.append(('pusing.mp3', T, -6, 1.5))
    elif ef == 'panik':
        T = E; ins += ['-loop', '1', '-t', f'{D:.3f}', '-i', f'{K}/merah-h.png']
        flt += (f"[cv]split[c1][c2];[c1]trim=end={T:.3f}[c3];[c2]trim=start={T:.3f},setpts=PTS-STARTPTS,scale=1188:2112,"
                f"crop=1080:1920:x='54+42*sin(t*53)':y='96+34*cos(t*41)',setsar=1,format=yuv420p10le[c4];[c3][c4]concat=n=2:v=1:a=0[c5];"
                f"[{ni}:v]{RGB2},format=yuva444p10le[rd];[c5][rd]overlay=0:0:format=yuv420p10:enable='gte(t,{T:.3f})*lt(mod(t-{T:.3f},0.4),0.2)'[cw];"); ni += 1
        sfx.append(('alarm.mp3', T, -13, 1.5))
    else:
        flt += "[cv]null[cw];"
    for zt in zooms: sfx.append(('zoom.mp3', max(0, zt - 0.08), -10, 0.55))  # V3: whoosh lembut tiap zoom
    if ef == 'dramatis':
        for q_, dt in enumerate((0, 0.4, 0.8)): sfx.append(('dundun.mp3', E + dt, -7 + q_ * 2, 0.42 if q_ < 2 else 1.5))
    if ef == 'enjoy': sfx.append(('aaah.mp3', M(6.40), -8, 2.0))
    if ef == 'tidur': sfx.append(('ngorok.mp3', M(o['end']) + 0.05, -4, 1.6))
    # teks: pertanyaan + subtitle per kalimat (kalimat terakhir sampai akhir klip)
    flt += f"[1:v]{RGB2},format=yuva444p10le[tq];[cw][tq]overlay=0:0:format=yuv420p10[t0];"
    for j, (s0, s1, _) in enumerate(o['subs']):
        hlg(f'{K}/s{i}_{j}.png', f'{K}/s{i}_{j}-h.png'); ins += ['-i', f'{K}/s{i}_{j}-h.png']
        b = D if j == len(o['subs']) - 1 else M(s1)
        flt += f"[{ni}:v]{RGB2},format=yuva444p10le[ts{j}];[t{j}][ts{j}]overlay=0:0:format=yuv420p10:enable='between(t,{M(s0):.3f},{b - 0.001:.3f})'[t{j + 1}];"; ni += 1
    last = f"t{len(o['subs'])}"
    if ef == 'tidur': flt += f"[{last}]fade=t=out:st={M(o['end']) + 0.2:.3f}:d=1.35[vo];"
    else: flt += f"[{last}]null[vo];"
    for j, (f_, st, vol, ln) in enumerate(sfx):
        ins += ['-i', SFX + f_]; ms = max(0, round(st * 1000))
        flt += f"[{ni}:a]{AF},volume={vol}dB,atrim=0:{ln:.3f},afade=t=out:st={max(ln - 0.25, 0):.3f}:d=0.25,adelay={ms}|{ms}[x{j}];"; ni += 1
    flt += '[ca]' + ''.join(f'[x{j}]' for j in range(len(sfx))) + f"amix=inputs={1 + len(sfx)}:duration=first:normalize=0,apad,atrim=0:{D:.4f}[ao]"
    open(f'{K}/f{i}.txt', 'w').write(flt)
    run(*ins, '-filter_complex_script', f'{K}/f{i}.txt', '-map', '[vo]', '-map', '[ao]', '-frames:v', str(n), *ENC, '-c:a', 'pcm_s16le', f'{K}/p{i}.mov')
    parts.append(f'{K}/p{i}.mov'); durs.append(D); print(o['f'], ef, round(D, 2), flush=True)
hlg(f'{K}/tutup.png', f'{K}/tutup-h.png')
run('-loop', '1', '-i', f'{K}/tutup-h.png', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-vf', f'fps=30,{RGB2},format=yuv420p10le',
    '-frames:v', str(round(TUTUP * 30)), '-t', str(TUTUP), *ENC, '-c:a', 'pcm_s16le', f'{K}/tutup.mov')
parts.append(f'{K}/tutup.mov'); N = len(parts)
ins = sum([['-i', p] for p in parts], [])
run(*ins, '-filter_complex', ''.join(f'[{k}:v][{k}:a]' for k in range(N)) + f'concat=n={N}:v=1:a=1[vv][aa]', '-map', '[vv]', '-map', '[aa]', *ENCF, '-c:a', 'pcm_s16le', f'{K}/gabung.mov')
run('-i', f'{K}/gabung.mov', '-c:v', 'copy', '-tag:v', 'hvc1', '-an', f'{K}/gambar.mp4')
run('-i', f'{K}/gabung.mov', '-vn', f'{K}/suara.wav')
t = 0; mulai = []
for d in durs: mulai.append(round(t, 2)); t += d
json.dump({'mulai_klip': mulai, 'durasi_klip': durs}, open(f'{K}/timeline.json', 'w'), indent=1)
print('durasi', round(t + TUTUP, 2))
