import {createRequire} from 'node:module'; const require=createRequire(import.meta.url); const { chromium } = require('playwright');
const items=[
 ['lt_dana','lt','Dana Reyes','Chief Marketing Officer'],['lt_priya','lt','Priya Nair','Content Marketer'],['lt_tom','lt','Tom Becker','Demand Gen Manager'],
 ['sub_dana1','sub','“We just needed one marketer.”'],['sub_dana2','sub','“Just… one.”'],
 ['sub_priya1','sub','“He doesn\'t drink coffee. I offered.”'],['sub_priya2','sub','“He just… stared.”'],
 ['sub_tom1','sub','“He came to the party.”'],['sub_tom2','sub','“Technically.”'],['sub_tom3','sub','“He refreshed 400 pages.”'],
 ['cap_party','cap','FRIDAY, <span>9:15 PM</span>'],
];
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1920,height:1080}});
await p.goto('http://127.0.0.1:8765/ov.html'); await p.waitForFunction(()=>window.ready===true);
for(const [n,k,a,c] of items){await p.evaluate(([k,a,c])=>window.make(k,a,c),[k,a,c]);await p.screenshot({path:`ov/${n}.png`,omitBackground:true});}
await b.close(); console.log('overlays done');
