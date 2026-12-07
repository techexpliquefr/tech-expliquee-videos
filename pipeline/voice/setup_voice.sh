#!/bin/bash
# Installe Chatterbox Multilingual (MIT) dans /home/claude/voice/cbx + dechiffre la voix de reference.
# usage: ./setup_voice.sh <CLE>   (la CLE est dans le doc du Project claude.ai "voix/cle_voix.txt")
set -e
CLE="$1"; [ -z "$CLE" ] && { echo "CLE manquante"; exit 1; }
V=/home/claude/voice; mkdir -p $V; cd $V
command -v uv >/dev/null || pip install --break-system-packages -q uv
[ -d cbx ] || uv venv -q -p 3.12 cbx
source cbx/bin/activate
uv pip install -q chatterbox-tts==0.1.7 "setuptools<81" soundfile librosa faster-whisper noisereduce num2words
deactivate
printf %s "$CLE" > /tmp/cle_voix
openssl enc -d -aes-256-cbc -pbkdf2 -iter 200000 -in /home/claude/tech-expliquee-videos/pipeline/voice/voix_ref.opus.enc -out $V/voix_ref.opus -pass file:/tmp/cle_voix
rm -f /tmp/cle_voix
ffmpeg -y -loglevel error -i $V/voix_ref.opus -ac 1 -ar 24000 $V/ref_cbx.wav
$V/cbx/bin/python /home/claude/tech-expliquee-videos/pipeline/voice/clean_audio.py ref $V/ref_cbx.wav $V/ref_cbx_clean.wav
echo "voix prete: $V/ref_cbx.wav"
