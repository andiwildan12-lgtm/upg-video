// usage: node v12/grabseq.js <name> <tStartOld> <tEndOld> <nFrames> x y w h
const {chromium}=require('playwright');const fs=require('fs');
const [name,a,b2,n,x,y,w,h]=process.argv.slice(2);const cfg=JSON.parse(fs.readFileSync('cfg.json'));
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('http://localhost:8776/scaling.html');await p.waitForFunction('window.ready===true',null,{timeout:90000});await p.evaluate(c=>window.setup(c),cfg);
fs.mkdirSync('v12/'+name,{recursive:true});
for(let i=0;i<+n;i++){const t=+a+(+b2-+a)*i/Math.max(1,+n-1);
 await p.evaluate(t=>{window.render(t);for(const id of ['sub','lbl','tg1','tg2','fpill','hook','num','mL','pas','cta','fol'])(document.getElementById(id)||{style:{}}).style.visibility='hidden';document.querySelectorAll('#micro > div').forEach(d=>d.style.visibility='hidden');document.querySelector('canvas').style.filter='none';document.getElementById('fade').style.opacity=0;},t);
 await p.screenshot({path:`v12/${name}/${String(i).padStart(3,'0')}.jpg`,type:'jpeg',quality:88,clip:{x:+x,y:+y,width:+w,height:+h}});}
await b.close();console.log(name,'ok');})();
