#!/bin/bash
# Assemble master + web version + cutdowns. Run after all frames are rendered.
set -e
cd "$(dirname "$0")"
OUT=${OUT:-$(cd ..; pwd)}
mkdir -p "$OUT/cutdowns"
python3 edit.py only-missing
python3 score2.py
# master: high quality
ffmpeg -y -loglevel error -i film_video.mp4 -i film_audio.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -preset slow -tune film \
  -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart master.mp4
# web version for the repo (stays under GitHub's 100 MB file limit): 2-pass ~6.2 Mbps
ffmpeg -y -loglevel error -i master.mp4 -c:v libx264 -b:v 6200k -preset slow -pass 1 -passlogfile p2 -an -f mp4 /dev/null
ffmpeg -y -loglevel error -i master.mp4 -c:v libx264 -b:v 6200k -preset slow -pass 2 -passlogfile p2 -c:a aac -b:a 160k -movflags +faststart "$OUT/slate-the-job-description.mp4"
# cutdowns: segment range + 2.9s "Hire Slate" tag from the end card
TAG_START=$(python3 -c "import json;t=json.load(open('timeline.json'));s={x['id']:x for x in t['segments']};print(s['22_endcard']['start']+5.6)")
cut () { # name startSeg endSeg
  read A B < <(python3 -c "import json;t=json.load(open('timeline.json'));s={x['id']:x for x in t['segments']};print(s['$2']['start'], s['$3']['start']+s['$3']['dur'])")
  ffmpeg -y -loglevel error -i master.mp4 -filter_complex \
   "[0:v]trim=$A:$B,setpts=PTS-STARTPTS[v1];[0:a]atrim=$A:$B,asetpts=PTS-STARTPTS,afade=t=in:d=0.05[a1];\
    [0:v]trim=$TAG_START:$(python3 -c "print($TAG_START+2.9)"),setpts=PTS-STARTPTS,fade=t=in:d=0.25[v2];\
    [0:a]atrim=$TAG_START:$(python3 -c "print($TAG_START+2.9)"),asetpts=PTS-STARTPTS[a2];\
    [v1][a1][v2][a2]concat=n=2:v=1:a=1[v][a]" \
   -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT/cutdowns/$1.mp4"
}
cut slate-cutdown-job-description 01_dana 04_titles
cut slate-cutdown-coffee 06_priya 08_sip
cut slate-cutdown-312am 14_crisis 16_graph
ls -la master.mp4 "$OUT"/*.mp4 "$OUT"/cutdowns/*.mp4
