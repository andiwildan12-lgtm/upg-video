// Ambil frame overlay pada detik tertentu: node kerja/shot1.js '[1.5,7.5]'  (server http di kerja/, port 8811)
const {chromium}=require('playwright');
(async()=>{const T=JSON.parse(process.argv[2]);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8811/'+(process.argv[3]||'ov.html'));await p.evaluate(()=>document.fonts.ready);
for(let i=0;i<T.length;i++){await p.evaluate(t=>window.go(t),T[i]);await p.screenshot({path:`kerja/papan_${i}.png`,omitBackground:true});}
await b.close();})();
