// Render semua frame overlay: node kerja/shotall.js <halaman> <jumlah frame> <folder keluar>  (server http di kerja/, port 8811)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [pg,N,od]=[process.argv[2],+process.argv[3],process.argv[4]];fs.mkdirSync(od,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8811/'+pg);await p.evaluate(()=>document.fonts.ready);
for(let k=0;k<N;k++){await p.evaluate(t=>window.go(t),k/30);await p.screenshot({path:`${od}/${String(k).padStart(4,'0')}.png`,omitBackground:true});}
await b.close();console.log('ok',N);})();
