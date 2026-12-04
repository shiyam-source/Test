#!/usr/bin/env python3
"""Turns x-playbook/content/*.py into HTML pages for every visual asset.
Run render_all.sh rather than this file directly. Output: x-playbook/build/html/<format>/<slug>.html
"""
import html, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "content"))
import config as C
import f1_docs, f2_swipes, f3_threads, f6_docs  # noqa: E402

OUT = os.path.join(ROOT, "build", "html")
LOGO_SVG = open(os.path.join(os.path.dirname(ROOT), "citation-halflife", "assets", "slate-logo.svg")).read()
LOGO_SVG = re.sub(r'width="100%" height="100%" ', "", LOGO_SVG)
LOGO_ICON = LOGO_SVG.replace('viewBox="0 0 98 26"', 'viewBox="0 0 27 26"')
OR, PEACH = "#EE6216", "#FFAF85"

def e(s):
    return html.escape(s, quote=False)

def write(fmt, slug, doc):
    d = os.path.join(OUT, fmt)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, slug + ".html"), "w") as f:
        f.write(doc)

# ---------------------------------------------------------------- shared paginator
PAGINATE_JS = r"""
<script>
// Packs .blk elements from #src into fixed-size .page elements; shrinks type until it fits maxPages.
function paginate(o){
  const src=document.getElementById('src');
  const blocks=[...src.children];
  let scale=1.0;
  for(let attempt=0;attempt<40;attempt++){
    document.documentElement.style.setProperty('--s',scale);
    const pages=[[]]; let used=0;
    const hs=blocks.map(b=>b.getBoundingClientRect().height);
    hs.forEach((h,i)=>{ if(used+h>o.avail && pages[pages.length-1].length){pages.push([]);used=0;} pages[pages.length-1].push(i); used+=h; });
    // last page needs room for the sources line
    let last=pages[pages.length-1], lastUsed=last.reduce((a,i)=>a+hs[i],0);
    if(lastUsed>o.availLast){ const mv=[]; while(lastUsed>o.availLast && last.length>1){const i=last.pop(); mv.unshift(i); lastUsed-=hs[i];} if(mv.length) pages.push(mv); }
    if(o.minPages===2 && pages.length===1){ const all=pages[0], tot=all.reduce((a,i)=>a+hs[i],0); let acc=0,k=0; while(k<all.length-1 && acc+hs[all[k]]<=tot*0.56){acc+=hs[all[k]];k++;} pages.splice(0,1,all.slice(0,Math.max(1,k)),all.slice(Math.max(1,k))); }
    if(pages.length<=o.maxPages){ build(pages,blocks,o); return; }
    scale-=0.025;
  }
}
function build(pages,blocks,o){
  const out=document.getElementById('out');
  pages.forEach((idxs,pi)=>{
    const p=document.createElement('div'); p.className='page';
    const c=document.createElement('div'); c.className='content'; p.appendChild(c);
    idxs.forEach(i=>c.appendChild(blocks[i]));
    if(pi===pages.length-1 && o.sources){const s=document.createElement('div'); s.className='sources'; s.innerHTML=o.sources; p.appendChild(s);}
    const f=document.createElement('div'); f.className='footer'; f.innerHTML=o.footer; p.appendChild(f);
    out.appendChild(p);
  });
  document.getElementById('src').remove();
  document.body.dataset.ready='1';
}
</script>
"""

# ---------------------------------------------------------------- F1: Ryze-style white document
F1_CSS = f"""
:root{{--s:1}}
*{{box-sizing:border-box}}
body{{margin:0;background:#fff;font-family:"Liberation Sans",Arimo,Arial,sans-serif;color:#000;-webkit-font-smoothing:antialiased}}
#src{{position:absolute;left:0;top:0;width:763px;visibility:hidden}}
.page{{width:927px;height:1200px;position:relative;background:#fff;padding:76px 82px 0;overflow:hidden;margin-bottom:20px}}
.content{{width:763px}}
.blk{{padding-bottom:calc(19px*var(--s))}}
h1{{font-weight:400;font-size:calc(38.5px*var(--s));letter-spacing:-.3px;line-height:1.25;margin:0;padding-bottom:calc(8px*var(--s))}}
h1 .hl{{background:{OR};color:#fff;padding:0 .2em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
h2{{font-size:calc(18px*var(--s));font-weight:700;line-height:1.36;margin:0 0 calc(5px*var(--s))}}
ul{{margin:0;padding-left:calc(35px*var(--s))}}
li{{font-size:calc(16.3px*var(--s));line-height:1.5;color:#111}}
.sources{{position:absolute;left:82px;right:82px;bottom:78px;font-size:12.5px;line-height:1.5;color:#555}}
.footer{{position:absolute;left:82px;right:82px;bottom:30px;border-top:1px solid #e4e4e4;padding-top:13px;font-size:13.6px;display:flex;justify-content:space-between;align-items:center}}
.footer .b{{color:{OR};font-weight:700}}
.footer .h{{color:#555}}
"""

