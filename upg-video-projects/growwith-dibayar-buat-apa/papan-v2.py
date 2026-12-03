"""Papan gambar V2 (footage baru + tone GrowWith): still footage + blur rekening + logo + overlay (ov.html). Pakai: python3 papan.py <folder footage> <out.jpg>"""
import subprocess,sys,json,numpy as np,cv2
from tone import hitung,terapkan
from PIL import Image
D,OUT=sys.argv[1],sys.argv[2]
# (detik timeline, file, detik di klip)
P=[(1.5,'awal.MOV',50.5),(7.5,'awal.MOV',58.0),(12.3,'IMG_0236.MOV',1.0),(16.0,'IMG_9385.mov',1.7),(24.5,'IMG_0256.MOV',0.8),
   (29.0,'IMG_9425.mov',14.4),(34.0,'IMG_9447.mov',4.85),(37.6,'end.MOV',2.45),(41.0,None,0)]
def still(f,t):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',f'{D}/{f}','-frames:v','1','-vf','scale=1080:1920','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(1920,1080,3).copy()
def blur_rek(fr):
    m=np.zeros(fr.shape[:2],np.float32); m[1540:1850,0:1080]=1; m=cv2.GaussianBlur(m,(0,0),12)[...,None]
    return (fr*(1-m)+cv2.GaussianBlur(fr,(0,0),28)*m).astype(np.uint8)
LG=np.asarray(Image.open('aset/logo-lapisan.png')).astype(np.float32)/255
ov=subprocess.run(['node','kerja/shot1.js',json.dumps([p[0] for p in P]),'ov-v2.html'],capture_output=True,text=True); print(ov.stdout,ov.stderr)
tiles=[]
for i,(tt,f,t) in enumerate(P):
    fr=np.full((1920,1080,3),(247,244,243),np.uint8) if f is None else still(f,t)
    if f: fr=terapkan(fr,hitung([still(f,t+k) for k in (-1.0,0.0,1.0) if t+k>=0]))
    if f=='awal.MOV': fr=blur_rek(fr)
    rgb=fr[...,::-1].astype(np.float32)
    if f: rgb=rgb*(1-LG[...,3:])+LG[...,:3]*255*LG[...,3:]
    o=np.asarray(Image.open(f'kerja/papan_{i}.png').convert('RGBA')).astype(np.float32)
    rgb=rgb*(1-o[...,3:]/255)+o[...,:3]*(o[...,3:]/255)
    im=Image.fromarray(rgb.astype(np.uint8)).resize((360,640))
    tiles.append(im)
W=Image.new('RGB',(360*len(tiles)+10*(len(tiles)-1),640),'white')
for i,im in enumerate(tiles): W.paste(im,(i*370,0))
W.save(OUT,quality=88)
