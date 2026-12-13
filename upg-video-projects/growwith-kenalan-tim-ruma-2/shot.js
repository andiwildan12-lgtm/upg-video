// Render frame animasi (anim.html): freeze 12 orang x 48 frame, judul 66 frame (transparan), penutup 90 frame. Pakai: node shot.js <port>
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(`http://localhost:${process.argv[2]}/anim.html`);await p.evaluate(()=>document.fonts.ready);
const go=async(js,f,omit)=>{await p.evaluate(js);await p.evaluate(()=>Promise.all([...document.images].map(i=>i.complete?1:new Promise(r=>i.onload=r))));await p.screenshot({path:f,omitBackground:omit});};
for(const d of ['frz','ttl','end','lg']) fs.mkdirSync(d,{recursive:true});
const P=[2,3,4,5,6,7,8,9,10,1,11,12]; // urutan V4: indeks stiker per posisi
for(let pos=1;pos<=12;pos++) for(let k=0;k<48;k++) await go(`frz(${P[pos-1]},${k/30},${pos})`,`frz/${pos}_${String(k).padStart(2,'0')}.png`,false);
for(let k=0;k<66;k++) await go(`ttl(${k/30})`,`ttl/${String(k).padStart(2,'0')}.png`,true);
for(let k=0;k<90;k++) await go(`end(${k/30})`,`end/${String(k).padStart(2,'0')}.png`,false);
for(let k=0;k<84;k++) await go(`lg(${k/30})`,`lg/${String(k).padStart(2,'0')}.png`,false);
console.log('ok');await b.close();})();
