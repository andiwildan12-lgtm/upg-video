"""Freeze-frame stiker (GrowWith kenalan tim Ruma v2): latar foto hitam-putih lembut, orang tetap berwarna + garis putih.
Pakai: python3 stiker.py <foto.jpg> <out_prefix> [kiri|kanan]  (opsional: hanya orang paling kiri/kanan yang berwarna)  -> <out>_bg.png (latar abu), <out>_st.png (stiker RGBA), <out>_col.png (warna penuh)"""
import sys, numpy as np, cv2
from PIL import Image
from rembg import remove, new_session
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert('RGB').resize((1080,1920), Image.LANCZOS)
a = np.array(remove(im, session=new_session('birefnet-general-lite'), only_mask=True)).astype(np.float32)/255
a = np.clip((a-0.5)*4+0.5,0,1)                       # tepi lebih tegas
if len(sys.argv) > 3:                                  # sorot satu orang saja (komponen terpisah)
    n, lab, st, c = cv2.connectedComponentsWithStats((a > 0.5).astype(np.uint8))
    big = [i for i in range(1, n) if st[i, 4] > 20000]
    keep = (max if sys.argv[3] == 'kanan' else min)(big, key=lambda i: c[i][0])
    m = cv2.dilate((lab == keep).astype(np.uint8), np.ones((15, 15), np.uint8)).astype(np.float32)
    a = a * m
rgb = np.array(im).astype(np.float32)
g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
g = g*0.85+38                                          # hitam-putih lembut (kontras turun, sedikit terang)
bg = np.stack([g,g,g],-1)
bg = cv2.GaussianBlur(bg,(0,0),2.2)
Image.fromarray(np.clip(bg,0,255).astype(np.uint8)).save(out+'_bg.png')
k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(29,29))
ol = cv2.dilate((a>0.5).astype(np.uint8),k).astype(np.float32)
ol = cv2.GaussianBlur(ol,(0,0),1.2)
A = np.maximum(ol, a)
C = rgb*a[...,None] + 255*(1-a[...,None])              # isi = foto warna, sisa garis = putih
st = np.dstack([C, A*255]).astype(np.uint8)
Image.fromarray(st,'RGBA').save(out+'_st.png')
im.save(out+'_col.png')
