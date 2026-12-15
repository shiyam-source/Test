// node render.js -> arr-theater.png (1080x1350 at 2x)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'arr-theater.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  const bottom = await p.evaluate(() => Math.round(document.querySelector('.q').getBoundingClientRect().bottom));
  await (await p.$('#cap')).screenshot({ path: path.join(__dirname, 'arr-theater.png') });
  await b.close(); console.log('content bottom', bottom, 'of 1350');
})();
