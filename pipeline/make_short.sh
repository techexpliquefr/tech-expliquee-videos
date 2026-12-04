#!/bin/bash
# usage: ./make_short.sh <key> <outname>   (needs ep.json[<key>_fr], gaps_ep.json[<key>_fr], audio/<key>_fr.wav in repo, covers2 entry <key>, scenes_<key> in gen.py)
set -e
K=$1; OUT=$2; T=/home/claude/te; R=/home/claude/tech-expliquee-videos
cd $T
python3 caps.py ${K}_fr >/dev/null && sed -i "s/\([0-9]\)_\([0-9]\)/\1 \2/g" prev/${K}_fr.caps.json
python3 gen.py $K fr "$(cat prev/${K}_fr.dur.json)" "$(cat prev/${K}_fr.caps.json)"
python3 covers2.py && python3 snap_cover.py $K
python3 shoot.py --video $T/pages/${K}_fr.html $T/out/${K}_v.mp4
cd out
ffmpeg -y -loglevel error -i ${K}_v.mp4 -i $R/audio/${K}_fr.wav -c:v copy -c:a aac -b:a 160k -af "loudnorm=I=-14:TP=-1.5:LRA=11" -shortest ${K}_m.mp4
ffmpeg -y -loglevel error -loop 1 -framerate 30 -t 0.3 -i ../covers2/$K.png -f lavfi -t 0.3 -i anullsrc=r=48000:cl=stereo -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -r 30 -c:a aac -ar 48000 ${K}_c.mp4
ffmpeg -y -loglevel error -i ${K}_c.mp4 -i ${K}_m.mp4 -filter_complex "[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 160k $OUT.mp4
cp $OUT.mp4 $R/videos/ && cp ../covers2/$K.png $R/covers/dark/
ffprobe -v error -show_entries format=duration -of csv=p=0 $OUT.mp4
