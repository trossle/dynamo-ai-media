#!/bin/bash
# two-pass-ish: measure, then gain + limiter to land at -14 LUFS
f="$1"; I=$(ffmpeg -i "$f" -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | tail -1 | awk '{print $2}')
G=$(python3 -c "print(round(-14-($I),2))")
ffmpeg -v error -y -i "$f" -c:v copy -af "volume=${G}dB,alimiter=limit=0.89:level=false" -c:a aac -b:a 160k -movflags +faststart "${f%.mp4}_n.mp4" && mv "${f%.mp4}_n.mp4" "$f"
echo "$f was $I, gain $G, now $(ffmpeg -i "$f" -af ebur128 -f null - 2>&1 | grep -A1 'Integrated loudness' | tail -1 | awk '{print $2}')"
