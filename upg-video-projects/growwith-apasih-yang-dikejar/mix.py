"""Audio: efek saja, tanpa musik, tanpa suara klip (isinya arahan dari balik kamera). Pakai: python3 mix.py
pop judul 0,0 · whoosh tipis saat papan dibalik · cekrek tiap kartu foto · pop penutup. Lalu gabung + loudnorm -14 LUFS."""
import json, subprocess
K = 'kerja/v'; X = '../../.claude/skills/produksi-video-klinik/scripts/sfx'
tl = json.load(open(f'{K}/timeline.json')); T = tl['durasi']
ev = [('pop', 0.05, -8)] + [('whoosh', t + 0.1, -16) for t in tl['balik']] + [('click', t - 0.02, -3) for t in tl['kartu']]
ev += [('pop', tl['tutup'] + 0.05, -8), ('pop', tl['tutup'] + 0.25, -10)]
LEN = {'whoosh': 0.6}
a = ['ffmpeg', '-nostdin', '-v', 'error', '-y']; fl = []; lab = []
for k, (n, t, db) in enumerate(ev):
    a += ['-i', f'{X}/sfx_{n}.mp3']; ms = int(max(0, t) * 1000)
    tr = f'atrim=0:{LEN[n]},afade=t=out:st={LEN[n]-0.12}:d=0.12,' if n in LEN else ''
    fl.append(f'[{k}:a]{tr}aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{k}]'); lab.append(f'[s{k}]')
k = len(ev); fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z]'); lab.append('[z]')
fl.append(''.join(lab) + f'amix=inputs={k+1}:normalize=0,apad=whole_dur={T},atrim=0:{T}[m]')
a += ['-filter_complex', ';'.join(fl), '-map', '[m]', '-c:a', 'pcm_s16le', f'{K}/fx.wav']
subprocess.run(a, check=True)
def lufs(f):
    e = subprocess.run(['ffmpeg', '-i', f, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(e[e.rindex('I:'):].split()[1])
g = -14.0 - lufs(f'{K}/fx.wav')
for _ in range(3):   # naikkan ke -14 LUFS, puncak ditahan limiter -1,5 dB; ulang karena limiter sedikit menurunkan loudness
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{K}/fx.wav', '-af', f'volume={g:.2f}dB,alimiter=limit=0.84:level=0:attack=2:release=40', f'{K}/fx14.wav'], check=True)
    l = lufs(f'{K}/fx14.wav'); print('LUFS', l)
    if abs(l + 14) < 0.4: break
    g += -14 - l
ln = 'anull'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', f'{K}/video.mp4', '-i', f'{K}/fx14.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                '-af', f'{ln},aresample=48000', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest',
                'output/growwith-apasih-yang-dikejar-v1.mp4'], check=True)
print('ok', len(ev), 'efek')
