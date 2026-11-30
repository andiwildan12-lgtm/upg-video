"""GrowWith kenalan tim Ruma v2 (Rancangan V3, ACC Dwi 30 Nov 2026): susun video 1080x1920/30 fps.
Per orang: klip asli 1,5 dtk (Kak Saldi 2,2 dtk + judul) -> freeze 1,6 dtk (frame dari shot.js) ; penutup 3 dtk.
Pakai: python3 build.py <folder footage> <folder kerja> <out.mp4>"""
import subprocess, sys, json, numpy as np
from PIL import Image
D, K, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
W, H, FPS = 1080, 1920, 30
C = {1:'dji_mimo_20261125_114330_0027_1795595430182_video',2:'dji_export_20261127_101547_1795745747144_editor',3:'VID_20261127_102119',
     4:'dji_mimo_20261125_110730_0010_1795595444871_video',5:'VID_20261127_102351',6:'VID_20261127_102204',7:'dji_export_20261127_101715_1795745835715_editor',
     8:'dji_export_20261127_101614_1795745774990_editor',9:'dji_mimo_20261125_114034_0024_1795595433289_video',10:'dji_export_20261127_101647_1795745807069_editor',
     11:'dji_mimo_20261125_111304_0019_1795595435127_video',12:'dji_mimo_20261125_114330_0027_1795595430182_video'}
def dur(f): return float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def clip(f,t0,n):
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',f'{t0:.3f}','-i',f,'-vf',f'fps={FPS},scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    last=None
    for _ in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=np.frombuffer(b,np.uint8).reshape(H,W,3)
        yield last
    p.kill()
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
    '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
n=0; tl={'frz':[],'klip':[]}
for i in range(1,13):
    f=f'{D}/{C[i]}.mp4'; L=dur(f)
    nc = 66 if i==1 else 45
    t0 = 1.9 if i==12 else L-(nc/FPS)-0.1
    tl['klip'].append({'i':i,'t':round(n/FPS,3),'src':C[i],'in':round(t0,2)})
    for k,fr in enumerate(clip(f,t0,nc)):
        if i==1:
            o=Image.open(f'{K}/ttl/{k:02d}.png').convert('RGBA'); a=np.asarray(o).astype(np.float32)/255
            fr=(fr*(1-a[...,3:])+a[...,:3]*255*a[...,3:]).astype(np.uint8)
        enc.stdin.write(fr.tobytes()); n+=1
    tl['frz'].append({'i':i,'t':round(n/FPS,3)})
    for k in range(48):
        enc.stdin.write(np.asarray(Image.open(f'{K}/frz/{i}_{k:02d}.png').convert('RGB')).tobytes()); n+=1
tl['end']=round(n/FPS,3)
for k in range(90):
    enc.stdin.write(np.asarray(Image.open(f'{K}/end/{k:02d}.png').convert('RGB')).tobytes()); n+=1
enc.stdin.close(); enc.wait(); tl['frames']=n; tl['durasi']=round(n/FPS,3)
json.dump(tl,open(OUT.replace('.mp4','.json'),'w'),indent=1); print('frames',n,n/FPS)
