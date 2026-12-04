#!/usr/bin/env python3
"""Builds the shareable playbook page: x-playbook/site/index.html + site/img (JPEG previews of every asset).
Reads build/posts.json (from make_posts.py) and SOURCES.md."""
import html, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.path.join(ROOT, "site")
sys.path.insert(0, os.path.join(ROOT, "content"))
import config as C  # noqa: E402
from build_html import LOGO_SVG  # noqa: E402

FIX = {"x": "X", "ai": "AI", "b2b": "B2B", "chatgpt": "ChatGPT", "dec": "Dec", "cmo": "CMO", "1b": "$1B", "5k": "$5K",
       "hubspot": "HubSpot", "jotform": "Jotform", "merge": "Merge", "mintlify": "Mintlify", "evil": "Evil", "martians": "Martians",
       "tony": "Tony", "chan": "Chan", "miguel": "Miguel", "duck": "duck", "eric": "Eric", "siu": "Siu", "slate": "Slate",
       "google": "Google", "openai": "OpenAI", "meta": "Meta", "muse": "Muse", "salesforce": "Salesforce", "rankscope": "RankScope",
       "loop": "Loop", "moonshot": "Moonshot", "grok": "Grok", "linkedin": "LinkedIn", "stream": "Stream", "search": "Search",
       "console": "Console", "docs": "docs", "citation": "Citation", "lab": "Lab", "mode": "Mode"}


def short(p):
    if p["fmt"] == "F4":
        w = p["title"].split()
        return " ".join(w[:5]) + ("…" if len(w) > 5 else "")
    words = p["slug"].split("-")[2:]
    s = " ".join(FIX.get(w, w) for w in words)
    return s[0].upper() + s[1:]


def previews(posts):
    from PIL import Image
    os.makedirs(os.path.join(SITE, "img"), exist_ok=True)
    seen = {}
    for p in posts:
        for t in p["tweets"]:
            for a in t["attach"]:
                if a in seen:
                    continue
                name = os.path.splitext(os.path.basename(a))[0] + ".jpg"
                im = Image.open(os.path.join(ROOT, a)).convert("RGB")
                big = im.copy(); big.thumbnail((1500, 2400), Image.LANCZOS)
                big.save(os.path.join(SITE, "img", name), quality=84, optimize=True, progressive=True)
                th = im.copy(); th.thumbnail((640, 900), Image.LANCZOS)
                th.save(os.path.join(SITE, "img", "t-" + name), quality=78, optimize=True)
                seen[a] = name
    return seen


def sources_md():
    groups, cur = [], None
    for line in open(os.path.join(ROOT, "SOURCES.md")):
        line = line.rstrip()
        if line.startswith("## "):
            cur = [line[3:], []]; groups.append(cur)
        elif line.startswith("- ") and cur:
            cur[1].append(line[2:])
    return groups


