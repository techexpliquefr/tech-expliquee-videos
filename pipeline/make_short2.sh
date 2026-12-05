#!/bin/bash
# v2 (5 déc. 2026) : thème sombre, PAS de cover collée au début (le 1er frame = l'accroche),
# musique de fond (pipeline/music/bed.mp3, -20 dB environ) + "whoosh" à chaque changement de scène.
# usage: ./make_short2.sh <key> <outname>
set -e
K=$1; OUT=$2; T=/home/claude/te; R=/home/claude/tech-expliquee-videos
cd $T; mkdir -p prev pages out covers2
python3 caps.py ${K}_fr >/dev/null && sed -i "s/\([0-9]\)_\([0-9]\)/\1 \2/g" prev/${K}_fr.caps.json
TE_THEME=dark python3 gen.py $K fr "$(cat prev/${K}_fr.dur.json)" "$(cat prev/${K}_fr.caps.json)"
python3 covers2.py && python3 snap_cover.py $K
python3 shoot.py --video $T/pages/${K}_fr.html $T/out/${K}_v.mp4
cd out
# whoosh (bruit filtré, 0,35 s) + impact au début
[ -f whoosh.wav ] || ffmpeg -y -loglevel error -f lavfi -i "anoisesrc=d=0.35:c=pink:a=0.6" -af "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.12,afade=t=out:st=0.12:d=0.23,volume=0.5" -ar 48000 -ac 2 whoosh.wav
STARTS=$(python3 -c "import json;d=json.load(open('../prev/${K}_fr.dur.json'));t=0;o=[]
for x in d[:-1]: t+=x;o.append(str(int(max(0,t-0.15)*1000)))
print(' '.join(o))")
INPUTS=""; FILT=""; i=2
for ms in $STARTS; do INPUTS="$INPUTS -i whoosh.wav"; FILT="$FILT[$i:a]adelay=${ms}|${ms}[w$i];"; i=$((i+1)); done
MIX=""; for j in $(seq 2 $((i-1))); do MIX="$MIX[w$j]"; done
N=$((i))
ffmpeg -y -loglevel error -i $R/audio/${K}_fr.wav -stream_loop -1 -i $R/pipeline/music/bed.mp3 $INPUTS -filter_complex \
"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.0[v];[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=0.13[m];$FILT[v][m]${MIX}amix=inputs=$((N-0)):duration=first:normalize=0[a]" \
-map "[a]" -c:a pcm_s16le ${K}_mix.wav
ffmpeg -y -loglevel error -i ${K}_v.mp4 -i ${K}_mix.wav -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k -af "loudnorm=I=-14:TP=-1.5:LRA=11" -shortest $OUT.mp4
cp $OUT.mp4 $R/videos/ && cp ../covers2/$K.png $R/covers/dark/
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT.mp4
