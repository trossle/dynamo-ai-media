#!/bin/bash
set -e
D=$1; OUT=$2; cd $D
ls scene*.mp4 | sort -V | sed "s/^/file '/; s/$/'/" > list.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i list.txt -c copy video.mp4
ffmpeg -y -loglevel error -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 24 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart "$OUT"
ls -la "$OUT"; ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"