def f1_html(d):
    pre, hl, post = d["title"]
    t = f'{e(pre)} <span class="hl">{e(hl)}</span>' + (f" {e(post)}" if post else "")
    blocks = [f'<div class="blk"><h1>{t}</h1></div>']
    for head, bullets in d["sections"]:
        lis = "".join(f"<li>{e(b)}</li>" for b in bullets)
        blocks.append(f'<div class="blk"><h2>{e(head)}</h2><ul>{lis}</ul></div>')
    footer = (f'<span>Prepared by <span class="b">{C.BRAND}</span>, {e(C.BRAND_TAG)}</span>'
              f'<span class="h">{e(C.NAME)} &middot; {e(C.HANDLE)}</span>')
    opts = dict(avail=1200 - 76 - 104, availLast=1200 - 76 - 104 - 64, maxPages=4, sources=e(d["sources"]), footer=footer)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{F1_CSS}</style></head><body>'
            f'<div id="src">{"".join(blocks)}</div><div id="out"></div>{PAGINATE_JS}'
            f'<script>document.fonts.ready.then(()=>paginate({json.dumps(opts)}));</script></body></html>')

# ---------------------------------------------------------------- F6: Granola-style white document
F6_CSS = f"""
:root{{--s:1}}
*{{box-sizing:border-box}}
body{{margin:0;background:#fff;font-family:Inter,"Inter Display",sans-serif;color:#111;-webkit-font-smoothing:antialiased;font-feature-settings:"ss01" 0}}
#src{{position:absolute;left:0;top:0;width:1016px;visibility:hidden}}
.page{{width:1200px;height:1550px;position:relative;background:#fff;padding:84px 92px 0;overflow:hidden;margin-bottom:20px}}
.content{{width:1016px}}
.blk{{padding-bottom:calc(22px*var(--s))}}
h1{{font-weight:400;font-size:calc(44px*var(--s));letter-spacing:-.4px;line-height:1.3;margin:0;padding-bottom:calc(26px*var(--s));color:#161616}}
h1 .hl{{background:#FFD8BF;padding:0 .12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}}
h2{{font-size:calc(26px*var(--s));font-weight:600;letter-spacing:-.2px;line-height:1.3;margin:0 0 calc(8px*var(--s));color:#111}}
ul{{margin:0;padding-left:calc(38px*var(--s));list-style:none}}
li{{font-size:calc(22px*var(--s));line-height:1.38;margin:0 0 calc(6px*var(--s));position:relative;color:#1a1a1a}}
li:before{{content:"";position:absolute;left:calc(-24px*var(--s));top:calc(.55em);width:calc(8px*var(--s));height:calc(8px*var(--s));border-radius:50%;background:#111}}
.sources{{position:absolute;left:92px;right:92px;bottom:92px;font-size:15px;line-height:1.45;color:#777}}
.footer{{position:absolute;left:92px;right:92px;bottom:40px;font-size:15px;color:#9a9a9a;display:flex;justify-content:space-between;align-items:center}}
.footer .lg svg{{height:15px;width:auto;color:#9a9a9a;vertical-align:-2px}}
.footer b{{color:#555;font-weight:600}}
"""

def f6_html(d):
    pre, hl = d["title"]
    blocks = [f'<div class="blk"><h1>{e(pre)} <span class="hl">{e(hl)}</span></h1></div>']
    for head, bullets in d["sections"]:
        lis = "".join(f"<li>{e(b)}</li>" for b in bullets)
        blocks.append(f'<div class="blk"><h2>{e(head)}</h2><ul>{lis}</ul></div>')
    footer = (f'<span class="lg">{LOGO_SVG} &nbsp;{C.BRAND}</span>'
              f'<span><b>{e(C.NAME)}</b> &middot; {e(C.HANDLE)}</span>')
    opts = dict(avail=1550 - 84 - 110, availLast=1550 - 84 - 150, maxPages=2, minPages=2, sources=e(d["sources"]), footer=footer)
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{F6_CSS}</style></head><body>'
            f'<div id="src">{"".join(blocks)}</div><div id="out"></div>{PAGINATE_JS}'
            f'<script>document.fonts.ready.then(()=>paginate({json.dumps(opts)}));</script></body></html>')

