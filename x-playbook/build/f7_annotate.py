#!/usr/bin/env python3
"""Format 7 assets: a real screenshot of the source page with a red box and red arrows, as in the original.

Inputs: build/f7src/<slug>.jpg (2x capture of the source page) and <slug>.meta.json (phrase positions in CSS px,
relative to the capture). Captures come from bin/capture_f7 (Apify playwright-scraper); see render_all.sh.
Output: build/html/f7/<slug>.html, shot by shoot.js into assets/f7/<slug>.png.
"""
import json, math, os, sys
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from build_html import LOGO_SVG, C, e, write  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "content"))
import f7_threads  # noqa: E402

SRC = os.path.join(HERE, "f7src")
RED = "#E8234A"
# Per-shot framing tweaks in CSS px: extra room below the last mark, and a horizontal crop.
EXTRA_BOTTOM = {"f7-08-moonshot": 120, "f7-06-rankscope": 330, "f7-07-loop-earplugs": -122}
TOP_PAD = {"f7-06-rankscope": 60}
CROP_X = {"f7-08-moonshot": (45, 642)}
ANGLES = {"f7-07-loop-earplugs": [58, 72]}   # degrees from straight below; +ve = tail to the right
ARROW_LEN = {"f7-07-loop-earplugs": 64}
SNAP_OFF = {"f7-07-loop-earplugs"}
MIN_H = {"f7-07-loop-earplugs": 0.45, "f7-09-search-console": 0.4}      # min height as a share of width
WINDOW = {"f7-10-x-algorithm": (900, 950), "f7-09-search-console": (500, 400)}  # arrows kept within (above, below) the box
# Hand-framed shots (CSS px of the capture): the stat card is part of an image grid the phrase search can't box.
MANUAL = {"f7-03-openai-1b": dict(crop=(0, 480, 792, 1228), box=(400.5, 742, 179, 129.5), arrows=[(229, 1120.9, 165, 30)])}


def brightness(path):
    from PIL import Image
    im = Image.open(path).convert("L").resize((64, 64))
    px = list(im.tobytes())
    return sum(px) / len(px)


def union(lines, pad):
    py = min(pad * 0.8, max(4, lines[0]["h"] * 0.3))
    x0 = min(l["x"] for l in lines) - pad
    y0 = min(l["y"] for l in lines) - py
    x1 = max(l["x"] + l["w"] for l in lines) + pad
    y1 = max(l["y"] + l["h"] for l in lines) + py
    return x0, y0, x1, y1


def arrow(tx, ty, ang_deg, length=86):
    """Arrow whose head touches (tx, ty), coming from angle ang_deg (0 = from straight below, +ve = from the right)."""
    a = math.radians(ang_deg)
    sx, sy = tx + math.sin(a) * length, ty + math.cos(a) * length
    # head: filled triangle
    dx, dy = tx - sx, ty - sy
    n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
    hl, hw = 17, 9
    bx, by = tx - ux * hl, ty - uy * hl
    p1 = (bx + -uy * hw, by + ux * hw); p2 = (bx - -uy * hw, by - ux * hw)
    return (f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{bx + ux*2:.1f}" y2="{by + uy*2:.1f}" stroke="{RED}" '
            f'stroke-width="5" stroke-linecap="round"/>'
            f'<polygon points="{tx:.1f},{ty:.1f} {p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}" fill="{RED}" '
            f'stroke="{RED}" stroke-width="2" stroke-linejoin="round"/>')


def _quiet_row(rows, y, W):
    """Std-dev of pixel row y (CSS px) of the 2x image: low = blank gap between lines."""
    r = rows[min(max(int(y * 2), 0), len(rows) - 1)]
    mu = sum(r) / len(r)
    return (sum((v - mu) ** 2 for v in r) / len(r)) ** 0.5