CSS = r"""
/* VOICE  work: a founder's operating plan for one month on X, dense and scannable
   IDEA   a printed content-calendar board from SlateHQ, every slot filled, every post ready to paste
   PICTURE the December board: 24 posting days, three slots each, coloured by slot type, each chip jumps to its post
   COLOUR Slate orange #EE6216 as the one flat field up top, ink, peach #FFAF85 for documents, white or night ground
   TYPE   Inter Tight 600 for titles, Inter for text
   LAYOUT laptop: title and figures across the orange band, the board full width beneath; phone: title, board as a day list */
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#111111);--ink:light-dark(#141414,#f0f0f0);--mut:light-dark(#5d5d5d,#a3a3a3);--line:light-dark(#e6e6e6,#2b2b2b);--card:light-dark(#f7f7f6,#191919);--panel:light-dark(#ffffff,#161616);--or:#EE6216;--pe:#FFAF85;--a:light-dark(#141414,#f0f0f0);--a-ink:light-dark(#ffffff,#141414)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:72px}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:"Inter Tight",Inter,sans-serif;letter-spacing:-.02em;line-height:1.08;margin:0;text-wrap:balance}
a{color:inherit}
.wrap{max-width:1240px;margin:0 auto}
.band{padding:clamp(28px,4vw,56px) max(5vw,16px)}
.top{background:var(--or);color:#160b04}
.brand{display:flex;align-items:center;gap:10px;font-weight:600;font-size:15px}
.brand svg{height:18px;width:auto;color:#160b04}
.hd{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:32px;align-items:end;margin:22px 0 26px}
h1{font-size:clamp(32px,4.6vw,52px);font-weight:700}
.lede{font-size:17px;max-width:62ch;margin:14px 0 0}
.figs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px 20px}
.fig b{display:block;font:700 clamp(28px,3.4vw,40px)/1 "Inter Tight",sans-serif}
.fig span{font-size:14px}
.board{background:var(--panel);color:var(--ink);border-radius:14px;padding:16px;box-shadow:0 1px 0 rgba(0,0,0,.08)}
.bhead{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px 16px;align-items:baseline;margin:0 4px 12px}
.bhead h2{font-size:22px}
.keys{display:flex;flex-wrap:wrap;gap:6px 14px;font-size:13px;color:var(--mut)}
.keys i{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:6px}
.cal{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:6px}
.dow{font-size:13px;color:var(--mut);padding:0 6px}
.day{border:1px solid var(--line);border-radius:9px;padding:7px;min-height:132px;display:flex;flex-direction:column;gap:4px}
.day.off{background:var(--card);color:var(--mut)}
.dn{font-size:13px;font-weight:600;display:flex;justify-content:space-between;gap:6px}
.dn em{font-style:normal;font-weight:500;color:var(--or);font-size:12.5px;text-align:right}
.chip{display:block;text-decoration:none;font-size:13px;line-height:1.25;padding:5px 7px;border-radius:6px;border:1px solid transparent}
.chip b{font-weight:700;margin-right:4px}
.sA{background:var(--a);color:var(--a-ink)}
.sB{background:var(--pe);color:#160b04}
.sC{border-color:var(--line);background:var(--panel)}
.chip:hover,.chip:focus-visible{outline:2px solid var(--or);outline-offset:1px}
nav{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line)}
nav .wrap{display:flex;gap:4px;overflow-x:auto;padding:8px max(5vw,16px);scrollbar-width:none}
nav .wrap::-webkit-scrollbar{display:none}
nav a{flex:none;text-decoration:none;font-size:14px;font-weight:500;padding:8px 12px;border-radius:8px}
nav a:hover{background:var(--card)}
.cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px}
h2.sec{font-size:clamp(26px,3vw,34px);margin-bottom:10px}
.sub{color:var(--mut);max-width:70ch;margin:0 0 22px}
.step h3{font-size:18px;margin:0 0 6px}
.step p,.step li{margin:0 0 8px;font-size:15.5px}
.step ul{padding-left:18px;margin:0}
.bet{display:grid;grid-template-columns:repeat(auto-fit,minmax(15em,1fr));gap:14px;margin-top:18px}
.bet div{border-top:3px solid var(--or);padding-top:10px}
.bet b{display:block;font:700 26px/1.1 "Inter Tight",sans-serif;margin-bottom:4px}
.bet span{font-size:15px}
.fmt{border-top:1px solid var(--line)}
.fh{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.2fr);gap:12px 36px;margin-bottom:22px;align-items:start}
.fh h2{font-size:clamp(26px,3vw,34px)}
.fh .code{color:var(--or)}
.fh p{margin:0 0 6px}
.meta{color:var(--mut);font-size:14px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:18px}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:14px;display:flex;flex-direction:column;gap:10px;scroll-margin-top:72px}
.card:target{outline:3px solid var(--or)}
.ct{display:flex;justify-content:space-between;gap:10px;font-size:13px;color:var(--mut)}
.ct b{color:var(--ink)}
.shots{display:flex;gap:6px;overflow-x:auto;scroll-snap-type:x mandatory}
.shots button{flex:0 0 auto;padding:0;border:1px solid var(--line);border-radius:8px;background:#fff;cursor:zoom-in;scroll-snap-align:start;overflow:hidden;position:relative}
.shots img{display:block;height:200px;width:auto;max-width:none}
.shots .n{position:absolute;right:6px;bottom:6px;background:rgba(0,0,0,.72);color:#fff;font-size:12px;padding:1px 7px;border-radius:9px}
.txt{white-space:pre-wrap;font-size:15px;line-height:1.5;max-height:15.5em;overflow:hidden;position:relative;overflow-wrap:anywhere}
.txt::after{content:"";position:absolute;left:0;right:0;bottom:0;height:3em;background:linear-gradient(transparent,var(--card))}
.open .txt{max-height:none}.open .txt::after{display:none}
.tw{border-top:1px dashed var(--line);padding-top:8px;margin-top:8px}
.tw:first-child{border:0;margin:0;padding:0}
.tw .lab{display:flex;justify-content:space-between;align-items:center;font-size:12.5px;color:var(--mut);margin-bottom:2px}
.shot{font-size:13.5px;color:var(--mut);font-style:italic}
.cta{font-size:14px;background:var(--panel);border:1px solid var(--line);border-radius:8px;padding:9px 11px}
.acts{display:flex;gap:8px;flex-wrap:wrap;margin-top:auto}
button.b{font:600 14px/1 Inter,sans-serif;min-height:40px;padding:0 14px;border-radius:8px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer}
button.b.pri{background:var(--or);border-color:var(--or);color:#160b04}
button.b:focus-visible,.shots button:focus-visible{outline:2px solid var(--or);outline-offset:2px}
button.mini{font:600 12px/1 Inter,sans-serif;padding:5px 9px;border-radius:6px;border:1px solid var(--line);background:var(--panel);color:var(--ink);cursor:pointer;min-height:28px}
.src h3{font-size:18px;margin:18px 0 6px}
.src li{font-size:14px;margin-bottom:6px;color:var(--mut)}
.src li b{color:var(--ink);font-weight:600}
footer{border-top:1px solid var(--line);font-size:14px;color:var(--mut)}
footer .wrap{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px}
dialog{border:0;padding:0;background:transparent;max-width:min(96vw,1100px);max-height:96vh}
dialog::backdrop{background:rgba(0,0,0,.82)}
.lb{display:flex;flex-direction:column;gap:8px;align-items:center}
.lb img{max-width:min(96vw,1100px);max-height:84vh;width:auto;height:auto;border-radius:6px;background:#fff}
.lbbar{display:flex;gap:8px;align-items:center;color:#fff;font-size:14px}
.lbbar button{min-height:44px;min-width:44px;border-radius:8px;border:1px solid #555;background:#1b1b1b;color:#fff;font:600 15px Inter,sans-serif;cursor:pointer;padding:0 14px}
@media(max-width:900px){.hd{grid-template-columns:1fr}.cols{grid-template-columns:1fr}.fh{grid-template-columns:1fr}}
@media(max-width:700px){.cal{grid-template-columns:1fr}.dow,.day.pad{display:none}.day{min-height:0}.figs{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(min-width:900px){nav{position:sticky}}
@media(prefers-reduced-motion:no-preference){html{scroll-behavior:smooth}}
"""

