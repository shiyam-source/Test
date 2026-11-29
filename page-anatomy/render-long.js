// node render-long.js -> .long/tile-*.png + .long/meta.json (one continuous infographic at 2x), then: python3 make-scroll-video.py
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const dir = __dirname, out = path.join(dir, '.long');
  fs.rmSync(out, { recursive: true, force: true }); fs.mkdirSync(out);
  const logo = fs.readFileSync(path.join(dir, 'logo.svg.txt'), 'utf8');
  let html = fs.readFileSync(path.join(dir, 'panels.html'), 'utf8').split('<!--LOGO-->').join(logo)
    .replace('PAGE TEMPLATE · 01 / 04', 'PAGE TEMPLATE')
    .replace('</head>', `<style>
      body{margin:0}.panel+.panel{margin-top:0}
      .panel:not(#p1) .top{display:none}
      .panel:not(#p4) .ftr{display:none}
      .howto{display:none}
      .panel:not(#p1){padding-top:6px}
      .panel:not(#p1) .ph{margin-top:60px}
    </style></head>`);
  const built = path.join(dir, '.long-built.html'); fs.writeFileSync(built, html);
  const b = await chromium.launch();
  const S = 2, W = 1080;
  const p = await b.newPage({ viewport: { width: W, height: 1350 }, deviceScaleFactor: S });
  await p.goto('file://' + built); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  const H = Math.ceil(await p.evaluate(() => document.documentElement.scrollHeight));
  // section anchors to pause on (CSS px from top)
  const stops = await p.evaluate(() => {
    const y = el => el.getBoundingClientRect().top + window.scrollY;
    const out = [];
    document.querySelectorAll('.maph, .ph, .sec').forEach(e => out.push(Math.round(y(e) - 110)));
    return out;
  });
  const T = 3000; let k = 0;
  for (let top = 0; top < H; top += T, k++) {
    const h = Math.min(T, H - top);
    await p.screenshot({ path: path.join(out, `tile-${String(k).padStart(2, '0')}.png`), clip: { x: 0, y: top, width: W, height: h }, fullPage: true });
  }
  fs.writeFileSync(path.join(out, 'meta.json'), JSON.stringify({ W, H, S, tiles: k, stops }));
  await b.close(); fs.unlinkSync(built);
  console.log('height', H, 'tiles', k, 'stops', stops.join(','));
})();
