"""Genere la narration avec la voix clonee (Chatterbox Multilingual, fr).
usage: cbx/bin/python cbx_gen.py <paras_tts.json> <ref.wav> <out.wav>
Ecrit out.wav (24 kHz) + out.wav.json {dur, starts[]} (debut de chaque paragraphe)."""
import sys, json, torch, numpy as np, soundfile as sf, time
torch.set_num_threads(2)
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
paras=json.load(open(sys.argv[1])); ref=sys.argv[2]; out=sys.argv[3]
m=ChatterboxMultilingualTTS.from_pretrained(device='cpu'); sr=m.sr
import gc; torch.set_grad_enabled(False)
m.prepare_conditionals(ref, exaggeration=0.45)  # une seule fois (evite la fuite memoire)
# controle par transcription de chaque paragraphe (relance si le texte prononce ne correspond pas)
import re, difflib, unicodedata, librosa
from faster_whisper import WhisperModel
from num2words import num2words
W=WhisperModel('small',device='cpu',compute_type='int8')
def norm(t):
    t=re.sub(r'(\d+)[,.](\d+)', lambda g: num2words(int(g.group(1)),lang='fr')+' virgule '+num2words(int(g.group(2)),lang='fr'), t.replace('\u202f','').replace(' 000',' mille'))
    t=re.sub(r'\d+', lambda g: num2words(int(g.group(0)),lang='fr'), t)
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if unicodedata.category(c)!='Mn')
    return re.sub(r'[^a-z]+','',t)
def score(w,p):
    y=librosa.resample(w,orig_sr=sr,target_sr=16000)
    seg,_=W.transcribe(y,language='fr',beam_size=1,word_timestamps=True)
    seg=list(seg); words=[x for s_ in seg for x in (s_.words or [])]
    h=' '.join(x.text for x in seg)
    return difflib.SequenceMatcher(None,norm(h),norm(p)).ratio(), h, words
def trim_words(w,words):
    """7 dec. : le modele continue de marmonner apres la phrase (bruit grave, 1 a 5 s).
    On coupe juste apres le dernier mot reconnu et on raccourcit les blancs > 0,45 s entre les mots."""
    if not words: return w, 0.0
    longest=max(x.end-x.start for x in words)
    keep=[(0.0, words[0].end)]  # ne jamais couper le debut : Whisper rate parfois les premiers mots (7 dec.)
    for a,b in zip(words,words[1:]):
        seg_=w[int((a.end+0.05)*sr):int((b.start-0.05)*sr)]
        quiet=len(seg_)>0 and np.sqrt(np.mean(seg_**2))<0.03*np.abs(w).max()  # vrai blanc, pas un mot rate par Whisper
        if b.start-a.end>0.45 and quiet: keep[-1]=(keep[-1][0], a.end+0.12); keep.append((b.start-0.12, b.end))
        else: keep[-1]=(keep[-1][0], b.end)
    keep[-1]=(keep[-1][0], min(len(w)/sr, keep[-1][1]+0.25))
    out=[]; f=int(0.012*sr)
    for k,(a,b) in enumerate(keep):
        c=w[int(a*sr):int(b*sr)].copy()
        if len(c)>2*f: c[:f]*=np.linspace(0,1,f); c[-f:]*=np.linspace(1,0,f)
        out.append(c)
        if k<len(keep)-1: out.append(np.zeros(int(0.25*sr),np.float32))
    return np.concatenate(out), longest
pieces=[]; starts=[]; cur=0.0; gap=np.zeros(int(0.35*sr),dtype=np.float32)
for i,p in enumerate(paras):
    t=time.time()
    nw=len(p.split()); lo,hi=nw/4.2, nw/1.8+1.5   # duree plausible (s) ; hors bornes = hallucination / coupure
    best=None
    for essai in range(4):
        w=m.generate(p, language_id='fr', exaggeration=0.45, cfg_weight=0.5).squeeze(0).numpy().astype(np.float32)
        a=np.abs(w); idx=np.where(a>a.max()*0.02)[0]; w=w[max(0,idx[0]-int(0.03*sr)):idx[-1]+int(0.08*sr)]
        if not (lo <= len(w)/sr <= hi):
            print('  rejet duree', i, round(len(w)/sr,1), 's (attendu', round(lo,1), '-', round(hi,1), ')', flush=True); continue
        sc,h,words=score(w,p)
        w,longest=trim_words(w,words)
        if longest>1.2: sc-=0.1; print('  mot etire', i, round(longest,1), 's', flush=True)  # marmonnement dans un mot
        if best is None or sc>best[0]: best=(sc,w)
        if sc>=0.92: break
        print('  rejet texte', i, round(sc,2), '|', h.strip()[:120], flush=True)
    if best is not None: w=best[1]
    gc.collect()
    starts.append(round(cur,3)); pieces.append(w); cur+=len(w)/sr
    if i<len(paras)-1: pieces.append(gap); cur+=len(gap)/sr
    print(i, round(len(w)/sr,2),'s', round(time.time()-t),'s', flush=True)
y=np.concatenate(pieces); sf.write(out,y,sr)
json.dump({'dur':len(y)/sr,'starts':starts},open(out+'.json','w')); print('total',round(len(y)/sr,1))
