// Screenshots every HTML page in build/html into assets/ at 2x. Usage: node shoot.js [format ...]
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const ROOT = path.resolve(__dirname, '..');
const HTML = path.join(ROOT, 'build', 'html'), OUT = path.join(ROOT, 'assets');
const SEL = { f1: '.page', f6: '.page', f2: '.page', f3: '.hero, .sheet', f7: '.shot' };
(async () => {
  const only = process.argv.slice(2);
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ deviceScaleFactor: 2, viewport: { width: 1700, height: 1000 } });
  const page = await ctx.newPage();
  for (const fmt of fs.readdirSync(HTML).sort()) {
    if (only.length && !only.includes(fmt)) continue;
    const od = path.join(OUT, fmt); fs.mkdirSync(od, { recursive: true });
    for (const f of fs.readdirSync(path.join(HTML, fmt)).filter(x => x.endsWith('.html')).sort()) {
      const slug = f.replace(/\.html$/, '');
      await page.goto('file://' + path.join(HTML, fmt, f));
      await page.waitForSelector('body[data-ready="1"]', { timeout: 20000 });
      const els = await page.$$(SEL[fmt]);
      for (let i = 0; i < els.length; i++) {
        // f7 is a photo-like page screenshot: JPEG keeps it ~5x smaller than PNG at the same look
        const ext = fmt === 'f7' ? 'jpg' : 'png';
        const name = els.length > 1 ? `${slug}-${i + 1}.${ext}` : `${slug}.${ext}`;
        await els[i].screenshot(ext === 'jpg' ? { path: path.join(od, name), type: 'jpeg', quality: 92 } : { path: path.join(od, name) });
      }
      console.log(fmt, slug, els.length);
    }
  }
  await browser.close();
})();