# ---------------------------------------------------------------- F2: swipe file
F2_CSS = f"""
:root{{--s:1}}
*{{box-sizing:border-box}}
body{{margin:0;background:#fff;font-family:Inter,sans-serif;color:#111;-webkit-font-smoothing:antialiased}}
.page{{width:1008px;height:1186px;position:relative;background:#fff;padding:34px 36px 0;overflow:hidden}}
.kick{{font-size:9.5px;letter-spacing:1.6px;color:#8a8a8a;font-weight:500}}
h1{{font-family:"Inter Display",Inter,sans-serif;font-size:calc(33px*var(--s));font-weight:800;letter-spacing:-.9px;margin:6px 0 4px;line-height:1.1;color:#0b0b0b}}
.sub{{font-size:calc(12.6px*var(--s));color:#6f6f6f;margin-bottom:calc(20px*var(--s))}}
.star{{color:{OR}}}
.cols{{display:grid;grid-template-columns:1fr 1fr;column-gap:34px;align-items:start}}
.sec{{border-top:1.6px solid #111;padding-top:calc(8px*var(--s));margin-bottom:calc(16px*var(--s))}}
.sh{{display:flex;align-items:baseline;gap:8px;margin-bottom:calc(5px*var(--s))}}
.sh b{{font-size:calc(9.6px*var(--s));letter-spacing:1.3px;text-transform:uppercase;font-weight:800}}
.sh span{{font-size:calc(9px*var(--s));color:#9a9a9a}}
.row{{display:grid;grid-template-columns:calc(22px*var(--s)) 1fr;padding:calc(4.6px*var(--s)) 0;border-bottom:1px solid #efefef}}
.row:last-child{{border-bottom:0}}
.n{{font-size:calc(9.6px*var(--s));color:#a8a8a8;padding-top:2px}}
.t{{font-size:calc(11.4px*var(--s));font-weight:700;line-height:1.3;color:#0f0f0f}}
.t .br{{color:#a3a3a3;font-weight:500}}
.l{{font-size:calc(8.8px*var(--s));color:#8e8e8e;margin-top:1px}}
.footer{{position:absolute;left:36px;right:36px;bottom:22px;border-top:1px solid #ececec;padding-top:12px;display:flex;justify-content:space-between;align-items:center}}
.footer .fl{{font-size:9.6px;color:#9a9a9a}}
.footer .fr{{display:flex;align-items:center;gap:12px;font-size:12.5px;font-weight:800;color:#0b0b0b}}
.footer .fr svg{{height:13px;width:auto;color:#0b0b0b}}
.footer .sep{{width:1px;height:14px;background:#d9d9d9}}
"""

def brackets(t):
    return re.sub(r"\[([^\]]+)\]", lambda m: f'<span class="br">[{e(m.group(1))}]</span>', e(t).replace("&lt;", "<").replace("&gt;", ">")) if "[" in t else e(t)

def f2_html(d):
    secs = d["sections"]
    total = sum(len(r) + 1.6 for _, _, r in secs)
    col1, acc = [], 0
    for i, s in enumerate(secs):
        if acc + (len(s[2]) + 1.6) / 2 > total / 2 and col1:
            break
        col1.append(s); acc += len(s[2]) + 1.6
    col2 = secs[len(col1):]
    n = 0
    def render(cols):
        nonlocal n
        out = ""
        for name, desc, rows in cols:
            rs = ""
            for text, lab, star in rows:
                n += 1
                st = ' <span class="star">★</span>' if star else ""
                rs += f'<div class="row"><div class="n">{n}</div><div><div class="t">{brackets(text)}{st}</div><div class="l">{e(lab)}</div></div></div>'
            out += f'<div class="sec"><div class="sh"><b>{e(name)}</b><span>{e(desc)}</span></div>{rs}</div>'
        return out
    c1 = render(col1); c2 = render(col2)
    sub = e(d["subtitle"]).replace("★", '<span class="star">★</span>')
    footer = (f'<span class="fl">{e(d["footer_left"])}</span>'
              f'<span class="fr"><span>{LOGO_SVG}</span><span class="sep"></span><span>{e(C.HANDLE)}</span></span>')
    fit = """<script>document.fonts.ready.then(()=>{const p=document.querySelector('.page'),c=document.querySelector('.cols');let s=1.12;
      for(let i=0;i<40;i++){document.documentElement.style.setProperty('--s',s); const b=c.getBoundingClientRect().bottom-p.getBoundingClientRect().top; if(b<=1186-62) break; s-=0.02;}
      document.body.dataset.ready='1';});</script>"""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{F2_CSS}</style></head><body>'
            f'<div class="page"><div class="kick">SWIPE FILE &middot; STEAL THESE</div><h1>{e(d["title"])}</h1><div class="sub">{sub}</div>'
            f'<div class="cols"><div>{c1}</div><div>{c2}</div></div><div class="footer">{footer}</div></div>{fit}</body></html>')

