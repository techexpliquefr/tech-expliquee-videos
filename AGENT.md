# AGENT — TECH EXPLIQUÉE (production et publication automatiques)

Chaîne sans visage, en **français uniquement**, sur l'actu tech, la cybersécurité, l'IA et les arnaques.
Comptes : TikTok @tech.explique, Instagram @tech.expliquee, YouTube @techexpliquée.

## 1. Règles éditoriales (non négociables)
- **Exactitude avant tout** : chaque chiffre, date ou nom doit venir d'une source trouvée pendant le run (WebSearch / WebFetch). Si une info n'est pas confirmée, le dire (« selon X », « non confirmé »). Ne rien inventer.
- **Sujets** : outil principal = **`pipeline/yt_outliers.py`** (API YouTube Data v3, gratuite, 10 000 unités/jour, ~650 par run) : `python3 pipeline/yt_outliers.py <CLE> 48` ; la clé est dans le doc du Project `voix/cle_youtube.txt` (ligne `CLE=...`), **ne jamais l'afficher ni la committer**. Il liste les Shorts FR des 48 dernières heures classés par vues/abonnés (comme les outliers vidIQ) et vues/heure. **vidIQ** (plan gratuit : 150 crédits/mois, 5 par appel) : **1 seul appel payant par run maximum** (outliers Shorts `fr`), sinon le stock est vide avant la fin du mois (cas du 11 déc. 2026). Si vidIQ n'a plus de crédits, continuer avec `yt_outliers.py` + WebSearch, sans bloquer le run. Priorité (voir 1 ter) : IA et déclarations des patrons de la tech, actu tech mondiale, cyber, arnaques — partout dans le monde, pas seulement en France ; actu tech du jour. **Rien de lié au Maroc.**
- **Titres et accroches** : mots recherchés (« arnaque », « hacker », « mot de passe », « IA »), on tutoie le spectateur, on nomme le danger concret. Pas de jargon.
- **Aucun être vivant** dans les visuels : ni humains, ni animaux, ni insectes, ni poissons (ex. pas de 🐞 🎣 🙈 🙋 🗣️ 👂). Utiliser des objets et des symboles.
- **Shorts : 28 à 35 s** (format v2 du 5 déc. 2026), 6 à 7 paragraphes, environ 90 à 110 mots. Plus de cover collée au début : la 1re image EST l'accroche (`make_short2.sh`). La cover sombre reste générée pour la grille, choisir l'image via `thumbnailOffset` (≈600 ms).
- **Mention IA** = bouton de la plateforme (`isAiGenerated: true`), **jamais** une ligne dans la légende.
- Série « Les piratages de 2026 » : la numérotation des épisodes doit rester cohérente (dernier épisode programmé : ép. 9 « Australie », 11 déc. 2026).
- Ne jamais republier un sujet déjà publié : vérifier les posts Buffer des 14 derniers jours avant de choisir.

## 0. Diagnostic du 5 déc. 2026 (à lire avant tout — détail dans `docs/analyse-2026-12-05.md`)
- **TikTok : ~45 % des vidéos ont fait 0 à 5 vues.** Ça arrive les jours à 5-8 posts et quand deux posts sont à moins de 3 h d'écart : le compte est bridé. → **TikTok : 3 posts/jour MAXIMUM, au moins 4 h d'écart** (12:30, 17:30, 21:30). Instagram : 4/jour max (12:00, 15:00, 18:00, 21:00), jamais deux posts à moins de 2 h.
- **Rétention trop faible** : 4 à 9 s regardées sur des vidéos de 45-50 s (10-20 %). → vidéos de 28-35 s, une info par phrase, pas de contexte inutile.
- **Format « diapo beige » sans son** : les Reels/TikTok qui cartonnent dans la niche FR (vidIQ) ont fond sombre très contrasté, musique de fond et bruitages, texte d'accroche visible dès la 1re image. → `make_short2.sh` : thème sombre, whoosh à chaque scène. **Pas de musique de fond** (décision du propriétaire, 5 déc.).
- **Sujets trop techniques** (post-quantique, Netfilter, Bel-0, Ergo) : 0 partage. Expliquer simplement et dire pourquoi ça compte ; les alertes avec un réflexe concret marchent bien, mais depuis le 8 déc. ce n'est plus une obligation (voir 1 ter).
- **0 partage** : finir par une raison d'envoyer la vidéo à quelqu'un (« Envoie ça à ta mère / à celui qui achète sur Vinted »), pas seulement « abonne-toi ».

