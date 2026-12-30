// Render penutup.html per frame (30 fps, 3,8 dtk) ke kerja/cta/fNNN.png
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{fs.mkdirSync('kerja/cta',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+process.cwd()+'/penutup.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(let i=0;i<114;i++){const t=i/30*1000;await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),t);
await p.screenshot({path:`kerja/cta/f${String(i).padStart(3,'0')}.png`});}await b.close()})()
