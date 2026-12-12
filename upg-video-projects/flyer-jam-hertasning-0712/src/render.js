const {chromium}=require('playwright');const path=require('path');
const [html,out,w,h]=process.argv.slice(2);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w,height:+h}});
await p.goto('file://'+path.resolve(html));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
const ov=await p.evaluate(()=>[document.body.scrollHeight,document.body.scrollWidth]);console.log('scroll',ov);
await p.screenshot({path:out,type:'png'});await b.close();})();
