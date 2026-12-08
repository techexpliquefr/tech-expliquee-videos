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

## 1 ter. Choisir les sujets : intéressants pour TOUT LE MONDE (consigne du propriétaire, 7 déc. 2026)
Le propriétaire a jugé « pas top » des sujets comme la rançon Nestlé (concerne surtout ses employés) ou un réglage Google de niche. Avant de garder un sujet, il doit passer **ce test, noté sur 5**. Garder seulement les sujets à 4 ou 5 :
1. **Test de la mère** : ma mère, qui ne s'intéresse pas à la tech, se sent-elle concernée dès la 1re phrase ?
2. **Masse** : ça touche des millions de Français (WhatsApp, iPhone/Android, SMS, banque, CAF/Ameli/impôts, La Poste, Vinted/Leboncoin, Netflix, ChatGPT, Free/Orange/SFR/Bouygues…) ? Une entreprise ou un outil que le grand public ne connaît pas = non.
3. **Danger ou gain pour LUI** : il risque de perdre de l'argent, son compte, ses données, ou il gagne une astuce utile aujourd'hui ?
4. **Réflexe en 1 phrase** : on peut dire quoi faire en une phrase simple ?
5. **Envie de partager** : on a un « Envoie ça à… » naturel (ta mère, tes parents, ceux qui achètent sur Vinted) ?
**À éviter** : fuites de données d'une seule entreprise peu connue, rançongiciels contre des sociétés, sujets B2B/développeurs, crypto, géopolitique de l'IA, réglages de niche, chiffres sans conséquence pour le spectateur.
**Calendrier du public** : penser à ce que les gens vivent cette semaine (prime de Noël le 15 déc., cadeaux et colis, soldes, impôts, rentrée, vacances). Une arnaque qui colle au calendrier bat une actu tech.
**Où chercher** (en plus de vidIQ) : alertes de Cybermalveillance.gouv.fr, gendarmerie et police (pages Facebook relayées par la presse locale), caf.fr / service-public.gouv.fr, Le Parisien, Ouest-France, BFM Tech, Frandroid, Numerama, Clubic, 60 Millions, Que Choisir. Pour l'IA : seulement les nouveautés qu'on peut utiliser (ChatGPT, Gemini, WhatsApp, Instagram), ou les arnaques qui utilisent l'IA (voix clonée, deepfake).
**Réserve de sujets** si l'actu du jour est faible (toujours vérifier une source récente) : voix clonée d'un proche, faux conseiller bancaire, QR code piégé, SMS Ameli/carte Vitale, faux SMS de PV ou d'amende, compte WhatsApp volé par code à 6 chiffres, Vinted/Leboncoin faux paiement, faux support Microsoft/Apple, codes et réglages cachés du téléphone, appli qui vide la batterie ou espionne.
Dans le résumé de fin de run, donner pour chaque sujet sa note sur 5 et le « Envoie ça à… ».
**Revue des posts déjà programmés (consigne du 7 déc.)** : à chaque run, noter aussi sur 5 les Shorts déjà programmés et pas encore publiés (Buffer `status: scheduled`). Si l'un d'eux a moins de 4, le remplacer : fabriquer un meilleur sujet, puis `edit_post` sur le même post (même créneau, nouvelle vidéo, nouvelle légende et nouveau titre TikTok/YouTube) sur toutes les plateformes où il est programmé. Ne jamais toucher un post déjà publié ni un post qui part dans moins de 45 min. Si le temps manque pour fabriquer le remplaçant, laisser le post tel quel et le signaler dans le résumé.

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
  4. La voix clonée parle à ~2,6 mots/s : viser **80 à 95 mots** par Short pour rester vers 35-40 s. Nombres en toutes lettres dans le texte TTS.
  5. Ne jamais committer `audio/` des tests ni la clé.
  6. **UNIQUEMENT la voix du propriétaire** (consigne du 6 déc. 2026 : « n'utilise que ma voix dorénavant »). **Aucune autre voix, plus de repli Gemini/Charon.** Si Chatterbox échoue (installation, domaine bloqué, temps), ne rien publier avec une autre voix : envoyer une notification qui explique le blocage, et laisser le planning tel quel.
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
5 quater. **1re scène = « carte d'actu » (inspirée de @thehackernews, 8 déc. 2026)** : utiliser `hook_card(kicker, titre, résumé, emoji, tampon)` de `gen.py` comme 1re scène de chaque Short (exemples : `scenes_paie269`, `scenes_leclercnoel`). Visuel sombre + gros émoji en haut, bande jaune, carte claire avec « ⚠️ ALERTE ARNAQUE · SUJET — tech expliquée », **titre factuel façon dépêche** (un chiffre + une marque connue + ce qui se passe, ≤ 70 caractères, ex. « Faux SMS Ameli : « renouvelle ta carte Vitale » est une arnaque ») et **une ligne de résumé** (le danger concret). Tout est visible dès la 1re image (c'est la miniature), le tampon arrive ensuite. Le kicker change selon le sujet : ALERTE ARNAQUE, ALERTE CYBER, ACTU IA, ASTUCE.
6. **Vérifier avant de publier** : `python3 shoot.py /home/claude/te/pages/<k>_fr.html /tmp/x <t1> <t2> ...` sur 6 à 8 instants, regarder les images avec Read (texte qui déborde, émoji vivant, scène vide), corriger, refaire.
7. Commit + push, vérifier l'URL raw (200), puis publier via Buffer.

