"""Nettoyage audio de la voix clonee (supprime souffle / residus de musique).
usage: python clean_audio.py ref <in.wav> <out.wav>   -> reference propre (garde la parole seule + debruitage)
       python clean_audio.py out <in.wav> <out.wav>   -> narration generee propre (debruitage + silences nets)
"""
import sys, numpy as np, soundfile as sf, noisereduce as nr
from scipy.signal import butter, sosfiltfilt

mode, src, dst = sys.argv[1], sys.argv[2], sys.argv[3]
y, sr = sf.read(src, dtype='float32')
if y.ndim > 1: y = y.mean(1)
y = sosfiltfilt(butter(4, 75, 'highpass', fs=sr, output='sos'), y).astype(np.float32)

hop = int(0.02 * sr)
def env(x):
    n = len(x) // hop
    return np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)

def speech_mask(x, thr_db, pad_s):
    e = 20 * np.log10(env(x)); m = e > (e.max() + thr_db)
    p = int(pad_s / 0.02); mm = m.copy()
    for i in np.where(m)[0]: mm[max(0, i - p):i + p + 1] = True
    return mm

if mode == 'ref':
    m = speech_mask(y, -38, 0.12)
    noise = np.concatenate([y[i * hop:(i + 1) * hop] for i in np.where(~m)[0]] or [y[:sr // 2]])
    y = nr.reduce_noise(y=y, sr=sr, y_noise=noise, stationary=True, prop_decrease=0.9)
    # ne garder que la parole (enleve les passages musique/silence), courts fondus
    segs, i = [], 0
    while i < len(m):
        if m[i]:
            j = i
            while j < len(m) and m[j]: j += 1
            s = y[i * hop:j * hop].copy(); f = min(len(s) // 2, int(0.01 * sr))
            s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
            segs += [s, np.zeros(int(0.08 * sr), np.float32)]; i = j
        else: i += 1
    y = np.concatenate(segs)
else:
    m = speech_mask(y, -42, 0.06)
    quiet = np.where(~m)[0]
    noise = np.concatenate([y[i * hop:(i + 1) * hop] for i in quiet]) if len(quiet) > 10 else None
    y = nr.reduce_noise(y=y, sr=sr, y_noise=noise, stationary=noise is not None, prop_decrease=0.85)
    # gate doux : silences entre les mots = vrai silence
    g = np.repeat(m.astype(np.float32), hop); g = np.pad(g, (0, len(y) - len(g)))
    k = int(0.015 * sr); g = np.convolve(g, np.ones(k) / k, 'same')
    y = y * np.clip(g, 0.0, 1.0)
y = y / max(1e-6, np.abs(y).max()) * 0.95
sf.write(dst, y.astype(np.float32), sr)
print('ok', mode, round(len(y) / sr, 2), 's')
