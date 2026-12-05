const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const srv=http.createServer((q,s)=>{const p=path.join(__dirname,decodeURIComponent(q.url.split('?')[0]));fs.readFile(p,(e,d)=>{if(e){s.writeHead(404);return s.end();}s.writeHead(200,{'Content-Type':p.endsWith('.js')?'text/javascript':p.endsWith('.html')?'text/html':p.endsWith('.woff2')?'font/woff2':p.endsWith('.png')?'image/png':p.endsWith('.jpg')?'image/jpeg':'application/octet-stream'});s.end(d);});}).listen(8771);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const v of ['vital','mati','ngilu','lapisan']){const p=await b.newPage({viewport:{width:900,height:1100}});await p.goto(`http://localhost:8771/tooth.html?v=${v}`);await p.waitForFunction('window.DONE',{timeout:20000});await p.screenshot({path:`tooth_${v}.png`,omitBackground:true});await p.close();}
await b.close();srv.close();})();
