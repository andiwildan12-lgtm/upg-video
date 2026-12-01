// node render_ov.js <outdir> [t1,t2,...]  -> PNG transparan per frame (30 fps) atau hanya probe
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const T={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2','.png':'image/png','.jpg':'image/jpeg','.json':'application/json'};
const dir=__dirname, out=process.argv[2], probe=process.argv[3];
const TL=JSON.parse(fs.readFileSync(path.join(dir,process.env.TLF||'tl.json')));
const srv=http.createServer((q,s)=>{const p=path.join(dir,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'Content-Type':T[path.extname(p)]||'application/octet-stream'});s.end(d);});}).listen(8773);
(async()=>{fs.mkdirSync(out,{recursive:true});const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
await pg.addInitScript(`window.TL=${JSON.stringify(TL)}`);await pg.goto('http://localhost:8773/ov.html');await pg.waitForFunction('window.READY');
const times=probe?probe.split(',').map(Number):[...Array(Math.round(TL.dur*30)).keys()].map(i=>i/30);
for(let i=0;i<times.length;i++){await pg.evaluate(t=>setT(t),times[i]);await pg.evaluate(()=>Promise.all([...document.images].map(im=>im.complete&&im.naturalWidth?0:new Promise(res=>{im.onload=im.onerror=res;}))));await pg.screenshot({path:path.join(out,probe?`p_${times[i].toFixed(2)}.png`:`${String(i).padStart(5,'0')}.png`),omitBackground:true});}
await b.close();srv.close();})();
