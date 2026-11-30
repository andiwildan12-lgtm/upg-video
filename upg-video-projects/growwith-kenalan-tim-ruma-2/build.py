"""GrowWith kenalan tim Ruma v2 (Rancangan V7, ACC Dwi 30 Nov 2026): susun video 1080x1920/30 fps.
Per orang: klip asli 1,5 dtk (Kak Hardi 2,2 dtk + judul) -> freeze 1,6 dtk (frame dari shot.js); transisi geser 8 frame freeze -> orang berikutnya;
penutup 3 dtk -> animasi logo 2,8 dtk (crossfade 6 frame); logo utama kecil di atas tengah di semua frame kecuali animasi logo.
Pakai: python3 build.py <folder footage> <folder kerja> <out.mp4>"""
import subprocess, sys, json, numpy as np
from PIL import Image
D, K, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS = 1080, 1920, 30
ORDER=[(2,'dji_export_20261127_101547_1795745747144_editor',2.80,66,[('tepuk',2.95),('balik',3.45),('tunjuk',3.75)]),
 (3,'VID_20261127_102119',1.20,45,[('balik',1.50),('tunjuk',2.20)]),
 (4,'dji_mimo_20261125_110730_0010_1795595444871_video',2.15,45,[('tepuk',2.25),('balik',2.85),('tunjuk',3.30)]),
 (5,'VID_20261127_102351',1.05,45,[('tepuk',1.15),('tunjuk',2.30)]),
 (6,'VID_20261127_102204',0.75,45,[('tepuk',0.85),('balik',1.60),('tunjuk',2.00)]),
 (7,'dji_export_20261127_101715_1795745835715_editor',0.40,45,[('tepuk',0.55),('tunjuk',1.15),('balik',1.60)]),
 (8,'dji_export_20261127_101614_1795745774990_editor',0.30,45,[('tepuk',0.45),('balik',0.95),('tunjuk',1.20)]),
 (9,'dji_mimo_20261125_114034_0024_1795595433289_video',1.70,45,[('tepuk',1.85),('tunjuk',2.40),('balik',2.85)]),
 (10,'dji_export_20261127_101647_1795745807069_editor',1.05,45,[('tepuk',1.20),('tunjuk',1.55),('balik',2.45)]),
 (1,'dji_mimo_20261125_114330_0027_1795595430182_video',2.60,45,[('tunjuk',2.75),('balik',3.05)]),
 (11,'dji_mimo_20261125_111304_0019_1795595435127_video',0.60,45,[('tepuk',0.70),('balik',1.35),('tunjuk',1.60)]),
 (12,'dji_mimo_20261125_114330_0027_1795595430182_video',1.20,45,[('tunjuk',1.35),('balik',2.45)])]
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def clip(f,t0,n):
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',f'{t0:.3f}','-i',f,'-vf',f'fps={FPS},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for _ in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=np.frombuffer(b,np.uint8).reshape(H,W,3)
        yield last
    p.kill()
import cv2
LOGO=np.asarray(Image.open(f'{K}/../aset/logo-lapisan.png')).astype(np.float32)/255
LA=LOGO[...,3:]; LC=LOGO[...,:3]*255
def logo(fr): return (fr*(1-LA)+LC*LA).astype(np.uint8)
def whip(A,B):   # geser cepat ke kiri + blur gerak; A = 4 frame akhir, B = 4 frame awal
    out=[]
    for k in range(8):
        p=(k+0.5)/8; e=p*p*(3-2*p); dx=int(round(e*W))
        f=np.zeros((H,W,3),np.uint8); a=A[min(k,3)]; bb=B[max(k-4,0)]
        f[:,:W-dx]=a[:,dx:]; f[:,W-dx:]=bb[:,:dx]
        L=int(10+70*np.sin(np.pi*p)); ker=np.ones((1,L),np.float32)/L
        out.append(cv2.filter2D(f,-1,ker))
    return out
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
    '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
n=0; tl={'frz':[],'klip':[],'transisi':[]}; tail=None
def put(fr,lg=True):
    global n
    enc.stdin.write((logo(fr) if lg else fr).tobytes()); n+=1
def mulai(frames):      # 4 frame pertama bagian baru: transisi dari ekor freeze sebelumnya
    global tail
    if tail is None:
        for f in frames: put(f)
    else:
        tl['transisi'].append(round((n+4)/FPS,3))
        for f in whip(tail,frames): put(f)
    tail=None
for pos,(p,src,t0,nc,ev) in enumerate(ORDER,1):
    f=f'{D}/{src}.mp4'; c0=(n+(4 if tail is not None else 0))/FPS
    tl['klip'].append({'pos':pos,'p':p,'t':round(c0,3),'src':src,'in':t0,'efek':[(k,round(c0+(x-t0),3)) for k,x in ev]})
    head4=[]
    for k,fr in enumerate(clip(f,t0,nc)):
        if pos==1:
            o=Image.open(f'{K}/ttl/{k:02d}.png').convert('RGBA'); a=np.asarray(o).astype(np.float32)/255
            fr=(fr*(1-a[...,3:])+a[...,:3]*255*a[...,3:]).astype(np.uint8)
        if k<4:
            head4.append(fr)
            if k==3: mulai(head4)
            continue
        put(fr)
    tl['frz'].append({'pos':pos,'p':p,'t':round(n/FPS,3)})
    fz=[np.asarray(Image.open(f'{K}/frz/{pos}_{k:02d}.png').convert('RGB')) for k in range(48)]
    for fr in fz[:44]: put(fr)
    tail=fz[44:]   # 4 frame ekor ditulis lewat transisi ke bagian berikutnya
tl['end']=round(n/FPS,3)
E=[np.asarray(Image.open(f'{K}/end/{k:02d}.png').convert('RGB')) for k in range(90)]
mulai(E[:4])
for fr in E[4:]: put(fr)
last=logo(E[-1]).astype(np.float32)
tl['logo']=round(n/FPS,3)
for k in range(84):
    fr=np.asarray(Image.open(f'{K}/lg/{k:02d}.png').convert('RGB'))
    if k<6: fr=(last*(1-(k+1)/7)+fr*((k+1)/7)).astype(np.uint8)
    put(fr,False)
enc.stdin.close(); enc.wait(); tl['frames']=n; tl['durasi']=round(n/FPS,3)
json.dump(tl,open(OUT.replace('.mp4','.json'),'w'),indent=1); print('frames',n,n/FPS)
