"""Voix clonée pour une vidéo longue (Dossier / récap) : un fichier audio par chapitre.
usage: /home/claude/voice/cbx/bin/python voice_long.py <PFX>
Lit pipeline/long/<PFX>_script.py (CH = [(chapitre, [(texte TTS, slide), ...]), ...]) et écrit :
  audio/<PFX>_<chapitre>.wav (nettoyé), pipeline/long/lr_<PFX>.json {chap:{dur,gaps}}, pipeline/long/al_<PFX>.json {chap:[débuts]}
Ensuite : cp -r pipeline /home/claude/te && cd /home/claude/te/long && PFX=<PFX> python3 snap.py && PFX=<PFX> python3 render_long.py full"""
import sys, json, subprocess, os
PFX = sys.argv[1]
V = '/home/claude/voice'; R = '/home/claude/tech-expliquee-videos'; L = f'{R}/pipeline/long'
PY = f'{V}/cbx/bin/python'; C = f'{R}/pipeline/voice/clean_audio.py'; REF = f'{V}/ref_cbx_clean.wav'
if not os.path.exists(REF): subprocess.run([PY, C, 'ref', f'{V}/ref_cbx.wav', REF], check=True)
ns = {}; exec(open(f'{L}/{PFX}_script.py').read(), ns)
lrp, alp = f'{L}/lr_{PFX}.json', f'{L}/al_{PFX}.json'
LR = json.load(open(lrp)) if os.path.exists(lrp) else {}
AL = json.load(open(alp)) if os.path.exists(alp) else {}
for name, ps in ns['CH']:
    out = f'{R}/audio/{PFX}_{name}.wav'
    if name in LR and os.path.exists(out): print('deja fait', name); continue
    raw = f'{V}/{PFX}_{name}_raw.wav'
    paras = [p for p, _ in ps]; parts = []
    for gi in range(0, len(paras), 3):  # 3 paragraphes par processus (la memoire grimpe a chaque paragraphe)
        tj = f'{V}/{PFX}_{name}_{gi}_tts.json'; pr = f'{V}/{PFX}_{name}_{gi}_raw.wav'
        if not os.path.exists(pr + '.json'):
            json.dump(paras[gi:gi + 3], open(tj, 'w'), ensure_ascii=False)
            for essai in range(3):
                if subprocess.run([PY, f'{R}/pipeline/voice/cbx_gen.py', tj, REF, pr]).returncode == 0: break
            else: sys.exit(f'echec {name} {gi}')
        parts.append(pr)
    import numpy as np, soundfile as sf
    gap = np.zeros(int(0.35 * 24000), np.float32); ys, starts, cur = [], [], 0.0
    for j, pr in enumerate(parts):
        y, sr = sf.read(pr, dtype='float32'); dd = json.load(open(pr + '.json'))
        starts += [round(cur + s, 3) for s in dd['starts']]; ys.append(y); cur += len(y) / sr
        if j < len(parts) - 1: ys.append(gap); cur += len(gap) / sr
    sf.write(raw, np.concatenate(ys), 24000); d = {'dur': cur, 'starts': starts}
    subprocess.run([PY, C, 'out', raw, out], check=True)
    LR[name] = {'dur': d['dur'], 'gaps': [[round(s - 0.35, 3), 0.35] for s in d['starts'][1:]]}
    AL[name] = d['starts']
    json.dump(LR, open(lrp, 'w'), indent=1); json.dump(AL, open(alp, 'w'), indent=1)
    print('chapitre', name, round(d['dur'], 1), 's', flush=True)
print('TOTAL', round(sum(v['dur'] for v in LR.values()), 1), 's')