JS = r"""
{
const D=JSON.parse(document.getElementById('data').textContent);
const IMG=D.img, SH=D.short;
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const bySlug={};D.posts.forEach(p=>bySlug[p.slug]=p);
const code={};['F1','F2','F3','F4','F5','F6','F7'].forEach(f=>D.posts.filter(p=>p.fmt===f).forEach((p,i)=>code[p.slug]=f+'-'+String(i+1).padStart(2,'0')));
const when={};D.calendar.forEach(c=>c.slots.forEach((s,k)=>when[s]={day:c.day,slot:'ABC'[k]}));
// calendar: Mon 7 Dec .. Sun 3 Jan
const cal=document.getElementById('cal');
const byDate={};D.calendar.forEach(c=>byDate[c.date]=c);
let h=['Mon','Tue','Wed','Thu','Fri','Sat','Sun'].map(d=>`<div class="dow">${d}</div>`).join('');
for(let i=0;i<28;i++){
  const d=new Date(2026,11,7+i), key=`${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,'0')}-${String(d.getDate()).padStart(2,'0')}`;
  const lab=d.toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short'});
  const c=byDate[key];
  if(!c){h+=`<div class="day off ${i>24?'pad':''}"><div class="dn"><span>${esc(lab)}</span></div>${i===18?'<span class="meta">Christmas, off</span>':i>24?'<span class="meta">Next plan</span>':''}</div>`;continue;}
  h+=`<div class="day"><div class="dn"><span>${esc(c.day)}</span>${c.note?`<em>${c.note.startsWith('Your')?'Article':'Quote it'}</em>`:''}</div>`+
     c.slots.map((s,k)=>`<a class="chip s${'ABC'[k]}" href="#${s}"><b>${code[s]}</b>${esc(SH[s])}</a>`).join('')+`</div>`;
}
cal.innerHTML=h;
// format sections
const shots=(list,slug)=>list.length?`<div class="shots">${list.map((a,i)=>`<button type="button" data-slug="${slug}" data-i="${i}" aria-label="Open image ${i+1} of ${list.length}"><img loading="lazy" src="img/t-${IMG[a]}" alt="${esc(code[slug])} image ${i+1}">${list.length>1?`<span class="n">${i+1}/${list.length}</span>`:''}</button>`).join('')}</div>`:'';
const allImgs=p=>p.tweets.flatMap(t=>t.attach);
function card(p){
  const w=when[p.slug], imgs=allImgs(p);
  let body;
  if(p.fmt==='F3'){
    body=`<div class="txt">${p.tweets.map((t,i)=>`<div class="tw"><div class="lab"><span>${esc(t.note)}${t.attach.length?' · with image':''}</span><button class="mini" data-copy="${p.slug}" data-t="${i}" type="button">Copy</button></div>${esc(t.text)}${t.shot?`\n<span class="shot">Screenshot: ${esc(t.shot)}</span>`:''}</div>`).join('')}</div>`;
  } else body=`<div class="txt">${esc(p.tweets[0].text)}</div>`;
  const cta=p.fmt==='F7'?`<div class="cta">Replies with <b>"${esc(p.keyword)}"</b> get the ${esc(p.cta_asset)}. Rather not gate it? End with: "${esc(p.cta_open)}"<br><span class="meta">Screenshot source: <a href="${esc(p.source)}">${esc(p.source.replace(/^https?:\/\/(www\.)?/,'').slice(0,48))}</a></span></div>`:'';
  return `<article class="card" id="${p.slug}"><div class="ct"><b>${code[p.slug]}</b><span>${w?esc(w.day)+' · slot '+w.slot:''}</span></div>${shots(imgs,p.slug)}${body}${cta}
  <div class="acts"><button class="b pri" type="button" data-copy="${p.slug}" data-t="${p.fmt==='F3'?0:-1}">${p.fmt==='F3'?'Copy tweet 1':'Copy post'}</button><button class="b" type="button" data-more>Show all</button></div></article>`;
}
D.formats.forEach(f=>{document.getElementById('g-'+f.id).innerHTML=D.posts.filter(p=>p.fmt===f.id).map(card).join('');});
// copy + expand
function copy(text,btn){
  const done=()=>{const o=btn.textContent;btn.textContent='Copied';setTimeout(()=>btn.textContent=o,1400);};
  const fallback=()=>{const ta=document.createElement('textarea');ta.value=text;document.body.appendChild(ta);ta.select();try{document.execCommand('copy');done();}catch(e){btn.textContent='Select and copy';}ta.remove();};
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(done).catch(fallback);}else fallback();
}
document.addEventListener('click',e=>{
  const c=e.target.closest('[data-copy]');
  if(c){const p=bySlug[c.dataset.copy],t=+c.dataset.t;copy(t<0?p.tweets[0].text:p.tweets[t].text,c);return;}
  const m=e.target.closest('[data-more]');
  if(m){const card=m.closest('.card');card.classList.toggle('open');m.textContent=card.classList.contains('open')?'Show less':'Show all';return;}
  const s=e.target.closest('.shots button');
  if(s){openLb(s.dataset.slug,+s.dataset.i);}
});
// lightbox
const lb=document.getElementById('lb'),li=document.getElementById('lbi'),lc=document.getElementById('lbc');
let cur=null,ix=0;
function show(){const list=allImgs(bySlug[cur]);ix=(ix+list.length)%list.length;li.src='img/'+IMG[list[ix]];li.alt=code[cur]+' image '+(ix+1);lc.textContent=`${code[cur]} · ${ix+1} of ${list.length} · ${list[ix].split('/').pop()}`;}
function openLb(slug,i){cur=slug;ix=i;show();try{lb.showModal();}catch(e){lb.setAttribute('open','');}}
document.getElementById('lbp').onclick=()=>{ix--;show();};
document.getElementById('lbn').onclick=()=>{ix++;show();};
document.getElementById('lbx').onclick=()=>lb.close();
lb.addEventListener('click',e=>{if(e.target===lb)lb.close();});
document.addEventListener('keydown',e=>{if(!lb.open)return;if(e.key==='ArrowLeft'){ix--;show();}if(e.key==='ArrowRight'){ix++;show();}});
}
"""


