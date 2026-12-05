// Render HTML desain -> PNG (Playwright). node render.js
const {chromium} = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const files = [['feed1-tebak',1350],['feed2-tim',1350],['feed3-fakta',1350],['story-tim',1920]];
  for (const [f,h] of files) { const p = await b.newPage({viewport:{width:1080,height:h}});
    await p.goto('file://'+path.resolve(f+'.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    await p.screenshot({path:`out/${f}.png`}); await p.close(); }
  await b.close(); console.log('ok');
})();
