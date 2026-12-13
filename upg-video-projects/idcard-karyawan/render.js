// Render HTML kartu -> PNG (ukuran asli) + PDF (ukuran fisik kartu). Dipanggil oleh buat.py.
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));const b=await chromium.launch();
for(const j of jobs){const p=await b.newPage({viewport:{width:j.w,height:j.h}});
 await p.goto('file://'+j.html);await p.evaluate(()=>document.fonts.ready);
 await p.waitForFunction(()=>[...document.images].every(i=>i.complete&&i.naturalWidth>0));
 await p.screenshot({path:j.png});
 const mmW=j.mm[0],mmH=j.mm[1];await p.pdf({path:j.pdf,width:mmW+'mm',height:mmH+'mm',scale:(mmW/25.4*96)/j.w,printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});
 await p.close();console.log('  ',j.png);}
await b.close();})().catch(e=>{console.error(e);process.exit(1)});
