"""Remplace l'etape TTS Gemini pour un Short : voix clonee + gaps_ep.json + controle par transcription.
usage: /home/claude/voice/cbx/bin/python voice_short.py <cle> '<json paragraphes TTS (nombres en lettres)>'
Produit /home/claude/tech-expliquee-videos/audio/<cle>_fr.wav et l'entree gaps_ep.json["<cle>_fr"]."""
import sys, json, subprocess, os
k=sys.argv[1]; paras=json.loads(sys.argv[2])
V='/home/claude/voice'; R='/home/claude/tech-expliquee-videos'; T='/home/claude/te'
json.dump(paras,open(f'{V}/{k}_tts.json','w'),ensure_ascii=False)
PY=f'{V}/cbx/bin/python'; C=f'{R}/pipeline/voice/clean_audio.py'; REF=f'{V}/ref_cbx_clean.wav'
if not os.path.exists(REF): subprocess.run([PY,C,'ref',f'{V}/ref_cbx.wav',REF],check=True)  # reference sans musique ni souffle
subprocess.run([f'{V}/cbx/bin/python', f'{R}/pipeline/voice/cbx_gen.py', f'{V}/{k}_tts.json', REF, f'{V}/{k}_raw.wav'], check=True)
os.replace(f'{V}/{k}_raw.wav.json',f'{V}/{k}.wav.json')
subprocess.run([PY,C,'out',f'{V}/{k}_raw.wav',f'{V}/{k}.wav'],check=True)  # debruitage + silences nets
d=json.load(open(f'{V}/{k}.wav.json'))
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{V}/{k}.wav','-af','highpass=f=60','-ar','24000','-ac','1',f'{R}/audio/{k}_fr.wav'],check=True)
G=json.load(open(f'{T}/gaps_ep.json')); G[f'{k}_fr']={'dur':d['dur'],'gaps':[[round(s-0.35,3),0.35] for s in d['starts'][1:]]}
json.dump(G,open(f'{T}/gaps_ep.json','w'),indent=1)
# controle : transcription (verifier mots manquants / repetitions)
from faster_whisper import WhisperModel
import soundfile as sf, librosa
y,sr=sf.read(f'{V}/{k}.wav',dtype='float32'); y=librosa.resample(y,orig_sr=sr,target_sr=16000)
seg,_=WhisperModel('small',device='cpu',compute_type='int8').transcribe(y,language='fr')
print('TRANSCRIPTION:', ' '.join(s.text.strip() for s in seg))
print('DUREE:', round(d['dur'],1),'s')
