import json,os,re,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
title,cfg,out=sys.argv[1],sys.argv[2],sys.argv[3];ts=[float(x) for x in sys.argv[4:]]
c=json.load(open(cfg));subs=c['subs']
def txt(t):
  for a,b,s in subs:
    if a-0.05<=t<=b+0.4:return re.sub('<[^>]+>','',s)
  return ''
w,h=320,569;cols=8;rows=(len(ts)+cols-1)//cols;ch=90
im=Image.new('RGB',(w*cols,60+rows*(h+ch)),'#FBF8F3');d=ImageDraw.Draw(im)
F=lambda n,b=False:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'%('-Bold' if b else ''),n)
d.text((20,16),title,fill='#0F4F4B',font=F(26,True))
fs=sorted(os.listdir('probe'),key=lambda f:float(f[1:-4]))
for i,(t,f) in enumerate(zip(ts,fs)):
  x,y=(i%cols)*w,60+(i//cols)*(h+ch)
  im.paste(Image.open('probe/'+f).resize((w-6,h)),(x+3,y))
  d.text((x+8,y+h+6),'%.1f dtk'%t,fill='#C94A4F',font=F(24,True))
  s=txt(t);d.text((x+8,y+h+38),s[:30],fill='#06332F',font=F(19))
  if len(s)>30:d.text((x+8,y+h+62),s[30:60],fill='#06332F',font=F(19))
im.save(out,quality=88)
