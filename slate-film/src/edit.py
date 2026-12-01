"""Edit decision list + segment builder for the Slate hybrid film.

Each segment becomes a 1920x1080 / 24 fps intermediate (video only). AI clips are conformed
(scale/crop, grade, grain, letterbox) and get overlays; code shots come from PNG frame folders.
Writes timeline.json (segment starts) for the score. Usage: python3 edit.py [only-missing]
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
AI = os.path.join(ROOT, '..', 'ai')
SEG = os.path.join(ROOT, 'seg'); os.makedirs(SEG, exist_ok=True)
FPS = 24

# (id, kind, source, in, out, overlays[(png, rel_start, rel_end)], note)
EDL = [
    ('01_dana',      'ai',   'dana',     0.40, 3.80, [('lt_dana', 0.2, 3.0), ('sub_dana1', 0.5, 2.5)]),
    ('02_jd',        'code', 'Bclean',   0.60, 7.00, []),
    ('03_dana',      'ai',   'dana',     3.80, 7.60, [('sub_dana2', 0.3, 2.3)]),
    ('04_titles',    'code', 'Bclean',   7.00, 8.50, []),
    ('05_birth',     'code', 'A',        0.00, 10.0, []),
    ('06_priya',     'ai',   'priya',    0.00, 4.00, [('lt_priya', 0.2, 3.4), ('sub_priya1', 0.0, 2.05), ('sub_priya2', 2.1, 3.9)]),
    ('07_coffee',    'code', 'coffee',   0.00, 4.60, []),
    ('08_sip',       'ai',   'priya',    4.30, 6.40, []),
    ('09_party',     'ai',   'tom',      0.00, 3.00, [('cap_party', 0.2, 2.8)]),
    ('10_night',     'code', 'night',    0.00, 4.40, []),
    ('11_tom',       'ai',   'tom',      3.20, 10.10, [('lt_tom', 0.2, 3.0), ('sub_tom1', 0.3, 1.8), ('sub_tom2', 2.7, 3.8), ('sub_tom3', 4.5, 6.8)]),
    ('12_cv',        'code', 'cv',       0.00, 6.20, []),
    ('13_tabs',      'code', 'tabs',     0.00, 6.50, []),
    ('14_crisis',    'code', 'crisis',   0.00, 6.00, []),
    ('15_dm',        'code', 'dm',       0.00, 8.00, []),
    ('16_graph',     'code', 'graph',    0.00, 5.20, []),
    ('17_hearts',    'code', 'hearts',   0.00, 3.20, []),
    ('18_ooo',       'code', 'ooo',      0.00, 5.20, []),
    ('19_saturday',  'code', 'saturday', 0.00, 4.40, []),
    ('20_lock',      'code', 'lock',     0.00, 4.60, []),
    ('21_quote',     'code', 'quote',    0.00, 4.80, []),
    ('22_endcard',   'code', 'endcard',  0.00, 8.50, []),
]

def frames_dir(src):
    return os.path.join(ROOT, {'A': 'framesA', 'Bclean': 'frames_Bclean'}.get(src, f'frames_{src}'))

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-2000:]); raise SystemExit(f'ffmpeg failed: {cmd[-1]}')

def build(seg, only_missing):
    sid, kind, src, a, b, ovs = seg
    out = os.path.join(SEG, sid + '.mp4')
    if only_missing and os.path.exists(out): return out
    n = round((b - a) * FPS)
    enc = ['-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', str(FPS), '-an', out]
    if kind == 'code':
        d = frames_dir(src); start = round(a * FPS)
        if not os.path.isdir(d) or len(os.listdir(d)) < start + n:
            print(f'  skip {sid}: frames not ready'); return None
        run(['ffmpeg', '-y', '-loglevel', 'error', '-framerate', str(FPS), '-start_number', str(start), '-i', f'{d}/f_%05d.png',
             '-frames:v', str(n)] + enc)
    else:
        inputs = ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', os.path.join(AI, src + '.mp4')]
        fc = ('[0:v]scale=1920:-2:flags=lanczos,crop=1920:1080,fps=24,'
              'eq=contrast=1.05:saturation=0.94:gamma=0.98,colorbalance=rs=0.02:bs=-0.02,'
              'noise=alls=6:allf=t,'
              'drawbox=x=0:y=0:w=iw:h=103:color=black:t=fill,drawbox=x=0:y=ih-103:w=iw:h=103:color=black:t=fill[v0]')
        last = 'v0'
        for i, (png, s, e) in enumerate(ovs):
            inputs += ['-loop', '1', '-t', f'{b - a:.3f}', '-i', os.path.join(ROOT, 'ov', png + '.png')]
            fc += (f';[{i + 1}:v]format=rgba,fade=t=in:st={s}:d=0.18:alpha=1,fade=t=out:st={max(s, e - 0.18)}:d=0.18:alpha=1[o{i}]'
                   f';[{last}][o{i}]overlay=0:0:shortest=1[v{i + 1}]')
            last = f'v{i + 1}'
        run(['ffmpeg', '-y', '-loglevel', 'error'] + inputs + ['-filter_complex', fc, '-map', f'[{last}]', '-frames:v', str(n)] + enc)
    return out

if __name__ == '__main__':
    only_missing = 'only-missing' in sys.argv
    t = 0.0; timeline = []; ready = True
    for seg in EDL:
        out = build(seg, only_missing)
        if out is None: ready = False
        d = round((seg[4] - seg[3]) * FPS) / FPS
        timeline.append({'id': seg[0], 'kind': seg[1], 'src': seg[2], 'in': seg[3], 'out': seg[4], 'start': round(t, 4), 'dur': d})
        t += d
    json.dump({'total': t, 'segments': timeline}, open(os.path.join(ROOT, 'timeline.json'), 'w'), indent=1)
    print(f'timeline total {t:.2f}s; all segments ready: {ready}')
    if ready:
        with open(os.path.join(SEG, 'list.txt'), 'w') as f:
            for seg in EDL: f.write(f"file '{seg[0]}.mp4'\n")
        run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', os.path.join(SEG, 'list.txt'), '-c', 'copy', os.path.join(ROOT, 'film_video.mp4')])
        print('wrote film_video.mp4')