## 5. Publication Buffer
- Organisation `6b0f43874143c65cd42e51bd`. Canaux : TikTok `6b0f44f78541f09ecb10e7d8`, Instagram `6b0f44798541f09ecb10d5f3`, YouTube `6b0f590e8541f09ecb126d3a`.
- Instagram : `metadata.instagram={type:"reel",shouldShareToFeed:true,isAiGenerated:true}`, vidéo avec `thumbnailOffset:600`. Légende courte : **1re ligne = mots-clés recherchés + accroche** (ex. « Arnaque Vinted : … »), 2 lignes de faits, le réflexe ✅, un appel au partage 📤, puis **3 à 5 hashtags précis** (#arnaque + 2-3 de niche : #arnaquevinted, #astuceiphone…). Jamais #maroc.
- TikTok : `metadata.tiktok={title:"...",isAiGenerated:true}`, **`thumbnailOffset:100`** (constat du 8 déc. : avec 600, TikTok affiche l'image vers 6 s, donc la 2e scène, au lieu de l'accroche ; avec 100, l'accroche s'affiche), légende = phrase recherchable (TikTok est un moteur de recherche) + 3 hashtags.
- YouTube : la description ne doit contenir **ni `<` ni `>`** (Buffer refuse le post) : écrire « Réglages, Général, … » et pas « Réglages > Général ».
- YouTube Short : `metadata.youtube={type:"short",title:"... #shorts",categoryId:"28",madeForKids:false,isAiGenerated:true,privacy:"public"}`.
- `mode:"customScheduled"` + `dueAt` au format `2026-12-05T12:00:00+00:00` (Casablanca = UTC+0), ou `shareNow` pour l'urgent.

## 5 ter. Reels d'essai Instagram (décision du propriétaire, 8 déc. 2026 : option 1)
- La fonction « Essai » d'Instagram montre un Reel d'abord UNIQUEMENT à des non-abonnés ; il n'apparaît pas sur le profil, et il est partagé à tous s'il marche. Buffer ne sait pas l'activer ; vidIQ oui (gratuit, 0 crédit), mais seulement en publication immédiate.
- Les 4 Reels du jour restent programmés sur Buffer comme d'habitude. **En plus**, chaque run publie **1 Reel d'essai** via vidIQ : une variante d'un Short du jour avec une **autre accroche** (1er paragraphe et 1re scène différents, nouvelle clé `<k>b`, même voix clonée), pour tester quelle accroche marche le mieux.
- Étapes : `vidiq_social_account_list` (platform INSTAGRAM, prendre le compte @tech.expliquee avec canPublish=true) → `vidiq_video_upload` avec l'URL raw GitHub de la vidéo → `vidiq_instagram_publish_reel` avec `videoUrl` (le videoUrl rendu par l'upload), la légende, `isAiGenerated:true`, `trialParams:{graduationStrategy:"SS_PERFORMANCE"}` (partage automatique à tous s'il performe), puis continuer avec `containerId` / `mcpJobId` jusqu'à PUBLISHED. Ne jamais relancer un échec automatiquement.
- Si aucun compte Instagram n'est relié à vidIQ (ou canPublish=false), ne pas publier d'essai et le signaler dans le résumé.
- Au run suivant, comparer les stats de l'essai et du Reel normal du même sujet (temps regardé, partages) et en tirer la règle d'accroche du jour.

## 6. Fin de run
Résumé bref en français : sujets choisis (et pourquoi, chiffres vidIQ), vidéos créées, créneaux programmés par plateforme, sources principales, problèmes (quota TTS, limite YouTube…).
