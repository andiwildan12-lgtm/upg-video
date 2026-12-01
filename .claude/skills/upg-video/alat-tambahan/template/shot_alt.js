const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.join(__dirname,'alt_text.html'));await p.waitForFunction('window.READY');
for(const id of ['A','B','C']){await p.evaluate(i=>show(i),id);await p.screenshot({path:path.join(__dirname,'../work/alt/txt_'+id+'.png'),omitBackground:true});}await b.close();})();
