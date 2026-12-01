// Usage: node render.mjs <page.html> <outDir> [fps] [w] [h] [ss] [start] [end]
import {createRequire} from 'node:module'; const require=createRequire(import.meta.url); const { chromium } = require('playwright');
import fs from 'node:fs';
const [,, pageName, outDir, fpsS='30', wS='1920', hS='1080', ssS='1.5', startS, endS] = process.argv;
const fps=+fpsS, W=+wS, H=+hS, SS=+ssS;
fs.mkdirSync(outDir,{recursive:true});
const browser=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const page=await browser.newPage({viewport:{width:W,height:H},deviceScaleFactor:1});
page.on('console',m=>{if(m.type()==='error')console.error('[page]',m.text());});
page.on('pageerror',e=>console.error('[pageerror]',e.message));
await page.goto(`http://127.0.0.1:8765/${pageName}${pageName.includes('?')?'&':'?'}w=${W}&h=${H}&ss=${SS}`);
await page.waitForFunction(()=>window.ready===true,null,{timeout:120000});
const dur=await page.evaluate(()=>window.DUR);
const start=startS?+startS:0, end=endS?+endS:dur;
const n0=Math.round(start*fps), n1=Math.round(end*fps);
const t0=Date.now();
for(let f=n0;f<n1;f++){
  await page.evaluate(t=>window.seek(t), f/fps);
  await page.screenshot({path:`${outDir}/f_${String(f).padStart(5,'0')}.png`});
  if((f-n0)%30===0) console.log(`frame ${f}/${n1} ${((Date.now()-t0)/(f-n0+1)).toFixed(0)}ms/frame`);
}
await browser.close();
console.log('done', ((Date.now()-t0)/1000).toFixed(1)+'s');
