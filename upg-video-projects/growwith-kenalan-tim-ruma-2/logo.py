"""Logo utama GrowWith (wordmark + ikon, tanpa baris 'UPG Dental Care x Ruma Dental'; dari Dwi 30 Nov 2026) di atas tengah:
lebar 220 px, y 150, tanpa latar/cahaya putih (permintaan Dwi); bayangan gelap tipis supaya tetap terbaca di latar terang."""
from PIL import Image, ImageFilter
def siapkan(path, w=220, y=150):
    L=Image.open(path); L=L.resize((w,round(L.height*w/L.width)),Image.LANCZOS)
    a=L.split()[3].filter(ImageFilter.GaussianBlur(3))
    sh=Image.new('RGBA',L.size,(0,0,0,0)); sh.putalpha(a.point(lambda v:int(v*0.35)))
    c=Image.new('RGBA',(1080,1920),(0,0,0,0)); x=(1080-w)//2; c.alpha_composite(sh,(x+1,y+3)); c.alpha_composite(L,(x,y)); return c