def page(data, groups):
    e = lambda s: html.escape(s, quote=True)
    n_img = len(data["img"])
    fmt_html = ""
    for f in data["formats"]:
        fmt_html += f"""<section class="band fmt" id="{f['id'].lower()}"><div class="wrap">
<div class="fh"><div><h2><span class="code">{f['id']}</span> {e(f['name'])}</h2><p class="meta">Format from {e(f['origin'])} · {e(f['kind'])}</p></div>
<div><p>{e(f['how'])}</p></div></div>
<div class="grid" id="g-{f['id']}"></div></div></section>"""
    src_html = "".join(f"<h3>{e(g)}</h3><ul>" + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>" for g, items in groups)
    nav = "".join(f'<a href="#{f["id"].lower()}">{f["id"]} {e(f["name"])}</a>' for f in data["formats"])
    blob = json.dumps(data, ensure_ascii=False).replace("</", "<\\/")
    return f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>X Playbook December</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@600;700&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<header class="band top"><div class="wrap">
<div class="brand">{LOGO_SVG}<span>SlateHQ · X playbook for {e(C.NAME)} ({e(C.HANDLE)})</span></div>
<div class="hd"><div><h1>70 posts for December, in seven formats that already spread on X</h1>
<p class="lede">Three posts a day from 7 to 31 December, all about what's changing now and what 2027 brings for B2B marketing: agents reading sites, ads inside AI answers, Grok Bot teams. Every reply stays handwritten. Every number has a source.</p></div>
<div class="figs"><div class="fig"><b>70</b><span>posts, ready to paste</span></div><div class="fig"><b>{n_img}</b><span>images: docs, swipes, heroes, screenshots</span></div>
<div class="fig"><b>3 a day</b><span>24 posting days, 25 Dec off</span></div><div class="fig"><b>30-40</b><span>handwritten replies in the first hour</span></div></div></div>
<div class="board"><div class="bhead"><h2>The December board</h2><div class="keys"><span><i style="background:var(--a)"></i>A: thread or breakdown</span><span><i style="background:var(--pe)"></i>B: document</span><span><i style="border:1px solid var(--line)"></i>C: swipe, list or one-liner</span><span style="color:var(--or)">Article / Quote it: your weekly Article, quoted next day</span></div></div>
<div class="cal" id="cal"></div></div>
</div></header>
<nav aria-label="Sections"><div class="wrap"><a href="#bet">The bet</a><a href="#routine">Daily routine</a>{nav}<a href="#sources">Sources</a></div></nav>
<section class="band" id="bet"><div class="wrap"><h2 class="sec">The bet: buyers send agents first, and founders get found on X</h2>
<p class="sub">This is why every post is about the next 12 months rather than last quarter. The numbers below are all from the last six weeks.</p>
<div class="bet">
<div><b>&gt;50%</b><span>of HTTP requests to Google's Gemini API docs now come from agents, CLIs and tools, not browsers (Google, 30 Nov)</span></div>
<div><b>~1 in 3</b><span>brand site visits in Cyber Week were non-human (Salesforce, 3 Dec)</span></div>
<div><b>$1B</b><span>annualised ChatGPT Ads revenue in under 200 days, 100,000+ advertisers (OpenAI)</span></div>
<div><b>75%</b><span>of B2B purchase decisions influenced by AI agents in 2027 (Forrester prediction, Oct)</span></div>
<div><b>7.1x / 28x</b><span>a reply, and a mutual's reply on your original post, weighted against a like in X's open ranking code</span></div>
</div></div></section>
<section class="band" id="routine" style="background:var(--card)"><div class="wrap"><h2 class="sec">How each day runs</h2>
<p class="sub">Your own plan from 2 December, with what the fast growers in your research did on top. Bots help with research and drafts. People get the replies.</p>
<div class="cols">
<div class="step"><h3>Before and after each post</h3><ul>
<li>Post the slot, then stay for the first hour. Reply by hand to 30-40 accounts on posts under an hour old.</li>
<li>Answer every reply on your own post in that hour. A reply is weighted 7.1x a like; a mutual's reply on your original post 28x.</li>
<li>Posts drop out of For You after 48 hours, so the first day is the post.</li></ul></div>
<div class="step"><h3>Every week</h3><ul>
<li>Wednesday: your own X Article (not in this pack). Thursday: quote it. Tony Chan's quote the next day beat the day Elon reposted him: 116,465 vs 72,448 verified impressions.</li>
<li>Sunday: share the week's numbers in public. Followers, replies, profile visits.</li>
<li>Re-score: which format got replies per 100 views, not just views. Move the winner into slot A.</li></ul></div>
<div class="step"><h3>Never</h3><ul>
<li>No automated replies, likes, follows or DMs.</li>
<li>No tagging strangers. A mute is weighted -83x a like, a report -330x.</li>
<li>No numbers older than about six weeks unless it's the baseline for a 2027 call. Vendor numbers say "vendor" on the asset.</li></ul></div>
</div></div></section>
{fmt_html}
<section class="band src" id="sources"><div class="wrap"><h2 class="sec">Sources</h2>
<p class="sub">Every number in the posts and on the images comes from this sheet (researched 4 Dec 2026). The full-resolution images and every source file are in the repo under x-playbook/.</p>
{src_html}</div></section>
<footer class="band"><div class="wrap"><span>Prepared by SlateHQ, the autonomous marketing coworker</span><span>{e(C.NAME)} · {e(C.HANDLE)}</span></div></footer>
<dialog id="lb" aria-label="Image viewer"><div class="lb"><img id="lbi" alt=""><div class="lbbar"><button id="lbp" type="button" aria-label="Previous image">&larr;</button><span id="lbc"></span><button id="lbn" type="button" aria-label="Next image">&rarr;</button><button id="lbx" type="button">Close</button></div></div></dialog>
<script type="application/json" id="data">{blob}</script>
<script>{JS}</script>
</body></html>"""


if __name__ == "__main__":
    data = json.load(open(os.path.join(HERE, "posts.json")))
    data["img"] = previews(data["posts"])
    data["short"] = {p["slug"]: short(p) for p in data["posts"]}
    os.makedirs(SITE, exist_ok=True)
    open(os.path.join(SITE, "index.html"), "w").write(page(data, sources_md()))
    print("site ->", os.path.join(SITE, "index.html"), len(data["img"]), "images")
