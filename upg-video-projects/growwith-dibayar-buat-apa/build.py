"""GrowWith "POV: jelasin kerjaanmu ke bocil" (Rancangan V3, ACC Dwi 3 Des 2026). Video dasar: potongan klip + tone GrowWith + blur rekening + zoom pelan
+ zoom cepat di punchline Dwi + latar penutup + logo GrowWith kecil di atas. Pakai: python3 build.py <folder footage> <out.mp4>"""
import subprocess,sys,numpy as np,cv2
from PIL import Image
from tone import hitung,terapkan
D,OUT=sys.argv[1],sys.argv[2]; W,H,FPS=1080,1920,30
# (file, mulai, durasi)
SEG=[('awal.MOV',44.85,10.25),('awal.MOV',56.60,5.15),('IMG_0236.MOV',0.0,3.0),('IMG_9385.mov',0.0,9.4),('IMG_0256.MOV',0.0,4.0),
     ('IMG_9425.mov',13.1,4.0),('IMG_9447.mov',4.05,1.95),('end.MOV',0.0,4.6)]
END=2.5
LG=np.asarray(Image.open('aset/logo-lapisan.png')).astype(np.float32)/255; LA=LG[...,3:]; LC=LG[...,2::-1]*255  # BGR
def logo(f): return (f*(1-LA)+LC*LA).astype(np.uint8)
def frames(f,t0,dur):
    n=round(dur*FPS)
    p=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',f'{t0:.3f}','-i',f'{D}/{f}','-t',f'{dur+0.5:.3f}','-vf',f'fps={FPS},scale={W}:{H}',
        '-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    out=[];last=None
    while len(out)<n:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        last=np.frombuffer(b,np.uint8).reshape(H,W,3); out.append(last)
    p.kill()
    while len(out)<n: out.append(last)
    return out
def blur_rek(fr):
    m=np.zeros(fr.shape[:2],np.float32); m[1540:1850,:]=1; m=cv2.GaussianBlur(m,(0,0),12)[...,None]
    return (fr*(1-m)+cv2.GaussianBlur(fr,(0,0),28)*m).astype(np.uint8)
def zoom(f,s,cx=540,cy=900):
    if abs(s-1)<1e-4: return f
    return cv2.warpAffine(f,cv2.getRotationMatrix2D((cx,cy),0,s),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p',OUT],stdin=subprocess.PIPE)
LUT={}
n=0
for i,(f,t0,dur) in enumerate(SEG):
    fr=frames(f,t0,dur)
    if f not in LUT: LUT[f]=hitung([x[::4,::4] for x in fr[::max(1,len(fr)//8)]])
    for k,x in enumerate(fr):
        x=terapkan(x,LUT[f])
        if f=='awal.MOV': x=blur_rek(x)
        s=1.0+0.05*k/len(fr)
        if i==len(SEG)-1 and k/FPS>=2.0: s*=1.0+0.12*min(1,(k/FPS-2.0)/0.15)   # zoom cepat saat "nonton TikTok"
        x=zoom(x,s)
        enc.stdin.write(logo(x).tobytes()); n+=1
bg=np.full((H,W,3),(247,244,243),np.uint8)   # #F3F4F7
for k in range(round(END*FPS)): enc.stdin.write(logo(bg).tobytes()); n+=1
enc.stdin.close(); enc.wait(); print('frames',n,n/FPS)
