#!/bin/bash
# finish.sh raw.mp4 out.mp4 hero_sec cta_sec
set -e
ffmpeg -v error -y -i "$1" -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 44100 -c:a aac -b:a 160k -movflags +faststart "$2"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$2")
mkdir -p qc; rm -f qc/*.png; i=0
for t in 0 0.5 1.5 3 $(python3 -c "print($D/2)") $3 $4 $(python3 -c "print($D-0.2)"); do
  ffmpeg -v error -y -ss $t -i "$2" -frames:v 1 -vf scale=360:-1 qc/$i.png; i=$((i+1)); done
python3 -c "
from PIL import Image,ImageDraw
ims=[Image.open(f'qc/{i}.png') for i in range(8)]; w,h=ims[0].size
s=Image.new('RGB',(w*4,h*2))
for i,im in enumerate(ims): s.paste(im,((i%4)*w,(i//4)*h))
s.save('qc/sheet.png')"
ffmpeg -v error -i "$2" -af ebur128=framelog=quiet -f null - 2>&1 | grep -E "^\s+I:" | head -1
echo "dur $D size $(du -h $2 | cut -f1)"
