#!/bin/bash
# usage: mkaudio.sh out.wav chap1 chap2 ...
out=$1; shift; args=(); f=""; n=0
for c in "$@"; do args+=(-i ${ADIR:-/home/claude/tech-expliquee-videos/audio}/${PFX:-rsa}_$c.wav); f+="[$n:a]aresample=24000,apad=pad_dur=0.7[a$n];"; n=$((n+1)); done
cat=""; for i in $(seq 0 $((n-1))); do cat+="[a$i]"; done
ffmpeg -y -loglevel error "${args[@]}" -filter_complex "${f}${cat}concat=n=$n:v=0:a=1[o]" -map "[o]" -ac 1 $out
