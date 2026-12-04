// node render.js [scale] -> slide-01..04.png (2x by default) + carousel.pdf
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const scale = +(process.argv[2] || 2);
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: scale });
  await p.goto('file://' + path.resolve(__dirname, 'slides.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  // report any slide whose content overflows its frame
  const over = await p.evaluate(() => [...document.querySelectorAll('section.slide')].flatMap(s => {
    const r = s.getBoundingClientRect(), f = s.querySelector('.ftr').getBoundingClientRect();
    return [...s.querySelectorAll('*')].filter(e => !e.closest('.ftr') && !e.closest('.stats') && getComputedStyle(e).position !== 'absolute')
      .map(e => e.getBoundingClientRect()).filter(q => q.height && q.bottom > f.top - 8).length ? [s.id] : [];
  }));
  if (over.length) console.log('WARNING content reaches footer on:', over.join(', '));
  const slides = await p.$$('section.slide');
  for (let i = 0; i < slides.length; i++)
    await slides[i].screenshot({ path: path.join(__dirname, `slide-0${i + 1}.png`) });
  await p.pdf({ path: path.join(__dirname, 'carousel.pdf'), width: '1080px', height: '1350px', printBackground: true });
  await b.close(); console.log('rendered', slides.length, 'slides + carousel.pdf');
})();
