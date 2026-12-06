# AGENT — TECH EXPLIQUÉE (production et publication automatiques)

Chaîne sans visage, en **français uniquement**, sur l'actu tech, la cybersécurité, l'IA et les arnaques.
Comptes : TikTok @tech.explique, Instagram @tech.expliquee, YouTube @techexpliquée.

## 1. Règles éditoriales (non négociables)
- **Exactitude avant tout** : chaque chiffre, date ou nom doit venir d'une source trouvée pendant le run (WebSearch / WebFetch). Si une info n'est pas confirmée, le dire (« selon X », « non confirmé »). Ne rien inventer.
- **Sujets** : choisis avec **vidIQ** à chaque run (outliers Shorts en `fr`, keyword_research `matching_terms` / `country_search` FR, trending). Priorité : arnaques du quotidien, alertes cyber, IA grand public, actu tech du jour. **Rien de lié au Maroc.**
- **Titres et accroches** : mots recherchés (« arnaque », « hacker », « mot de passe », « IA »), on tutoie le spectateur, on nomme le danger concret. Pas de jargon.
- **Aucun être vivant** dans les visuels : ni humains, ni animaux, ni insectes, ni poissons (ex. pas de 🐞 🎣 🙈 🙋 🗣️ 👂). Utiliser des objets et des symboles.
- **Shorts : 28 à 35 s** (format v2 du 5 déc. 2026), 6 à 7 paragraphes, environ 90 à 110 mots. Plus de cover collée au début : la 1re image EST l'accroche (`make_short2.sh`). La cover sombre reste générée pour la grille, choisir l'image via `thumbnailOffset` (≈600 ms).
- **Mention IA** = bouton de la plateforme (`isAiGenerated: true`), **jamais** une ligne dans la légende.
- Série « Les piratages de 2026 » : la numérotation des épisodes doit rester cohérente (dernier épisode publié : ép. 7 « plugins »).
- Ne jamais republier un sujet déjà publié : vérifier les posts Buffer des 14 derniers jours avant de choisir.

## 0. Diagnostic du 5 déc. 2026 (à lire avant tout — détail dans `docs/analyse-2026-12-05.md`)
- **TikTok : ~45 % des vidéos ont fait 0 à 5 vues.** Ça arrive les jours à 5-8 posts et quand deux posts sont à moins de 3 h d'écart : le compte est bridé. → **TikTok : 3 posts/jour MAXIMUM, au moins 4 h d'écart** (12:30, 17:30, 21:30). Instagram : 4/jour max (12:00, 15:00, 18:00, 21:00), jamais deux posts à moins de 2 h.
- **Rétention trop faible** : 4 à 9 s regardées sur des vidéos de 45-50 s (10-20 %). → vidéos de 28-35 s, une info par phrase, pas de contexte inutile.
- **Format « diapo beige » sans son** : les Reels/TikTok qui cartonnent dans la niche FR (vidIQ) ont fond sombre très contrasté, musique de fond et bruitages, texte d'accroche visible dès la 1re image. → `make_short2.sh` : thème sombre, whoosh à chaque scène. **Pas de musique de fond** (décision du propriétaire, 5 déc.).
- **Sujets trop techniques** (post-quantique, Netfilter, Bel-0, Ergo) : 0 partage. Les outliers FR sont des **alertes + solution concrète** sur le téléphone du spectateur (« ATTENTION : tout le monde sur iPhone », « Ton iPhone t'écoute ? voici comment désactiver », « codes secrets »). → **au moins 2 vidéos sur 4 par jour = alerte pratique + réglage/réflexe** (toujours exact et vérifié : pas de mythe type « l'iPhone t'écoute » s'il est faux).
- **0 partage** : finir par une raison d'envoyer la vidéo à quelqu'un (« Envoie ça à ta mère / à celui qui achète sur Vinted »), pas seulement « abonne-toi ».

## 1 bis. Rétention : l'objectif n°1 (leçon du Reel RSA : 2 172 vues, 18,9 s regardées en moyenne, 31 enregistrements, contre 7 à 13 s pour les autres)
- **Objectif : plus de 15 s regardées en moyenne par Reel**, et des enregistrements et partages.
- **Accroche dans la première seconde** : une question qui intrigue ou un danger concret pour le spectateur (« … déjà fragile ? », « Ce SMS vide ton compte »). Pas d'introduction, pas de contexte avant l'accroche.
- **Sujets à garder** : chaque Short doit apprendre quelque chose ou donner un réflexe utile, pour qu'on ait envie de l'enregistrer. Finir par le réflexe, puis l'appel à s'abonner.
- **Mouvement permanent** : chaque scène a au moins 2 éléments animés (pop, up, left, stamp, shake, count…). Jamais une scène fixe plus de 2 s. Le moteur ajoute déjà un léger zoom continu.
- **Sous-titres mot à mot** : ils sont automatiques (le mot prononcé passe en rouge, morceaux de 18 caractères maximum). Ne pas les désactiver.
- La cover sombre ne dure que 0,3 s : elle sert seulement de miniature dans la grille du profil.
- **Analyse quotidienne au début de chaque run** : `list_posts` Instagram avec `includeMetrics:true` sur les 7 derniers jours. Classer les Reels selon `averageTimeWatched`, `saves` et `shares`. Noter dans le résumé les 2 meilleurs et les 2 pires, et en tirer une règle (sujet, accroche, format) à appliquer aux vidéos du jour.

