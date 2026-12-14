// node render.js -> cofounder-map.png (1080x1350 at 2x, for LinkedIn and X)
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'cofounder-map.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const over = await p.evaluate(() => { const s = document.querySelector('.bt').getBoundingClientRect(); const f = document.querySelector('.ftr').getBoundingClientRect(); return Math.round(s.bottom - f.top); });
  await (await p.$('#cap')).screenshot({ path: path.join(__dirname, 'cofounder-map.png') });
  await b.close(); console.log('overlap px (want < -10):', over);
})();