## 1 bis. Rétention : l'objectif n°1 (leçon du Reel RSA : 2 172 vues, 18,9 s regardées en moyenne, 31 enregistrements, contre 7 à 13 s pour les autres)
- **Objectif : plus de 15 s regardées en moyenne par Reel**, et des enregistrements et partages.
- **Accroche dans la première seconde** : une question qui intrigue ou un danger concret pour le spectateur (« … déjà fragile ? », « Ce SMS vide ton compte »). Pas d'introduction, pas de contexte avant l'accroche.
- **Sujets à garder** : chaque Short doit apprendre quelque chose ou donner un réflexe utile, pour qu'on ait envie de l'enregistrer. Finir par le réflexe, puis l'appel à s'abonner.
- **Mouvement permanent** : chaque scène a au moins 2 éléments animés (pop, up, left, stamp, shake, count…). Jamais une scène fixe plus de 2 s. Le moteur ajoute déjà un léger zoom continu.
- **Sous-titres mot à mot** : ils sont automatiques (le mot prononcé passe en rouge, morceaux de 18 caractères maximum). Ne pas les désactiver.
- La cover sombre ne dure que 0,3 s : elle sert seulement de miniature dans la grille du profil.
- **Analyse quotidienne au début de chaque run** : `list_posts` Instagram avec `includeMetrics:true` sur les 7 derniers jours. Classer les Reels selon `averageTimeWatched`, `saves` et `shares`. Noter dans le résumé les 2 meilleurs et les 2 pires, et en tirer une règle (sujet, accroche, format) à appliquer aux vidéos du jour.

## 1 ter. Choisir les sujets : ce qui est INTÉRESSANT, partout dans le monde (consigne du propriétaire, 8 déc. 2026 — remplace le « test sur 5 » grand public du 7 déc.)
- **Critère unique : est-ce intéressant ?** Une info qui surprend, qui fait parler, qui apprend quelque chose ou qui touche beaucoup de monde. Plus de note sur 5, plus de « test de la mère », plus d'obligation que le sujet touche la France.
- **Portée mondiale** : le public parle français mais vit partout. Ne pas centrer les vidéos sur la France (les derniers runs ont trop insisté sur CAF, Ameli, gendarmerie…). Un sujet français reste possible s'il est vraiment fort, mais pas par défaut.
- **Sujets à chercher en priorité** :
  - **IA** : déclarations des patrons (Sam Altman/OpenAI, Dario Amodei/Anthropic, Sundar Pichai/Google, Satya Nadella/Microsoft, Jensen Huang/Nvidia, Mark Zuckerberg/Meta, Elon Musk/xAI, Demis Hassabis/DeepMind…), nouveaux modèles, annonces, chiffres, polémiques, régulation (États-Unis, UE, Chine…).
  - **Tech mondiale** : Apple, Google, Microsoft, Meta, Amazon, Nvidia, Samsung, TikTok… lancements, décisions, procès, rachats.
  - **Cyber** : grosses attaques, failles qui touchent des millions d'appareils, cyberespionnage, piratages spectaculaires (série « Les piratages de 2026 »).
  - **Arnaques** : toujours bienvenues quand elles sont nouvelles ou massives, dans n'importe quel pays.
