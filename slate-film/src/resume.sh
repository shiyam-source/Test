#!/bin/bash
# usage: resume.sh shot:dur ...  — renders only the frames that are missing
cd "$(dirname "$0")"
for spec in "$@"; do sh=${spec%%:*}; dur=${spec##*:}; mkdir -p frames_$sh
  n=$(ls frames_$sh | wc -l); start=$(python3 -c "print($n/24)")
  node render.mjs "desk.html?shot=$sh" frames_$sh 24 1920 1080 1.5 $start $dur >> log_$sh.txt 2>&1
done
