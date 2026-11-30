"""Audio V7: hook detik pertama + transisi geser + animasi logo + opsi B (dipilih Dwi 30 Nov 2026) + efek gerak V4 (tepuk=snap, berbalik=whoosh tipis, menunjuk=ding): cekrek tiap freeze + whoosh saat kartu meluncur + pop julukan + pop kecil n/12; judul & penutup pop.
Tanpa musik, tanpa suara klip. Pakai: python3 mix.py <timeline.json> <folder sfx> <out.wav>"""
import json, subprocess, sys
tl=json.load(open(sys.argv[1])); X=sys.argv[2]; OUT=sys.argv[3]; T=tl['durasi']
ev=[('pop',0.1,-8),('whoosh',0.0,-8),('shimmer',0.1,-14)]   # hook detik pertama (V7)
for z in tl['frz']:
    t=z['t']; ev+= [('click',t-0.02,-2),('whoosh',t+0.08,-16),('pop',t+0.30,-17),('pop',t+0.50,-8)]
ev+=[('pop',tl['end'],-8),('pop',tl['end']+0.3,-8)]
ev+=[('whoosh',t-0.25,-8) for t in tl.get('transisi',[])]          # transisi geser (V7)
L0=tl.get('logo')
if L0 is not None: ev+=[('whoosh',L0+0.10,-12),('whoosh',L0+0.30,-16),('pop',L0+0.55,-8),('pop',L0+0.75,-8),('shimmer',L0+1.0,-12)]   # animasi logo (V7)
G={'tepuk':('snap',-10,0.45),'balik':('whoosh',-16,0.6),'tunjuk':('notif',-13,0.7)}   # efek gerak (Rancangan V4)
for c in tl['klip']:
    for k,t in c['efek']: ev.append((G[k][0],t,G[k][1]))
a=['ffmpeg','-nostdin','-v','error','-y']; fl=[]; lab=[]
LEN={'snap':0.45,'whoosh':0.6,'notif':0.7}
for k,(n,t,db) in enumerate(ev):
    a+=['-i',f'{X}/sfx_{n}.mp3']; ms=int(max(0,t)*1000)
    tr=f'atrim=0:{LEN[n]},afade=t=out:st={LEN[n]-0.12}:d=0.12,' if n in LEN else ''
    fl.append(f'[{k}:a]{tr}aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{k}]'); lab.append(f'[s{k}]')
k=len(ev); fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z]'); lab.append('[z]')
fl.append(''.join(lab)+f'amix=inputs={k+1}:normalize=0,apad=whole_dur={T},atrim=0:{T},volume=4dB,alimiter=limit=0.89:level=0[out]')
a+=['-filter_complex',';'.join(fl),'-map','[out]','-c:a','pcm_s16le',OUT]
subprocess.run(a,check=True); print('ok',len(ev),'efek')