# ---------------------------------------------------------------- F3: dark hero (1600x900) + dark bonus sheet
ICONS = {
 "doc": '<path d="M6 3h9l5 5v13H6z" fill="none" stroke="#fff" stroke-width="2.2" stroke-linejoin="round"/><path d="M9 12h8M9 16h8M9 8h4" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>',
 "bars": '<rect x="4" y="13" width="4" height="8" rx="1" fill="#fff"/><rect x="10" y="8" width="4" height="13" rx="1" fill="#fff"/><rect x="16" y="4" width="4" height="17" rx="1" fill="#fff"/>',
 "search": '<circle cx="10" cy="10" r="6" fill="none" stroke="#fff" stroke-width="2.4"/><path d="M15 15l5.5 5.5" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/>',
 "target": '<circle cx="12" cy="12" r="8" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="12" cy="12" r="3.5" fill="#fff"/><path d="M12 1v4M12 19v4M1 12h4M19 12h4" stroke="#fff" stroke-width="2.2" stroke-linecap="round"/>',
}

def shape(kind, color):
    paths = {
     "hex": "M150 10 L275 82 L275 228 L150 300 L25 228 L25 82 Z",
     "cloud": "M70 240 C18 240 12 168 64 158 C58 92 132 66 168 112 C196 56 270 70 262 146 C300 154 296 240 248 240 Z",
     "tri": "M150 20 L290 270 L10 270 Z",
     "blob": "M60 70 C120 10 250 20 280 90 C310 170 280 260 180 280 C90 300 20 240 25 160 C28 120 35 95 60 70 Z",
    }
    return (f'<svg viewBox="0 0 300 300" class="shp" style="overflow:visible"><defs><filter id="g{kind}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="28"/></filter></defs>'
            f'<path d="{paths[kind]}" fill="{color}" opacity=".55" filter="url(#g{kind})"/>'
            f'<path d="{paths[kind]}" fill="{color}" stroke="{color}" stroke-width="18" stroke-linejoin="round"/></svg>')

