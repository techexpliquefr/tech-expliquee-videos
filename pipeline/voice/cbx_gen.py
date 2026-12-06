"""Genere la narration avec la voix clonee (Chatterbox Multilingual, fr).
usage: cbx/bin/python cbx_gen.py <paras_tts.json> <ref.wav> <out.wav>
Ecrit out.wav (24 kHz) + out.wav.json {dur, starts[]} (debut de chaque paragraphe)."""
import sys, json, torch, numpy as np, soundfile as sf, time
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
paras=json.load(open(sys.argv[1])); ref=sys.argv[2]; out=sys.argv[3]
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu'); sr=m.sr
pieces=[]; starts=[]; cur=0.0; gap=np.zeros(int(0.35*sr),dtype=np.float32)
for i,p in enumerate(paras):
    t=time.time()
    nw=len(p.split()); lo,hi=nw/4.2, nw/1.8+1.5   # duree plausible (s) ; hors bornes = hallucination / coupure
    for essai in range(4):
        w=m.generate(p, language_id='fr', audio_prompt_path=ref, exaggeration=0.45, cfg_weight=0.5).squeeze(0).numpy().astype(np.float32)
        a=np.abs(w); idx=np.where(a>a.max()*0.02)[0]; w=w[max(0,idx[0]-int(0.03*sr)):idx[-1]+int(0.08*sr)]
        if lo <= len(w)/sr <= hi: break
        print('  rejet', i, round(len(w)/sr,1), 's (attendu', round(lo,1), '-', round(hi,1), ') -> nouvel essai', flush=True)
    starts.append(round(cur,3)); pieces.append(w); cur+=len(w)/sr
    if i<len(paras)-1: pieces.append(gap); cur+=len(gap)/sr
    print(i, round(len(w)/sr,2),'s', round(time.time()-t),'s', flush=True)
y=np.concatenate(pieces); sf.write(out,y,sr)
json.dump({'dur':len(y)/sr,'starts':starts},open(out+'.json','w')); print('total',round(len(y)/sr,1))
