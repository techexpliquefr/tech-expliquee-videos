# Pipeline TECH EXPLIQUÉE

1. Voix : Gemini `gemini-3.8-flash-tts`, voix `Fenrir`, appelée depuis le navigateur intégré de l'appli Claude (onglet generativelanguage.googleapis.com). Pas de systemInstruction : le style va en tag au début du texte. Paragraphes séparés par une ligne vide = scènes.
2. Transfert : le navigateur envoie le WAV dans `audio/` de ce dépôt via l'API GitHub (jeton stocké dans le localStorage de cet onglet, clé `te_gh`). Puis `git pull` côté Claude.
3. Découpage : pauses détectées dans l'audio + proportion de caractères par paragraphe → durées des 6 scènes.
4. Images : `python3 gen.py <video> <fr|ar> '<durées json>'` crée `pages/<video>_<lang>.html` (scènes dans gen.py), `shoot.py --video` rend en MP4 1080×1920 30 fps.
5. Son : ffmpeg, loudnorm -14 LUFS, AAC 160k.
6. Publication : vidéos poussées dans `videos/`, URL raw GitHub passée à Buffer (TikTok @tech.explique, Instagram @tech.expliquee).