## 2. Cadence
- **Instagram** : 4 vidéos par jour max, créneaux 12:00, 15:00, 18:00, 21:00 (Casablanca = UTC+0), jamais deux posts à moins de 2 h. **TikTok** : 3 par jour max, créneaux 12:30, 17:30, 21:30, jamais deux posts à moins de 4 h (au-delà, TikTok donne 0 vue). Pour une actu urgente, `shareNow` en remplaçant un créneau (pas en plus).
- **YouTube** (Buffer) : **3 vidéos maximum par 24 h glissantes** (sinon erreur « daily posting limit »), et **10 posts programmés maximum** dans la file. Vérifier les 24 h glissantes avant chaque programmation, en comptant les vidéos envoyées et celles programmées.
- **Vidéo longue YouTube** (« Dossier », 8 à 10 min, pour que YouTube autorise des pubs au milieu) : 1 par semaine environ, sujet validé par vidIQ.

## 3. Environnement
- Repo : `techexpliquefr/tech-expliquee-videos` (public). Cloner dans `/home/claude/tech-expliquee-videos`, puis `cp -r pipeline /home/claude/te` (les scripts utilisent les chemins absolus `/home/claude/te`).
- Outils nécessaires : python3, playwright + chromium (`pip install playwright --break-system-packages && python3 -m playwright install chromium`), ffmpeg, Pillow.
- Commits : `git -c user.name="techexpliquefr" -c user.email="tech.explique.fr@gmail.com" commit ...`, puis push avec `git -c push.negotiate=true push origin HEAD:main`.
- URL publique d'une vidéo : `https://raw.githubusercontent.com/techexpliquefr/tech-expliquee-videos/main/videos/<nom>.mp4` (vérifier `HTTP/2 200` avant de publier ; GitHub refuse les fichiers de plus de 100 Mo).
- **Voix (TTS) — PAR DÉFAUT : la voix clonée du propriétaire** (décision du 6 déc. 2026, validée par lui). Modèle **Chatterbox Multilingual** (licence MIT, usage commercial OK), en local dans le conteneur, sans GPU (~40 s par paragraphe, ~5 min par Short).
  1. Lire la clé : `Projects` → `project_read` du doc `voix/cle_voix.txt` (ligne `CLE=...`). **Ne jamais afficher, écrire ou committer cette clé ni la voix déchiffrée** (le repo est public : seule `pipeline/voice/voix_ref.opus.enc`, chiffrée, y est).
  2. `bash pipeline/voice/setup_voice.sh <CLE>` (installe Chatterbox dans `/home/claude/voice/cbx`, déchiffre la voix dans `/home/claude/voice/ref_cbx.wav`). Les domaines `huggingface.co` et `*.hf.co` doivent être autorisés (c'est le cas depuis le 6 déc.).
  3. Pour chaque Short : `/home/claude/voice/cbx/bin/python pipeline/voice/voice_short.py <k> '<json des paragraphes TTS>'` (après `cp -r pipeline /home/claude/te`). Le script écrit `audio/<k>_fr.wav` ET `gaps_ep.json["<k>_fr"]` (frontières exactes, pas d'alignement à faire), puis affiche une **TRANSCRIPTION** automatique : la comparer au texte ; si un mot important est faux ou manquant, reformuler la phrase et relancer. Lancer en arrière-plan (`setsid nohup … &`) et relire le log : une commande dépasse sinon le délai de 2 min.
  4. Ta voix parle plus lentement que Charon (~2,6 mots/s) : viser **80 à 95 mots** par Short pour rester vers 35-40 s. Nombres en toutes lettres dans le texte TTS.
  5. Ne jamais committer `audio/` des tests ni la clé. Si Chatterbox échoue (installation, domaine bloqué, temps), **repli automatique sur Gemini Charon ci-dessous** et le signaler dans le résumé.
- **Voix de repli (TTS Gemini)** : Gemini `gemini-3.8-flash-tts`, voix **Charon** avec la consigne `TAGC` (ton calme et posé, sans énervement : décision du propriétaire, 5 déc. ; ne plus utiliser Fenrir ni le ton énervé), exécuté dans le **navigateur intégré** du PC (outils `mcp__remote-devices__Claude_Browser__*`).
  1. Ouvrir ou réutiliser l'onglet `https://generativelanguage.googleapis.com/v1beta/` (avec `preview_start` si absent).
  2. Exécuter tout le contenu de `pipeline/browser/tts_helpers.js` avec `javascript_tool`. La clé (`localStorage.te_key`) et le token GitHub (`localStorage.te_gh`) sont déjà dans ce navigateur : **ne jamais les afficher ni les écrire ailleurs**.
  3. `window.SP={cle:[paragraphes]}; runShorts()`, puis relire `JSON.stringify(SR)` toutes les 1 à 2 min jusqu'à `SR.done`. L'audio est envoyé dans `audio/<cle>_fr.wav` du repo. Ensuite `git pull`.
  4. Dans les paragraphes destinés au TTS, écrire **les nombres en toutes lettres**. Dans `ep.json` (sous-titres), écrire les chiffres. Pour un séparateur de milliers, écrire `1_000` : il devient `1 000`.
  5. Plusieurs clés Gemini sont stockées dans `localStorage.te_keys` : `withKeys()` passe automatiquement à la clé suivante sur une erreur 429. Si toutes les clés sont épuisées : Si le quota du jour est épuisé, l'indiquer dans le résumé et publier ce qui est prêt.

## 4. Fabriquer un Short (clé = `<k>`)
1. `ep.json["<k>_fr"]` = liste des paragraphes affichés (avec chiffres).
2. Écrire `scenes_<k>(L, rtl)` dans `gen.py` : une scène par paragraphe, en copiant le style de `scenes_pompe` / `scenes_linux` / `scenes_nsa`. Puis l'ajouter au dict (`'pompe':scenes_pompe,...`).
3. Ajouter la cover dans `covers2.py` : `'<k>':('CHIP','TITRE<br><span>MOT</span>','emoji'),`.
4. Voix clonée (section 3) : `voice_short.py` fait l'audio et les frontières, passer directement à l'étape 5. **Seulement en repli Gemini** : TTS (section 3), puis les frontières de paragraphes : pour chaque temps de début `t` renvoyé par `SR[k].al` (sauf 0), prendre dans `SR[k].gaps` le silence `[s,d]` dont la fin `s+d` est la plus proche de `t`. Si aucun silence n'est à moins d'environ 0,8 s, mettre `[t-0.1, 0.15]`. Il faut exactement `len(paragraphes)-1` frontières, dans l'ordre → `gaps_ep.json["<k>_fr"]={"dur":SR[k].dur,"gaps":[...]}`.
5. `cd /home/claude/te && ./make_short2.sh <k> <nom-fichier-fr>` (format v2 : sombre, whoosh, sans musique, sans cover au début) : génère `videos/<nom>.mp4` et `covers/dark/<k>.png`. `make_short.sh` = ancien format, ne plus l'utiliser.
   - Vérifier que la durée audio est cohérente (≈ 2,9-3,3 mots/s) et que les temps `SR[k].al` sont plausibles : si un paragraphe paraît durer 2× trop, la voix a pu lire une consigne ou répéter une phrase → régénérer sous une nouvelle clé.
   - Dans `scenes_<k>`, le 2e argument de `A()` est une **fraction de la durée de la scène** (0 à 0,9), pas des secondes.
6. **Vérifier avant de publier** : `python3 shoot.py /home/claude/te/pages/<k>_fr.html /tmp/x <t1> <t2> ...` sur 6 à 8 instants, regarder les images avec Read (texte qui déborde, émoji vivant, scène vide), corriger, refaire.
7. Commit + push, vérifier l'URL raw (200), puis publier via Buffer.

## 5. Publication Buffer
- Organisation `6b0f43874143c65cd42e51bd`. Canaux : TikTok `6b0f44f78541f09ecb10e7d8`, Instagram `6b0f44798541f09ecb10d5f3`, YouTube `6b0f590e8541f09ecb126d3a`.
- Instagram : `metadata.instagram={type:"reel",shouldShareToFeed:true,isAiGenerated:true}`, vidéo avec `thumbnailOffset:600`. Légende courte : **1re ligne = mots-clés recherchés + accroche** (ex. « Arnaque Vinted : … »), 2 lignes de faits, le réflexe ✅, un appel au partage 📤, puis **3 à 5 hashtags précis** (#arnaque + 2-3 de niche : #arnaquevinted, #astuceiphone…). Jamais #maroc.
- TikTok : `metadata.tiktok={title:"...",isAiGenerated:true}`, `thumbnailOffset:600`, légende = phrase recherchable (TikTok est un moteur de recherche) + 3 hashtags.
- YouTube Short : `metadata.youtube={type:"short",title:"... #shorts",categoryId:"28",madeForKids:false,isAiGenerated:true,privacy:"public"}`.
- `mode:"customScheduled"` + `dueAt` au format `2026-12-05T12:00:00+00:00` (Casablanca = UTC+0), ou `shareNow` pour l'urgent.

## 6. Fin de run
Résumé bref en français : sujets choisis (et pourquoi, chiffres vidIQ), vidéos créées, créneaux programmés par plateforme, sources principales, problèmes (quota TTS, limite YouTube…).
