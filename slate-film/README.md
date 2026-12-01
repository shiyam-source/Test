# Slate film: code-rendered test

`slate-test-cold-open-and-birth.mp4` is an 18.5s, 1080p, 24fps test of the "Job Description" concept. It covers the cold open (the job description that never ends) and the birth (Slate forms from everything it swallows, then "Day 1.").

Everything is rendered from code. No AI video model is involved.

- `src/shotB.html`: cold open (HTML/CSS, 3D card, motion blur, mockumentary lower third)
- `src/shotA.html`: the birth (three.js; fur shell shader, plush limbs, particles, starfield)
- `src/score.py`: procedural soundtrack and sound design (numpy/scipy)
- `src/render.mjs`: renders a page frame by frame with headless Chromium

Re-render:

```bash
cd slate-film/src && npm install && python3 -m http.server 8765 &
node render.mjs shotB.html framesB 24 1920 1080 1
node render.mjs shotA.html framesA 24 1920 1080 1.5
python3 score.py
ffmpeg -framerate 24 -i framesB/f_%05d.png -framerate 24 -i framesA/f_%05d.png -i score.wav \
  -filter_complex "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]" -map "[v]" -map 2:a \
  -c:v libx264 -crf 17 -c:a aac -b:a 192k out.mp4
```