def trim(m, jpg, W, H):
    """Crop to the annotated area plus context, snapping both edges to blank rows so no line is cut in half."""
    from PIL import Image
    im = Image.open(jpg).convert("L")
    im = im.resize((im.width // 4, im.height))  # keep vertical resolution
    px = list(im.tobytes())
    rows = [px[i * im.width:(i + 1) * im.width] for i in range(im.height)]
    marks = [m["box"]] + [a for a in (m.get("arrows") or []) if a and 0 <= a["lines"][0]["y"] < H - 40]
    t = min(k["y"] for k in marks) - TOP_PAD.get(m.get("slug", ""), 190)
    btm = max(k["y"] + k["h"] for k in marks) + 150 + EXTRA_BOTTOM.get(m.get("slug", ""), 0)
    min_h = MIN_H.get(m.get("slug", ""), 0.62) * W
    if btm - t < min_h:
        btm = t + min_h
    t, btm = max(0, t), min(H, btm)

    def snap(y, lo, hi, prefer_out):
        best, bv = y, 1e9
        for yy in range(int(lo), int(hi)):
            if 0 <= yy < H:
                v = _quiet_row(rows, yy, W) + abs(yy - y) * 0.02
                if v < bv:
                    best, bv = yy, v
        return best
    t = 0 if t < 30 else snap(t, t - 60, t + 30, True)
    if m.get("slug") not in SNAP_OFF:
        btm = H if btm > H - 30 else snap(btm, btm - 30, btm + 80, True)
    oy, nh = t, btm - t

    def sh(o):
        if not o:
            return o
        o = dict(o, y=o["y"] - oy)
        o["lines"] = [dict(l, y=l["y"] - oy) for l in o["lines"]]
        return o
    m = dict(m, box=sh(m["box"]), arrows=[sh(a) for a in (m.get("arrows") or [])])
    return m, nh, oy


def build(p):
    slug = p["slug"]
    jpg, meta = os.path.join(SRC, slug + ".jpg"), os.path.join(SRC, slug + ".meta.json")
    if not (os.path.exists(jpg) and os.path.exists(meta)):
        print("skip (no capture)", slug)
        return False
    m = json.load(open(meta))
    W, H = m["clip"]["width"], m["clip"]["height"]
    dark = brightness(jpg) < 110
    m["slug"] = slug
    if slug in MANUAL:
        mm = MANUAL[slug]
        r = lambda x, y, w, h: dict(x=x, y=y, w=w, h=h, lines=[dict(x=x, y=y, w=w, h=h)])
        m = dict(m, box=r(*mm["box"]), arrows=[r(*a) for a in mm["arrows"]])
        x0, y0, x1, y1 = mm["crop"]
        CROP_X[slug] = (x0, x1)
        oy, H = y0, y1 - y0
        m["box"] = dict(m["box"], y=m["box"]["y"] - oy, lines=[dict(l, y=l["y"] - oy) for l in m["box"]["lines"]])
        m["arrows"] = [dict(a, y=a["y"] - oy, lines=[dict(l, y=l["y"] - oy) for l in a["lines"]]) for a in m["arrows"]]
    else:
        by = m["box"]["y"]
        up, down = WINDOW.get(slug, (500, 950))
        m["arrows"] = [a if a and by - up <= a["y"] <= by + down else None for a in (m.get("arrows") or [])]
        m, H, oy = trim(m, jpg, W, H)
    ox = 0
    if slug in CROP_X:
        ox, x1 = CROP_X[slug]
        W = x1 - ox
        def shx(o):
            if not o:
                return o
            o = dict(o, x=o["x"] - ox)
            o["lines"] = [dict(l, x=l["x"] - ox) for l in o["lines"]]
            return o
        m = dict(m, box=shx(m["box"]), arrows=[shx(a) for a in (m.get("arrows") or [])])
    svg = []
    bx0, by0, bx1, by1 = union(m["box"]["lines"], 12)
    bx0, by0 = max(bx0, 6), max(by0, 6)
    bx1, by1 = min(bx1, W - 6), min(by1, H - 6)
    svg.append(f'<rect x="{bx0:.1f}" y="{by0:.1f}" width="{bx1-bx0:.1f}" height="{by1-by0:.1f}" rx="7" '
               f'fill="none" stroke="{RED}" stroke-width="5"/>')
    angles = ANGLES.get(slug, [-38, 32, -8, 40])
    alen = ARROW_LEN.get(slug, 86)
    for i, a in enumerate(m.get("arrows") or []):
        if not a:
            continue
        l0 = a["lines"][0]
        if l0["y"] < 0 or l0["y"] > H - 40:
            continue
        # skip arrows whose target sits inside the red box
        cx, cy = l0["x"] + l0["w"] / 2, l0["y"] + l0["h"] / 2
        if by0 <= cy <= by1 and bx0 <= cx <= bx1:
            continue
        tx = l0["x"] + min(l0["w"] * 0.45, 70)
        ty = l0["y"] + l0["h"] + 2
        ang = angles[i % len(angles)]
        sx = tx + math.sin(math.radians(ang)) * alen
        if sx < 14 or sx > W - 14:
            ang = -ang
        if ty + math.cos(math.radians(ang)) * alen + 6 > H:  # no room below: point down from above
            ty = l0["y"] - 2
            ang = 180 - ang
        svg.append(arrow(tx, ty, ang, alen))
    bg, fg, mut, line = (("#111", "#f2f2f2", "#9a9a9a", "#2a2a2a") if dark
                         else ("#fafafa", "#111", "#6b6b6b", "#e6e6e6"))
    domain = urlparse(p["shot"]["url"]).netloc.replace("www.", "")
    if "x.com" in domain:
        domain = "x.com/" + p["shot"]["url"].split("/")[3]
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Inter;src:local('Inter')}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{background:#777;font-family:Inter,'Liberation Sans',sans-serif}}
.shot{{width:{W}px;background:{bg}}}
.img{{position:relative;width:{W}px;height:{H}px;background:url('../../f7src/{slug}.jpg') -{ox}px -{oy}px/{m['clip']['width']}px {m['clip']['height']}px no-repeat}}
svg{{position:absolute;inset:0;overflow:visible}}
.ft{{height:46px;display:flex;align-items:center;justify-content:space-between;padding:0 22px;border-top:1px solid {line};
     font-size:13px;color:{mut}}}
.ft .l{{display:flex;align-items:center;gap:8px;color:{fg}}}
.ft .l svg{{position:static;height:15px;width:auto;color:{fg}}}
.ft b{{color:{fg};font-weight:600}}
</style></head><body>
<div class="shot"><div class="img"><svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{''.join(svg)}</svg></div>
<div class="ft"><span class="l">{LOGO_SVG}<b>{e(C.BRAND)}</b></span><span>Source: {e(domain)}</span>
<span><b>{e(C.NAME)}</b> &middot; {e(C.HANDLE)}</span></div></div>
<script>const i=new Image();i.onload=()=>document.body.dataset.ready='1';i.src='../../f7src/{slug}.jpg';</script>
</body></html>"""
    write("f7", slug, doc)
    return True


if __name__ == "__main__":
    n = sum(build(p) for p in f7_threads.POSTS)
    print(n, "f7")
