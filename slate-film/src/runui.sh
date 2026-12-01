#!/bin/bash
cd "$(dirname "$0")"
for sh in cv crisis dm graph ooo lock quote; do rm -rf frames_$sh; node render.mjs "ui.html?shot=$sh" frames_$sh 24 1920 1080 1 > log_$sh.txt 2>&1; done
rm -rf frames_Bclean; node render.mjs "shotB.html?clean=1" frames_Bclean 24 1920 1080 1 > log_Bclean.txt 2>&1
