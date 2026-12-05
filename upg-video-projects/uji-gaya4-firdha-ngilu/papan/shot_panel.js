const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const T={'.js':'text/javascript','.html':'text/html','.woff2':'font/woff2','.png':'image/png','.jpg':'image/jpeg'};
const srv=http.createServer((q,s)=>{const p=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'Content-Type':T[path.extname(p)]||'application/octet-stream'});s.end(d);});}).listen(8772);
(async()=>{const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1080,height:1920}});
for(let i=1;i<=10;i++){await pg.goto(`http://localhost:8772/panel.html?p=${i}`);await pg.waitForFunction('window.DONE');await pg.waitForTimeout(150);await pg.screenshot({path:`../p/p${String(i).padStart(2,'0')}.png`});}
await b.close();srv.close();})();
