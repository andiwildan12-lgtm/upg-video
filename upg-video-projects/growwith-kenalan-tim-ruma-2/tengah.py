"""Posisi stiker seragam (permintaan Dwi 30 Nov 2026): rombongan orang di tengah horizontal, puncak kepala ±y 760,
kaki/bawah tetap menempel bawah layar bila di foto aslinya terpotong; ukuran dibatasi lebar layar.
Latar ikut digeser/diskala bersama stiker; area kosong diisi pantulan latar.
Pakai: python3 tengah.py <folder kerja>  (baca p{i}_bg.png/p{i}_st.png -> tulis p{i}_bgC.png/p{i}_stC.png)"""
import sys, numpy as np, cv2
from PIL import Image
K=sys.argv[1]; W,H=1080,1920; TOP=820; BOT=1800
# perbaikan 1 Des 2026 (pantulan terlihat di v3): Kak Saldi (p1) & Kak Dwi (p12) diperbesar + dipotong, bukan dicerminkan
OVR={1:(1.12,0.0),12:(1.38,-364.0),3:(1.12,None)}   # 3 = Kak Dian: dibatasi supaya kepala tidak tertutup kartu (sedikit kiri dari tengah)
for i in range(1,13):
    bg=np.array(Image.open(f'{K}/p{i}_bg.png').convert('RGB')); st=np.array(Image.open(f'{K}/p{i}_st.png'))
    a=st[...,3]>128; ys,xs=np.where(a); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); w,h=x1-x0,y1-y0
    potong = y1>=H-3
    s = (H-TOP)/(H-y0) if potong else (BOT-TOP)/h
    s = min(s, 1.10*W/w, 1.6); s = max(s, 1.0)   # tidak diperkecil; boleh terpotong tipis di sisi (maks 10%)
    cx=(x0+x1)/2
    tx = W/2 - s*cx
    ty = (H - s*H) if potong else (TOP - s*y0)          # potong: tepi bawah tetap di bawah layar; utuh: puncak kepala di TOP
    need = 540/cx if cx<540 else 540/(1080-cx)                      # skala minimum supaya bisa di tengah tanpa celah di sisi
    if need<=1.4 and need>s: s=need; ty = (H - s*H) if potong else (TOP - s*y0)
    tx = W/2 - s*cx
    if i in OVR:
        s,ty = OVR[i]; tx = W/2 - s*cx
        if ty is None: ty = (H - s*H) if potong else (TOP - s*y0)
    tx = min(0, max(W - s*W, tx)); ty = min(0, max(H - s*H, ty))   # gambar selalu menutup layar: tanpa pantulan/bingkai (perbaikan 1 Des 2026)
    M=np.float32([[s,0,tx],[0,s,ty]])
    fill=cv2.GaussianBlur(cv2.resize(bg,(W,H)),(0,0),25)
    mask=cv2.warpAffine(np.ones((H,W),np.float32),M,(W,H))
    bgC=cv2.warpAffine(bg,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    stC=cv2.warpAffine(st,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    Image.fromarray(bgC).save(f'{K}/p{i}_bgC.png'); Image.fromarray(stC,'RGBA').save(f'{K}/p{i}_stC.png')
    b=stC[...,3]>128; yy,xx=np.where(b); print(i,'skala',round(s,2),'puncak',yy.min(),'tengah x',round((xx.min()+xx.max())/2))
