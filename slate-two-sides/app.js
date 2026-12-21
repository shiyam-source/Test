{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const stage=$('#stage'),slab=$('#slab'),dock=$('#dock'),faces={self:$('#face-self'),team:$('#face-team')};
let side='self',p=0,raf=0;

/* ---------- the flip ---------- */
const place=()=>{dock.style.setProperty('--p',p);const up=Math.sin(Math.PI*p);slab.style.transform=`translateZ(${-35-1250*up}px) rotateX(${9*up}deg) rotateY(${-180*p}deg)`;document.body.dataset.side=p<.5?'self':'team'};
const settle=()=>{side=p<.5?'self':'team';p=side==='self'?0:1;dock.style.setProperty('--p',p);stage.classList.remove('turning');slab.style.transform='';for(const k in faces)faces[k].inert=k!==side;$('#t-self').setAttribute('aria-pressed',side==='self');$('#t-team').setAttribute('aria-pressed',side==='team');document.body.dataset.side=side};
const turn=(to,ms=1250)=>{cancelAnimationFrame(raf);const a=p,b=to==='team'?1:0;if(calm||a===b){p=b;return settle()}stage.classList.add('turning');const t0=performance.now();const step=t=>{const k=Math.min(1,(t-t0)/(ms*Math.max(.35,Math.abs(b-a)))),e=k<.5?4*k**3:1-((-2*k+2)**3)/2;p=a+(b-a)*e;place();k<1?raf=requestAnimationFrame(step):settle()};raf=requestAnimationFrame(step)};
const sections={self:['night','desk','quilt','versus','price99'],team:['bridge','build','ready','hours']};
const go=(to,push=true)=>{turn(to);if(push)try{history.replaceState(null,'',to==='team'?'#for-me':'#myself')}catch{}};
const route=()=>{const h=location.hash.slice(1);const to=h==='for-me'||sections.team.includes(h)?'team':'self';if(to!==side)turn(to);const el=h&&document.getElementById(h);if(el&&el.closest('.face'))setTimeout(()=>el.scrollIntoView(),to!==side?1300:0)};
addEventListener('hashchange',route);
$$('.top a').forEach(a=>a.onclick=e=>{e.preventDefault();$(a.getAttribute('href')).scrollIntoView({behavior:calm?'auto':'smooth'})});
$$('[data-flip]').forEach(b=>b.addEventListener('click',()=>{if(!dragged)go(b.dataset.flip)}));
/* grab the toggle and turn the slab by hand */
let grab=null,dragged=false;
dock.addEventListener('pointerdown',e=>{dragged=false;grab={x:e.clientX,p,id:e.pointerId}});
addEventListener('pointermove',e=>{if(!grab||e.pointerId!==grab.id)return;const d=(e.clientX-grab.x)/(dock.clientWidth/2);if(!dragged&&Math.abs(d)<.04)return;if(calm)return;dragged=true;cancelAnimationFrame(raf);stage.classList.add('turning');p=Math.max(0,Math.min(1,grab.p+d));place()});
const drop=()=>{if(grab&&dragged){go(p<.5?'self':'team');setTimeout(()=>dragged=false,30)}grab=null};addEventListener('pointerup',drop);addEventListener('pointercancel',drop);

/* ---------- render loop: only what can be seen ---------- */
const seen={self:true,team:true};
for(const[k,id]of[['self','#night'],['team','#bridge']])new IntersectionObserver(r=>seen[k]=r[0].isIntersecting,{root:faces[k]}).observe($(id));
const hs=[];let warm=0;
const loop=t=>{const both=stage.classList.contains('turning')||warm<3;warm++;
 if(window.Night&&(both||side==='self'&&seen.self))Night.frame(calm?4000:t);
 if((both||side==='team'&&seen.team)){Bridge.frame(calm?t/1000+9:t);hs.forEach((h,i)=>{const[x,y]=Bridge.screen(i);h.style.transform=`translate(${x}px,${y}px)`})}
 if(auto&&side==='self'&&seen.self&&!calm){tm=(tm+(t-lastT)/62000)%1;setTime(tm)}lastT=t;requestAnimationFrame(loop)};
addEventListener('pointermove',e=>{const x=e.clientX/innerWidth*2-1,y=e.clientY/innerHeight*2-1;window.Night?.point(x,y);Bridge.point?.(x,y)});

/* ---------- night clock ---------- */
const LOG=[[0,'You close the laptop. Slate clocks in.'],[.07,'Slate is reading your site, and two rivals.'],[.16,'Three pages are losing clicks. Slate found out why.'],[.3,'Slate is rewriting a page that lost clicks.'],[.45,'Drafting answers to 12 questions buyers ask AI.'],[.58,'Writing 52 outreach notes. None sent yet.'],[.7,'A rival shipped a new page. Slate drafted a better one.'],[.8,'Packing up. Your list is being sorted.'],[.9,'Good morning. Four things need a yes.']];
let tm=.36,auto=true,lastT=0;const moon=$('#moon'),clk=$('#clk'),log=$('#log');
const setTime=v=>{tm=v;const m=Math.round((22*60+v*600)/10)*10%1440,s=String(m/60|0).padStart(2,'0')+':'+String(m%60).padStart(2,'0');if(clk.textContent!==s){clk.textContent=s;moon.setAttribute('aria-valuetext',s)}moon.value=v*1000;const l=LOG.filter(x=>x[0]<=v).at(-1)[1];if(log.textContent!==l)log.textContent=l;$('#night').classList.toggle('dawn',v>.83);window.Night?.set(v)};
moon.addEventListener('input',()=>{auto=false;setTime(Math.min(.999,moon.value/1000))});
{let d=null;const c=$('#night');c.addEventListener('pointerdown',e=>{if(!window.Night||e.target.closest('button,input,a,label'))return;const r=c.getBoundingClientRect(),[x,y]=Night.moonAt();if(Math.hypot(e.clientX-r.left-x,e.clientY-r.top-y)<110){d={x:e.clientX,t:tm};auto=false;c.setPointerCapture(e.pointerId);e.preventDefault()}});c.addEventListener('pointermove',e=>{if(d)setTime(Math.max(0,Math.min(.999,d.t+(e.clientX-d.x)/(c.clientWidth*.5))))});for(const k of['pointerup','pointercancel'])c.addEventListener(k,()=>d=null)}
setTime(tm);

/* ---------- morning cards ---------- */
const CARDS=[
['3 pages, rewritten','They lost the most clicks this month. New versions are in your voice and staged in Webflow.','#1f2fe6','<g><rect x="60" y="34" width="90" height="118" rx="10" fill="#ff8fc4" transform="rotate(-9 105 93)"/><rect x="115" y="26" width="96" height="126" rx="10" fill="#fff6e9"/><path d="M130 50h64M130 68h64M130 86h44" stroke="#0a0f4f" stroke-width="8" stroke-linecap="round"/><path d="M176 128l16 14 34-38" fill="none" stroke="#ff6a13" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></g>'],
['12 answers for AI search','Buyers asked, AI answered, and you were not in it. These pages go after the gap.','#ff8fc4','<g><rect x="40" y="30" width="150" height="62" rx="28" fill="#0a0f4f"/><path d="M70 90v26l30-26z" fill="#0a0f4f"/><path d="M68 54h92M68 70h60" stroke="#fff" stroke-width="7" stroke-linecap="round"/><rect x="118" y="92" width="128" height="56" rx="26" fill="#ff6a13"/><path d="M142 120h78" stroke="#1a0b00" stroke-width="9" stroke-linecap="round"/></g>'],
['52 notes to real people','Researched one by one. Not one has been sent, because you have not said so.','#ffb03a','<g fill="#fff6e9" stroke="#0a0f4f" stroke-width="6" stroke-linejoin="round"><g transform="rotate(-8 100 90)"><rect x="42" y="52" width="122" height="80" rx="10"/><path d="M42 58l61 42 61-42" fill="none"/></g><g transform="rotate(7 190 100)"><rect x="122" y="66" width="122" height="80" rx="10"/><path d="M122 72l61 42 61-42" fill="none"/></g></g>'],
['An answer to your rival','They launched a comparison page on Tuesday. Here is yours, and it is fairer.','#7fd0ff','<g stroke="#0a0f4f" stroke-width="6"><rect x="44" y="60" width="84" height="92" rx="10" fill="#c5cbe0"/><rect x="146" y="28" width="98" height="124" rx="10" fill="#fff6e9"/></g><path d="M62 84h48M62 102h32M166 56h58M166 76h58M166 96h36" stroke="#0a0f4f" stroke-width="7" stroke-linecap="round"/><circle cx="222" cy="130" r="22" fill="#ff6a13"/>']];
const pile=$('#pile');let yes=0,back=0,cards=[];
const stack=()=>cards.forEach((c,i)=>{c.style.transform=`translate3d(${i*7}px,${i*13}px,${-i*70}px) rotate(${[0,3,-3,5][i]}deg)`;c.style.zIndex=9-i;c.inert=i>0});
const deal=()=>{yes=back=0;pile.innerHTML=CARDS.map(([h,t,c,s])=>`<article class="card"><div class="pic" style="background:${c}"><svg viewBox="0 0 290 180" aria-hidden="true">${s}</svg></div><h3>${h}</h3><p>${t}</p></article>`).join('');cards=[...pile.children];stack();cards.forEach(bind);$('#tally').textContent='4 things on your desk.';$('#yes').disabled=$('#no').disabled=false};
const fling=ok=>{const c=cards.shift();if(!c)return;ok?yes++:back++;c.dataset.v=ok?'Yes':'Not yet';c.style.setProperty('--o',1);c.style.transform=`translate(${ok?130:-130}%,-40px) rotate(${ok?28:-28}deg)`;c.style.opacity=0;setTimeout(()=>c.remove(),450);stack();
 $('#tally').textContent=cards.length?`${yes} shipped, ${back} sent back, ${cards.length} to go.`:`${yes} shipped, ${back} sent back. That was the whole job.`;
 if(!cards.length){$('#yes').disabled=$('#no').disabled=true;const d=document.createElement('div');d.className='alldone';d.innerHTML='<h3>Go have breakfast.</h3><button class="btn cta" id="more">Deal the cards again</button>';pile.append(d);d.querySelector('button').onclick=deal}};
const bind=c=>{let x0=null,dx=0;c.onpointerdown=e=>{x0=e.clientX;dx=0;c.setPointerCapture(e.pointerId);c.classList.add('drag')};c.onpointermove=e=>{if(x0===null)return;dx=e.clientX-x0;c.style.transform=`translateX(${dx}px) rotate(${dx/14}deg)`;c.dataset.v=dx>0?'Yes':'Not yet';c.style.setProperty('--o',Math.min(1,Math.abs(dx)/110))};c.onpointerup=c.onpointercancel=e=>{if(x0===null)return;x0=null;c.classList.remove('drag');c.offsetWidth;if(Math.abs(dx)>100&&e.type==='pointerup')fling(dx>0);else{c.style.setProperty('--o',0);stack()}}};
deal();$('#yes').onclick=()=>fling(true);$('#no').onclick=()=>fling(false);

/* ---------- quilt ---------- */
const I=d=>`<svg viewBox="0 0 80 80" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${d}</svg>`;
$('#patches').innerHTML=[
['AI search','Gets you named when buyers ask ChatGPT, Gemini or Perplexity.','#1f2fe6','#fff6e9','<path d="M12 16h56v36H40L26 66V52H12z"/><path d="M28 34h24"/>'],
['SEO and content','Finds pages that are slipping and rewrites them before you notice.','#ffb03a','#0a0f4f','<path d="M20 10h30l12 12v48H20z"/><path d="M32 36h18M32 52h18"/>'],
['Offsite','Finds the threads and sites your buyers already trust.','#fff6e9','#0a0f4f','<circle cx="22" cy="58" r="10"/><circle cx="58" cy="22" r="10"/><path d="M30 50l20-20"/>'],
['Outreach','Writes to the right people, one at a time, and waits for your yes.','#ff4f6d','#22020a','<path d="M10 38L70 12 52 68 38 46z"/><path d="M38 46L70 12"/>'],
['Creators','Ranks people by who really reads them, then briefs the best few.','#7fd0ff','#0a0f4f','<circle cx="40" cy="26" r="14"/><path d="M14 68c4-16 14-22 26-22s22 6 26 22"/>'],
['Competitors','Spots what rivals publish and has your answer drafted.','#0a0f4f','#ffd9ec','<circle cx="24" cy="46" r="13"/><circle cx="56" cy="46" r="13"/><path d="M18 34l6-16M62 34l-6-16M37 44h6"/>'],
['Reporting','Tells you what moved, why, and what it is doing next.','#ff6a13','#1a0b00','<path d="M14 66V46M32 66V32M50 66V40M68 66V14"/>'],
['Your job','Sleep. Then say yes or no.','#ffffff','#0a0f4f','<path d="M56 48A26 26 0 1 1 32 14a21 21 0 0 0 24 34z"/>']
].map(([h,t,b,c,s])=>`<article style="--b:${b};--c:${c}">${I(s)}<h3>${h}</h3><p>${t}</p></article>`).join('');

/* ---------- bridge handles ---------- */
const MON=['Today','Month 2','Month 4','Month 6','Month 9','Month 12'],box=$('#handles');
MON.forEach((m,i)=>{const b=document.createElement('button');b.type='button';b.setAttribute('role','slider');b.setAttribute('aria-label','Outcome at '+m.toLowerCase());b.setAttribute('aria-orientation','vertical');b.setAttribute('aria-valuemin',0);b.setAttribute('aria-valuemax',100);box.append(b);hs.push(b);let on=false;
 b.onpointerdown=e=>{on=true;b.setPointerCapture(e.pointerId);e.preventDefault();b.focus({focusVisible:false})};b.onpointermove=e=>{if(on)Bridge.pull(i,e.clientY-$('#bridge').getBoundingClientRect().top)};b.onpointerup=b.onpointercancel=()=>on=false;
 b.onkeydown=e=>{const d={ArrowUp:.35,ArrowRight:.35,ArrowDown:-.35,ArrowLeft:-.35}[e.key];if(d){e.preventDefault();Bridge.set(i,Bridge.hts[i]+d)}}});
const count=()=>{const h=Bridge.hts,avg=h.reduce((a,b)=>a+b)/h.length,rise=Math.max(...h.slice(1).map((v,i)=>Math.max(0,v-h[i])));$('#n-a').textContent=2+Math.round(avg*1.6);$('#n-w').textContent=4+Math.round(avg*2.6);$('#n-c').textContent=3+Math.round(avg+rise*1.5);$('#n-h').textContent=2*Math.round((8+avg*9+rise*8)/2);hs.forEach((b,i)=>b.setAttribute('aria-valuenow',Math.round(h[i]/6.4*100)));
 $('#loadhint').textContent=rise>3.4?'That is a steep climb. More of our people go under it.':avg<.6?'A flat line needs very little. You can ask for more.':h.at(-1)<h[0]?'You drew it going down. We would talk you out of that.':'Pull any point on the line. The structure under it changes to carry the load.'};
Bridge.on(count);count();if(Bridge.off)box.hidden=true;

/* ---------- commission an agent ---------- */
const OPT={
 when:{'a deal goes quiet':['Trigger','CRM shows no activity for 10 days'],'a rival changes pricing':['Trigger','Watches rival sites every night'],'a page loses traffic':['Trigger','Search data drops below its normal range'],'a customer leaves a review':['Trigger','New review on G2 or your store']},
 read:{'our sales calls':['Reads','Transcripts, through your call recorder'],'our product docs':['Reads','Your docs and changelog, kept in sync'],'our data warehouse':['Reads','Approved tables, read-only'],'what AI says about us':['Reads','Answers from the main AI engines']},
 make:{'a battlecard':['Makes','A one-page battlecard in your template'],'a new landing page':['Makes','A page built from your own components'],'a follow-up email':['Makes','A draft in the account owner’s voice'],'a plan for the week':['Makes','Three actions, ranked by likely effect']},
 ask:{'the account owner':['Asks','One yes from the owner, in Slack'],'our brand team':['Asks','Brand review, with changes marked'],'our legal team':['Asks','Legal sign-off, with a full history']},
 to:{'Slack':['Delivers','Posted to your channel'],'HubSpot':['Delivers','Written to the right record'],'Webflow':['Delivers','Staged first, live after approval'],'our own API':['Delivers','Sent to an endpoint we build with you']}};
const pick=k=>`<select id="ag-${k}" aria-label="${k}">${Object.keys(OPT[k]).map(o=>`<option>${o}</option>`).join('')}</select>`;
$('#sentence').innerHTML=`“When <span class="nb">${pick('when')},</span> read <span class="nb">${pick('read')},</span> make <span class="nb">${pick('make')},</span> check with ${pick('ask')} and send it to <span class="nb">${pick('to')}.”</span>`;
const spec=ch=>{$('#spec').innerHTML=Object.keys(OPT).map(k=>{const[b,t]=OPT[k][$('#ag-'+k).value];return`<li class="${k===ch?'new':''}"><b>${b}</b><span>${t}</span></li>`}).join('');$('#specfoot').textContent='An example of a spec we would agree with you. It runs on Slate, and a person on our side answers for it.'};
$('#sentence').onchange=e=>spec(e.target.id.slice(3));spec('when');

/* ---------- hours ---------- */
const HR=[['think','Thinking hours','Strategists choose what to go after, and what to ignore.','#fff'],['build','Building hours','Engineers build agents, workflows and API connections.','#10120b'],['run','Running hours','Operators check the work, ship it and report on it.','#8fb31a']];
const PRE={lean:[[8,12,16],'You have a product, a few people and no marketing engine. Most hours go into getting one running.'],ai:[[12,44,18],'You already think in agents. Most hours go into building and connecting, and your team extends it.'],ent:[[40,60,64],'You have brand, legal and many teams. Hours are spread evenly, with more people running it day to day.']};
$('#stacks').innerHTML=HR.map(([k,h,t,c])=>`<div class="stk" style="--f:${c}"><div class="iso ${k==='build'?'dark':''}" id="iso-${k}"></div><label for="hr-${k}"><output id="o-${k}"></output>${h}</label><p>${t}</p><input type="range" id="hr-${k}" min="4" max="80" step="4"></div>`).join('');
HR.forEach(([k])=>$('#iso-'+k).innerHTML=Array(20).fill('<i></i>').join(''));
const mix=()=>HR.forEach(([k])=>{const v=+$('#hr-'+k).value;$('#o-'+k).textContent=v;[...$('#iso-'+k).children].forEach((b,i)=>{const on=i<v/4;b.style.opacity=on?1:0;b.style.zIndex=i;b.style.bottom=on?i*4.55+'%':'110%'})});
let kind='ai';const preset=k=>{kind=k;HR.forEach(([h],i)=>$('#hr-'+h).value=PRE[k][0][i]);$('#why').textContent=PRE[k][1]+' This is an example monthly mix, and each block is 4 hours.';$$('[data-pre]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.pre===k));mix()};
$$('[data-pre]').forEach(b=>b.onclick=()=>preset(b.dataset.pre));$('#stacks').oninput=mix;preset('ai');

/* ---------- signup flow ---------- */
const su=$('#signup'),de=$('#demo');let step=0;
const GO=['Get named in AI answers','Win back lost traffic','Publish without hiring','Beat one specific rival'];
$('#su-goals').innerHTML=GO.map((g,i)=>`<label><input type="radio" name="goal" id="su-g${i}" value="${g}"${i?'':' checked'}>${g}</label>`).join('');
$('#ticks').innerHTML=[...Array(12)].map((_,i)=>`<line y1="-80" y2="-74" transform="rotate(${i*30})"/>`).join('');
const wake=()=>{const m=+$('#su-wake').value,h=m/60|0,s=`${h}:${String(m%60).padStart(2,'0')} am`;$('#wakeout').textContent=s;$('#su-wake').setAttribute('aria-valuetext',s);$('#hh').setAttribute('transform',`rotate(${m/2})`);$('#mh').setAttribute('transform',`rotate(${m%60*6})`);return s};$('#su-wake').oninput=wake;wake();
const clean=v=>v.trim().replace(/^https?:\/\//i,'').replace(/^www\./i,'').replace(/\/.*$/,''),isSite=v=>/^[a-z0-9-]+(\.[a-z0-9-]+)+$/i.test(clean(v)),isMail=v=>/^\S+@\S+\.\S+$/.test(v.trim());
const show=n=>{step=n;$$('#suform fieldset').forEach((f,i)=>f.classList.toggle('on',i===n));$$('.dots i').forEach((d,i)=>d.classList.toggle('on',i===n));$('#su-back').style.visibility=n?'visible':'hidden';$('#su-next').textContent=n===2?'Set the alarm':'Next';$('#su-err').textContent='';su.classList.toggle('done',n===3)};
$('#suform').onsubmit=e=>{e.preventDefault();const er=t=>$('#su-err').textContent=t;
 if(step===0&&!isSite($('#su-site').value)){er('Add your website, like yourcompany.com.');return $('#su-site').focus()}
 if(step===2){if(!isMail($('#su-mail').value)){er('Add an email so the list has somewhere to go.');return $('#su-mail').focus()}
  const goal=$('#suform [name=goal]:checked').value.replace(/^./,c=>c.toLowerCase());$('#su-sum').textContent=`Slate starts on ${clean($('#su-site').value)} tonight. The first job is to ${goal}. At ${wake()} your list will be waiting, and nothing goes live until you say yes. Your 14 free days start now, then it is $99 a month.`}
 if(step<3)show(step+1)};
$('#su-back').onclick=()=>show(Math.max(0,step-1));
$('#heroform').onsubmit=e=>{e.preventDefault();$('#su-site').value=$('#site1').value;show(0);su.showModal();if(isSite($('#site1').value))$('#su-r1').focus()};

/* ---------- demo flow ---------- */
let slot='';{const d=new Date(),o=[];while(o.length<4){d.setDate(d.getDate()+1);if(d.getDay()%6)o.push([d.toLocaleDateString('en',{weekday:'short',month:'short',day:'numeric'}),['10:00 am','2:00 pm','11:30 am','4:00 pm'][o.length]])}
$('#slots').innerHTML=o.map(([a,b])=>`<button type="button" aria-pressed="false" data-slot="${a} at ${b}">${a}<br>${b}</button>`).join('');$('#slots').onclick=e=>{const b=e.target.closest('button');if(!b)return;slot=b.dataset.slot;$$('#slots button').forEach(x=>x.setAttribute('aria-pressed',x===b))}}
{const c=$('#pad'),x=c.getContext('2d');x.lineWidth=6;x.lineCap=x.lineJoin='round';let on=false;const at=e=>{const r=c.getBoundingClientRect();return[(e.clientX-r.left)*c.width/r.width,(e.clientY-r.top)*c.height/r.height]};c.onpointerdown=e=>{on=true;c.setPointerCapture(e.pointerId);x.beginPath();x.moveTo(...at(e))};c.onpointermove=e=>{if(on){x.lineTo(...at(e));x.stroke()}};c.onpointerup=c.onpointercancel=()=>on=false}
$('#deform').onsubmit=e=>{e.preventDefault();const er=t=>$('#de-err').textContent=t,co=$('#de-co'),ml=$('#de-mail');if(!co.value.trim()){er('Add your company name.');return co.focus()}if(!isMail(ml.value)){er('Add a work email for the invite.');return ml.focus()}if(!slot)return er('Pick a time that suits you.');er('');
 const s=$('#stamp');s.innerHTML='<b>Ours to carry now</b><span></span>';s.lastChild.textContent=`${slot}. We come to the call having read ${co.value.trim()}’s site, with a first drawing of the agents, workflows and hours it would take.`;$('#deform').classList.add('signed');s.scrollIntoView({block:'nearest'})};
$$('[data-open]').forEach(b=>b.onclick=()=>{if(b.dataset.open==='signup'){show(0);su.showModal()}else{$('#deform').classList.remove('signed');if(b.id==='mixcta')$('#de-size').value=kind;de.showModal()}});
$$('[data-close]').forEach(b=>b.onclick=()=>b.closest('dialog').close());
for(const d of[su,de])d.addEventListener('click',e=>{if(e.target===d)d.close()});

/* ---------- keep state when a new version loads ---------- */
const keep=['site1','su-site','su-r1','su-r2','su-wake','su-mail','de-goal','de-co','de-size','de-by','de-mail'],hot=window.claude?.hot;
hot?.snapshot?.(()=>({side,step,su:su.open,de:de.open,f:keep.map(i=>$('#'+i).value)}));
const start=d=>{if(d?.f){keep.forEach((i,n)=>{if(d.f[n]!=null)$('#'+i).value=d.f[n]});wake();show(Math.min(2,d.step|0));if(d.side==='team')p=1;settle();if(d.su)su.showModal();if(d.de)de.showModal()}else{const h=location.hash.slice(1);if(h==='for-me'||sections.team.includes(h))p=1;settle();if(document.getElementById(h)?.closest('.face'))document.getElementById(h).scrollIntoView()}requestAnimationFrame(loop)};
show(0);hot?.ready?hot.ready(start):start(hot?.data);
}