- **Citations de patrons** : citer seulement des phrases trouvées dans une source fiable pendant le run (interview, blog officiel, conférence, post vérifié), avec la date et le média. Ne jamais inventer ni arrondir une citation ; traduire fidèlement en français et dire « selon X » si la source est indirecte.
- **Rien de lié au Maroc** (règle inchangée).
- **Où chercher** (en plus de vidIQ) : **le fil de The Hacker News** (thehackernews.com, instagram.com/thehackernews : y prendre les NOUVELLES, pas le format ; tous ses sujets sont possibles s'ils sont intéressants), The Verge, TechCrunch, Reuters Tech, Bloomberg Tech, BBC Tech, Les Échos / Le Monde Pixels, BFM Tech, Numerama, Frandroid, blogs officiels (OpenAI, Anthropic, Google, Meta, Microsoft, Apple Newsroom), X/blogs des patrons cités par la presse.
- **Mélange conseillé sur 4 Shorts** : au moins 1 sujet IA (annonce ou déclaration d'un patron), le reste selon l'actu (cyber, tech, arnaque). Une vidéo utile avec un réflexe concret reste un bon format, mais ce n'est plus une obligation.
- **Revue des posts déjà programmés** : à chaque run, regarder les Shorts déjà programmés et pas encore publiés (Buffer `status: scheduled`). Si l'un d'eux est clairement sans intérêt ou dépassé, le remplacer : fabriquer un meilleur sujet, puis `edit_post` sur le même post (même créneau, nouvelle vidéo, nouvelle légende et nouveau titre TikTok/YouTube) sur toutes les plateformes où il est programmé. Ne jamais toucher un post déjà publié ni un post qui part dans moins de 45 min.
- Dans le résumé de fin de run : pour chaque sujet, pourquoi il est intéressant (en une phrase) et la source principale.

## 2. Cadence
- **Instagram** : 4 vidéos par jour max, créneaux 12:00, 15:00, 18:00, 21:00 (Casablanca = UTC+0), jamais deux posts à moins de 2 h. **TikTok** : 3 par jour max, créneaux 12:30, 17:30, 21:30, jamais deux posts à moins de 4 h (au-delà, TikTok donne 0 vue). Pour une actu urgente, `shareNow` en remplaçant un créneau (pas en plus).
- **YouTube** (Buffer) : **3 vidéos maximum par 24 h glissantes** (sinon erreur « daily posting limit »), et **10 posts programmés maximum** dans la file. Vérifier les 24 h glissantes avant chaque programmation, en comptant les vidéos envoyées et celles programmées. **Buffer refuse aussi plus de 2 vidéos YouTube par jour calendaire** (erreur « maximum number of posts YouTube allows in a day (2) », constat du 13 déc. 2026).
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
  4. La voix clonée parle à ~2,6 mots/s : viser **80 à 95 mots** par Short pour rester vers 35-40 s. Nombres en toutes lettres dans le texte TTS.
  5. Ne jamais committer `audio/` des tests ni la clé.
  6. **UNIQUEMENT la voix du propriétaire** (consigne du 6 déc. 2026 : « n'utilise que ma voix dorénavant »). **Aucune autre voix, plus de repli Gemini/Charon.** Si Chatterbox échoue (installation, domaine bloqué, temps), ne rien publier avec une autre voix : envoyer une notification qui explique le blocage, et laisser le planning tel quel.
  5 bis. **Processus en arrière-plan (13 déc.)** : un `setsid nohup` est tué quelques minutes après la fin du tour. Pour une voix longue (Dossier ≈ 1 h 30 à 2 h), rester dans le tour et surveiller avec des `sleep` jusqu'à la fin.
  6 bis. **Mémoire (7 déc.)** : Chatterbox prend ~5,7 Go sur 7. Ne JAMAIS lancer `make_short2.sh` (Chromium) pendant une génération de voix : le processus est tué (SIGKILL) ou Chromium plante. Générer toutes les voix d'abord, puis tous les rendus.
  6 ter. **Marmonnements (7 déc.)** : le « bruit » signalé par le propriétaire venait de Chatterbox qui continue à marmonner 1 à 5 s après chaque phrase. `cbx_gen.py` coupe maintenant chaque paragraphe juste après le dernier mot reconnu (horodatage Whisper) et raccourcit les blancs > 0,45 s. Ne pas retirer cette étape. Effet : la voix parle ~3 mots/s, viser 90 à 105 mots pour 32-38 s.
  7. Nettoyage du bruit (demande du 6 déc.) : `voice_short.py` utilise `ref_cbx_clean.wav` (référence sans musique ni souffle, créée par `clean_audio.py ref`) et passe la narration dans `clean_audio.py out` (débruitage + silences nets). Ne pas retirer ces étapes.

## 4. Fabriquer un Short (clé = `<k>`)
1. `ep.json["<k>_fr"]` = liste des paragraphes affichés (avec chiffres).
2. Écrire `scenes_<k>(L, rtl)` dans `gen.py` : une scène par paragraphe, en copiant le style de `scenes_pompe` / `scenes_linux` / `scenes_nsa`. Puis l'ajouter au dict (`'pompe':scenes_pompe,...`).
3. Ajouter la cover dans `covers2.py` : `'<k>':('CHIP','TITRE<br><span>MOT</span>','emoji'),`.
4. Voix clonée (section 3) : `voice_short.py` fait l'audio et les frontières, passer directement à l'étape 5.
5. `cd /home/claude/te && ./make_short2.sh <k> <nom-fichier-fr>` (format v2 : sombre, whoosh, sans musique, sans cover au début) : génère `videos/<nom>.mp4` et `covers/dark/<k>.png`. `make_short.sh` = ancien format, ne plus l'utiliser.
   - Vérifier que la durée audio est cohérente (≈ 2,5-2,8 mots/s) et la TRANSCRIPTION : si un paragraphe paraît durer 2× trop, la voix a pu lire une consigne ou répéter une phrase → régénérer sous une nouvelle clé.
   - Dans `scenes_<k>`, le 2e argument de `A()` est une **fraction de la durée de la scène** (0 à 0,9), pas des secondes.
5 bis. **Miniature Instagram (consigne du 8 déc. 2026)** : la grille du profil coupe le haut et le bas de la vidéo. Sur la 1re scène, TOUT le contenu (chip « ARNAQUE · … », titre, émoji, tampon) doit tenir entre **y = 440 et y = 1 480 px** (carré central 1080×1080). Positions de référence : chip `top:450px`, titre `top:560px`, émoji `top:910px` taille 170, tampon `top:1130px`. Ne plus mettre la chip à 190 px ni le titre à 330 px. Contrôle obligatoire : extraire l'image à 0,6 s (`ffmpeg -ss 0.6 -i videos/<nom>.mp4 -frames:v 1 /tmp/t.png`), tracer des lignes à y = 420 et y = 1 500 px, et regarder avec Read que rien ne dépasse.
6. **Vérifier avant de publier** : `python3 shoot.py /home/claude/te/pages/<k>_fr.html /tmp/x <t1> <t2> ...` sur 6 à 8 instants, regarder les images avec Read (texte qui déborde, émoji vivant, scène vide), corriger, refaire.
7. Commit + push, vérifier l'URL raw (200), puis publier via Buffer.

## 5. Publication Buffer
- Organisation `6b0f43874143c65cd42e51bd`. Canaux : TikTok `6b0f44f78541f09ecb10e7d8`, Instagram `6b0f44798541f09ecb10d5f3`, YouTube `6b0f590e8541f09ecb126d3a`.
- Instagram : `metadata.instagram={type:"reel",shouldShareToFeed:true,isAiGenerated:true}`, vidéo avec `thumbnailOffset:600`. Légende courte : **1re ligne = mots-clés recherchés + accroche** (ex. « Arnaque Vinted : … »), 2 lignes de faits, le réflexe ✅, un appel au partage 📤, puis **3 à 5 hashtags précis** (#arnaque + 2-3 de niche : #arnaquevinted, #astuceiphone…). Jamais #maroc.
- TikTok : `metadata.tiktok={title:"...",isAiGenerated:true}`, **`thumbnailOffset:100`** (constat du 8 déc. : avec 600, TikTok affiche l'image vers 6 s, donc la 2e scène, au lieu de l'accroche ; avec 100, l'accroche s'affiche), légende = phrase recherchable (TikTok est un moteur de recherche) + 3 hashtags.
- **Miniatures YouTube** : `pipeline/yt_thumb.py` (OAuth de la chaîne, doc du Project `voix/youtube_oauth.txt` à copier dans `/home/claude/yt_oauth.txt`, jamais dans le repo). `list` = vidéos de la chaîne avec leur id ; `set <videoId> <image 1280x720>` = pose la miniature. À faire pour chaque Dossier après sa publication par Buffer (miniature dans `covers/`). Nécessite les fonctionnalités intermédiaires de la chaîne (validation par téléphone) : sinon erreur 403.
- YouTube : la description ne doit contenir **ni `<` ni `>`** (Buffer refuse le post) : écrire « Réglages, Général, … » et pas « Réglages > Général ».
- YouTube Short : `metadata.youtube={type:"short",title:"... #shorts",categoryId:"28",madeForKids:false,isAiGenerated:true,privacy:"public"}`.
- `mode:"customScheduled"` + `dueAt` au format `2026-12-05T12:00:00+00:00` (Casablanca = UTC+0), ou `shareNow` pour l'urgent.

## 5 ter. Reels d'essai Instagram (décision du propriétaire, 8 déc. 2026 : option 1)
- La fonction « Essai » d'Instagram montre un Reel d'abord UNIQUEMENT à des non-abonnés ; il n'apparaît pas sur le profil, et il est partagé à tous s'il marche. Buffer ne sait pas l'activer ; vidIQ oui (gratuit, 0 crédit), mais seulement en publication immédiate.
- Les 4 Reels du jour restent programmés sur Buffer comme d'habitude. **En plus**, chaque run publie **1 Reel d'essai** via vidIQ : une variante d'un Short du jour avec une **autre accroche** (1er paragraphe et 1re scène différents, nouvelle clé `<k>b`, même voix clonée), pour tester quelle accroche marche le mieux.
- Étapes : `vidiq_social_account_list` (platform INSTAGRAM, prendre le compte @tech.expliquee avec canPublish=true) → `vidiq_video_upload` avec l'URL raw GitHub de la vidéo → `vidiq_instagram_publish_reel` avec `videoUrl` (le videoUrl rendu par l'upload), la légende, `isAiGenerated:true`, `trialParams:{graduationStrategy:"SS_PERFORMANCE"}` (partage automatique à tous s'il performe), puis continuer avec `containerId` / `mcpJobId` jusqu'à PUBLISHED. Ne jamais relancer un échec automatiquement.
- Si aucun compte Instagram n'est relié à vidIQ (ou canPublish=false), ne pas publier d'essai et le signaler dans le résumé. **13 déc. 2026 : aucun compte Instagram relié à vidIQ** → pas d'essai tant que le propriétaire ne l'a pas reconnecté.
- Au run suivant, comparer les stats de l'essai et du Reel normal du même sujet (temps regardé, partages) et en tirer la règle d'accroche du jour.

## 6. Fin de run
Résumé bref en français : sujets choisis (et pourquoi, chiffres vidIQ), vidéos créées, créneaux programmés par plateforme, sources principales, problèmes (quota TTS, limite YouTube…).