F3_CSS = f"""
*{{box-sizing:border-box}}
body{{margin:0;background:#050505;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}
.hero{{width:1600px;height:900px;position:relative;overflow:hidden;background:radial-gradient(ellipse at 50% 0%,#1b1b1b 0%,#070707 55%,#030303 100%)}}
.shp{{position:absolute;width:300px;height:300px}}
.ico{{position:absolute;width:70px;height:70px}}
.pill{{position:absolute;padding:13px 34px;border-radius:40px;background:#0e0e0e;border:2px solid #3a3a3a;color:#fff;font-weight:800;font-size:24px;letter-spacing:-.2px;white-space:nowrap;transform:translateX(-50%)}}
.head{{position:absolute;left:800px;top:18px;width:230px;height:230px;margin-left:-115px;border-radius:50%;background:#151515;border:3px solid #2a2a2a;box-shadow:0 0 90px rgba(238,98,22,.28)}}
.head svg{{position:absolute;left:50%;top:16px;transform:translateX(-50%);width:50px;height:auto;color:{OR}}}
.panel{{position:absolute;left:330px;top:118px;width:940px;height:860px;border-radius:30px;background:#0b0b0b;border:2px solid #2c2c2c;box-shadow:0 30px 80px rgba(0,0,0,.6);padding:30px 30px}}
.toppill{{position:absolute;left:800px;top:94px;transform:translateX(-50%);background:#fff;color:#0a0a0a;padding:12px 30px;border-radius:16px;font-weight:800;font-size:33px;letter-spacing:-.4px;white-space:nowrap;z-index:5}}
.pt{{color:#fff;font-weight:700;font-size:23px;margin-top:4px}}
.ps{{color:#8b8b8b;font-size:15px;margin-top:4px}}
.card{{background:#131313;border:1.5px solid #262626;border-radius:16px}}
.brandmark{{position:absolute;left:34px;top:26px;display:flex;align-items:center;gap:12px;color:#6d6d6d;font-size:15px;font-weight:600}}
.brandmark svg{{height:15px;width:auto;color:#6d6d6d}}
/* kinds */
.tiles{{display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:272px;gap:18px;margin-top:26px}}
.tiles.six{{grid-template-columns:1fr 1fr 1fr}}
.tile{{padding:30px 30px 24px;display:flex;flex-direction:column}}
.tile b{{display:block;color:#fff;font-size:78px;font-weight:800;letter-spacing:-2px;line-height:1}}
.tiles.six .tile b{{font-size:60px}}
.tile span{{display:block;color:#c9c9c9;font-size:21px;line-height:1.35;margin-top:16px}}
.tile i{{display:block;color:#6f6f6f;font-size:15px;font-style:normal;margin-top:auto}}
.list{{margin-top:22px}}
.lr{{display:flex;align-items:center;gap:16px;padding:12px 18px;margin-bottom:10px}}
.lr .k{{width:30px;height:30px;border-radius:9px;flex:none;display:flex;align-items:center;justify-content:center;color:#0a0a0a;font-weight:800;font-size:15px}}
.lr .nm{{color:#fff;font-weight:700;font-size:20px;flex:1}}
.lr .ds{{color:#8f8f8f;font-size:16px;text-align:right}}
.tl{{margin-top:24px;position:relative;padding-left:26px}}
.tl:before{{content:"";position:absolute;left:9px;top:10px;bottom:10px;width:2px;background:#2d2d2d}}
.tr{{display:flex;gap:22px;align-items:center;padding:15px 0;position:relative}}
.tr:before{{content:"";position:absolute;left:-22px;width:12px;height:12px;border-radius:50%;background:{OR};top:50%;margin-top:-6px}}
.tr b{{color:{PEACH};font-size:24px;width:118px;font-weight:700}}
.tr span{{color:#fff;font-size:27px;font-weight:600}}
.bars{{display:flex;align-items:flex-end;gap:34px;height:420px;margin-top:30px;padding:0 40px;border-bottom:1.5px solid #2d2d2d}}
.bar{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;height:100%}}
.bar .v{{color:#fff;font-weight:800;font-size:30px;margin-bottom:10px}}
.bar .c{{width:100%;border-radius:10px 10px 0 0;background:#4c95e8}}
.bar .c.or{{background:{OR}}}
.blabels{{display:flex;gap:34px;padding:12px 40px 0}}
.blabels div{{flex:1;text-align:center;color:#9a9a9a;font-size:16px}}
.note{{color:#8b8b8b;font-size:16px;margin-top:18px}}
.org{{margin-top:22px}}
.mgr{{margin:8px auto 28px;width:400px;text-align:center;padding:22px;color:#fff;font-weight:800;font-size:28px;border-color:{OR}}}
.groups{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:16px}}
.gh{{text-align:center;border-radius:10px;padding:13px;font-weight:800;font-size:18px;letter-spacing:1.6px;margin-bottom:16px}}
.gi{{display:flex;align-items:center;gap:14px;padding:19px 18px;margin-bottom:14px;color:#fff;font-weight:700;font-size:23px}}
.gi i{{width:22px;height:22px;border-radius:6px;flex:none}}
.prompt{{margin-top:30px;padding:34px 36px;font-family:"JetBrains Mono",monospace;color:#eaeaea;font-size:27px;line-height:1.55;white-space:pre-wrap}}
.prompt .cur{{display:inline-block;width:12px;height:24px;background:{OR};vertical-align:-4px}}
.tbl{{margin-top:22px}}
.tbl .r{{display:grid;grid-template-columns:1.1fr 1fr;padding:19px 24px;border-bottom:1px solid #222;font-size:23px}}
.tbl .r b{{color:#fff;font-weight:700}}.tbl .r span{{color:#a8a8a8}}
.tbl .r.h{{color:#6f6f6f;font-size:13px;letter-spacing:1.4px;text-transform:uppercase;font-weight:700}}
"""

