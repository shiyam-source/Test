# python3 make-scroll-video.py -> anatomy-scroll.mp4 (1080x1350, X + LinkedIn) and anatomy-long.png
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw

D = os.path.dirname(os.path.abspath(__file__))
L = os.path.join(D, '.long')
m = json.load(open(os.path.join(L, 'meta.json')))
S, W, H = m['S'], m['W'], m['H']
tiles = [Image.open(os.path.join(L, f'tile-{i:02d}.png')).convert('RGB') for i in range(m['tiles'])]
full = Image.new('RGB', (W * S, sum(t.height for t in tiles)), 'white')
y = 0
for t in tiles:
    full.paste(t, (0, y)); y += t.height
full.save(os.path.join(D, 'anatomy-long.png'), optimize=True)

VW, VH, FPS = 1080, 1350, 30
win = VH  # window height in CSS px (page is 1080 wide = video width)
maxy = H - win
SPEED = 150          # CSS px per second while scrolling
HOLD_START, HOLD_STOP, HOLD_END = 3.0, 1.6, 3.5

# build the timeline: list of scroll targets with holds at each section anchor
stops = sorted(set(min(maxy, max(0, s)) for s in m['stops'] if s > 200)) + [maxy]
frames = []                       # y offset (CSS px) per frame
frames += [0.0] * int(HOLD_START * FPS)
cur = 0.0
for s in stops:
    dist = s - cur
    if dist <= 0: continue
    n = max(1, int(dist / SPEED * FPS))
    for i in range(1, n + 1):
        t = i / n
        e = 0.5 - 0.5 * math.cos(math.pi * t)   # ease in-out per leg
        frames.append(cur + dist * e)
    cur = s
    frames += [cur] * int((HOLD_END if s == maxy else HOLD_STOP) * FPS)

out = os.path.join(D, 'anatomy-scroll.mp4')
ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24',
                       '-s', f'{VW}x{VH}', '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'medium',
                       '-crf', '18', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
OR = (238, 98, 22)
for fy in frames:
    top = int(round(fy * S))
    crop = full.crop((0, top, W * S, top + win * S)).resize((VW, VH), Image.LANCZOS)
    d = ImageDraw.Draw(crop)
    prog = fy / maxy if maxy else 1
    d.rectangle([0, VH - 6, VW, VH], fill=(236, 234, 231))
    d.rectangle([0, VH - 6, int(VW * prog), VH], fill=OR)
    ff.stdin.write(crop.tobytes())
ff.stdin.close(); ff.wait()
print('frames', len(frames), 'seconds', round(len(frames) / FPS, 1), 'stops', len(stops))
