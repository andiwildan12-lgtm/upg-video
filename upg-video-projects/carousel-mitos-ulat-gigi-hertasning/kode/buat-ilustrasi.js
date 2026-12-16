// Render ilustrasi 2.5D ke aset/ilus-<v>.png (latar transparan, dipangkas rapat).
// Jalankan dari folder proyek: node kode/buat-ilustrasi.js
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1400,height:1500}});
for(const v of ['sehat','plak','asam','lubang','ulat','sikat','periksa']){
 await p.goto('file://'+path.resolve(__dirname,'ilustrasi.html')+'?v='+v);await p.waitForFunction('window.DONE');
 const box=await p.evaluate(()=>{const c=document.getElementById('c'),d=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
  let x0=c.width,y0=c.height,x1=0,y1=0;for(let y=0;y<c.height;y++)for(let x=0;x<c.width;x++)if(d[(y*c.width+x)*4+3]>8){if(x<x0)x0=x;if(x>x1)x1=x;if(y<y0)y0=y;if(y>y1)y1=y;}
  return {x:x0,y:y0,width:x1-x0+1,height:y1-y0+1};});
 await p.screenshot({path:path.resolve(__dirname,'../aset/ilus-'+v+'.png'),clip:box,omitBackground:true});console.log(v,box.width,box.height);}
await b.close();})();