GROUP_COLORS = ["#3b82f6", OR, "#22c55e"]
CORNER = [("hex", "#8b5cf6", (35, 95), "doc", (195, 470)),
          ("cloud", "#f97316", (1265, 95), "bars", (1405, 470)),
          ("tri", "#3b82f6", (35, 545), "search", (195, 840)),
          ("blob", "#22c55e", (1265, 545), "target", (1405, 840))]

def hero_panel(h):
    k = h["kind"]
    head = f'<div class="pt">{e(h["title"])}</div><div class="ps">{e(h["sub"])}</div>'
    if k in ("tiles", "tiles6"):
        cls = "tiles six" if k == "tiles6" else "tiles"
        ts = "".join(f'<div class="card tile"><b>{e(a)}</b><span>{e(b)}</span><i>{e(c)}</i></div>' for a, b, c in h["tiles"])
        body = f'<div class="{cls}">{ts}</div>'
    elif k == "list":
        cols = [OR, PEACH, "#4c95e8", "#22c55e", "#8b5cf6"]
        rs = "".join(f'<div class="card lr"><span class="k" style="background:{cols[i%5]}">{i+1}</span><span class="nm">{e(a)}</span><span class="ds">{e(b)}</span></div>' for i, (a, b) in enumerate(h["rows"]))
        body = f'<div class="list">{rs}</div>'
    elif k == "timeline":
        rs = "".join(f'<div class="tr"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in h["rows"])
        body = f'<div class="tl">{rs}</div>'
    elif k == "bars":
        mx = max(v for _, v, _ in h["bars"])
        bs = "".join(f'<div class="bar"><div class="v">{e(lbl)}</div><div class="c{" or" if i%2 else ""}" style="height:{max(4, v/mx*330):.0f}px"></div></div>' for i, (_, v, lbl) in enumerate(h["bars"]))
        ls = "".join(f'<div>{e(n)}</div>' for n, _, _ in h["bars"])
        body = f'<div class="bars">{bs}</div><div class="blabels">{ls}</div><div class="note">{e(h.get("note",""))}</div>'
    elif k == "org":
        gs = ""
        for gi, (g, items) in enumerate(h["groups"]):
            c = GROUP_COLORS[gi % 3]
            its = "".join(f'<div class="card gi"><i style="background:{c}"></i>{e(x)}</div>' for x in items)
            gs += f'<div><div class="gh" style="background:{c}22;color:{c};border:1.5px solid {c}">{e(g.upper())}</div>{its}</div>'
        body = f'<div class="org"><div class="card mgr">{e(h["top"])}</div><div class="groups">{gs}</div></div>'
    elif k == "prompt":
        body = f'<div class="card prompt">{e(h["text"])}<span class="cur"></span></div>'
    elif k == "table":
        rs = f'<div class="r h"><span>{e(h["cols"][0])}</span><span>{e(h["cols"][1])}</span></div>'
        rs += "".join(f'<div class="r"><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in h["rows"])
        body = f'<div class="card tbl">{rs}</div>'
    else:
        raise ValueError(k)
    return head + body

def f3_hero_html(t):
    h = t["hero"]
    parts = []
    for i, (kind, color, (x, y), ico, (lx, ly)) in enumerate(CORNER):
        parts.append(f'<div style="position:absolute;left:{x}px;top:{y}px">{shape(kind, color)}'
                     f'<svg class="ico" viewBox="0 0 24 24" style="left:{115 if i%2==0 else 115}px;top:118px">{ICONS[ico]}</svg></div>')
    labels = "".join(f'<div class="pill" style="left:{lx}px;top:{ly-36}px">{e(lbl)}</div>' for lbl, (_, _, _, _, (lx, ly)) in zip(h["labels"], CORNER))
    head = f'<div class="head">{LOGO_ICON}</div>'
    mark = f'<div class="brandmark"><span>{LOGO_SVG}</span><span>{e(C.HANDLE)}</span></div>'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{F3_CSS}</style></head><body>'
            f'<div class="hero">{"".join(parts)}{head}<div class="panel">{hero_panel(h)}</div>'
            f'<div class="toppill">{e(h["top"])}</div>{labels}{mark}</div>'
            f'<script>document.fonts.ready.then(()=>document.body.dataset.ready="1")</script></body></html>')

BONUS_CSS = f"""
*{{box-sizing:border-box}}
body{{margin:0;background:#0d0d0d;font-family:Inter,sans-serif;-webkit-font-smoothing:antialiased}}
.sheet{{width:1200px;background:#0d0d0d;padding:56px 60px 40px;color:#fff}}
.kick{{font-size:13px;letter-spacing:2px;color:{OR};font-weight:700}}
h1{{font-family:"Inter Display",Inter,sans-serif;font-size:46px;font-weight:800;letter-spacing:-1.2px;margin:10px 0 30px;line-height:1.1}}
.rule{{display:flex;gap:22px;align-items:flex-start;padding:18px 22px;border:1.5px solid #252525;background:#141414;border-radius:14px;margin-bottom:12px}}
.rule b{{color:{OR};font-size:22px;width:34px;font-weight:800}}
.rule span{{font-size:23px;line-height:1.35;color:#f1f1f1}}
table{{width:100%;border-collapse:separate;border-spacing:0;border:1.5px solid #252525;border-radius:14px;overflow:hidden;background:#141414}}
th{{text-align:left;font-size:13px;letter-spacing:1.5px;text-transform:uppercase;color:#7d7d7d;padding:16px 20px;border-bottom:1.5px solid #252525;font-weight:700}}
td{{font-size:20px;padding:15px 20px;border-bottom:1px solid #222;color:#cfcfcf;line-height:1.35}}
tr:last-child td{{border-bottom:0}}
td:first-child{{color:#fff;font-weight:700}}
.note{{color:#7d7d7d;font-size:16px;margin-top:16px}}
.stats{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:14px}}
.st{{background:#141414;border:1.5px solid #252525;border-radius:14px;padding:22px 22px 18px}}
.st b{{display:block;font-size:46px;font-weight:800;letter-spacing:-1.5px;color:#fff;line-height:1}}
.st span{{display:block;font-size:18px;color:#cfcfcf;margin-top:10px;line-height:1.3}}
.st i{{display:block;font-size:13px;color:#6f6f6f;font-style:normal;margin-top:8px}}
.ft{{display:flex;justify-content:space-between;align-items:center;margin-top:34px;padding-top:18px;border-top:1px solid #222;color:#7d7d7d;font-size:16px;font-weight:600}}
.ft svg{{height:16px;width:auto;color:#cfcfcf;vertical-align:-2px}}
"""

def f3_bonus_html(t):
    label, b = t["bonus"]
    k = b["kind"]
    if k == "rules":
        body = "".join(f'<div class="rule"><b>{i+1:02d}</b><span>{e(r)}</span></div>' for i, r in enumerate(b["rows"]))
    elif k == "table":
        th = "".join(f"<th>{e(c)}</th>" for c in b["cols"])
        trs = "".join("<tr>" + "".join(f"<td>{e(c)}</td>" for c in row) + "</tr>" for row in b["rows"])
        body = f"<table><tr>{th}</tr>{trs}</table>" + (f'<div class="note">{e(b["note"])}</div>' if b.get("note") else "")
    elif k == "stats":
        body = '<div class="stats">' + "".join(f'<div class="st"><b>{e(a)}</b><span>{e(c)}</span><i>{e(s)}</i></div>' for a, c, s in b["rows"]) + "</div>"
    ft = f'<div class="ft"><span>{LOGO_SVG} &nbsp;{C.BRAND}</span><span>{e(C.NAME)} &middot; {e(C.HANDLE)}</span></div>'
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{BONUS_CSS}</style></head><body>'
            f'<div class="sheet"><div class="kick">BONUS &middot; SAVE THIS</div><h1>{e(b["title"])}</h1>{body}{ft}</div>'
            f'<script>document.fonts.ready.then(()=>document.body.dataset.ready="1")</script></body></html>')

def main():
    for d in f1_docs.DOCS: write("f1", d["slug"], f1_html(d))
    for d in f2_swipes.SWIPES: write("f2", d["slug"], f2_html(d))
    for t in f3_threads.THREADS:
        write("f3", t["slug"] + "-hero", f3_hero_html(t))
        write("f3", t["slug"] + "-bonus", f3_bonus_html(t))
    for d in f6_docs.DOCS: write("f6", d["slug"], f6_html(d))
    print("html written to", OUT)

if __name__ == "__main__":
    main()
