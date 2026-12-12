"""Papan gambar V2: 6 klip + penutup, dari kerja/papan/p0..p6.png."""
from PIL import Image, ImageDraw, ImageFont
from urutan import URUTAN
D='kerja/papan/'; F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
dur=[o['b']-o['a'] for o in URUTAN]; t=0; ket=[]
for i,o in enumerate(URUTAN):
    ket.append(f"{t:.1f}-{t+dur[i]:.1f} dtk  #{i+1}\n{o['f'][:-4]}\n{'HOOK: host langsung tanya' if i==0 else ('PALING AKHIR' if i==5 else '')}"); t+=dur[i]
ket.append(f"{t:.1f}-{t+2:.1f} dtk\nPenutup follow")
W,H=360,640; im=Image.new('RGB',(W*7+80,H+190),'#F3F4F7'); d=ImageDraw.Draw(im)
f=ImageFont.truetype(F,21); ft=ImageFont.truetype(F,28)
d.text((10,12),'Papan gambar V2 · GrowWith "Dok, apa bahasa Gen Z-nya?" · klip utuh, cut langsung, suara asli, tanpa musik',font=ft,fill='#020202')
for i in range(7):
    x=10+i*(W+10); im.paste(Image.open(f'{D}p{i}.png').convert('RGB').resize((W,H)),(x,60))
    d.multiline_text((x,H+70),ket[i],font=f,fill='#020202',spacing=5)
im.save('papan-gambar-V2.jpg',quality=88); print(t+2)
