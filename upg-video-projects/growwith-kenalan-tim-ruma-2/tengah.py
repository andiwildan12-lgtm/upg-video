"""Posisi stiker seragam (permintaan Dwi 30 Nov 2026): rombongan orang di tengah horizontal, puncak kepala ±y 760,
kaki/bawah tetap menempel bawah layar bila di foto aslinya terpotong; ukuran dibatasi lebar layar.
Latar ikut digeser/diskala bersama stiker; area kosong diisi pantulan latar.
Pakai: python3 tengah.py <folder kerja>  (baca p{i}_bg.png/p{i}_st.png -> tulis p{i}_bgC.png/p{i}_stC.png)"""
import sys, numpy as np, cv2
from PIL import Image
K=sys.argv[1]; W,H=1080,1920; TOP=820; BOT=1800
for i in range(1,13):
    bg=np.array(Image.open(f'{K}/p{i}_bg.png').convert('RGB')); st=np.array(Image.open(f'{K}/p{i}_st.png'))
    a=st[...,3]>128; ys,xs=np.where(a); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max(); w,h=x1-x0,y1-y0
    potong = y1>=H-3
    s = (H-TOP)/(H-y0) if potong else (BOT-TOP)/h
    s = min(s, 1.10*W/w, 1.6); s = max(s, 1.0)   # tidak diperkecil; boleh terpotong tipis di sisi (maks 10%)
    cx=(x0+x1)/2
    tx = W/2 - s*cx
    ty = (H - s*H) if potong else (TOP - s*y0)          # potong: tepi bawah tetap di bawah layar; utuh: puncak kepala di TOP
    M=np.float32([[s,0,tx],[0,s,ty]])
    fill=cv2.GaussianBlur(cv2.resize(bg,(W,H)),(0,0),25)
    mask=cv2.warpAffine(np.ones((H,W),np.float32),M,(W,H))
    bgC=cv2.warpAffine(bg,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)   # area kosong = pantulan latar (dinding) supaya tanpa bingkai
    stC=cv2.warpAffine(st,M,(W,H),flags=cv2.INTER_LINEAR,borderValue=(0,0,0,0))
    Image.fromarray(bgC).save(f'{K}/p{i}_bgC.png'); Image.fromarray(stC,'RGBA').save(f'{K}/p{i}_stC.png')
    b=stC[...,3]>128; yy,xx=np.where(b); print(i,'skala',round(s,2),'puncak',yy.min(),'tengah x',round((xx.min()+xx.max())/2))
