import subprocess,sys
C={
'rsa':('RUMEUR','RSA-2048<br>A-T-IL <span>TOMBÉ</span>&nbsp;?','🔐'),
'artex':('ALERTE FBI','UNE IA PIRATE<br>UN RÉSEAU<br>EN <span>3&nbsp;H</span>','🤖'),
'pqc':('CHIFFREMENT','LE CHIFFREMENT<br>DE <span>DEMAIN</span><br>DÉJÀ FRAGILE&nbsp;?','⚛️'),
'binance':('PIRATAGES 2026 · ÉP.1','UN ENTRETIEN<br>À <span>6&nbsp;MILLIARDS&nbsp;$</span>','💼'),
'anthropic':('IA · ACTU','IL FREINE<br><span>SA PROPRE IA</span>&nbsp;?!','🛑'),
'usa':('PIRATAGES 2026 · ÉP.2','FBI, CIA…<br>LES USA<br><span>PIRATÉS</span>','🚨'),
'onepw':('PIRATAGES 2026 · ÉP.3','1PASSWORD<br><span>PIRATÉ</span>&nbsp;!','🔑'),
'bel0':('IA · VIE PRIVÉE','CETTE IA NE PEUT<br>PAS <span>LIRE</span><br>TA QUESTION','🔒'),
'rumeur':('FAKE NEWS','L’IA N’A PAS<br>CASSÉ <span>INTERNET</span>','❌'),
'iaweek':('EN 30 SECONDES','L’IA<br><span>CETTE SEMAINE</span>','⏱️'),
'ergo':('IA · ACTU','AMAZON<br>DÉFIE <span>CLAUDE</span>&nbsp;!','⚔️'),
'bred':('PIRATAGES 2026 · ÉP.6','UNE BANQUE<br>FRANÇAISE<br><span>PIRATÉE</span>','🏦'),
'pony':('PIRATAGES 2026 · ÉP.7','CE PLUGIN IA<br>VOLE TES<br><span>MOTS DE PASSE</span>','🧩'),
'rsi':('IA · ACTU','L’IA CONSTRUIT<br>LA PROCHAINE<br><span>IA</span>','⚙️'),
'gemlive':('IA · ACTU','CETTE IA<br>RÉPOND EN<br><span>0,39&nbsp;S</span>','⚡'),
'macompta':('PIRATAGES 2026 · ÉP.5','UNE PLATEFORME<br>AGRÉÉE<br><span>PIRATÉE</span>','🧾'),
'nsa':('ALERTE · CHIFFREMENT','LA NSA<br>SONNE<br>L’<span>ALARME</span>','🚨'),
'linux':('ALERTE · FAILLE CRITIQUE','UN BUG DE<br><span>21&nbsp;ANS</span><br>DANS LINUX','⚠️'),
'onprem':('IA · ACTU','CLAUDE<br>SANS LE<br><span>CLOUD</span>','🏦'),
'top5p':('TOP 5 · 2026','LES 5 PIRATAGES<br>LES PLUS<br><span>FOUS</span>','🔓'),
'pompe':('ARNAQUE · CARTE BANCAIRE','LE PLEIN QUI<br><span>VIDE</span> TON<br>COMPTE','⛽'),
'fauxcons':('ARNAQUE · BANQUE','CE N’EST PAS<br>TA <span>BANQUE</span>','📞'),
'cartes':('ALERTE · CARTES BANCAIRES','+ DE <span>700&nbsp;000</span><br>CARTES<br>VOLÉES','💳'),
'godf':('PIRATAGES 2026 · ÉP.4','CE VIRUS<br>LIT TES <span>SMS</span>&nbsp;!','📱'),
'chu':('ALERTE · DONNÉES DE SANTÉ','SOIGNÉ À<br><span>BORDEAUX</span>&nbsp;?','🏥'),
'ps5photo':('ARNAQUE · VINTED','TU PAIES<br>UNE <span>PHOTO</span>&nbsp;?','🎮'),
'metapub':('ARNAQUE · FACEBOOK','CETTE PUB<br>EST UNE<br><span>ARNAQUE</span>','💰'),
'gironum':('ALERTE · FUITE','TA <span>MAIRIE</span><br>PIRATÉE&nbsp;?','🏛️'),
'chromep256':('ALERTE · CHROME','CHROME VA<br><span>BLOQUER</span><br>DES SITES','⛔'),
'chu2':('ALERTE · DONNÉES DE SANTÉ','SOIGNÉ À<br><span>BORDEAUX</span>&nbsp;?','🏥'),
'ps52':('ARNAQUE · VINTED','TU PAIES<br>UNE <span>PHOTO</span>&nbsp;?','🎮'),
'meta2':('ARNAQUE · FACEBOOK','CETTE PUB<br>EST UNE<br><span>ARNAQUE</span>','💰'),
'meta4':('ARNAQUE · FACEBOOK','CETTE PUB<br>EST UNE<br><span>ARNAQUE</span>','💰'),
}
for k,(chip,title,emo) in C.items():
    html=f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../engine/base.css"><style>
html,body{{background:#1B1B1B}}#bg{{background-image:radial-gradient(circle,#333 2.6px,transparent 3px)}}
.t{{position:absolute;left:60px;right:60px;top:560px;text-align:center;font-family:D;font-weight:900;font-size:124px;line-height:1.02;letter-spacing:-3px;color:#FBF9F3}}
.t span{{color:#FFD23F}}</style></head><body><div id="bg"></div>
<div class="abs center" style="top:330px"><span class="chip red" style="font-size:54px">{chip}</span></div>
<div class="t">{title}</div>
<div class="abs center" style="top:1080px;font-size:190px;line-height:1">{emo}</div>
<div class="abs center" style="top:1370px"><span style="font-family:D;font-weight:900;font-size:40px;letter-spacing:6px;color:#FFD23F">TECH EXPLIQUÉE</span></div>
</body></html>'''
    open(f'pages/c2_{k}.html','w').write(html)
