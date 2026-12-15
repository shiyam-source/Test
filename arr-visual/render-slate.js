// node render-slate.js -> arr-theater-slate.png (1080x1350 at 2x, Slate design system)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const logo = fs.readFileSync(path.join(__dirname, 'logo.svg.txt'), 'utf8');
  const built = path.join(__dirname, '.slate-built.html');
  fs.writeFileSync(built, fs.readFileSync(path.join(__dirname, 'arr-theater-slate.html'), 'utf8').replace('<!--LOGO-->', logo));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + built); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const gap = await p.evaluate(() => Math.round(document.querySelector('.ftr').getBoundingClientRect().top - document.querySelector('.bt').getBoundingClientRect().bottom));
  await (await p.$('#cap')).screenshot({ path: path.join(__dirname, 'arr-theater-slate.png') });
  await b.close(); fs.unlinkSync(built); console.log('gap above footer', gap);
})();
