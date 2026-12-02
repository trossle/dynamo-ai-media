#!/bin/bash
# vomix.sh <reel dir> <vo mp3> <out mp4>
set -e; D=$1; VO=$2; OUT=$3; cd $D
bash /home/claude/storyfinal.sh $D $D/music-only.mp4 >/dev/null
PK=$(ffmpeg -i $VO -af volumedetect -f null - 2>&1 | grep max_volume | awk '{print $5}')
G=$(python3 -c "print(round(-3.1-($PK),2))")
ffmpeg -y -loglevel error -i music-only.mp4 -i $VO -filter_complex "[1:a]aresample=48000,volume=${G}dB,highpass=f=75,equalizer=f=3200:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=3:attack=4:release=90:makeup=1.5,adelay=250:all=1[v];[0:a]aresample=48000[m];[m][v]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[o]" -map 0:v -map "[o]" -c:v copy -c:a aac -b:a 160k -movflags +faststart "$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$OUT"; ls -la "$OUT"
