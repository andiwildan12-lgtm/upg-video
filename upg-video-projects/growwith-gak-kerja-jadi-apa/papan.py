"""Papan gambar V1: 5 panel dari kerja/papan/p1..p5.png + keterangan."""
from PIL import Image, ImageDraw, ImageFont
D='kerja/papan/'; F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
ket=['0-3 dtk  Hook: pertanyaan utuh\n(drg., subtitle per kata)','Jawaban\n"jadi pengacara"','Reveal 1 dtk: kilat + freeze,\norang berwarna, blok jawaban','Lanjut klip: "Kenapa?"\n+ jawaban lucunya','Penutup 2,5 dtk\najakan follow']
W,H=432,768; im=Image.new('RGB',(W*5+60,H+200),'#F3F4F7'); d=ImageDraw.Draw(im)
f=ImageFont.truetype(F,24); ft=ImageFont.truetype(F,30)
d.text((10,12),'Papan gambar V1 · GrowWith "Gak kerja di klinik, jadi apa?" (7 orang, pola sama tiap orang)',font=ft,fill='#020202')
for i in range(5):
    p=Image.open(f'{D}p{i+1}.png').convert('RGBA')
    if i!=4:
        base=Image.open(D+['hook.jpg','jawab.jpg','frz_bg.png','lucu.jpg'][i]).convert('RGBA').resize((1080,1920)); base.alpha_composite(p); p=base
    x=10+i*(W+10); im.paste(p.convert('RGB').resize((W,H)),(x,60))
    d.multiline_text((x,H+72),ket[i],font=f,fill='#020202',spacing=6)
im.save('papan-gambar-V1.jpg',quality=88)
