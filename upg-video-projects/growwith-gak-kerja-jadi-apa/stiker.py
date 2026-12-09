"""Freeze-frame stiker GrowWith (dari growwith-kenalan-tim-ruma-2, dengan pilihan orang lewat titik).
Pakai: python3 stiker.py <foto.jpg> <out_prefix> [x y]  -> <out>_bg.png (latar abu lembut), <out>_st.png (orang berwarna + garis putih)
x y = titik (koordinat 1080x1920) di badan orang yang menjawab; komponen topeng yang memuat titik itu yang dipakai."""
import sys, numpy as np, cv2
from PIL import Image
from rembg import remove, new_session
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB').resize((1080,1920), Image.LANCZOS)
a = np.array(remove(im, session=new_session('birefnet-general-lite'), only_mask=True)).astype(np.float32)/255
a = np.clip((a-0.5)*4+0.5,0,1)
if len(sys.argv) > 4:
    x, y = int(sys.argv[3]), int(sys.argv[4])
    n, lab, st, c = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    keep = lab[y, x]
    if keep == 0: sys.exit(f'titik {x},{y} tidak kena orang')
    m = cv2.dilate((lab == keep).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(np.float32)
    a = a * m
rgb = np.array(im).astype(np.float32)
g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)*0.85+38
bg = cv2.GaussianBlur(np.stack([g,g,g],-1),(0,0),2.2)
Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).save(out+'_bg.png')
ol = cv2.GaussianBlur(cv2.dilate((a>0.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(29,29))).astype(np.float32),(0,0),1.2)
C = rgb*a[...,None] + 255*(1-a[...,None])
Image.fromarray(np.dstack([C, np.maximum(ol,a)*255]).astype(np.uint8),'RGBA').save(out+'_st.png')
