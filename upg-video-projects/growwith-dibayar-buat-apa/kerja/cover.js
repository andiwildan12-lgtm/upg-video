// node kerja/cover.js <out.png>  (server http di kerja/, port 8811)
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8811/cover.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>i.onload=r))));
await p.screenshot({path:process.argv[2]});await b.close();})();
