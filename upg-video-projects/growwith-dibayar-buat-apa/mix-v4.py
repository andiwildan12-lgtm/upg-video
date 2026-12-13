"""Audio V4 (ACC Dwi 3 Des 2026): sama dengan V3, tetapi potongan pertama (pertanyaan) memakai kerja/awal-pertanyaan-final.wav (bunyi ck dihapus).
Audio V3: suara asli tiap potongan (fade 20 ms) + whoosh tiap ganti orang, pop kartu nama, ding punchline, pop penutup + efek animasi logo. Tanpa musik.
Pakai: python3 mix.py <folder footage> <folder sfx> <out.wav>"""
import subprocess,sys
D,X,OUT=sys.argv[1],sys.argv[2],sys.argv[3]
from build_seg import SEG,END,LOGO
T=sum(s[2] for s in SEG)+END+LOGO
a=['ffmpeg','-nostdin','-v','error','-y'];fl=[];lab=[];k=0;t=0.0;cuts=[]
for i,(f,t0,d) in enumerate(SEG):
    if i==0: a+=['-i','kerja/awal-pertanyaan-final.wav']; t0=0.0
    else: a+=['-i',f'{D}/{f}']
    fl.append(f'[{k}:a]atrim={t0}:{t0+d},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.02,afade=t=out:st={d-0.02}:d=0.02,adelay={int(t*1000)}|{int(t*1000)}[s{k}]')
    lab.append(f'[s{k}]');cuts.append(t);t+=d;k+=1
E=t
ev=[('pop',0.35,-10)]
ev+=[('whoosh',c-0.12,-12) for c in cuts[2:]]+[('whoosh',E-0.12,-12)]
ev+=[('pop',c+0.1,-12) for c in cuts[2:]]
ev+=[('notif',cuts[-1]+2.0,-12),('pop',E+0.35,-9)]
L=E+END; ev+=[('whoosh',L+0.10,-12),('whoosh',L+0.30,-16),('pop',L+0.55,-9),('pop',L+0.75,-9),('shimmer',L+1.0,-13)]
LEN={'whoosh':0.6,'notif':0.7}
for n,tt,db in ev:
    a+=['-i',f'{X}/sfx_{n}.mp3'];ms=int(max(0,tt)*1000)
    tr=f'atrim=0:{LEN[n]},afade=t=out:st={LEN[n]-0.12}:d=0.12,' if n in LEN else ''
    fl.append(f'[{k}:a]{tr}aresample=48000,aformat=channel_layouts=stereo,volume={db}dB,adelay={ms}|{ms}[s{k}]');lab.append(f'[s{k}]');k+=1
fl.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{T}[z]');lab.append('[z]')
fl.append(''.join(lab)+f'amix=inputs={k+1}:normalize=0,apad=whole_dur={T},atrim=0:{T},loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]')
a+=['-filter_complex',';'.join(fl),'-map','[out]','-c:a','pcm_s16le',OUT]
subprocess.run(a,check=True);print('ok',T,'cuts',[round(c,2) for c in cuts])
