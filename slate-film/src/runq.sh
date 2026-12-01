#!/bin/bash
# usage: runq.sh shot1 shot2 ...
cd "$(dirname "$0")"
for sh in "$@"; do rm -rf frames_$sh; node render.mjs "desk.html?shot=$sh" frames_$sh 24 1920 1080 1.5 > log_$sh.txt 2>&1; done
