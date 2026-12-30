import json,subprocess,urllib.parse,os
from PIL import Image
from data import KLIP
os.makedirs('kerja/papan',exist_ok=True)
js=["const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});"]
for k in KLIP:
    for mode in ('s','p'):
        q=dict(bg=f'kerja/fr/{k["f"]}.png',n=k['n'],r=k['r'])
        if mode=='s': q['s']=k['subs'][0][2]
        else: q['p']=k['punch']
        h=urllib.parse.quote(json.dumps(q))
        js.append(f"await p.goto('file://'+process.cwd()+'/overlay.html?{k['f']}{mode}#{h}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);await p.screenshot({{path:'kerja/papan/{k['f']}{mode}.png'}});")
js.append("await b.close()})()")
open('kerja/papan/s.js','w').write(''.join(js)); subprocess.run(['node','kerja/papan/s.js'],check=True)
W,H=216,384; c=Image.new('RGB',(9*W+80,2*H+30),'#F3F4F7')
for i,k in enumerate(KLIP):
    for j,m in enumerate('sp'): c.paste(Image.open(f'kerja/papan/{k["f"]}{m}.png').convert('RGB').resize((W,H)),(10+i*(W+7),10+j*(H+10)))
c.save('papan-gambar-V1.jpg',quality=88)
