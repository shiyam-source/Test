import {createRequire} from 'node:module'; const require=createRequire(import.meta.url); const { chromium } = require('playwright');
const [,,pageName,times,W='1280',H='720',SS='1.5']=process.argv;
const browser=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const page=await browser.newPage({viewport:{width:+W,height:+H}});
page.on('console',m=>{if(m.type()==='error'||m.type()==='warning')console.error('[page]',m.text().slice(0,400));});
page.on('pageerror',e=>console.error('[pageerror]',e.message));
await page.goto(`http://127.0.0.1:8765/${pageName}${pageName.includes('?')?'&':'?'}w=${W}&h=${H}&ss=${SS}`);
await page.waitForFunction(()=>window.ready===true,null,{timeout:120000});
for(const t of times.split(',').map(Number)){const s=Date.now();await page.evaluate(t=>window.seek(t),t);await page.screenshot({path:`probe_${pageName.replace('.html','')}_${t}.png`});console.log(t,Date.now()-s,'ms');}
await browser.close();
