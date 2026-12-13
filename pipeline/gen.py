#!/usr/bin/env python3
"""Génère les pages HTML animées : python3 gen.py <video> <lang> <durées json>"""
import json, sys, os

# ---------- textes à l'écran ----------
TX = {
 'binance': {
  'fr': dict(chip='ARNAQUE · CRYPTO', t1='UN ENTRETIEN<br>D\'EMBAUCHE…', s1='VOLÉS',
     date2='SEPTEMBRE 2026', call='Entretien en visio', rh='RH', you='TOI',
     c1='Vrai site d\'emploi', c2='2 entretiens en visio', c3='Tout a l\'air pro',
     file3='exercice_test.py', s3='LOGICIEL ESPION', t3='L\'« EXERCICE »',
     date4='29 OCTOBRE', w='Portefeuille', rec='LE PLUS GROS VOL CRYPTO DE L\'HISTOIRE', fbi='Le FBI accuse', tt='TraderTraitor', kp='pirates nord-coréens',
     enc='Chiffrement', encok='intact', hum='Humain', humko='piégé', exe='lance_moi.exe', no='NON !',
     t6='ET SI LES <span>MATHS</span><br>LÂCHAIENT ?', cracked='CASSÉ', solid='SOLIDE… pour l\'instant', cta='LA SUITE : notre vidéo RSA'),
  'ar': dict(chip='احتيال · كريبتو', t1='مقابلةُ عمل…', s1='مسروقة',
     date2='سبتمبر 2026', call='مقابلة عبر الفيديو', rh='HR', you='أنت',
     c1='موقع توظيف حقيقي', c2='مقابلتان عبر الفيديو', c3='كل شيء يبدو احترافيًا',
     file3='exercice_test.py', s3='برنامج تجسّس', t3='«التمرين»',
     date4='29 أكتوبر', w='محفظة', rec='أكبر سرقة كريبتو في التاريخ', fbi='الـFBI يتّهم', tt='TraderTraitor', kp='قراصنة من كوريا الشمالية',
     enc='التشفير', encok='سليم', hum='الإنسان', humko='مخدوع', exe='lance_moi.exe', no='لا!',
     t6='ماذا لو انهارت<br><span>الرياضيات</span>؟', cracked='مكسور', solid='قوي… حتى الآن', cta='التتمّة: فيديو RSA'),
  'darija': dict(chip='نصبة · كريبتو', t1='أونترفيو ديال الخدمة…', s1='تسرقو',
     date2='شتنبر 2026', call='أونترفيو بالفيديو', rh='HR', you='نتا',
     c1='سيت ديال الخدمة حقيقي', c2='جوج أونترفيوات بالفيديو', c3='كلشي باين بروفيسيونيل',
     file3='exercice_test.py', s3='برنامج ديال التجسس', t3='«التمرين»',
     date4='29 أكتوبر', w='بزطام', rec='أكبر سرقة كريبتو فالتاريخ', fbi='الـFBI كيتهم', tt='TraderTraitor', kp='هاكرز من كوريا الشمالية',
     enc='التشفير', encok='سالم', hum='بنادم', humko='تشمّت', exe='lance_moi.exe', no='لا!',
     t6='إلا طاحت<br><span>الرياضيات</span>؟', cracked='تهرّس', solid='قوي… حتى لدابا', cta='الباقي: فيديو RSA'),
 },
 'anthropic': {
  'fr': dict(chip='IA · ACTU', t1='IL APPUIE SUR<br>LE <span>FREIN</span> !', s1='STOP',
     name='Dario Amodei', role='PDG d\'Anthropic · Claude', loop='L\'IA construit<br>la prochaine IA', since='depuis cet été',
     nov='NOV.', jan='JANV.', delay='+6 semaines min.', eng='100+ ingénieurs → sécurité', train='Prochain modèle',
     zero='0', inc='INCIDENT', prud='PRUDENCE',
     law='PROJET DE LOI', l1='L\'État teste les IA les plus puissantes', l2='Il bloque leur sortie si la sécurité ne suit pas', oai='OpenAI aussi veut encadrer l\'IA',
     q='RALENTIR <span>L\'IA</span> ?', b1='SAGESSE', b2='ERREUR', com='Dis-le en commentaire'),
  'ar': dict(chip='ذكاء اصطناعي · أخبار', t1='ضغط على<br><span>الفرامل</span>!', s1='توقّف',
     name='داريو أمودي', role='رئيس أنثروبيك · Claude', loop='الذكاء الاصطناعي يبني<br>الذكاء الاصطناعي التالي', since='منذ هذا الصيف',
     nov='نوفمبر', jan='يناير', delay='+6 أسابيع على الأقل', eng='+100 مهندس ← الأمان', train='النموذج القادم',
     zero='0', inc='حادث', prud='حذر',
     law='مشروع قانون', l1='الدولة تختبر أقوى الأنظمة', l2='تمنع إطلاقها إذا لم يكن الأمان كافيًا', oai='OpenAI أيضًا تريد تقنين الذكاء الاصطناعي',
     q='إبطاء<br><span>الذكاء الاصطناعي</span>؟', b1='حكمة', b2='خطأ', com='أخبرنا في التعليقات'),
  'darija': dict(chip='الذكاء الاصطناعي · أخبار', t1='ضغط على<br><span>الفران</span>!', s1='حبس',
     name='داريو أمودي', role='المدير ديال أنثروبيك · Claude', loop='الذكاء الاصطناعي كيبني<br>الذكاء الاصطناعي اللي جاي', since='من هاد الصيف',
     nov='نونبر', jan='يناير', delay='+6 سيمانات على الأقل', eng='+100 مهندس ← الأمان', train='الموديل الجاي',
     zero='0', inc='حادث', prud='الحذر',
     law='مشروع قانون', l1='الدولة كتجرب أقوى الأنظمة', l2='كتمنع خروجها إلا الأمان ماشي كافي', oai='OpenAI حتى هي بغات تقنين الذكاء الاصطناعي',
     q='نبطّأو<br><span>الذكاء الاصطناعي</span>؟', b1='حكمة', b2='غلطة', com='قولها لينا فالكومونتير'),
 }}

# ---------- icônes ----------
BRIEF = '''<svg width="300" height="260" viewBox="0 0 300 260"><rect x="95" y="20" width="110" height="60" rx="18" fill="none" stroke="#1B1B1B" stroke-width="18"/><rect x="20" y="70" width="260" height="170" rx="30" fill="#2F4FE0" stroke="#1B1B1B" stroke-width="14"/><rect x="20" y="130" width="260" height="14" fill="#1B1B1B"/><rect x="128" y="118" width="44" height="40" rx="8" fill="#FFD23F" stroke="#1B1B1B" stroke-width="8"/></svg>'''
BUG = '''<svg width="230" height="230" viewBox="0 0 230 230"><g stroke="#1B1B1B" stroke-width="14" stroke-linecap="round"><line x1="60" y1="90" x2="20" y2="70"/><line x1="170" y1="90" x2="210" y2="70"/><line x1="55" y1="130" x2="15" y2="130"/><line x1="175" y1="130" x2="215" y2="130"/><line x1="60" y1="170" x2="22" y2="195"/><line x1="170" y1="170" x2="208" y2="195"/><line x1="95" y1="45" x2="80" y2="15"/><line x1="135" y1="45" x2="150" y2="15"/></g><ellipse cx="115" cy="135" rx="62" ry="78" fill="#E5484D" stroke="#1B1B1B" stroke-width="12"/><line x1="115" y1="65" x2="115" y2="210" stroke="#1B1B1B" stroke-width="10"/><circle cx="115" cy="55" r="32" fill="#1B1B1B"/></svg>'''
LOCK = '''<svg width="200" height="230" viewBox="0 0 200 230"><path d="M50 100 V70 a50 50 0 0 1 100 0 V100" fill="none" stroke="#1B1B1B" stroke-width="20"/><rect x="18" y="95" width="164" height="125" rx="26" fill="#2F4FE0" stroke="#1B1B1B" stroke-width="12"/><circle cx="100" cy="150" r="16" fill="#FBF9F3"/><rect x="93" y="155" width="14" height="34" rx="6" fill="#FBF9F3"/></svg>'''
HOOK = '''<svg width="200" height="230" viewBox="0 0 200 230"><path d="M120 20 V150 a45 45 0 1 1 -90 0 V128 L10 150" fill="none" stroke="#1B1B1B" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/><circle cx="120" cy="22" r="16" fill="#E5484D" stroke="#1B1B1B" stroke-width="8"/></svg>'''
FILE = '''<svg width="90" height="110" viewBox="0 0 90 110"><path d="M8 8 H58 L82 32 V102 H8 Z" fill="#FBF9F3" stroke="#1B1B1B" stroke-width="8" stroke-linejoin="round"/><path d="M58 8 V32 H82" fill="none" stroke="#1B1B1B" stroke-width="8"/><rect x="20" y="55" width="50" height="10" rx="4" fill="#E5484D"/><rect x="20" y="75" width="36" height="10" rx="4" fill="#1B1B1B"/></svg>'''
DOC = '''<svg width="150" height="180" viewBox="0 0 150 180"><path d="M10 10 H105 L140 45 V170 H10 Z" fill="#FBF9F3" stroke="#1B1B1B" stroke-width="10" stroke-linejoin="round"/><g fill="#1B1B1B"><rect x="30" y="65" width="90" height="10" rx="4"/><rect x="30" y="90" width="90" height="10" rx="4"/><rect x="30" y="115" width="60" height="10" rx="4"/></g><circle cx="110" cy="140" r="22" fill="#E5484D" stroke="#1B1B1B" stroke-width="7"/></svg>'''

def gauge():
    ticks=''.join(f'<line x1="300" y1="70" x2="300" y2="110" stroke="#1B1B1B" stroke-width="12" stroke-linecap="round" transform="rotate({a} 300 300)"/>' for a in range(-90,91,30))
    return f'''<svg width="600" height="360" viewBox="0 0 600 360" style="overflow:visible">
<path d="M40 300 A260 260 0 0 1 560 300" fill="none" stroke="#1B1B1B" stroke-width="44" stroke-linecap="round"/>
<path d="M40 300 A260 260 0 0 1 560 300" fill="none" stroke="#FBF9F3" stroke-width="26" stroke-linecap="round"/>
<path d="M430 75 A260 260 0 0 1 560 300" fill="none" stroke="#E5484D" stroke-width="26" stroke-linecap="round"/>
{ticks}
<g class="a" data-a="needle" data-r0="75" data-r1="-70" data-at="0.25" data-dur="1.1" style="transform-origin:300px 300px"><line x1="300" y1="300" x2="300" y2="85" stroke="#1B1B1B" stroke-width="18" stroke-linecap="round"/></g>
<circle cx="300" cy="300" r="34" fill="#2F4FE0" stroke="#1B1B1B" stroke-width="12"/></svg>'''

def A(a, at=0, extra='', dur=None, cls='', style='', inner='', tag='div'):
    d = f' data-dur="{dur}"' if dur else ''
    return f'<{tag} class="a {cls}" data-a="{a}" data-at="{at}"{d} {extra} style="{style}">{inner}</{tag}>'

def scenes_binance(L, rtl):
    al = 'right' if rtl else 'left'
    s = []
    # 1 accroche
    s.append(f'''
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span class="chip red">{L["chip"]}</span>')}</div>
 <div class="abs center" style="top:330px">{A('pop',0.04,inner=BRIEF)}</div>
 <div class="abs center title" style="top:640px">{A('up',0.08,inner=L['t1'])}</div>
 <div class="abs center" style="top:{1000 if not rtl else 960}px">{A('count',0.25,cls='num',style='font-size:118px;color:#E5484D;direction:ltr',extra='data-from="0" data-to="6300000000" data-pre="$" data-sep=" "',dur=1.4)}</div>
 <div class="abs center" style="top:1210px">{A('stamp',0.62,inner=f'<span class="stamp">{L["s1"]}</span>')}</div>''')
    # 2 recruteur
    s.append(f'''
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span class="chip">{L["date2"]}</span>')}</div>
 <div class="abs card" style="left:90px;right:90px;top:330px;height:470px;overflow:hidden">
   <div style="background:#1B1B1B;color:#FBF9F3;font-size:44px;padding:18px 34px;display:flex;align-items:center;gap:18px"><span style="width:26px;height:26px;border-radius:50%;background:#E5484D;display:inline-block"></span>{L['call']}</div>
   <div style="display:flex;gap:30px;padding:40px;justify-content:center">
     {A('pop',0.08,inner=f'<div style="width:340px;height:260px;border-radius:26px;background:#2F4FE0;border:7px solid #1B1B1B;display:flex;align-items:center;justify-content:center;font-size:120px;color:#FBF9F3;font-family:D">{L["rh"]}</div>')}
     {A('pop',0.16,inner=f'<div style="width:340px;height:260px;border-radius:26px;background:#FFD23F;border:7px solid #1B1B1B;display:flex;align-items:center;justify-content:center;font-size:96px">{L["you"]}</div>')}
   </div></div>
 <div class="abs" style="left:90px;right:90px;top:880px">
   {A(al,0.3,inner=f'<div class="card check row"><span class="ok">✓</span>{L["c1"]}</div>')}
   {A(al,0.52,inner=f'<div class="card check row"><span class="ok">✓</span>{L["c2"]}</div>')}
   {A(al,0.74,inner=f'<div class="card check row"><span class="ok">✓</span>{L["c3"]}</div>')}
 </div>''')
    # 3 piège
    code = ['def solve(data):', '    # ton exercice ici', '    return sorted(data)', '', 'import os, base64', 'os.system(payload)']
    lines = ''.join(A('type', 0.08+i*0.07, dur=0.35, inner=c or ' ') for i, c in enumerate(code))
    s.append(f'''
 <div class="abs center title" style="top:200px">{A('up',0,inner=L['t3'])}</div>
 <div class="abs card" id="ed" style="left:80px;right:80px;top:380px;height:640px;overflow:hidden">
   <div style="background:#1B1B1B;color:#FBF9F3;font-family:M;font-size:40px;padding:18px 34px;direction:ltr;text-align:left">● ● ●&nbsp;&nbsp;{L['file3']}</div>
   <div class="code" style="padding:34px 44px">{lines}</div>
   {A('class',0.62,extra='data-cls="on"',cls='alarm abs',style='inset:0')}
 </div>
 <div class="abs center" style="top:1080px">{A('shake',0.62,inner=BUG)}</div>
 <div class="abs center" style="top:1340px">{A('stamp',0.7,inner=f'<span class="stamp" style="{"font-size:86px" if rtl else ""}">{L["s3"]}</span>')}</div>''')
    # 4 casse
    wallets = ''.join(f'''<div style="flex:1">{A('pop',0.05+i*0.05,inner=f"""<div class="card" style="height:330px;padding:18px;display:flex;flex-direction:column;justify-content:flex-end;border-radius:28px"><div style="height:100%;display:flex;align-items:flex-end"><div class="a" data-a="bar" data-prop="height" data-w0="100" data-w="3" data-at="{0.2+i*0.06}" data-dur="1.2" style="width:100%;height:100%;background:#FFD23F;border:6px solid #1B1B1B;border-radius:16px"></div></div><div style="font-size:34px;text-align:center;margin-top:10px">{L['w']}</div></div>""")}</div>''' for i in range(3))
    s.append(f'''
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span class="chip red">{L["date4"]}</span>')}</div>
 <div class="abs" style="left:90px;right:90px;top:330px;display:flex;gap:34px;direction:ltr">{wallets}</div>
 <div class="abs center" style="top:740px">{A('count',0.18,cls='num',style='font-size:112px;color:#E5484D;direction:ltr',extra='data-from="0" data-to="6300000000" data-pre="-$" data-sep=" "',dur=1.3)}</div>
 <div class="abs center" style="top:920px">{A('pop',0.45,inner=f'<span class="chip yel" style="font-size:44px">{L["rec"]}</span>')}</div>
 <div class="abs card" style="left:120px;right:120px;top:1080px;padding:40px;text-align:center">
   {A('fade',0.62,inner=f'<div class="sub">{L["fbi"]}</div>')}
   {A('pop',0.68,inner=f'<div class="num" style="font-size:96px;color:#E5484D;direction:ltr;letter-spacing:-3px">{L["tt"]}</div>')}
   {A('fade',0.76,inner=f'<div class="sub" style="color:#2F4FE0">{L["kp"]}</div>')}
 </div>''')
    # 5 leçon
    s.append(f'''
 <div class="abs" style="left:80px;right:80px;top:220px;display:flex;gap:40px">
   <div style="flex:1">{A('pop',0.03,inner=f'<div class="card" style="padding:40px 20px;text-align:center">{LOCK}<div class="sub" style="margin-top:20px">{L["enc"]}</div><div class="row" style="justify-content:center;margin-top:16px"><span class="ok">✓</span><span class="sub" style="color:#1FA971">{L["encok"]}</span></div></div>')}</div>
   <div style="flex:1">{A('pop',0.2,inner=f'<div class="card" style="padding:40px 20px;text-align:center;border-color:#E5484D">{HOOK}<div class="sub" style="margin-top:20px">{L["hum"]}</div><div class="row" style="justify-content:center;margin-top:16px"><span class="ko">✗</span><span class="sub" style="color:#E5484D">{L["humko"]}</span></div></div>')}</div>
 </div>
 <div class="abs center" style="top:930px">{A('up',0.5,inner=f'<div class="card row" style="display:inline-flex;padding:26px 44px;direction:ltr">{FILE}<span class="num" style="font-size:62px;letter-spacing:-2px">{L["exe"]}</span></div>')}</div>
 <div class="abs center" style="top:1180px">{A('stamp',0.72,inner=f'<span class="stamp" style="font-size:190px;padding:0 70px">{L["no"]}</span>')}</div>''')
    # 6 RSA
    s.append(f'''
 <div class="abs center title" style="top:200px">{A('up',0,inner=L['t6'])}</div>
 <div class="abs" style="left:90px;right:90px;top:{560 if not rtl else 620}px">
   {A('left',0.2,inner=f"""<div class="card" style="padding:34px;margin-bottom:46px"><div class="row" style="justify-content:space-between;direction:ltr"><span class="num" style="font-size:68px">RSA-260</span><span class="num" style="font-size:44px;color:#777">862 bits</span></div><div style="height:56px;border:6px solid #1B1B1B;border-radius:14px;margin-top:18px;overflow:hidden;direction:ltr"><div class="a" data-a="bar" data-w="42" data-at="0.25" style="height:100%;background:#E5484D"></div></div><div class="row" style="margin-top:20px"><span class="ko">✗</span><span class="sub" style="color:#E5484D">{L['cracked']}</span></div></div>""")}
   {A('left',0.45,inner=f"""<div class="card" style="padding:34px"><div class="row" style="justify-content:space-between;direction:ltr"><span class="num" style="font-size:68px">RSA-2048</span><span class="num" style="font-size:44px;color:#777">2048 bits</span></div><div style="height:56px;border:6px solid #1B1B1B;border-radius:14px;margin-top:18px;overflow:hidden;direction:ltr"><div class="a" data-a="bar" data-w="100" data-at="0.5" data-dur="0.8" style="height:100%;background:#2F4FE0"></div></div><div class="row" style="margin-top:20px"><span class="ok">✓</span><span class="sub" style="color:#2F4FE0">{L['solid']}</span></div></div>""")}
 </div>
 <div class="abs center" style="top:1390px">{A('pulse',0.78,inner=f'<span class="chip blue" style="font-size:52px;padding:22px 44px">▶ {L["cta"]}</span>')}</div>''')
    return s

def scenes_anthropic(L, rtl):
    al = 'right' if rtl else 'left'
    s = []
    s.append(f'''
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span class="chip blue">{L["chip"]}</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.03,inner=gauge())}</div>
 <div class="abs center title" style="top:820px">{A('up',0.12,inner=L['t1'])}</div>
 <div class="abs center" style="top:{1150 if not rtl else 1200}px">{A('stamp',0.6,inner=f'<span class="stamp">{L["s1"]}</span>')}</div>''')
    loop = f'''<svg width="560" height="560" viewBox="0 0 560 560">
<g class="a" data-a="spin" data-speed="40" style="transform-origin:280px 280px"><circle cx="280" cy="280" r="200" fill="none" stroke="#1B1B1B" stroke-width="16" stroke-dasharray="70 40"/>
<path d="M480 280 l-30 -40 h60 z" fill="#E5484D" stroke="#1B1B1B" stroke-width="8"/><path d="M80 280 l30 40 h-60 z" fill="#E5484D" stroke="#1B1B1B" stroke-width="8"/></g>
<circle cx="280" cy="280" r="120" fill="#2F4FE0" stroke="#1B1B1B" stroke-width="12"/><text x="280" y="318" text-anchor="middle" font-family="D" font-weight="900" font-size="110" fill="#FBF9F3">{'AI' if rtl else 'IA'}</text></svg>'''
    s.append(f'''
 <div class="abs card" style="left:90px;right:90px;top:190px;padding:34px 44px">
   {A('fade',0,inner=f'<div style="font-size:72px;font-weight:900">{L["name"]}</div>')}
   {A('fade',0.06,inner=f'<div class="sub" style="color:#2F4FE0">{L["role"]}</div>')}</div>
 <div class="abs center" style="top:520px">{A('pop',0.3,inner=loop)}</div>
 <div class="abs center" style="top:1110px">{A('pop',0.22,inner=f'<span class="chip yel">{L["since"]}</span>')}</div>
 <div class="abs center title" style="top:1250px;font-size:76px">{A('up',0.5,inner=L['loop'])}</div>''')
    dots = ''.join('<i></i>' for _ in range(100))
    s.append(f'''
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span class="chip">{L["train"]}</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:330px;display:flex;align-items:center;justify-content:space-between">
   {A('pop',0.05,inner=f'<div class="card" style="width:330px;height:300px;display:flex;align-items:center;justify-content:center;font-size:84px;position:relative">{L["nov"]}<div class="a" data-a="stamp" data-at="0.2" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><svg width="260" height="260"><path d="M30 30 L230 230 M230 30 L30 230" stroke="#E5484D" stroke-width="30" stroke-linecap="round"/></svg></div></div>')}
   {A('pop',0.25,inner=f'<svg width="140" height="100" style="transform:scaleX({-1 if rtl else 1})"><path d="M10 50 H110 M80 15 L120 50 L80 85" fill="none" stroke="#1B1B1B" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg>')}
   {A('pop',0.3,inner=f'<div class="card" style="width:330px;height:300px;display:flex;align-items:center;justify-content:center;font-size:84px;background:#2F4FE0;color:#FBF9F3">{L["jan"]}</div>')}
 </div>
 <div class="abs center" style="top:710px">{A('pop',0.38,inner=f'<span class="chip red">{L["delay"]}</span>')}</div>
 <div class="abs center" style="top:880px">{A('dots',0.55,dur=1.4,cls='dots',inner=dots)}</div>
 <div class="abs center" style="top:1420px">{A('up',0.6,inner=f'<div class="sub">{L["eng"]}</div>')}</div>''')
    s.append(f'''
 <div class="abs center" style="top:330px">{A('pop',0.02,inner=f'<div style="font-family:D;font-weight:900;font-size:520px;line-height:1">{L["zero"]}</div>')}</div>
 <div class="abs center" style="top:900px">{A('up',0.12,inner=f'<div style="font-size:120px;font-weight:900">{L["inc"]}</div>')}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.5,inner=f'<span class="stamp" style="border-color:#2F4FE0;color:#2F4FE0">{L["prud"]}</span>')}</div>''')
    s.append(f'''
 <div class="abs card" style="left:80px;right:80px;top:200px;padding:44px">
   <div class="row">{A('pop',0,inner=DOC)}{A('fade',0.04,inner=f'<div style="font-size:78px;font-weight:900">{L["law"]}</div>')}</div>
   {A(al,0.2,inner=f'<div class="row" style="margin-top:40px;font-size:52px"><span class="ok">✓</span>{L["l1"]}</div>')}
   {A(al,0.45,inner=f'<div class="row" style="margin-top:34px;font-size:52px"><span class="ok">✓</span>{L["l2"]}</div>')}
 </div>
 <div class="abs center" style="top:1060px;padding:0 80px">{A('pop',0.75,inner=f'<span class="chip yel" style="font-size:46px;line-height:1.4">{L["oai"]}</span>')}</div>''')
    s.append(f'''
 <div class="abs center title" style="top:260px">{A('up',0,inner=L['q'])}</div>
 <div class="abs" style="left:100px;right:100px;top:760px;display:flex;gap:40px">
   <div style="flex:1">{A('pulse',0.15,extra='data-ph="0"',inner=f'<div class="card" style="text-align:center;padding:60px 0;font-size:84px;background:#2F4FE0;color:#FBF9F3">{L["b1"]}</div>')}</div>
   <div style="flex:1">{A('pulse',0.3,extra='data-ph="3.1"',inner=f'<div class="card" style="text-align:center;padding:60px 0;font-size:84px;background:#E5484D;color:#FBF9F3">{L["b2"]}</div>')}</div>
 </div>
 <div class="abs center" style="top:1180px">{A('up',0.5,inner=f'<div class="sub">{L["com"]}</div>')}</div>
 <div class="abs center" style="top:1290px">{A('pulse',0.55,inner='<svg width="120" height="140"><path d="M60 10 V120 M15 80 L60 125 L105 80" fill="none" stroke="#E5484D" stroke-width="20" stroke-linecap="round" stroke-linejoin="round"/></svg>')}</div>''')
    return s


TX['usa'] = {
 'fr': dict(chip='CYBER · USA', t1='LES USA PIRATÉS<br><span>EN SÉRIE</span> !', a=['FBI','CIA','USDA','AIR FORCE'],
   db='Base criminelle nationale', dbs='relie toutes les polices du pays', inv='ENQUÊTE EN COURS',
   same='LE MÊME JOUR', cia='Données non classifiées… mais exposées', usda='Systèmes de paiement touchés ?', ag='Ministère de l\'Agriculture',
   af='AIR FORCE · CLOUD ONE', cp='Plan de contrôle =', remote='télécommande universelle', more='autres incidents (Reuters)',
   ai='Outil d\'IA qui automatise le piratage', warn='Aucune preuve d\'un attaquant unique',
   q='ET TON <span>MOT DE PASSE</span>,<br>IL TIENT ?', tfa='Active la double authentification (2FA)', now='MAINTENANT'),
 'ar': dict(chip='سيبراني · أمريكا', t1='أمريكا<br><span>تُخترَق</span> تباعًا!', a=['FBI','CIA','USDA','AIR FORCE'],
   db='قاعدة البيانات الجنائية الوطنية', dbs='تربط كل أجهزة الشرطة', inv='تحقيق جارٍ',
   same='في اليوم نفسه', cia='بيانات غير سرّية… لكنها مكشوفة', usda='أنظمة الدفع مُصابة؟', ag='وزارة الزراعة',
   af='سلاح الجو · CLOUD ONE', cp='لوحة التحكّم =', remote='جهاز تحكّم شامل', more='حوادث أخرى (رويترز)',
   ai='أداة ذكاء اصطناعي تجعل الاختراق آليًا', warn='لا دليل على مهاجم واحد',
   q='وكلمةُ <span>مرورك</span>،<br>هل تصمد؟', tfa='فعّل المصادقة الثنائية (2FA)', now='الآن'),
}
DBI = """<svg width="200" height="230" viewBox="0 0 200 230"><g stroke="#1B1B1B" stroke-width="12" fill="#2F4FE0"><ellipse cx="100" cy="45" rx="80" ry="30"/><path d="M20 45 V185 A80 30 0 0 0 180 185 V45" /></g><path d="M20 95 A80 30 0 0 0 180 95 M20 140 A80 30 0 0 0 180 140" fill="none" stroke="#1B1B1B" stroke-width="10"/><ellipse cx="100" cy="45" rx="80" ry="30" fill="#FFD23F" stroke="#1B1B1B" stroke-width="12"/></svg>"""
CLOUD = """<svg width="420" height="270" viewBox="0 0 420 270"><path d="M110 230 H320 a80 80 0 0 0 0-160 a110 110 0 0 0 -205 25 a70 70 0 0 0 -5 135 z" fill="#FBF9F3" stroke="#1B1B1B" stroke-width="16" stroke-linejoin="round"/><g fill="#E5484D" stroke="#1B1B1B" stroke-width="8"><rect x="150" y="130" width="120" height="70" rx="14"/></g><circle cx="185" cy="165" r="12" fill="#FBF9F3"/><circle cx="235" cy="165" r="12" fill="#FBF9F3"/></svg>"""
CPU = """<svg width="260" height="260" viewBox="0 0 260 260"><g stroke="#1B1B1B" stroke-width="14" stroke-linecap="round">""" + ''.join(f'<line x1="{x}" y1="20" x2="{x}" y2="55"/><line x1="{x}" y1="205" x2="{x}" y2="240"/><line x1="20" y1="{x}" x2="55" y2="{x}"/><line x1="205" y1="{x}" x2="240" y2="{x}"/>' for x in (90,130,170)) + """</g><rect x="55" y="55" width="150" height="150" rx="26" fill="#E5484D" stroke="#1B1B1B" stroke-width="14"/><text x="130" y="152" text-anchor="middle" font-family="M" font-weight="800" font-size="62" fill="#FBF9F3">AI</text></svg>"""

def scenes_usa(L, rtl):
    al = 'right' if rtl else 'left'
    s = []
    badges = ''.join(f"""<div style="position:relative">{A('pop',0.12+i*0.12,inner=f'<div class="card" style="height:230px;display:flex;align-items:center;justify-content:center;font-family:D;font-weight:900;font-size:{92 if len(x)<5 else 68}px">{x}</div>')}<div style="position:absolute;right:-26px;top:-30px;pointer-events:none">{A('stamp',0.2+i*0.12,inner='<span class="stamp" style="font-size:44px;padding:2px 18px;border-width:7px">PIRATÉ</span>' if not rtl else '<span class="stamp" style="font-size:40px;padding:0 18px;border-width:7px">مُخترَق</span>')}</div></div>""" for i,x in enumerate(L['a']))
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span class="chip red">{L["chip"]}</span>')}</div>
 <div class="abs center title" style="top:330px">{A('up',0.03,inner=L['t1'])}</div>
 <div class="abs" style="left:100px;right:100px;top:{620 if not rtl else 680}px;display:grid;grid-template-columns:1fr 1fr;gap:40px;direction:ltr">{badges}</div>""")
    nodes=''.join(f'<line x1="300" y1="300" x2="{300+230*__import__("math").cos(a)}" y2="{300+230*__import__("math").sin(a)}" stroke="#1B1B1B" stroke-width="8" stroke-dasharray="18 12"/>' for a in [i*0.785 for i in range(8)])
    dots=''.join(f'<circle cx="{300+230*__import__("math").cos(a)}" cy="{300+230*__import__("math").sin(a)}" r="34" fill="#FFD23F" stroke="#1B1B1B" stroke-width="8"/>' for a in [i*0.785 for i in range(8)])
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner='<span class="chip" style="font-size:64px;font-family:D">FBI</span>')}</div>
 <div class="abs center" style="top:330px">{A('pop',0.05,inner=f'<svg width="600" height="600" viewBox="0 0 600 600">{nodes}{dots}<foreignObject x="200" y="185" width="200" height="230"><div xmlns="http://www.w3.org/1999/xhtml">{DBI}</div></foreignObject></svg>')}</div>
 <div class="abs center" style="top:980px">{A('up',0.2,inner=f'<div style="font-size:66px;font-weight:900">{L["db"]}</div><div class="sub" style="color:#2F4FE0">{L["dbs"]}</div>')}</div>
 <div class="abs center" style="top:1250px">{A('stamp',0.6,inner=f'<span class="stamp" style="font-size:84px">{L["inv"]}</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span class="chip yel">{L["same"]}</span>')}</div>
 <div class="abs" style="left:90px;right:90px;top:360px">
   {A(al,0.05,inner=f'<div class="card" style="padding:40px 44px;margin-bottom:50px"><div style="font-family:D;font-weight:900;font-size:110px;color:#E5484D">CIA</div><div class="sub">{L["cia"]}</div></div>')}
   {A(al,0.5,inner=f'<div class="card" style="padding:40px 44px"><div style="font-family:D;font-weight:900;font-size:110px;color:#2F4FE0">USDA</div><div class="sub" style="color:#777">{L["ag"]}</div><div class="sub">{L["usda"]}</div></div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span class="chip blue">{L["af"]}</span>')}</div>
 <div class="abs center" style="top:350px">{A('shake',0.05,inner=CLOUD)}</div>
 <div class="abs center" style="top:700px">{A('up',0.2,inner=f'<div class="sub">{L["cp"]}</div><div style="font-size:74px;font-weight:900;color:#E5484D">{L["remote"]}</div>')}</div>
 <div class="abs center" style="top:1020px">{A('pop',0.62,inner=f'<div class="card" style="display:inline-block;padding:30px 60px"><span class="a num" data-a="count" data-at="0.62" data-dur="0.8" data-from="0" data-to="6" data-pre="+" style="font-size:160px;color:#E5484D;direction:ltr;display:inline-block"></span><div class="sub">{L["more"]}</div></div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0.02,inner=CPU)}</div>
 <div class="abs center" style="top:520px">{A('up',0.08,inner='<div class="num" style="font-size:170px">ARTEX</div>')}</div>
 <div class="abs center" style="top:760px;padding:0 90px">{A('up',0.18,inner=f'<div class="sub">{L["ai"]}</div>')}</div>
 <div class="abs center" style="top:1000px;padding:0 90px">{A('pop',0.55,inner=f'<div class="card row" style="display:inline-flex;padding:30px 40px;border-color:#E5484D;font-size:52px"><span class="ko">!</span>{L["warn"]}</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:220px">{A('up',0,inner=L['q'])}</div>
 <div class="abs" style="left:120px;right:120px;top:{620 if not rtl else 700}px">{A('pop',0.12,inner='<div class="card" style="padding:40px;direction:ltr;text-align:left"><span class="a num" data-a="type" data-at="0.15" data-dur="0.8" style="font-size:110px;letter-spacing:10px">●●●●●●●●</span></div>')}</div>
 <div class="abs" style="left:100px;right:100px;top:{940 if not rtl else 1020}px">{A(al,0.4,inner=f'<div class="card check row"><span class="ok">✓</span>{L["tfa"]}</div>')}</div>
 <div class="abs center" style="top:{1230 if not rtl else 1300}px">{A('stamp',0.65,inner=f'<span class="stamp" style="font-size:130px">{L["now"]}</span>')}</div>""")
    return s

TX['onepw'] = {'fr': dict()}
TX['iaweek'] = {'fr': dict()}
KEYSVG = """<svg width="300" height="300" viewBox="0 0 300 300"><circle cx="150" cy="150" r="130" fill="#2F4FE0" stroke="#1B1B1B" stroke-width="14"/><circle cx="150" cy="150" r="70" fill="#FBF9F3" stroke="#1B1B1B" stroke-width="12"/><rect x="138" y="110" width="24" height="80" rx="10" fill="#1B1B1B"/></svg>"""
def scenes_onepw(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">LES PIRATAGES DE 2026 · ÉP. 3</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner='MÊME LE <span>GESTIONNAIRE</span><br>DE MOTS DE PASSE<br>PIRATÉ !')}</div>
 <div class="abs center" style="top:800px">{A('shake',-1,inner=KEYSVG)}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span style="display:inline-block;font-family:D;font-weight:900;font-size:130px;padding:10px 50px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:#FBF9F3">1Password</span>')}</div>
 <div class="abs center" style="top:520px">{A('pop',0.2,inner='<span class="chip red">19 NOVEMBRE</span>')}</div>
 <div class="abs card" style="left:120px;right:120px;top:680px;padding:40px;text-align:center">{A('up',0.35,inner='<div style="font-family:M;font-size:84px">GitHub</div><div class="sub">compte d’un employé</div>')}{A('stamp',0.65,inner='<span class="stamp" style="font-size:80px;margin-top:20px">PIRATÉ</span>')}</div>""")
    code=['git push origin main','+ steal(customers)','  .send(attacker)']
    lines=''.join(A('type',0.3+i*0.12,dur=0.4,inner=c) for i,c in enumerate(code))
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:84px">{A('up',0,inner='CODE <span>MALVEILLANT</span><br>DANS LES SERVEURS')}</div>
 <div class="abs card" style="left:80px;right:80px;top:520px;overflow:hidden"><div style="background:#1B1B1B;color:#FBF9F3;font-family:M;font-size:40px;padding:16px 30px">● ● ●  backend</div><div class="code" style="padding:30px 40px;font-size:50px">{lines}</div></div>
 <div class="abs center" style="top:980px">{A('shake',0.7,inner=BUG)}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px">{A('up',0,inner='<span>ASPIRÉS</span> :')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">✗</span>Noms</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ko">✗</span>E-mails</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ko">✗</span>Identifiants de comptes</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=LOCK.replace('width="200" height="230"','width="300" height="345"'))}</div>
 <div class="abs center title" style="top:640px;font-size:84px">{A('up',0.15,inner='COFFRES & MOTS<br>DE PASSE : <i>INTACTS</i>')}</div>
 <div class="abs center" style="top:1000px">{A('stamp',0.5,inner='<span class="stamp" style="border-color:#1FA971;color:#1FA971">OUF !</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:210px">{A('pop',0,inner='<span class="chip red">ATTENTION</span>')}</div>
 <div class="abs center title" style="top:360px;font-size:88px">{A('up',0.05,inner='MÉFIE-TOI DES<br><span>FAUX E-MAILS</span><br>« 1PASSWORD »')}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.55,inner='<span class="chip blue" style="font-size:54px;padding:22px 44px">▶ ABONNE-TOI POUR LA SUITE</span>')}</div>""")
    return s

def scenes_iaweek(L, rtl):
    def item(n,head,sub,ic):
        return f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner=f'<span style="display:inline-flex;width:170px;height:170px;border-radius:50%;background:#E5484D;color:#fff;border:10px solid #1B1B1B;align-items:center;justify-content:center;font-family:D;font-weight:900;font-size:110px">{n}</span>')}</div>
 <div class="abs center" style="top:430px">{A('pop',0.1,inner=ic)}</div>
 <div class="abs center title" style="top:{780}px;font-size:86px">{A('up',0.2,inner=head)}</div>
 <div class="abs center" style="top:1080px;padding:0 90px">{A('up',0.4,inner=f'<div class="sub">{sub}</div>')}</div>"""
    s=[]
    s.append(f"""
 <div class="abs center" style="top:220px">{A('fade',-1,inner=CPU)}</div>
 <div class="abs center title" style="top:560px;font-size:120px">{A('fade',-1,inner="L'IA<br><span>CETTE SEMAINE</span>")}</div>
 <div class="abs center" style="top:900px">{A('fade',-1,inner='<span class="chip yel" style="font-size:60px">EN 30 SECONDES ⏱</span>')}</div>""")
    s.append(item(1,"ANTHROPIC <span>REPOUSSE</span><br>SON PROCHAIN MODÈLE","+6 semaines minimum, pour la sécurité",gauge().replace('width="600" height="360"','width="500" height="300"')))
    s.append(item(2,"RUMEUR <span>DÉMENTIE</span>","Le chiffrement actuel n'a pas été cassé",LOCK.replace('width="200" height="230"','width="230" height="265"')))
    sat='<svg width="340" height="260" viewBox="0 0 340 260"><rect x="120" y="80" width="100" height="100" rx="14" fill="#FBF9F3" stroke="#1B1B1B" stroke-width="12"/><rect x="10" y="100" width="100" height="60" fill="#2F4FE0" stroke="#1B1B1B" stroke-width="10"/><rect x="230" y="100" width="100" height="60" fill="#2F4FE0" stroke="#1B1B1B" stroke-width="10"/><text x="170" y="145" text-anchor="middle" font-family="M" font-weight="800" font-size="40" fill="#E5484D">AI</text><circle cx="290" cy="30" r="10" fill="#FFD23F"/><circle cx="40" cy="230" r="7" fill="#FFD23F"/></svg>'
    s.append(item(3,"NVIDIA & SPACEX :<br>L'IA <span>DANS L'ESPACE</span>","Des serveurs d'IA en orbite",sat))
    s.append(item(4,"AMAZON SORT <span>ERGO</span>","Un nouveau modèle ouvert pour coder",'<div class="card code" style="display:inline-block;padding:40px 60px;font-size:70px">&lt;/&gt;</div>'))
    s.append(f"""
 <div class="abs center title" style="top:260px">{A('up',0,inner='LAQUELLE TE<br><span>CHOQUE</span> LE PLUS ?')}</div>
 <div class="abs center" style="top:700px">{A('pop',0.3,inner='<span class="chip" style="font-size:56px">1 · 2 · 3 · 4 ?</span>')}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.55,inner='<span class="chip blue" style="font-size:52px;padding:22px 44px">💬 RÉPONDS EN COMMENTAIRE</span>')}</div>""")
    return s

TX['bel0'] = {'fr': dict()}
def scenes_bel0(L, rtl):
    s=[]
    eye='<svg width="260" height="170" viewBox="0 0 260 170"><path d="M10 85 Q130 -20 250 85 Q130 190 10 85 Z" fill="#FBF9F3" stroke="#1B1B1B" stroke-width="12"/><circle cx="130" cy="85" r="42" fill="#2F4FE0" stroke="#1B1B1B" stroke-width="10"/><circle cx="130" cy="85" r="16" fill="#1B1B1B"/></svg>'
    noeye=eye.replace('</svg>','<path d="M25 160 L235 10" stroke="#E5484D" stroke-width="22" stroke-linecap="round"/></svg>')
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip blue">IA · VIE PRIVÉE</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="CETTE IA NE PEUT<br>PAS <span>LIRE</span> TA<br>QUESTION")}</div>
 <div class="abs center" style="top:820px">{A('fade',-1,inner=noeye)}</div>""")
    s.append(f"""
 <div class="abs center" style="top:230px">{A('pop',0,inner='<span style="display:inline-block;font-family:D;font-weight:900;font-size:180px;padding:10px 60px;border:12px solid #1B1B1B;border-radius:34px;box-shadow:16px 16px 0 #1B1B1B;background:#FFD23F;transform:rotate(-3deg)">Bel-0</span>')}</div>
 <div class="abs center" style="top:600px">{A('pop',0.25,inner='<span class="chip">BELFORT · BELGIQUE 🇧🇪</span>')}</div>
 <div class="abs card" style="left:110px;right:110px;top:780px;padding:34px;text-align:center">{A('up',0.45,inner='<div class="sub">issue du labo qui a créé le chiffrement</div><div class="num" style="font-size:120px;color:#2F4FE0">AES</div>')}</div>""")
    phone='<svg width="170" height="280" viewBox="0 0 170 280"><rect x="10" y="10" width="150" height="260" rx="28" fill="#FBF9F3" stroke="#1B1B1B" stroke-width="12"/><rect x="35" y="60" width="100" height="26" rx="10" fill="#2F4FE0"/><rect x="35" y="100" width="70" height="26" rx="10" fill="#D3CBB6"/></svg>'
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:84px">{A('up',0,inner='CHIFFRÉE <span>AVANT</span><br>DE PARTIR')}</div>
 <div class="abs" style="left:80px;right:80px;top:470px;display:flex;align-items:center;justify-content:space-between;direction:ltr">
   {A('pop',0.1,inner=phone)}
   {A('pop',0.3,inner='<svg width="150" height="100"><path d="M10 50 H120 M90 15 L130 50 L90 85" fill="none" stroke="#1B1B1B" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></svg>')}
   {A('pop',0.45,inner=CPU.replace('width="260" height="260"','width="230" height="230"'))}
 </div>
 <div class="abs card" style="left:110px;right:110px;top:830px;padding:30px;text-align:center;direction:ltr">{A('type',0.35,dur=1.2,cls='num',style='font-size:58px;color:#E5484D;display:block',inner='x9#fQ@2!kZ&7pL%')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:230px">{A('pop',0,inner=noeye)}</div>
 <div class="abs center title" style="top:480px;font-size:88px">{A('up',0.1,inner='LE SERVEUR<br>NE VOIT <span>RIEN</span>')}</div>
 <div class="abs center" style="top:820px">{A('pop',0.5,inner=KEYSVG.replace('width="300" height="300"','width="180" height="180"'))}</div>
 <div class="abs center" style="top:1030px">{A('up',0.55,inner='<span class="chip blue">TOI SEUL AS LA CLÉ</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red">LA LIMITE</span>')}</div>
 <div class="abs center" style="top:360px">{A('pop',0.1,inner=gauge().replace('width="600" height="360"','width="520" height="312"').replace('data-r0="75" data-r1="-70"','data-r0="-80" data-r1="-62"'))}</div>
 <div class="abs center" style="top:730px">{A('up',0.25,inner='<div class="num" style="font-size:110px">≈ 2 tokens/s</div>')}</div>
 <div class="abs center" style="top:930px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:90px">PROTOTYPE</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:86px">{A('up',0,inner='DEMAIN : TES DONNÉES<br>SENSIBLES, <span>ILLISIBLES</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:520px">
   {A('left',0.15,inner='<div class="card check row"><span class="ok">✓</span>Dossiers médicaux</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ok">✓</span>Code source</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ok">✓</span>Contrats</div>')}
 </div>
 <div class="abs center" style="top:1120px">{A('pulse',0.65,inner='<span class="chip blue" style="font-size:52px;padding:20px 40px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['godf'] = {'fr': dict()}
def phone_svg(inner, w=300, h=520):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 300 520"><rect x="10" y="10" width="280" height="500" rx="40" fill="#FBF9F3" stroke="#1B1B1B" stroke-width="14"/><rect x="110" y="28" width="80" height="14" rx="7" fill="#1B1B1B"/>{inner}</svg>'
def scenes_godf(L, rtl):
    s=[]
    sms=''.join(f'<rect x="{40 if i%2==0 else 90}" y="{80+i*80}" width="170" height="56" rx="20" fill="{"#D3CBB6" if i%2==0 else "#2F4FE0"}"/>' for i in range(4))+'<text x="150" y="450" text-anchor="middle" font-family="D" font-weight="900" font-size="90" fill="#E5484D">DH ?</text>'
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">LES PIRATAGES DE 2026 · ÉP. 4</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner='CE VIRUS LIT<br>TES <span>SMS</span> !')}</div>
 <div class="abs center" style="top:640px">{A('shake',-1,inner=phone_svg(sms,260,450))}</div>""")
    st=lambda n,l,at: A('pop',at,inner=f'<div class="card" style="padding:26px 10px;text-align:center"><div class="num" style="font-size:96px;color:#E5484D">{n}</div><div class="sub" style="font-size:44px">{l}</div></div>')
    s.append(f"""
 <div class="abs center" style="top:210px">{A('pop',0,inner='<span style="display:inline-block;font-family:D;font-weight:900;font-size:110px;padding:10px 44px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:#1B1B1B;color:#FBF9F3">Godfather Tech</span>')}</div>
 <div class="abs center" style="top:480px">{A('pop',0.2,inner='<span class="chip blue">VENDU SUR TELEGRAM</span>')}</div>
 <div class="abs" style="left:80px;right:80px;top:650px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:28px">{st('182','banques',0.4)}{st('56','pays',0.55)}{st('38','applis crypto',0.7)}</div>""")
    bank='<rect x="40" y="80" width="220" height="60" rx="14" fill="#2F4FE0"/><text x="150" y="122" text-anchor="middle" font-family="D" font-weight="900" font-size="34" fill="#fff">MA BANQUE</text>'
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:86px">{A('up',0,inner='UN <span>FAUX ÉCRAN</span><br>PAR-DESSUS')}</div>
 <div class="abs center" style="top:470px;position:absolute">{A('pop',0.1,inner=phone_svg(bank,300,520))}</div>
 <div class="abs center" style="top:640px">{A('up',0.35,inner='<div class="card" style="display:inline-block;width:330px;padding:24px;border-color:#E5484D;text-align:left"><div style="font-size:40px;font-weight:900">Connexion</div><div style="height:44px;border:5px solid #1B1B1B;border-radius:10px;margin-top:14px"></div><div style="height:44px;border:5px solid #1B1B1B;border-radius:10px;margin-top:12px"></div></div>')}</div>
 <div class="abs center" style="top:1030px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:62px">IDENTIFIANTS VOLÉS</span>')}</div>""")
    bars=''.join(f'<div style="display:flex;align-items:center;gap:20px;margin:18px 0"><div style="width:120px;font-size:44px;font-weight:900">#{i+1}</div><div style="flex:1;height:54px;border:6px solid #1B1B1B;border-radius:14px;overflow:hidden"><div class="a" data-a="bar" data-w="{w}" data-at="{0.3+i*0.1}" style="height:100%;background:{c}"></div></div></div>' for i,(w,c) in enumerate([(95,'#E5484D'),(70,'#FFD23F'),(40,'#2F4FE0')]))
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=CPU.replace('width="260" height="260"','width="200" height="200"'))}</div>
 <div class="abs center title" style="top:440px;font-size:84px">{A('up',0.1,inner="L'IA ESTIME<br>TA <span>FORTUNE</span>")}</div>
 <div class="abs card" style="left:110px;right:110px;top:720px;padding:20px 40px">{bars}</div>""")
    s.append(f"""
 <div class="abs" style="left:80px;right:80px;top:250px;display:flex;gap:40px">
   <div style="flex:1">{A('pop',0.05,inner='<div class="card" style="padding:40px 10px;text-align:center"><div style="font-size:150px">🏦</div><div class="sub">Banques</div><div class="row" style="justify-content:center;margin-top:16px"><span class="ok">✓</span><span class="sub" style="color:#1FA971">pas piratées</span></div></div>')}</div>
   <div style="flex:1">{A('pop',0.3,inner='<div class="card" style="padding:40px 10px;text-align:center;border-color:#E5484D"><div style="font-size:150px">📱</div><div class="sub">Ton téléphone</div><div class="row" style="justify-content:center;margin-top:16px"><span class="ko">✗</span><span class="sub" style="color:#E5484D">la cible</span></div></div>')}</div>
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px">{A('up',0,inner='LE <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:100px;right:100px;top:420px">
   {A('left',0.15,inner='<div class="card check row"><span class="ko">✗</span>Appli hors Play Store</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ko">✗</span>Accès à tes SMS</div>')}
 </div>
 <div class="abs center" style="top:900px">{A('pulse',0.7,inner='<span class="chip blue" style="font-size:52px;padding:20px 40px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['rumeur'] = {'fr': dict()}
def scenes_rumeur(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">IA · FAKE NEWS</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="L'IA N'A PAS<br>CASSÉ <span>INTERNET</span>")}</div>
 <div class="abs center" style="top:720px">{A('fade',-1,inner=LOCK.replace('width="200" height="230"','width="260" height="300"'))}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.35,inner='<span class="stamp" style="font-size:110px">FAUX</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red">RUMEUR DU WEEK-END</span>')}</div>
 <div class="abs card" style="left:100px;right:100px;top:380px;padding:40px;text-align:left">{A('up',0.1,inner='<div class="sub" style="color:#6b6b6b">📱 Réseaux sociaux</div><div style="font-family:D;font-weight:900;font-size:64px;margin-top:16px">« Un labo d’IA aurait cassé RSA-2048 » 😱</div>')}</div>
 <div class="abs center" style="top:820px">{A('pop',0.45,inner='<span class="chip yel" style="font-size:54px">🏦 Le chiffrement de ta banque</span>')}</div>
 <div class="abs center" style="top:1010px">{A('up',0.7,inner='<span class="chip blue" style="font-size:52px">Même Elon Musk la relaie</span>')}</div>""")
    col=lambda t,sub,ic,cl,at: A('pop',at,inner=f'<div class="card" style="padding:34px 10px;text-align:center;{cl}"><div style="font-size:110px">{ic}</div><div style="font-family:D;font-weight:900;font-size:54px">{t}</div><div class="sub" style="font-size:40px;margin-top:10px">{sub}</div></div>')
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:92px">{A('up',0,inner='ANTHROPIC<br><span>RÉPOND</span>')}</div>
 <div class="abs" style="left:80px;right:80px;top:520px;display:flex;gap:36px">
   <div style="flex:1">{col('RSA','aujourd’hui<br><b style="color:#1FA971">✓ intact</b>','🔒','',0.2)}</div>
   <div style="flex:1">{col('POST-QUANTIQUE','celui de demain<br><b style="color:#E5484D">⚠ attaque théorique</b>','🔮','border-color:#E5484D',0.5)}</div>
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:88px">{A('up',0,inner='LE <span>HIC</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.1,inner='<div style="font-size:230px;line-height:1">⚛️</div>')}</div>
 <div class="abs center" style="top:700px">{A('up',0.25,inner='<div class="card" style="display:inline-block;padding:26px 44px;font-family:D;font-weight:900;font-size:58px">Ordinateur quantique <span style="color:#E5484D">GÉANT</span></div>')}</div>
 <div class="abs center" style="top:960px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:80px">« GALACTIQUE »</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:86px">{A('up',0,inner="RIEN N'EST<br><span>CASSÉ</span> AUJOURD'HUI")}</div>
 <div class="abs" style="left:120px;right:120px;top:540px">
   {A('left',0.15,inner='<div class="card check row"><span class="ok">✓</span>RSA</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ok">✓</span>AES</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ok">✓</span>Ta banque</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=CPU.replace('width="260" height="260"','width="220" height="220"'))}</div>
 <div class="abs center title" style="top:500px;font-size:84px">{A('up',0.1,inner="MAIS L'IA TROUVE<br>DES FAILLES DE PLUS<br>EN PLUS <span>VITE</span>")}</div>
 <div class="abs center" style="top:960px">{A('pulse',0.5,inner='<span class="chip blue" style="font-size:52px;padding:20px 40px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['ergo'] = {'fr': dict()}
def scenes_ergo(L, rtl):
    s=[]
    card=lambda t,bg,fg: f'<div class="card" style="padding:40px 20px;text-align:center;background:{bg};color:{fg}"><div style="font-family:D;font-weight:900;font-size:76px">{t}</div></div>'
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip blue">IA · ACTU</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="AMAZON DÉFIE<br><span>CLAUDE</span> !")}</div>
 <div class="abs" style="left:90px;right:90px;top:720px;display:flex;align-items:center;gap:30px">
   <div style="flex:1">{A('fade',-1,inner=card('AMAZON','#FFD23F','#1B1B1B'))}</div>
   <div>{A('pulse',-1,inner='<span class="num" style="font-size:100px;color:#E5484D">VS</span>')}</div>
   <div style="flex:1">{A('fade',-1,inner=card('CLAUDE','#FBF9F3','#1B1B1B'))}</div>
 </div>
 <div class="abs center" style="top:1010px">{A('stamp',0.4,inner='<span class="stamp" style="font-size:72px">EN LIBRE ACCÈS</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span style="display:inline-block;font-family:D;font-weight:900;font-size:200px;padding:10px 70px;border:12px solid #1B1B1B;border-radius:34px;box-shadow:16px 16px 0 #1B1B1B;background:#FFD23F;transform:rotate(-3deg)">Ergo</span>')}</div>
 <div class="abs center" style="top:620px">{A('pop',0.2,inner='<div class="card code" style="display:inline-block;padding:30px 60px;font-size:80px">&lt;/&gt; CODE</div>')}</div>
 <div class="abs card" style="left:110px;right:110px;top:860px;padding:30px;text-align:center">{A('up',0.4,inner='<div class="num" style="font-size:120px;color:#2F4FE0">1 100 Mds</div><div class="sub">de paramètres</div>')}</div>""")
    dl='<svg width="200" height="200" viewBox="0 0 200 200"><path d="M100 20 V130 M55 90 L100 135 L145 90" fill="none" stroke="#1B1B1B" stroke-width="22" stroke-linecap="round" stroke-linejoin="round"/><rect x="25" y="160" width="150" height="24" rx="10" fill="#2F4FE0"/></svg>'
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:86px">{A('up',0,inner='TOUT LE <span>MODÈLE</span><br>EST PUBLIÉ')}</div>
 <div class="abs center" style="top:460px">{A('pop',0.15,inner=dl)}</div>
 <div class="abs" style="left:110px;right:110px;top:720px">
   {A('left',0.3,inner='<div class="card check row"><span class="ok">✓</span>Téléchargeable</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ok">✓</span>Sur tes serveurs</div>')}
   {A('left',0.7,inner='<div class="card check row"><span class="ok">✓</span>Modifiable</div>')}
 </div>""")
    def bars(rows,at0):
        out=''
        for i,(n,v,c) in enumerate(rows):
            out+=f'<div style="margin:26px 0"><div style="display:flex;justify-content:space-between;font-family:D;font-weight:900;font-size:50px"><span>{n}</span><span>{v}</span></div><div style="height:64px;border:6px solid #1B1B1B;border-radius:16px;overflow:hidden;margin-top:10px"><div class="a" data-a="bar" data-w="{v}" data-at="{at0+i*0.12}" style="height:100%;background:{c}"></div></div></div>'
        return out
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip">TEST DE CODE · DeepSWE</span>')}</div>
 <div class="abs card" style="left:90px;right:90px;top:380px;padding:30px 50px">{bars([('Ergo',74.2,'#FFD23F'),('Claude Opus 5.5',71.3,'#2F4FE0')],0.15)}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:80px;color:#1FA971;border-color:#1FA971">ERGO DEVANT</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner='<span class="chip red">⚠ CHIFFRES D’AMAZON</span>')}</div>
 <div class="abs card" style="left:90px;right:90px;top:360px;padding:20px 50px">{bars([('Kimi K3.1 Pro 🇨🇳',77.9,'#E5484D'),('Ergo',74.2,'#FFD23F'),('Claude Opus 5.5',71.3,'#2F4FE0')],0.3)}</div>
 <div class="abs center" style="top:1010px">{A('up',0.7,inner='<span class="chip blue" style="font-size:52px">Un modèle chinois fait mieux</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:260px;font-size:88px">{A('up',0,inner="LA GUERRE DE<br>L'IA <span>OUVERTE</span><br>EST LANCÉE")}</div>
 <div class="abs center" style="top:760px">{A('pop',0.3,inner='<div style="font-size:200px;line-height:1">⚔️</div>')}</div>
 <div class="abs center" style="top:1030px">{A('pulse',0.5,inner='<span class="chip blue" style="font-size:52px;padding:20px 40px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['ergo2'] = {'fr': dict()}
def scenes_ergo2(L, rtl):
    b=scenes_ergo(L, rtl)
    lock='<div style="font-size:120px;line-height:1">🔒</div>'
    s4=f"""
 <div class="abs center title" style="top:200px;font-size:86px">{A('up',0,inner="L'INVERSE DE<br><span>CLAUDE</span> &amp; CHATGPT")}</div>
 <div class="abs" style="left:80px;right:80px;top:560px;display:flex;gap:36px">
   <div style="flex:1">{A('pop',0.2,inner='<div class="card" style="padding:34px 10px;text-align:center"><div style="font-size:120px">🏢</div><div style="font-family:D;font-weight:900;font-size:50px">Claude, ChatGPT</div><div class="sub" style="font-size:40px;margin-top:10px;color:#E5484D">chez l’entreprise</div></div>')}</div>
   <div style="flex:1">{A('pop',0.5,inner='<div class="card" style="padding:34px 10px;text-align:center;border-color:#1FA971"><div style="font-size:120px">🏠</div><div style="font-family:D;font-weight:900;font-size:50px">Ergo</div><div class="sub" style="font-size:40px;margin-top:10px;color:#1FA971">chez toi</div></div>')}</div>
 </div>"""
    s5=f"""
 <div class="abs center title" style="top:200px;font-size:86px">{A('up',0,inner='RAPIDE ET <span>PAS CHER</span>')}</div>
 <div class="abs card" style="left:110px;right:110px;top:440px;padding:30px;text-align:center">{A('pop',0.15,inner='<div style="font-size:90px">⚡</div><div class="num" style="font-size:110px;color:#2F4FE0">400+</div><div class="sub">tokens par seconde</div>')}</div>
 <div class="abs card" style="left:110px;right:110px;top:910px;padding:30px;text-align:center">{A('pop',0.55,inner='<div class="num" style="font-size:110px;color:#1FA971">1 $</div><div class="sub">le million de tokens (entrée)</div>')}</div>"""
    last=b[5].replace("EST LANCÉE","EST LANCÉE").replace('▶ ABONNE-TOI','💬 TOI, LEQUEL ? · ▶ ABONNE-TOI').replace('font-size:52px;padding:20px 40px','font-size:44px;padding:20px 34px')
    return b[:3]+[s4,s5]+b[3:5]+[last]

TX['bred'] = {'fr': dict()}
TX['pony'] = {'fr': dict()}
def emo(e,size=200): return f'<div style="font-size:{size}px;line-height:1">{e}</div>'
def cta(chip):
    return f"""
 <div class="abs center" style="top:240px">{A('pop',0,inner=f'<span class="chip red" style="font-size:52px">{chip}</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:92px">{A('up',0.1,inner="NE RATE PAS<br>LA <span>SUITE</span>")}</div>
 <div class="abs center" style="top:720px">{A('pop',0.3,inner=emo('🔔',190))}</div>
 <div class="abs center" style="top:1000px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>"""
def scenes_bred(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">LES PIRATAGES DE 2026 · ÉP. 6</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="UNE BANQUE<br>FRANÇAISE <span>PIRATÉE</span>")}</div>
 <div class="abs center" style="top:690px">{A('fade',-1,inner=emo('🏦',260))}</div>
 <div class="abs center" style="top:1010px">{A('stamp',0.35,inner='<span class="stamp" style="font-size:72px">FUITE DE DONNÉES</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span style="display:inline-block;font-family:D;font-weight:900;font-size:130px;padding:10px 60px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:#2F4FE0;color:#FBF9F3">BRED</span>')}</div>
 <div class="abs center" style="top:500px">{A('up',0.15,inner='<div class="sub" style="font-size:52px">groupe Banque Populaire</div>')}</div>
 <div class="abs center" style="top:640px">{A('pop',0.35,inner='<span class="chip yel" style="font-size:56px">📅 Mardi 1er décembre</span>')}</div>
 <div class="abs center" style="top:820px">{A('shake',0.55,inner=emo('💻⚠️',170))}</div>""")
    off='<rect x="40" y="150" width="220" height="220" rx="30" fill="#E5484D"/><text x="150" y="285" text-anchor="middle" font-family="D" font-weight="900" font-size="130" fill="#FBF9F3">✕</text><text x="150" y="440" text-anchor="middle" font-family="D" font-weight="900" font-size="34" fill="#1B1B1B">INDISPONIBLE</text>'
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:90px">{A('up',0,inner='LA BANQUE<br><span>COUPE TOUT</span>')}</div>
 <div class="abs" style="left:110px;top:470px">{A('pop',0.15,inner=phone_svg(off,280,485))}</div>
 <div class="abs" style="left:450px;right:80px;top:560px">
   {A('left',0.35,inner='<div class="card check row"><span class="ko">✕</span>Appli</div>')}
   {A('left',0.55,inner='<div class="card check row"><span class="ko">✕</span>Banque en ligne</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:210px">{A('pop',0,inner='<span class="chip red">LE LENDEMAIN : FUITE CONFIRMÉE</span>')}</div>
 <div class="abs card" style="left:150px;right:150px;top:420px;padding:40px;text-align:center">{A('pop',0.2,inner='<div class="num" style="font-size:200px;color:#E5484D">&lt; 3 %</div><div class="sub" style="font-size:56px">des clients touchés</div>')}</div>""")
    s.append(f"""
 <div class="abs card" style="left:150px;right:150px;top:230px;padding:30px;text-align:center">{A('pop',0,inner='<div class="num" style="font-size:120px;color:#2F4FE0">1,7 M</div><div class="sub">clients revendiqués</div>')}</div>
 <div class="abs center" style="top:580px">{A('pop',0.3,inner=emo('⬇️',120))}</div>
 <div class="abs card" style="left:150px;right:150px;top:760px;padding:30px;text-align:center">{A('pop',0.5,inner='<div class="num" style="font-size:120px;color:#E5484D">≈ 50 000</div><div class="sub">personnes, au maximum (estimation)</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:230px;font-size:90px">{A('up',0,inner='BONNE<br><span style="color:#1FA971">NOUVELLE</span>')}</div>
 <div class="abs card" style="left:120px;right:120px;top:560px;padding:40px;text-align:center;border-color:#1FA971">{A('pop',0.25,inner='<div class="num" style="font-size:170px;color:#1FA971">0</div><div class="sub" style="font-size:50px">transaction frauduleuse détectée</div><div class="sub" style="font-size:40px;margin-top:10px;color:#6b6b6b">pour l’instant</div>')}</div>""")
    sms='<rect x="35" y="110" width="230" height="200" rx="24" fill="#D3CBB6"/><text x="55" y="160" font-family="D" font-weight="900" font-size="30" fill="#1B1B1B">Ta banque :</text><text x="55" y="205" font-family="D" font-size="28" fill="#1B1B1B">compte bloqué,</text><text x="55" y="245" font-family="D" font-size="28" fill="#1B1B1B">clique ici 👉</text><text x="150" y="430" text-anchor="middle" font-family="D" font-weight="900" font-size="90" fill="#E5484D">FAUX</text>'
    s.append(f"""
 <div class="abs center title" style="top:180px;font-size:84px">{A('up',0,inner='LE VRAI <span>DANGER</span>')}</div>
 <div class="abs" style="left:90px;top:360px">{A('shake',0.1,inner=phone_svg(sms,260,450))}</div>
 <div class="abs" style="left:400px;right:60px;top:380px">
   {A('left',0.35,inner='<div class="card check row" style="font-size:40px"><span class="ko">✕</span>Jamais tes codes</div>')}
   {A('left',0.55,inner='<div class="card check row" style="font-size:40px"><span class="ok">✓</span>Raccroche</div>')}
   {A('left',0.75,inner='<div class="card check row" style="font-size:40px"><span class="ok">✓</span>Rappelle ton conseiller</div>')}
 </div>""")
    s.append(cta('LES PIRATAGES DE 2026 · ÉP. 6'))
    return s
def scenes_pony(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">LES PIRATAGES DE 2026 · ÉP. 7</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="CE PLUGIN IA<br>VOLE TES <span>MOTS DE PASSE</span>")}</div>
 <div class="abs center" style="top:760px">{A('fade',-1,inner=emo('🧩🔑',220))}</div>
 <div class="abs center" style="top:1050px">{A('stamp',0.35,inner='<span class="stamp" style="font-size:80px">PIÈGE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<div class="card code" style="display:inline-block;padding:30px 60px;font-size:80px">&gt;_ Claude Code</div>')}</div>
 <div class="abs center" style="top:480px">{A('up',0.15,inner='<div class="sub" style="font-size:50px">l’assistant de code d’Anthropic</div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:640px;display:flex;gap:40px;align-items:center;justify-content:center">
   {A('pop',0.35,inner='<div class="card" style="padding:30px;text-align:center">'+emo('🧩',130)+'<div class="sub">original</div></div>')}
   {A('pop',0.5,inner='<span class="num" style="font-size:90px">→</span>')}
   {A('pop',0.65,inner='<div class="card" style="padding:30px;text-align:center;border-color:#E5484D">'+emo('🧩',130)+'<div class="sub" style="color:#E5484D">copie piégée</div></div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip">GitHub</span>')}</div>
 <div class="abs card" style="left:120px;right:120px;top:380px;padding:30px 40px">{A('up',0.1,inner='<div class="code" style="font-size:46px">skill-<b>improved</b> ✨</div><div class="sub" style="font-size:40px;margin-top:10px">« version améliorée »</div>')}</div>
 <div class="abs center" style="top:690px">{A('pop',0.35,inner='<span class="chip blue" style="font-size:52px">✓ Marche parfaitement</span>')}</div>
 <div class="abs center" style="top:860px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:72px">… MAIS PIÉGÉ</span>')}</div>""")
    s.append(f"""
 <div class="abs card" style="left:150px;right:150px;top:300px;padding:40px;text-align:center">{A('pop',0,inner='<div class="num" style="font-size:200px;color:#E5484D">487</div><div class="sub" style="font-size:56px">dépôts piégés</div>')}</div>
 <div class="abs center" style="top:800px">{A('up',0.35,inner='<span class="chip yel" style="font-size:52px">📅 depuis juillet</span>')}</div>""")
    steps=[('🛡️','Exceptions ajoutées à l’antivirus'),('🚀','Lancement de MopsStealer'),('🔑','Vol des mots de passe')]
    rows=''.join(A('left',0.15+i*0.22,inner=f'<div class="card check row" style="font-size:42px"><span style="font-size:60px;margin-right:16px">{e}</span>{t}</div>') for i,(e,t) in enumerate(steps))
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:84px">{A('up',0,inner='UNE FOIS <span>INSTALLÉ</span>')}</div>
 <div class="abs" style="left:90px;right:90px;top:430px">{rows}</div>""")
    s.append(f"""
 <div class="abs" style="left:90px;right:90px;top:230px;display:flex;gap:30px;justify-content:center">
   {A('pop',0,inner='<div class="card" style="padding:26px;text-align:center">'+emo('🔑',110)+'<div class="sub">mots de passe</div></div>')}
   {A('pop',0.15,inner='<div class="card" style="padding:26px;text-align:center">'+emo('🗝️',110)+'<div class="sub">accès GitHub</div></div>')}
 </div>
 <div class="abs center" style="top:560px">{A('up',0.3,inner='<span class="chip red" style="font-size:52px">→ envoyés aux pirates</span>')}</div>
 <div class="abs card" style="left:150px;right:150px;top:740px;padding:30px;text-align:center">{A('pop',0.55,inner='<div class="num" style="font-size:120px">3 / 3</div><div class="sub">scanners de sécurité n’ont rien vu</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:220px;font-size:90px">{A('up',0,inner='LE <span style="color:#1FA971">RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:480px">
   {A('left',0.2,inner='<div class="card check row"><span class="ok">✓</span>Extensions officielles</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ok">✓</span>Vérifie l’auteur</div>')}
   {A('left',0.7,inner='<div class="card check row"><span class="ko">✕</span>Pas juste le nom</div>')}
 </div>""")
    s.append(cta('LES PIRATAGES DE 2026 · ÉP. 7'))
    return s

TX['rsi'] = {'fr': dict()}
def scenes_rsi(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip blue">IA · ACTU</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="L'IA CONSTRUIT<br>LA PROCHAINE <span>IA</span>")}</div>
 <div class="abs" style="left:0;right:0;top:720px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('fade',-1,inner=CPU.replace('width="260" height="260"','width="200" height="200"'))}
   {A('pulse',-1,inner='<span class="num" style="font-size:110px;color:#E5484D">→</span>')}
   {A('pop',0.3,inner=CPU.replace('width="260" height="260"','width="260" height="260"'))}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span style="display:inline-block;font-family:D;font-weight:900;font-size:96px;padding:10px 50px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:#2F4FE0;color:#FBF9F3">Google DeepMind</span>')}</div>
 <div class="abs center" style="top:520px">{A('pop',0.2,inner=emo('🤖🖥️',190))}</div>
 <div class="abs card" style="left:110px;right:110px;top:800px;padding:30px;text-align:center">{A('up',0.4,inner='<div style="font-family:D;font-weight:900;font-size:54px">Des agents IA pilotent une partie<br>des ordinateurs du <span style="color:#2F4FE0">prochain Gemini</span></div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:220px;font-size:88px">{A('up',0,inner='ILS LANCENT<br>LEURS <span>EXPÉRIENCES</span>')}</div>
 <div class="abs center" style="top:560px">{A('spin',0.15,inner=emo('⚙️',220))}</div>
 <div class="abs center" style="top:880px">{A('pop',0.4,inner='<span class="chip yel" style="font-size:54px">pour améliorer le modèle suivant</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip">Sergey Brin · cofondateur de Google</span>')}</div>
 <div class="abs card" style="left:100px;right:100px;top:420px;padding:44px;text-align:center">{A('up',0.15,inner='<div style="font-size:120px;line-height:1;color:#E5484D;font-family:D;font-weight:900">“</div><div style="font-family:D;font-weight:900;font-size:62px">Les chercheurs et le modèle travaillent <span style="color:#2F4FE0">main dans la main</span></div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip blue">CHEZ GOOGLE</span>')}</div>
 <div class="abs card code" style="left:120px;right:120px;top:360px;padding:30px 40px;font-size:44px">{A('fade',0.1,inner='def nouveau_code():<br>&nbsp;&nbsp;# écrit par l’IA ✓')}</div>
 <div class="abs card" style="left:150px;right:150px;top:720px;padding:30px;text-align:center">{A('pop',0.4,inner='<div class="num" style="font-size:110px;color:#E5484D">&gt; 50 %</div><div class="sub">du code de production écrit par l’IA</div>')}</div>""")
    loop=''.join(A('pop',0.1+i*0.18,inner=f'<div class="card" style="padding:20px 30px;text-align:center;font-family:D;font-weight:900;font-size:56px">IA {n}</div>')+('' if i==2 else A('pop',0.18+i*0.18,inner='<div class="num" style="font-size:70px;text-align:center">↓</div>')) for i,n in enumerate(['v1','v2 ⬆','v3 ⬆⬆']))
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:76px">{A('up',0,inner="L'AUTO-AMÉLIORATION<br><span>RÉCURSIVE</span>")}</div>
 <div class="abs" style="left:300px;right:300px;top:470px">{loop}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:220px;font-size:88px">{A('up',0,inner="POUR L'INSTANT…")}</div>
 <div class="abs" style="left:110px;right:110px;top:450px">
   {A('left',0.2,inner='<div class="card check row"><span class="ok">✓</span>Des humains relisent tout</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ko">✕</span>Boucle complète : encore loin</div>')}
 </div>
 <div class="abs center" style="top:900px">{A('pop',0.7,inner='<span class="chip">selon DeepMind</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:280px;font-size:110px">{A('pop',0,inner='JUSQU’À<br><span>QUAND</span> ?')}</div>
 <div class="abs center" style="top:700px">{A('pop',0.25,inner='<span class="chip yel" style="font-size:54px">💬 Dis-le en commentaire</span>')}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['gemlive'] = {'fr': dict()}
def hbars(rows,at0):
    out=''
    for i,(n,v,w,c) in enumerate(rows):
        out+=f'<div style="margin:24px 0"><div style="display:flex;justify-content:space-between;font-family:D;font-weight:900;font-size:48px"><span>{n}</span><span>{v}</span></div><div style="height:60px;border:6px solid #1B1B1B;border-radius:16px;overflow:hidden;margin-top:10px"><div class="a" data-a="bar" data-w="{w}" data-at="{at0+i*0.12}" style="height:100%;background:{c}"></div></div></div>'
    return out
def scenes_gemlive(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip blue">IA · ACTU</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="CETTE IA RÉPOND<br>EN <span>0,39 S</span>")}</div>
 <div class="abs center" style="top:720px">{A('fade',-1,inner=emo('🎙️⚡',230))}</div>
 <div class="abs center" style="top:1030px">{A('stamp',0.35,inner='<span class="stamp" style="font-size:80px">NOUVEAU</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span style="display:inline-block;font-family:D;font-weight:900;font-size:110px;padding:10px 50px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:#FFD23F">Gemini 4 Live</span>')}</div>
 <div class="abs center" style="top:500px">{A('up',0.15,inner='<div class="sub" style="font-size:54px">la nouvelle IA vocale de Google</div>')}</div>
 <div class="abs card" style="left:200px;right:200px;top:680px;padding:30px;text-align:center">{A('pop',0.4,inner='<div class="num" style="font-size:150px;color:#2F4FE0">0,39 s</div><div class="sub">pour commencer à répondre</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip">TEMPS DE RÉPONSE · plus court = mieux</span>')}</div>
 <div class="abs card" style="left:90px;right:90px;top:360px;padding:20px 50px">{hbars([('Avant (Gemini 3.8 Live)','1,18 s',100,'#D3CBB6'),('Gemini 4 Live','0,39 s',33,'#2F4FE0')],0.15)}</div>
 <div class="abs center" style="top:840px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:84px;color:#1FA971;border-color:#1FA971">× 3 PLUS RAPIDE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner='<span class="chip">FACE AUX CONCURRENTS</span>')}</div>
 <div class="abs card" style="left:90px;right:90px;top:340px;padding:10px 50px">{hbars([('Voix OpenAI','≈ 1,3 s',100,'#D3CBB6'),('Grok Voice','0,81 s',62,'#D3CBB6'),('Gemini 4 Live','0,39 s',30,'#2F4FE0')],0.15)}</div>
 <div class="abs center" style="top:1020px">{A('up',0.6,inner='<span class="chip yel" style="font-size:44px">selon les chiffres publiés</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:88px">{A('up',0,inner='TRADUCTION<br><span>EN DIRECT</span>')}</div>
 <div class="abs center" style="top:500px">{A('spin',0.1,inner=emo('🌍',220))}</div>
 <div class="abs card" style="left:220px;right:220px;top:800px;padding:24px;text-align:center">{A('pop',0.35,inner='<div class="num" style="font-size:120px;color:#2F4FE0">70+</div><div class="sub">langues</div>')}</div>""")
    cam='<rect x="35" y="90" width="230" height="300" rx="20" fill="#D3CBB6"/><rect x="60" y="300" width="180" height="50" rx="10" fill="#1B1B1B"/><rect x="200" y="300" width="40" height="50" rx="8" fill="#E5484D"/><rect x="40" y="410" width="220" height="70" rx="22" fill="#2F4FE0"/><text x="150" y="455" text-anchor="middle" font-family="D" font-weight="900" font-size="28" fill="#FBF9F3">« Ça bouchonne ! »</text>'
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:84px">{A('up',0,inner='ELLE TE <span>PRÉVIENT</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.15,inner=phone_svg(cam,330,570))}</div>
 <div class="abs center" style="top:990px">{A('up',0.5,inner='<span class="chip yel" style="font-size:48px">📷 elle regarde avec toi</span>')}</div>""")
    s.append(f"""
 <div class="abs card" style="left:150px;right:150px;top:230px;padding:30px;text-align:center">{A('pop',0,inner='<div class="num" style="font-size:130px;color:#2F4FE0">2 000+</div><div class="sub">voix au choix</div>')}</div>
 <div class="abs card" style="left:110px;right:110px;top:640px;padding:30px;text-align:center">{A('pop',0.4,inner=emo('🔏',110)+'<div style="font-family:D;font-weight:900;font-size:50px;margin-top:10px">Filigrane invisible</div><div class="sub">preuve que le son vient d’une IA</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red">⚠ ATTENTION</span>')}</div>
 <div class="abs center title" style="top:380px;font-size:90px">{A('up',0.1,inner='CE SONT LES<br>TESTS DE <span>GOOGLE</span>')}</div>
 <div class="abs center" style="top:780px">{A('stamp',0.45,inner='<span class="stamp" style="font-size:66px">PAS ENCORE CONFIRMÉ</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:260px;font-size:84px">{A('up',0,inner="PARLER À UNE IA<br>COMME AU <span>TÉLÉPHONE</span>")}</div>
 <div class="abs center" style="top:620px">{A('pop',0.25,inner=emo('📞',190))}</div>
 <div class="abs center" style="top:920px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['macompta'] = {'fr': dict()}
def scenes_macompta(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">LES PIRATAGES DE 2026 · ÉP. 5</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="UNE PLATEFORME<br>AGRÉÉE <span>PIRATÉE</span>")}</div>
 <div class="abs center" style="top:700px">{A('fade',-1,inner=emo('🧾',250))}</div>
 <div class="abs center" style="top:1020px">{A('stamp',0.35,inner='<span class="stamp" style="font-size:68px">AGRÉÉE PAR L’ÉTAT</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span style="display:inline-block;font-family:D;font-weight:900;font-size:120px;padding:10px 56px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:#2F4FE0;color:#FBF9F3">MaCompta</span>')}</div>
 <div class="abs center" style="top:500px">{A('up',0.15,inner='<div class="sub" style="font-size:52px">comptabilité · facturation · paie</div>')}</div>
 <div class="abs card" style="left:200px;right:200px;top:660px;padding:30px;text-align:center">{A('pop',0.4,inner='<div class="num" style="font-size:130px;color:#2F4FE0">25 000</div><div class="sub">clients en France</div>')}</div>""")
    off='<rect x="40" y="150" width="220" height="220" rx="30" fill="#E5484D"/><text x="150" y="285" text-anchor="middle" font-family="D" font-weight="900" font-size="130" fill="#FBF9F3">✕</text><text x="150" y="440" text-anchor="middle" font-family="D" font-weight="900" font-size="38" fill="#1B1B1B">COUPÉE</text>'
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:56px">📅 Lundi 30 novembre</span>')}</div>
 <div class="abs center" style="top:370px">{A('shake',0.15,inner=phone_svg(off,300,520))}</div>
 <div class="abs center" style="top:950px">{A('pop',0.5,inner='<span class="chip red" style="font-size:54px">+ de 2 jours sans accès</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:210px;font-size:90px">{A('up',0,inner='UN PIRATE<br><span>AFFIRME</span>')}</div>
 <div class="abs card" style="left:220px;right:220px;top:530px;padding:30px;text-align:center">{A('pop',0.2,inner='<div class="num" style="font-size:170px;color:#E5484D">25 Go</div><div class="sub">de données volées</div>')}</div>
 <div class="abs center" style="top:930px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:84px">EN VENTE</span>')}</div>""")
    st=lambda n,l,c,at: A('left',at,inner=f'<div class="card" style="display:flex;align-items:center;justify-content:space-between;padding:22px 40px;margin:22px 0"><span class="num" style="font-size:84px;color:{c}">{n}</span><span class="sub" style="font-size:48px">{l}</span></div>')
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner='<span class="chip">SELON LE PIRATE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:330px">
   {st('1,2 M','factures','#E5484D',0.1)}
   {st('56 000','IBAN','#E5484D',0.3)}
   {st('🪪','passeports','#E5484D',0.55)}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red">⚠ ATTENTION</span>')}</div>
 <div class="abs center title" style="top:380px;font-size:88px">{A('up',0.1,inner='CHIFFRES<br>DU <span>PIRATE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:720px">
   {A('left',0.35,inner='<div class="card check row"><span class="ko">✕</span>Vol non confirmé par l’entreprise</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip blue" style="font-size:54px">DEPUIS SEPTEMBRE 2026</span>')}</div>
 <div class="abs" style="left:0;right:0;top:400px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.15,inner=emo('🏢',150))}{A('pop',0.3,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.45,inner=emo('🧾',150))}{A('pop',0.6,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.75,inner=emo('🏛️',150))}
 </div>
 <div class="abs card" style="left:110px;right:110px;top:700px;padding:30px;text-align:center">{A('up',0.5,inner='<div style="font-family:D;font-weight:900;font-size:52px">Factures électroniques <span style="color:#E5484D">obligatoires</span>, via une plateforme agréée</div>')}</div>""")
    inv='<div class="card" style="padding:28px 36px;text-align:left"><div style="font-family:D;font-weight:900;font-size:46px">🧾 Facture n°2026-118</div><div class="sub" style="font-size:40px;margin-top:8px">Montant : ✓ · Référence : ✓</div><div class="code" style="font-size:38px;margin-top:14px;color:#E5484D">Nouveau RIB : FR76 ••••</div></div>'
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:82px">{A('up',0,inner='L’ARNAQUE AU <span>FAUX RIB</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">{A('pop',0.1,inner=inv)}</div>
 <div class="abs" style="left:110px;right:110px;top:760px">
   {A('left',0.55,inner='<div class="card check row"><span class="ok">✓</span>📞 Appelle ton fournisseur</div>')}
   {A('left',0.75,inner='<div class="card check row"><span class="ok">✓</span>Au numéro habituel</div>')}
 </div>""")
    s.append(cta('LES PIRATAGES DE 2026 · ÉP. 5'))
    return s

TX['nsa'] = {'fr': dict()}
def scenes_nsa(L, rtl):
    s=[]
    box=lambda t,bg: f'<span style="display:inline-block;font-family:D;font-weight:900;font-size:110px;padding:10px 54px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:{bg};color:#FBF9F3">{t}</span>'
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ALERTE · CHIFFREMENT</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="LA NSA SONNE<br>L’<span>ALARME</span>")}</div>
 <div class="abs center" style="top:720px">{A('fade',-1,inner=emo('🚨',250))}</div>
 <div class="abs center" style="top:1030px">{A('stamp',0.35,inner='<span class="stamp" style="font-size:72px">INTERNET</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:56px">📅 2 décembre 2026</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.1,inner=box('NSA','#2F4FE0'))}</div>
 <div class="abs card" style="left:110px;right:110px;top:660px;padding:34px;text-align:center">{A('up',0.3,inner='<div style="font-family:D;font-weight:900;font-size:58px">Passer au chiffrement <span style="color:#E5484D">post-quantique</span><br>IMMÉDIATEMENT</div><div class="sub" style="margin-top:14px">systèmes de sécurité nationale</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:96px">{A('up',0,inner='LA <span>RAISON</span> ?')}</div>
 <div class="abs" style="left:0;right:0;top:450px;display:flex;justify-content:center;align-items:center;gap:40px">
   {A('pop',0.15,inner=emo('🤖',180))}{A('pop',0.3,inner='<span class="num" style="font-size:100px">→</span>')}{A('shake',0.45,inner=emo('🔐',180))}
 </div>
 <div class="abs card" style="left:110px;right:110px;top:760px;padding:30px;text-align:center">{A('up',0.5,inner='<div style="font-family:D;font-weight:900;font-size:54px">Des labos d’IA ont signalé des découvertes qui touchent des chiffrements <span style="color:#E5484D">utilisés aujourd’hui</span></div>')}</div>""")
    logos=['Amazon','Apple','Google','Microsoft','OpenAI','Anthropic','Oracle','Cloudflare']
    grid=''.join(A('pop',0.1+i*0.08,inner=f'<div class="card" style="padding:18px 10px;text-align:center;font-family:D;font-weight:900;font-size:46px">{n}</div>') for i,n in enumerate(logos))
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip blue">APPEL COMMUN</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:330px;display:grid;grid-template-columns:1fr 1fr;gap:26px">{grid}</div>
 <div class="abs center" style="top:1010px">{A('stamp',0.85,inner='<span class="stamp" style="font-size:76px">MIGREZ VITE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip">PDG de Cloudflare</span>')}</div>
 <div class="abs card" style="left:100px;right:100px;top:380px;padding:44px;text-align:center">{A('up',0.15,inner='<div style="font-size:120px;line-height:1;color:#E5484D;font-family:D;font-weight:900">“</div><div style="font-family:D;font-weight:900;font-size:62px">Ne sous-estimez pas ça.</div>')}</div>
 <div class="abs center" style="top:860px">{A('pop',0.5,inner='<span class="chip yel" style="font-size:60px">chiffrement post-IA</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:92px">{A('up',0,inner='TROUVÉ <span>QUOI</span> ?')}</div>
 <div class="abs center" style="top:420px">{A('pop',0.15,inner=emo('❓',200))}</div>
 <div class="abs" style="left:110px;right:110px;top:690px">
   {A('left',0.3,inner='<div class="card check row"><span class="ko">✕</span>Aucun algorithme nommé</div>')}
   {A('left',0.55,inner='<div class="card check row"><span class="ko">📉</span>Bitcoin : plus de −5 %</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:96px">{A('up',0,inner='PAS DE <span>PANIQUE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:470px">
   {A('left',0.2,inner='<div class="card check row"><span class="ok">✓</span>Pas une menace immédiate</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ok">✓</span>Rien de cassé publiquement</div>')}
 </div>
 <div class="abs center" style="top:900px">{A('pop',0.7,inner='<span class="chip">selon le gouvernement américain</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip blue">BONNE NOUVELLE</span>')}</div>
 <div class="abs card" style="left:180px;right:180px;top:380px;padding:30px;text-align:center">{A('pop',0.2,inner='<div class="num" style="font-size:190px;color:#2F4FE0;white-space:nowrap">73&nbsp;%</div><div class="sub">du trafic humain chez Cloudflare</div>')}</div>
 <div class="abs center" style="top:860px">{A('pop',0.5,inner='<span class="chip yel" style="font-size:56px">🛡️ déjà post-quantique</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">DOSSIER COMPLET</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:92px">{A('up',0.1,inner="RSA EXPLIQUÉ<br>DE <span>A À Z</span>")}</div>
 <div class="abs center" style="top:700px">{A('pop',0.3,inner=emo('▶️',190))}</div>
 <div class="abs center" style="top:980px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['linux'] = {'fr': dict()}
def scenes_linux(L, rtl):
    s=[]
    box=lambda t,bg,fs=110: f'<span style="display:inline-block;font-family:D;font-weight:900;font-size:{fs}px;padding:10px 54px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:{bg};color:#FBF9F3">{t}</span>'
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ALERTE · FAILLE CRITIQUE</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="UN BUG DE<br><span>21 ANS</span><br>DANS LINUX")}</div>
 <div class="abs center" style="top:820px">{A('fade',-1,inner=emo('⚠️',230))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=box('Netfilter','#2F4FE0'))}</div>
 <div class="abs center" style="top:470px">{A('pop',0.2,inner=emo('🧱',200))}</div>
 <div class="abs card" style="left:150px;right:150px;top:760px;padding:30px;text-align:center">{A('up',0.4,inner='<div style="font-family:D;font-weight:900;font-size:56px">Le pare-feu intégré au noyau</div><div class="sub" style="margin-top:10px">des millions de serveurs 🖥️</div>')}</div>""")
    frag=''.join(A('pop',0.1+i*0.12,inner=f'<div class="card" style="padding:16px 24px;font-family:D;font-weight:900;font-size:44px">📦 IPv6 · {i+1}/4</div>') for i in range(4))
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:84px">{A('up',0,inner='DES PAQUETS<br><span>DÉCOUPÉS</span>')}</div>
 <div class="abs" style="left:0;right:0;top:440px;display:flex;flex-wrap:wrap;justify-content:center;gap:24px;padding:0 120px">{frag}</div>
 <div class="abs center" style="top:900px">{A('shake',0.7,inner='<span class="chip red" style="font-size:56px">⚠ calcul qui déborde</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('📦',150))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('🧱',150))}{A('pop',0.5,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.65,inner=emo('🖥️',150))}
 </div>
 <div class="abs center" style="top:620px">{A('stamp',0.7,inner='<span class="stamp" style="font-size:80px">ÇA PASSE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:200px">
   {A('left',0,inner='<div class="card check row"><span class="ko">✕</span>Pas de mot de passe</div>')}
   {A('left',0.15,inner='<div class="card check row"><span class="ko">✕</span>Pas de clic de la victime</div>')}
 </div>
 <div class="abs card" style="left:220px;right:220px;top:620px;padding:30px;text-align:center">{A('pop',0.4,inner='<div class="num" style="font-size:170px;color:#E5484D;white-space:nowrap">9,1/10</div><div class="sub">selon Red Hat · CRITIQUE</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red">⚠ ATTENTION</span>')}</div>
 <div class="abs card" style="left:220px;right:220px;top:360px;padding:30px;text-align:center">{A('pop',0.15,inner='<div class="num" style="font-size:170px;color:#E8A317;white-space:nowrap">6,9/10</div><div class="sub">selon Ubuntu · MOYENNE</div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:820px">{A('left',0.5,inner='<div class="card check row"><span class="ok">✓</span>Aucune attaque confirmée</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:88px">{A('up',0,inner='QUE <span>FAIRE</span> ?')}</div>
 <div class="abs" style="left:110px;right:110px;top:420px">
   {A('left',0.15,inner='<div class="card check row"><span class="ok">✓</span>Correctifs : déjà là</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">⏳</span>Pas encore partout</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ok">✓</span>Couper IPv6 si inutile</div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:250px;display:flex;justify-content:center;gap:70px">
   {A('pop',0,inner=emo('📱',170))}{A('pop',0.15,inner=emo('💻',170))}
 </div>
 <div class="abs center" style="top:500px">{A('pop',0.3,inner='<span class="chip yel" style="font-size:56px">✓ pas concernés</span>')}</div>
 <div class="abs center" style="top:760px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:64px">ADMINS : MISE À JOUR</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:240px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">ALERTES CYBER</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:92px">{A('up',0.1,inner="NE RATE<br>AUCUNE <span>ALERTE</span>")}</div>
 <div class="abs center" style="top:720px">{A('pop',0.3,inner=emo('🔔',190))}</div>
 <div class="abs center" style="top:1000px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['onprem'] = {'fr': dict()}
def scenes_onprem(L, rtl):
    s=[]
    box=lambda t,bg,fs=100: f'<span style="display:inline-block;font-family:D;font-weight:900;font-size:{fs}px;padding:10px 50px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:16px 16px 0 #1B1B1B;background:{bg};color:#FBF9F3">{t}</span>'
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip blue">IA · ACTU</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="CLAUDE<br>SANS LE <span>CLOUD</span>")}</div>
 <div class="abs" style="left:0;right:0;top:720px;display:flex;justify-content:center;align-items:center;gap:40px">
   {A('fade',-1,inner=emo('☁️',190))}{A('pop',0.2,inner='<span class="num" style="font-size:120px;color:#E5484D">✕</span>')}{A('pop',0.4,inner=emo('🏦',190))}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">📍 re:Invent · Las Vegas</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.1,inner=box('AWS × Anthropic','#2F4FE0',84))}</div>
 <div class="abs card" style="left:110px;right:110px;top:660px;padding:34px;text-align:center">{A('up',0.3,inner='<div style="font-family:D;font-weight:900;font-size:58px">Claude tourne <span style="color:#2F4FE0">chez le client</span></div><div class="sub" style="margin-top:12px">dans son propre data center 🏢</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red">UNE PREMIÈRE</span>')}</div>
 <div class="abs center title" style="top:360px;font-size:84px">{A('up',0.1,inner='JUSQU’ICI…')}</div>
 <div class="abs" style="left:0;right:0;top:560px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.25,inner=emo('🏢',160))}{A('pop',0.4,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.55,inner=emo('☁️',160))}
 </div>
 <div class="abs center" style="top:880px">{A('pop',0.7,inner='<span class="chip" style="font-size:50px">tes données partaient dans le cloud</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:88px">{A('up',0,inner='QUI FAIT <span>QUOI</span> ?')}</div>
 <div class="abs" style="left:110px;right:110px;top:420px">
   {A('left',0.15,inner='<div class="card check row"><span class="ok">🏢</span>Client : salle + électricité</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ok">⚙️</span>Amazon : machines sur place</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🔒',220))}</div>
 <div class="abs card" style="left:120px;right:120px;top:540px;padding:34px;text-align:center">{A('up',0.2,inner='<div style="font-family:D;font-weight:900;font-size:60px">Les données <span style="color:#2F4FE0">restent dans le bâtiment</span></div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:860px">{A('left',0.5,inner='<div class="card check row"><span class="ko">✕</span>Ni Amazon, ni Anthropic</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:84px">{A('up',0,inner='POURQUOI C’EST<br><span>ÉNORME</span> ?')}</div>
 <div class="abs" style="left:0;right:0;top:520px;display:flex;justify-content:center;gap:50px">
   {A('pop',0.2,inner=emo('🏦',160))}{A('pop',0.35,inner=emo('🏛️',160))}{A('pop',0.5,inner=emo('⚡',160))}
 </div>
 <div class="abs center" style="top:800px">{A('pop',0.65,inner='<span class="chip red" style="font-size:52px">règles strictes sur les données</span>')}</div>""")
    st=lambda n,l,at: A('left',at,inner=f'<div class="card" style="display:flex;align-items:center;justify-content:space-between;padding:22px 40px;margin:22px 0"><span style="font-family:D;font-weight:900;font-size:66px;color:#2F4FE0">{n}</span><span class="sub" style="font-size:44px">{l}</span></div>')
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner='<span class="chip">ILS L’ENVISAGENT</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:330px">
   {st('Akbank','banque · Turquie',0.1)}
   {st('Forlex','juridique · Brésil',0.3)}
   {st('Petrobras','pétrole · Brésil',0.5)}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:220px;font-size:88px">{A('up',0,inner='PAS QUE <span>CLAUDE</span>')}</div>
 <div class="abs" style="left:0;right:0;top:500px;display:flex;justify-content:center;align-items:center;gap:40px">
   {A('pop',0.2,inner=box('Claude','#E07A2F',80))}{A('pop',0.4,inner='<span class="num" style="font-size:90px">+</span>')}{A('pop',0.55,inner=box('OpenAI','#1B1B1B',80))}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:280px;font-size:96px">{A('pop',0,inner='ET TON<br><span>ENTREPRISE</span> ?')}</div>
 <div class="abs center" style="top:700px">{A('pop',0.25,inner='<span class="chip yel" style="font-size:54px">💬 Dis-le en commentaire</span>')}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['top5p'] = {'fr': dict()}
def scenes_top5p(L, rtl):
    s=[]
    def rank(n,name,bg,e,stat,sub,ok=None):
        badge=f'<span style="display:inline-flex;align-items:center;justify-content:center;width:200px;height:200px;border-radius:50%;background:#E5484D;border:12px solid #1B1B1B;box-shadow:12px 12px 0 #1B1B1B;font-family:D;font-weight:900;font-size:110px;color:#FBF9F3">#{n}</span>'
        nm=f'<span style="display:inline-block;font-family:D;font-weight:900;font-size:90px;padding:8px 44px;border:12px solid #1B1B1B;border-radius:30px;box-shadow:14px 14px 0 #1B1B1B;background:{bg};color:#FBF9F3">{name}</span>'
        extra=f'<div class="abs" style="left:110px;right:110px;top:1050px">{A("left",0.6,inner=ok)}</div>' if ok else ''
        return f"""
 <div class="abs center" style="top:150px">{A('pop',0,inner=badge)}</div>
 <div class="abs center" style="top:410px">{A('pop',0.12,inner=nm)}</div>
 <div class="abs center" style="top:600px">{A('pop',0.25,inner=emo(e,150))}</div>
 <div class="abs card" style="left:140px;right:140px;top:800px;padding:26px;text-align:center">{A('up',0.35,inner=f'<div class="num" style="font-size:96px;color:#E5484D;white-space:nowrap">{stat}</div><div class="sub">{sub}</div>')}</div>{extra}"""
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">TOP 5 · 2026</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="LES 5 PIRATAGES<br>LES PLUS <span>FOUS</span>")}</div>
 <div class="abs center" style="top:760px">{A('fade',-1,inner=emo('🔓',240))}</div>
 <div class="abs center" style="top:1060px">{A('stamp',0.35,inner='<span class="stamp" style="font-size:66px">LE N°1 VA TE CHOQUER</span>')}</div>""")
    s.append(rank(5,'1Password','#2F4FE0','🔑','Clients','noms et e-mails aspirés','<div class="card check row"><span class="ok">✓</span>Coffres intacts</div>'))
    s.append(rank(4,'MaCompta','#2F4FE0','🧾','1,2 M','factures, selon le pirate','<div class="card check row"><span class="ko">✕</span>Non confirmé</div>'))
    s.append(rank(3,'BRED','#2F4FE0','🏦','50 000','clients touchés (max.)','<div class="card check row"><span class="ok">✓</span>Fuite confirmée</div>'))
    s.append(rank(2,'Claude Code','#E07A2F','🧩','487','dépôts GitHub piégés'))
    s.append(rank(1,'Binance','#1B1B1B','💰','6 Md$','le plus gros vol crypto','<div class="card check row"><span class="ko">✕</span>Un faux entretien d’embauche</div>'))
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:96px">{A('up',0,inner='LE POINT<br><span>COMMUN</span> ?')}</div>
 <div class="abs center" style="top:560px">{A('pop',0.2,inner=emo('🪝',220))}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.5,inner='<span class="stamp" style="font-size:70px">UN HUMAIN PIÉGÉ</span>')}</div>""")
    eps=''.join(A('pop',0.1+i*0.07,inner=f'<div class="card" style="padding:16px 0;text-align:center;font-family:D;font-weight:900;font-size:50px">ÉP. {i+1}</div>') for i in range(7))
    s.append(f"""
 <div class="abs center" style="top:190px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">LES PIRATAGES DE 2026</span>')}</div>
 <div class="abs" style="left:150px;right:150px;top:360px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:26px">{eps}</div>
 <div class="abs center" style="top:900px">{A('pop',0.7,inner='<span class="chip yel" style="font-size:54px">▶ chaque histoire en détail</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:280px;font-size:96px">{A('pop',0,inner='LEQUEL T’A<br>LE PLUS <span>CHOQUÉ</span> ?')}</div>
 <div class="abs center" style="top:700px">{A('pop',0.25,inner='<span class="chip yel" style="font-size:54px">💬 Dis-le en commentaire</span>')}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['pompe'] = {'fr': dict()}
def scenes_pompe(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · CARTE BANCAIRE</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="LE PLEIN QUI<br><span>VIDE</span> TON<br>COMPTE")}</div>
 <div class="abs center" style="top:860px">{A('fade',-1,inner=emo('⛽',230))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">📍 Alsace · 19-20 nov.</span>')}</div>
 <div class="abs center" style="top:430px">{A('pop',0.15,inner=emo('⛽',200))}</div>
 <div class="abs card" style="left:120px;right:120px;top:760px;padding:30px;text-align:center">{A('up',0.35,inner='<div style="font-family:D;font-weight:900;font-size:56px">Stations automatiques de grande surface</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('📱',170))}</div>
 <div class="abs card" style="left:150px;right:150px;top:470px;padding:30px;text-align:center">{A('pop',0.2,inner='<div class="num" style="font-size:92px;color:#E5484D;white-space:nowrap">500 à 1 000 €</div><div class="sub">retirés depuis l’étranger</div>')}</div>
 <div class="abs center" style="top:860px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:66px">QUELQUES MINUTES APRÈS</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('💳',150))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('🔍',150))}
 </div>
 <div class="abs" style="left:110px;right:110px;top:640px">
   {A('left',0.45,inner='<div class="card check row"><span class="ko">✕</span>Ta carte copiée</div>')}
   {A('left',0.65,inner='<div class="card check row"><span class="ko">✕</span>Ton code filmé</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip">📍 Vendée</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.15,inner=emo('⛽',190))}</div>
 <div class="abs card" style="left:120px;right:120px;top:700px;padding:30px;text-align:center">{A('up',0.3,inner='<div style="font-family:D;font-weight:900;font-size:58px">Aluminium dans le pistolet</div><div class="sub" style="margin-top:10px">la transaction reste ouverte</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:88px">{A('up',0,inner='LES <span>RÉFLEXES</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:420px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">✋</span>Cache ton code</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ko">🛑</span>Message bizarre ? Stop</div>')}
   {A('left',0.7,inner='<div class="card check row"><span class="ok">⛽</span>Pistolet raccroché</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:260px">{A('pop',0,inner=emo('🔔',220))}</div>
 <div class="abs card" style="left:120px;right:120px;top:620px;padding:34px;text-align:center">{A('up',0.2,inner='<div style="font-family:D;font-weight:900;font-size:58px">Active les <span style="color:#2F4FE0">notifications</span> de paiement</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">DOSSIER COMPLET</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:90px">{A('up',0.1,inner="6 ARNAQUES<br>QUI VIDENT<br>TON <span>COMPTE</span>")}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ SUR YOUTUBE</span>')}</div>""")
    return s

TX['fauxcons'] = {'fr': dict()}
def scenes_fauxcons(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · BANQUE</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="CE N’EST PAS<br>TA <span>BANQUE</span>")}</div>
 <div class="abs center" style="top:780px">{A('fade',-1,inner=emo('📞',230))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<div class="card" style="padding:30px 60px;text-align:center"><div class="sub">Appel entrant</div><div class="num" style="font-size:90px;color:#2F4FE0">Ma Banque</div><div class="sub">01 •• •• •• ••</div></div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:640px">
   {A('left',0.3,inner='<div class="card check row"><span class="ko">!</span>Il connaît ton nom</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ko">!</span>… et tes dépenses</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:84px">{A('up',0,inner='« PAIEMENTS<br><span>SUSPECTS</span> »')}</div>
 <div class="abs" style="left:110px;right:110px;top:560px">
   {A('left',0.3,inner='<div class="card check row"><span class="ko">📲</span>Valide sur ton appli</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ko">🔢</span>Lis-moi le code</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:330px">{A('pop',0,inner=emo('💸',230))}</div>
 <div class="abs center" style="top:760px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:66px">TU VALIDES SON VIREMENT</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">🎭 Spoofing</span>')}</div>
 <div class="abs card" style="left:150px;right:150px;top:400px;padding:30px;text-align:center">{A('pop',0.3,inner='<div class="num" style="font-size:150px;color:#E5484D;white-space:nowrap">245 M€</div><div class="sub">en 6 mois · 1er semestre 2025</div>')}</div>
 <div class="abs center" style="top:850px">{A('pop',0.6,inner='<span class="chip">Banque de France · OSMP</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:88px">{A('up',0,inner='TA BANQUE<br><span>JAMAIS</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:520px">
   {A('left',0.2,inner='<div class="card check row"><span class="ko">✕</span>« Valide pour annuler »</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ko">✕</span>« Lis-moi le code »</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('📵',200))}</div>
 <div class="abs" style="left:110px;right:110px;top:560px">
   {A('left',0.2,inner='<div class="card check row"><span class="ok">✓</span>Raccroche</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ok">💳</span>Rappelle le n° au dos</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">DOSSIER COMPLET</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:90px">{A('up',0.1,inner="6 ARNAQUES<br>QUI VIDENT<br>TON <span>COMPTE</span>")}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ SUR YOUTUBE</span>')}</div>""")
    return s

TX['cartes'] = {'fr': dict()}
def scenes_cartes(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ALERTE · CARTES BANCAIRES</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="+ DE <span>700 000</span><br>CARTES<br>VOLÉES")}</div>
 <div class="abs center" style="top:860px">{A('fade',-1,inner=emo('💳',230))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">🔍 SOCRadar</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.15,inner=emo('🖥️',190))}</div>
 <div class="abs card" style="left:140px;right:140px;top:700px;padding:30px;text-align:center">{A('pop',0.35,inner='<div class="num" style="font-size:120px;color:#E5484D;white-space:nowrap">737 793</div><div class="sub">numéros sur un serveur mal protégé</div>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:260px">
   {A('left',0.05,inner='<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:26px 40px;margin:20px 0"><span class="num" style="font-size:84px;color:#E5484D">400 250</span><span class="sub">non expirées</span></div>')}
   {A('left',0.45,inner='<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:26px 40px;margin:20px 0"><span class="num" style="font-size:84px;color:#E5484D">+ CVV</span><span class="sub">pour une partie</span></div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:220px">
   {A('left',0,inner='<div class="card check row"><span class="ok">✓</span>Les banques : pas piratées</div>')}
 </div>
 <div class="abs center" style="top:480px">{A('pop',0.3,inner='<span class="chip red" style="font-size:54px">Prestataires de paiement</span>')}</div>
 <div class="abs center" style="top:660px">{A('pop',0.5,inner='<span class="chip" style="font-size:50px">Royaume-Uni · Espagne · Russie</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:260px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('🤖',170))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('🏦',170))}
 </div>
 <div class="abs card" style="left:180px;right:180px;top:620px;padding:30px;text-align:center">{A('pop',0.55,inner='<div class="num" style="font-size:130px;color:#E5484D">≈ 3 $</div><div class="sub">par cible (estimation)</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:280px">{A('pop',0,inner=emo('🛒',220))}</div>
 <div class="abs center" style="top:640px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:70px">ACHATS AVANT NOËL</span>')}</div>
 <div class="abs center" style="top:860px">{A('pop',0.55,inner=emo('🎁',150))}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:84px">{A('up',0,inner='TES <span>RÉFLEXES</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">🔔</span>Notifications de paiement</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ok">🧾</span>Vérifie tes relevés</div>')}
   {A('left',0.55,inner='<div class="card check row"><span class="ko">🛑</span>Opposition au moindre doute</div>')}
   {A('left',0.8,inner='<div class="card check row"><span class="ok">⚖️</span>Ta banque doit rembourser</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">DOSSIER COMPLET</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:90px">{A('up',0.1,inner="6 ARNAQUES<br>QUI VIDENT<br>TON <span>COMPTE</span>")}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ SUR YOUTUBE</span>')}</div>""")
    return s

TX['aveu'] = {'fr': dict()}
def scenes_aveu(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">OPENAI × ANTHROPIC</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="LEURS IA ONT<br>TROUVÉ UNE<br><span>FAILLE</span>")}</div>
 <div class="abs center" style="top:860px">{A('fade',-1,inner=emo('🔓',230))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🤖',180))}</div>
 <div class="abs center" style="top:470px">{A('pop',0.25,inner='<span class="chip yel" style="font-size:54px">Modèles pas encore sortis</span>')}</div>
 <div class="abs center" style="top:680px">{A('shake',0.5,inner=emo('🔐',200))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:230px">{A('pop',0,inner=emo('📐',200))}</div>
 <div class="abs card" style="left:120px;right:120px;top:520px;padding:34px;text-align:center">{A('pop',0.3,inner='<div class="num" style="font-size:72px;color:#E5484D">DANS LES MATHS</div><div class="sub">des failles qui ont toujours existé</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:240px">{A('pop',0,inner='<span class="chip red" style="font-size:60px">🏛️ ALERTE NSA</span>')}</div>
 <div class="abs center" style="top:460px">{A('pop',0.3,inner='<span class="num" style="font-size:110px">2 DÉC.</span>')}</div>
 <div class="abs center" style="top:680px">{A('pop',0.55,inner='<span class="chip" style="font-size:48px">déclenchée par ces découvertes</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:84px">{A('up',0,inner='CE QU\'ILS <span>TAISENT</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:420px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">❓</span>Quels algorithmes ?</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">❓</span>Quelle méthode ?</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ko">❓</span>Quel calendrier ?</div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:240px">
   {A('left',0.05,inner='<div class="card check row"><span class="ok">✓</span>Standards post-quantiques OK</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ok">✓</span>Pas de menace immédiate</div>')}
 </div>
 <div class="abs center" style="top:720px">{A('pop',0.7,inner=emo('🛡️',200))}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs center" style="top:420px">{A('pop',0.2,inner=emo('📱',200))}{A('pop',0.35,inner=emo('💻',200))}</div>
 <div class="abs center" style="top:720px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:70px">MISES À JOUR</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">DOSSIER COMPLET</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:90px">{A('up',0.1,inner="LA FAILLE<br>QUE PERSONNE<br>NE <span>NOMME</span>")}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ SUR YOUTUBE</span>')}</div>""")
    return s

TX['btcq'] = {'fr': dict()}
def scenes_btcq(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ALERTE · BITCOIN</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="BITCOIN<br><span>−10 %</span><br>EN 24 H")}</div>
 <div class="abs center" style="top:860px">{A('fade',-1,inner=emo('📉',230))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">OpenAI × Anthropic</span>')}</div>
 <div class="abs center" style="top:420px">{A('pop',0.25,inner=emo('🤖',180))}</div>
 <div class="abs center" style="top:700px">{A('shake',0.5,inner=emo('🔓',200))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="num" style="font-size:180px">₿</span>')}</div>
 <div class="abs card" style="left:110px;right:110px;top:520px;padding:30px;text-align:center">{A('pop',0.3,inner='<div class="num" style="font-size:64px;color:#2F4FE0">COURBES ELLIPTIQUES</div><div class="sub">clé publique visible après une dépense</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🚚',200))}</div>
 <div class="abs card" style="left:140px;right:140px;top:560px;padding:30px;text-align:center">{A('pop',0.3,inner='<div class="num" style="font-size:110px;color:#E5484D;white-space:nowrap">≈ 32 000 ₿</div><div class="sub">River les met à l\'abri</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip yel" style="font-size:60px">Binance</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:440px">
   {A('left',0.2,inner='<div class="card check row"><span class="ok">🔀</span>Réserves vers adresses neuves</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ok">✓</span>« Aucune preuve publique »</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:260px">{A('pop',0,inner=emo('📉',220))}</div>
 <div class="abs card" style="left:140px;right:140px;top:620px;padding:30px;text-align:center">{A('pop',0.3,inner='<div class="num" style="font-size:120px;color:#E5484D;white-space:nowrap">~43 500 $</div><div class="sub">samedi après-midi</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">✓</span>Pas de panique</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">🛑</span>Phrase secrète : à personne</div>')}
 </div>
 <div class="abs center" style="top:820px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:70px">ARNAQUE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">DOSSIER COMPLET</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:90px">{A('up',0.1,inner="LA FAILLE<br>QUE PERSONNE<br>NE <span>NOMME</span>")}</div>
 <div class="abs center" style="top:900px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ SUR YOUTUBE</span>')}</div>""")
    return s

def share(txt, e1, e2):
    return f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('📤',190))}</div>
 <div class="abs center title" style="top:470px;font-size:84px">{A('up',0.15,inner=txt)}</div>
 <div class="abs" style="left:0;right:0;top:880px;display:flex;justify-content:center;gap:60px">{A('pop',0.4,inner=emo(e1,150))}{A('pop',0.55,inner=emo(e2,150))}</div>
 <div class="abs center" style="top:1120px">{A('pulse',0.7,inner='<span class="chip blue" style="font-size:50px;padding:18px 40px">🔔 ABONNE-TOI</span>')}</div>"""

TX['andro12'] = {'fr': dict()}
def scenes_andro12(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">⚠️ ALERTE · ANDROID</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="TOUT LE MONDE<br>SUR <span>ANDROID</span>")}</div>
 <div class="abs center" style="top:800px">{A('fade',-1,inner=emo('📱',230))}</div>
 <div class="abs center" style="top:1100px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:62px">VÉRIFIE ÇA</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">🛡️ Google · décembre 2026</span>')}</div>
 <div class="abs center" style="top:420px">{A('count',0.15,cls='num',style='font-size:300px;color:#E5484D',extra='data-from="0" data-to="85"',dur=1.0)}</div>
 <div class="abs center" style="top:800px">{A('up',0.4,inner='<div class="title" style="font-size:96px">FAILLES<br><span>CORRIGÉES</span></div>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:240px">
   {A('left',0.05,inner='<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:28px 40px;margin:24px 0"><span class="num" style="font-size:110px;color:#E5484D">1</span><span class="sub">critique · cœur du système</span></div>')}
   {A('left',0.4,inner='<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:28px 40px;margin:24px 0"><span class="num" style="font-size:110px;color:#E5484D">3</span><span class="sub">code exécuté à distance</span></div>')}
 </div>
 <div class="abs center" style="top:900px">{A('shake',0.65,inner=emo('🔓',170))}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:220px">
   {A('left',0,inner='<div class="card check row"><span class="ok">✓</span>Aucune attaque signalée</div>')}
 </div>
 <div class="abs center" style="top:520px">{A('pop',0.35,inner=emo('📢',180))}</div>
 <div class="abs center" style="top:820px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:60px">CONNUES DES PIRATES</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.15,inner='<div class="card" style="display:inline-block;padding:24px 36px;font-family:D;font-weight:900;font-size:46px">⚙️ 🔍 « correctif de sécurité »</div>')}</div>
 <div class="abs card" style="left:160px;right:160px;top:680px;padding:30px;text-align:center">{A('pop',0.5,inner='<div class="sub">Tu dois voir</div><div class="num" style="font-size:78px;color:#FFD23F;white-space:nowrap">1er déc. 2026</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🔄',200))}</div>
 <div class="abs" style="left:110px;right:110px;top:540px">
   {A('left',0.2,inner='<div class="card check row"><span class="ok">⬇️</span>Mise à jour du système</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ko">⏳</span>Selon la marque : plus tard</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À CELUI<br>QUI NE FAIT <span>JAMAIS</span><br>SES MISES À JOUR",'📱','🔄'))
    return s

TX['colis'] = {'fr': dict()}
def scenes_colis(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · COLIS DE NOËL</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="CE SMS<br>« COLIS »<br>EST UN <span>PIÈGE</span>")}</div>
 <div class="abs center" style="top:880px">{A('fade',-1,inner=emo('📦',230))}</div>""")
    s.append(f"""
 <div class="abs" style="left:120px;right:120px;top:230px">{A('pop',0,inner='<div class="card" style="padding:34px 40px"><div class="sub">SMS · maintenant</div><div style="font-family:D;font-weight:900;font-size:56px;margin-top:12px">Votre colis n’a pas pu être livré.</div><div class="sub" style="color:#FFD23F;margin-top:14px">👉 lien…</div></div>')}</div>
 <div class="abs center" style="top:820px">{A('stamp',0.45,inner='<span class="stamp" style="font-size:64px">« QUELQUES EUROS DE FRAIS »</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:220px;display:flex;flex-wrap:wrap;justify-content:center;gap:24px;padding:0 90px">
   {A('pop',0.0,inner='<span class="chip yel" style="font-size:52px">La Poste</span>')}{A('pop',0.12,inner='<span class="chip yel" style="font-size:52px">Colissimo</span>')}{A('pop',0.24,inner='<span class="chip yel" style="font-size:52px">Chronopost</span>')}{A('pop',0.36,inner='<span class="chip yel" style="font-size:52px">Mondial Relay</span>')}
 </div>
 <div class="abs center" style="top:700px">{A('up',0.55,inner='<div class="card" style="padding:26px 50px"><span class="num" style="font-size:110px;color:#E5484D">06 · 07</span></div>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('🔗',160))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('💳',160))}
 </div>
 <div class="abs center" style="top:700px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:70px">FAUX SITE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<div class="card" style="padding:30px 60px;text-align:center"><div class="sub">Appel entrant</div><div class="num" style="font-size:86px;color:#FFD23F">« Ta banque »</div></div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:640px">
   {A('left',0.35,inner='<div class="card check row"><span class="ko">!</span>Il a tes vraies infos</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">✕</span>Ne clique jamais</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ok">📲</span>Appli du transporteur</div>')}
   {A('left',0.65,inner='<div class="card check row"><span class="ok">🔢</span>Ton n° de suivi</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<div class="card" style="padding:24px 50px;text-align:center"><div class="sub">Transfère le SMS au</div><div class="num" style="font-size:130px;color:#FFD23F">33700</div></div>')}</div>
 <div class="abs center title" style="top:600px;font-size:76px">{A('up',0.3,inner="ENVOIE ÇA À CEUX<br>QUI COMMANDENT<br>EN <span>LIGNE</span>")}</div>
 <div class="abs center" style="top:1030px">{A('pop',0.55,inner=emo('🎁',150))}</div>""")
    return s

TX['coursier'] = {'fr': dict()}
def scenes_coursier(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · FAUX COURSIER</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="ON SONNE POUR<br>TA <span>CARTE</span> ?<br>FERME !")}</div>
 <div class="abs" style="left:0;right:0;top:860px;display:flex;justify-content:center;gap:50px">{A('fade',-1,inner=emo('🚪',210))}{A('shake',0.3,inner=emo('💳',210))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<div class="card" style="padding:30px 60px;text-align:center"><div class="sub">Appel entrant</div><div class="num" style="font-size:80px;color:#FFD23F">Banque · Gendarmerie</div></div>')}</div>
 <div class="abs center" style="top:640px">{A('stamp',0.35,inner='<span class="stamp" style="font-size:70px">« FRAUDE SUR TON COMPTE »</span>')}</div>
 <div class="abs center" style="top:880px">{A('pop',0.55,inner=emo('📞',150))}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:280px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('✂️',170))}{A('pop',0.2,inner=emo('💳',170))}
 </div>
 <div class="abs center" style="top:640px">{A('up',0.4,inner='<div class="card" style="display:inline-block;padding:26px 50px;font-family:D;font-weight:900;font-size:60px">🛵 Un coursier passe la prendre</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:96px">{A('up',0,inner='LA <span>PUCE</span><br>EST INTACTE')}</div>
 <div class="abs center" style="top:560px">{A('pop',0.25,inner=emo('💳',230))}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.5,inner='<span class="stamp" style="font-size:64px">LA CARTE MARCHE ENCORE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">📍 Vosges · Meurthe-et-Moselle · Haut-Rhin</span>')}</div>
 <div class="abs" style="left:0;right:0;top:420px;display:flex;justify-content:center;gap:40px">
  {A('pop',0.2,inner='<div class="card" style="padding:26px 40px;text-align:center"><div class="num" style="font-size:104px;color:#E5484D">24</div><div class="sub">victimes âgées</div></div>')}
  {A('pop',0.4,inner='<div class="card" style="padding:26px 40px;text-align:center"><div class="num" style="font-size:104px;color:#E5484D;white-space:nowrap">16 000 €</div><div class="sub">volés</div></div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip" style="font-size:52px">📍 Gard · cette semaine</span>')}</div>
 <div class="abs center" style="top:380px">{A('stamp',0.2,inner='<span class="stamp" style="font-size:66px">FAUSSE BANQUIÈRE ARRÊTÉE</span>')}</div>
 <div class="abs" style="left:0;right:0;top:640px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.45,inner=emo('💳',150))}{A('pop',0.55,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.65,inner=emo('💍',150))}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:180px">
   {A('left',0,inner='<div class="card check row"><span class="ko">✕</span>Aucun coursier envoyé</div>')}
   {A('left',0.2,inner='<div class="card check row"><span class="ok">📵</span>Raccroche</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ok">🏦</span>Rappelle ta banque</div>')}
 </div>
 <div class="abs center title" style="top:860px;font-size:72px">{A('up',0.65,inner="📤 ENVOIE ÇA À TES<br><span>GRANDS-PARENTS</span>")}</div>""")
    return s

TX['ujuh'] = {'fr': dict()}
def scenes_ujuh(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">PIRATAGES 2026 · ÉP.8</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="TU AS ACHETÉ<br>SUR <span>CE SITE</span> ?")}</div>
 <div class="abs center" style="top:720px">{A('fade',-1,inner='<div class="card" style="display:inline-block;padding:22px 40px;font-family:D;font-weight:900;font-size:58px">🛒 Un Jour Un Homme</div>')}</div>
 <div class="abs center" style="top:980px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:62px">DONNÉES EN FUITE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:220px">
   {A('left',0,inner='<div class="card check row"><span class="ko">!</span>Fuite confirmée</div>')}
 </div>
 <div class="abs" style="left:0;right:0;top:520px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.3,inner=emo('🖥️',160))}{A('pop',0.42,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.55,inner=emo('🔓',160))}
 </div>
 <div class="abs center" style="top:800px">{A('pop',0.65,inner='<span class="chip yel" style="font-size:54px">Prestataire : Arobases</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:240px">
   {A('left',0.05,inner='<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:28px 40px;margin:24px 0"><span class="num" style="font-size:96px;color:#E5484D">37 667</span><span class="sub">e-mails</span></div>')}
   {A('left',0.4,inner='<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:28px 40px;margin:24px 0"><span class="num" style="font-size:96px;color:#E5484D">34 779</span><span class="sub">téléphones</span></div>')}
 </div>
 <div class="abs center" style="top:820px">{A('pop',0.65,inner='<span class="chip" style="font-size:48px">publiés par un pirate</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:200px">
   {A('left',0.0,inner='<div class="card check row"><span class="ko">✕</span>Noms, adresses</div>')}
   {A('left',0.2,inner='<div class="card check row"><span class="ko">✕</span>Dates de naissance</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ko">✕</span>Montants d’achats</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ko">🔑</span>Mots de passe (chiffrés ?)</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip" style="font-size:50px">Fuites revendiquées · 5 déc.</span>')}</div>
 <div class="abs" style="left:0;right:0;top:420px;display:flex;flex-direction:column;align-items:center;gap:30px">
   {A('left',0.2,inner='<div class="card" style="padding:24px 50px;font-family:D;font-weight:900;font-size:64px">🏍️ Technique Extrême</div>')}
   {A('left',0.45,inner='<div class="card" style="padding:24px 50px;font-family:D;font-weight:900;font-size:64px">🍕 La Boîte à Pizza</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">🔑</span>Change ton mot de passe</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ok">♻️</span>Partout où tu le réutilises</div>')}
   {A('left',0.7,inner='<div class="card check row"><span class="ok">🔐</span>Double authentification</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('📧',190))}</div>
 <div class="abs center" style="top:470px">{A('stamp',0.2,inner='<span class="stamp" style="font-size:50px">FAUX MAILS DE COMMANDE</span>')}</div>
 <div class="abs center title" style="top:720px;font-size:76px">{A('up',0.45,inner="📤 ENVOIE ÇA À UN<br><span>CLIENT</span>")}</div>""")
    return s

EXTRA_CSS = '''
.alarm{background:rgba(229,72,77,0);transition:none;pointer-events:none}
.alarm.on{background:rgba(229,72,77,.28);outline:10px solid #E5484D}
.dots{display:inline-grid;grid-template-columns:repeat(10,44px);gap:12px}
.dots i{width:44px;height:44px;border-radius:50%;background:#FBF9F3;border:5px solid #1B1B1B;display:block}
.dots i.on{background:#2F4FE0}
#cap{position:absolute;left:70px;right:70px;top:1330px;text-align:center;font-family:D;font-weight:900;font-size:56px;line-height:1.15;color:#1B1B1B;white-space:nowrap}
#cap .w{display:inline-block;margin:0 .16em}#cap .w.f{opacity:.38}#cap .w.on{color:#E5484D}
#cap span{background:#FFD23F;border:7px solid #1B1B1B;border-radius:22px;padding:10px 26px;box-shadow:10px 10px 0 #1B1B1B;-webkit-box-decoration-break:clone;box-decoration-break:clone}
'''

TX['chu'] = {'fr': dict()}
def scenes_chu(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ALERTE · DONNÉES DE SANTÉ</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="SOIGNÉ À<br><span>BORDEAUX</span>&nbsp;?")}</div>
 <div class="abs center" style="top:720px">{A('fade',-1,inner=emo('🏥',230))}</div>
 <div class="abs center" style="top:1030px">{A('stamp',0.4,inner='<span class="stamp" style="font-size:72px">DARK WEB</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">✅ confirmé par le CHU</span>')}</div>
 <div class="abs card" style="left:140px;right:140px;top:420px;padding:34px;text-align:center">{A('pop',0.2,inner='<div class="num" style="font-size:150px;color:#E5484D;white-space:nowrap">≈ 4 M</div><div class="sub">de personnes concernées</div>')}</div>
 <div class="abs center" style="top:900px">{A('up',0.5,inner='<span class="chip" style="font-size:52px">données personnelles + santé</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:60px">Scarlettgroup</span>')}</div>
 <div class="abs center" style="top:400px">{A('shake',0.15,inner=emo('💀',190))}</div>
 <div class="abs" style="left:110px;right:110px;top:700px">
   {A('left',0.3,inner='<div class="card check row"><span class="ko">📅</span>22 nov. : revendication</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ko">🌐</span>Puis tout mis en ligne</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:180px;font-size:84px">{A('up',0,inner='SELON LES <span>PIRATES</span>')}</div>
 <div class="abs" style="left:0;right:0;top:420px;display:flex;justify-content:center;gap:40px">{A('pop',0.1,inner=emo('🪪',150))}{A('pop',0.25,inner=emo('🏠',150))}{A('pop',0.4,inner=emo('📞',150))}</div>
 <div class="abs card" style="left:120px;right:120px;top:700px;padding:30px;text-align:center">{A('pop',0.55,inner='<div class="num" style="font-size:110px;color:#E5484D;white-space:nowrap">+ 3,4 M</div><div class="sub">numéros de Sécurité sociale</div>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:220px">
   {A('left',0.05,inner='<div class="card check row"><span class="ko">🩺</span>Diagnostics</div>')}
   {A('left',0.25,inner='<div class="card check row"><span class="ko">💊</span>Ordonnances</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ko">🧪</span>Résultats d’analyses</div>')}
 </div>
 <div class="abs center" style="top:900px">{A('stamp',0.75,inner='<span class="stamp" style="font-size:62px">NON VÉRIFIÉ</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:220px">
   {A('left',0.05,inner='<div class="card check row"><span class="ok">⚖️</span>Plainte déposée</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ok">🏛️</span>CNIL + ANSSI prévenues</div>')}
   {A('left',0.55,inner='<div class="card check row"><span class="ok">🏥</span>Soins maintenus</div>')}
 </div>
 <div class="abs center" style="top:900px">{A('pop',0.8,inner=emo('🛡️',170))}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:180px;font-size:90px">{A('up',0,inner='LE VRAI <span>DANGER</span>')}</div>
 <div class="abs" style="left:0;right:0;top:420px;display:flex;justify-content:center;gap:40px">{A('shake',0.15,inner=emo('📞',160))}{A('shake',0.3,inner=emo('💬',160))}{A('shake',0.45,inner=emo('📧',160))}</div>
 <div class="abs center" style="top:720px">{A('pop',0.6,inner='<span class="chip red" style="font-size:52px">« Hôpital » · « Ameli » · « Mutuelle »</span>')}</div>
 <div class="abs center" style="top:900px">{A('up',0.8,inner='<span class="chip yel" style="font-size:52px">ils connaissent déjà ta vie</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">🔢</span>Jamais tes codes</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">💳</span>Jamais ta carte</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ok">📲</span>Raccroche et rappelle</div>')}
 </div>
 <div class="abs center" style="top:1000px">{A('pop',0.85,inner='<span class="chip blue" style="font-size:50px">le numéro officiel</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:240px">{A('pop',0,inner=emo('📤',200))}</div>
 <div class="abs center title" style="top:520px;font-size:86px">{A('up',0.15,inner="PARTAGE<br>À TES <span>PROCHES</span>")}</div>
 <div class="abs center" style="top:930px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['ps5photo'] = {'fr': dict()}
def scenes_ps5photo(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · VINTED</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="TU PAIES<br>UNE <span>PHOTO</span>&nbsp;?")}</div>
 <div class="abs" style="left:0;right:0;top:760px;display:flex;justify-content:center;align-items:center;gap:40px">{A('fade',-1,inner=emo('🎮',200))}{A('pop',0.3,inner='<span class="num" style="font-size:100px">→</span>')}{A('shake',0.5,inner=emo('🖼️',200))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">📅 GTA 6 · 19 novembre</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.15,inner=emo('🎮',180))}</div>
 <div class="abs card" style="left:150px;right:150px;top:680px;padding:30px;text-align:center">{A('pop',0.4,inner='<div class="num" style="font-size:150px;color:#E5484D">+98 %</div><div class="sub">recherches « PS5 » sur Leboncoin</div>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:90px">{A('up',0,inner='LES <span>ESCROCS</span>')}</div>
 <div class="abs card" style="left:150px;right:150px;top:420px;padding:30px;text-align:center">{A('pop',0.2,inner='<div class="num" style="font-size:120px;color:#2F4FE0;white-space:nowrap">250–380 €</div><div class="sub">l’annonce « PS5 »</div>')}</div>
 <div class="abs center" style="top:820px">{A('pop',0.5,inner=emo('📸',170))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip">tout en bas de l’annonce…</span>')}</div>
 <div class="abs card" style="left:90px;right:90px;top:360px;padding:40px;text-align:center">{A('up',0.2,inner='<div style="font-family:D;font-weight:900;font-size:56px">« Vous achetez uniquement une <span style="color:#E5484D">photographie</span> de la PS5. Aucune console n’est incluse. »</div>')}</div>
 <div class="abs center" style="top:900px">{A('pop',0.6,inner=emo('🔍',170))}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:260px;display:flex;justify-content:center;align-items:center;gap:40px">{A('pop',0.05,inner=emo('💸',170))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">=</span>')}{A('shake',0.35,inner=emo('🖼️',170))}</div>
 <div class="abs center" style="top:620px">{A('stamp',0.5,inner='<span class="stamp" style="font-size:70px">OU UN CARTON VIDE</span>')}</div>
 <div class="abs center" style="top:850px">{A('pop',0.7,inner=emo('📦',170))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip blue" style="font-size:54px">⚖️ un avocat, sur TF1</span>')}</div>
 <div class="abs card" style="left:110px;right:110px;top:400px;padding:40px;text-align:center">{A('up',0.2,inner='<div style="font-family:D;font-weight:900;font-size:58px">La petite mention ne suffit <span style="color:#E5484D">pas forcément</span> à protéger le vendeur</div>')}</div>
 <div class="abs center" style="top:880px">{A('pop',0.6,inner=emo('⚖️',170))}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">📜</span>Lis TOUTE l’annonce</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ok">#️⃣</span>Même les hashtags</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ko">🏷️</span>Prix trop bas = danger</div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:220px">
   {A('left',0.05,inner='<div class="card check row"><span class="ok">✅</span>Paie via la plateforme</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ko">✕</span>Jamais en dehors</div>')}
 </div>
 <div class="abs card" style="left:180px;right:180px;top:640px;padding:30px;text-align:center">{A('pop',0.55,inner='<div class="num" style="font-size:130px;color:#E5484D">2 jours</div><div class="sub">pour signaler sur Vinted</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:240px">{A('pop',0,inner=emo('🎁',200))}</div>
 <div class="abs center title" style="top:520px;font-size:84px">{A('up',0.15,inner="ENVOIE-LE<br>AVANT <span>NOËL</span>")}</div>
 <div class="abs center" style="top:930px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['metapub'] = {'fr': dict()}
def scenes_metapub(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · FACEBOOK / INSTAGRAM</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="CETTE PUB<br>EST UNE<br><span>ARNAQUE</span>")}</div>
 <div class="abs" style="left:0;right:0;top:900px;display:flex;justify-content:center;gap:40px">{A('fade',-1,inner=emo('⭐',180))}{A('shake',0.4,inner=emo('💰',180))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">📅 3 décembre 2026</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.15,inner='<span class="chip blue" style="font-size:70px;padding:20px 50px">🇪🇺 Commission européenne</span>')}</div>
 <div class="abs center" style="top:600px">{A('stamp',0.4,inner='<span class="stamp" style="font-size:76px">ACCUSE META</span>')}</div>
 <div class="abs center" style="top:850px">{A('up',0.6,inner='<span class="chip" style="font-size:50px">pubs frauduleuses</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:190px;font-size:90px">{A('up',0,inner='EN <span>CAUSE</span>')}</div>
 <div class="abs" style="left:0;right:0;top:420px;display:flex;justify-content:center;align-items:center;gap:30px">{A('pop',0.15,inner=emo('🤖',170))}{A('pop',0.3,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.45,inner=emo('🎬',170))}</div>
 <div class="abs card" style="left:110px;right:110px;top:720px;padding:30px;text-align:center">{A('up',0.6,inner='<div style="font-family:D;font-weight:900;font-size:54px">Fausses vidéos de célébrités pour des placements «&nbsp;<span style="color:#E5484D">garantis</span>&nbsp;»</div>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:260px">
   {A('left',0.05,inner='<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:26px 40px;margin:20px 0"><span class="num" style="font-size:96px;color:#2F4FE0">893</span><span class="sub">pubs signalées</span></div>')}
   {A('left',0.45,inner='<div class="card" style="display:flex;justify-content:space-between;align-items:center;padding:26px 40px;margin:20px 0"><span class="num" style="font-size:96px;color:#E5484D">27 %</span><span class="sub">seulement retirées</span></div>')}
 </div>
 <div class="abs center" style="top:900px">{A('pop',0.75,inner='<span class="chip" style="font-size:46px">associations de consommateurs</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip">documents internes de Meta</span>')}</div>
 <div class="abs card" style="left:140px;right:140px;top:400px;padding:30px;text-align:center">{A('pop',0.2,inner='<div class="num" style="font-size:130px;color:#E5484D;white-space:nowrap">≈ 16 Md$</div><div class="sub">en 2024 (estimation)</div>')}</div>
 <div class="abs center" style="top:860px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:62px">META CONTESTE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:54px">amende possible</span>')}</div>
 <div class="abs card" style="left:180px;right:180px;top:400px;padding:30px;text-align:center">{A('pop',0.2,inner='<div class="num" style="font-size:160px;color:#E5484D">6 %</div><div class="sub">du chiffre d’affaires mondial</div>')}</div>
 <div class="abs center" style="top:860px">{A('up',0.55,inner='<span class="chip yel" style="font-size:50px">conclusions provisoires</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">📈</span>« Rendement garanti »</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">⏰</span>« Offre valable 24 h »</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ko">⭐</span>Une star recommande</div>')}
 </div>
 <div class="abs center" style="top:1000px">{A('stamp',0.85,inner='<span class="stamp" style="font-size:70px">= ARNAQUE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🔍',190))}</div>
 <div class="abs card" style="left:110px;right:110px;top:500px;padding:34px;text-align:center">{A('up',0.2,inner='<div style="font-family:D;font-weight:900;font-size:56px">Lèvres décalées de la voix ?<br><span style="color:#E5484D">Deepfake</span></div>')}</div>
 <div class="abs center" style="top:900px">{A('pop',0.55,inner='<span class="chip red" style="font-size:52px">💳 jamais ta carte</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:240px">{A('pop',0,inner=emo('🛡️',200))}</div>
 <div class="abs center title" style="top:520px;font-size:84px">{A('up',0.15,inner="REPÈRE LES<br><span>ARNAQUES</span>")}</div>
 <div class="abs center" style="top:930px">{A('pulse',0.45,inner='<span class="chip blue" style="font-size:56px;padding:22px 44px">▶ ABONNE-TOI</span>')}</div>""")
    return s

TX['chu2']={'fr':dict()}; TX['meta4']={'fr':dict()}; TX['ps52']={'fr':dict()}; TX['meta2']={'fr':dict()}
def scenes_chu2(L,rtl): s=scenes_chu(L,rtl); return [s[i] for i in (0,1,3,4,6,7,8)]
def scenes_ps52(L,rtl): s=scenes_ps5photo(L,rtl); return [s[i] for i in (0,1,3,4,6,7,8)]
def scenes_meta2(L,rtl): s=scenes_metapub(L,rtl); return [s[i] for i in (0,2,3,5,6,7,8)]
for _k in ['chuvx','ps5vx','metavx','bredvx','ponyvx']: TX[_k]={'fr':dict()}
TX['coursiervx']={'fr':dict()}
TX['colisvx']={'fr':dict()}
for _k in ['colisvx2','coursiervx2','andro12vx','ujuhvx']: TX[_k]={'fr':dict()}

# ==== 7 déc. 2026 ====
for _k in ['whatsios','simswap','nestle','gglia']: TX[_k]={'fr':dict()}
def scenes_whatsios(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">⚠️ ALERTE · IPHONE</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="WHATSAPP<br>PEUT TE<br><span>DÉCONNECTER</span>")}</div>
 <div class="abs center" style="top:880px">{A('fade',-1,inner=emo('📱',230))}</div>
 <div class="abs center" style="top:1160px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:62px">TOUT LE MONDE SUR IPHONE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">💬 WhatsApp · alerte</span>')}</div>
 <div class="abs center" style="top:430px">{A('shake',0.2,inner=emo('☣️',200))}</div>
 <div class="abs" style="left:120px;right:120px;top:760px;">{A('up',0.35,inner='<div class="card" style="padding:30px;text-align:center"><div style="font-family:D;font-weight:900;font-size:58px">iPhone sur une <span style="color:#E5484D">vieille version</span> d’iOS</div></div>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('🌐',160))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('📱',160))}
 </div>
 <div class="abs center" style="top:700px">{A('stamp',0.5,inner='<span class="stamp" style="font-size:70px">UN SITE PIÉGÉ SUFFIT</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:130px;right:130px;top:220px;">{A('pop',0,inner='<div class="card" style="padding:30px;text-align:center"><div class="sub">WhatsApp</div><div style="font-family:D;font-weight:900;font-size:72px;color:#E5484D">Compte déconnecté</div></div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:640px">
   {A('left',0.4,inner='<div class="card check row"><span class="ok">🔄</span>Retour = iPhone à jour</div>')}
 </div>
 <div class="abs center" style="top:1000px">{A('pop',0.6,inner=emo('🔒',150))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">📅 Semaines à venir</span>')}</div>
 <div class="abs center title" style="top:430px;font-size:90px">{A('up',0.15,inner="POUR <span>TOUS</span><br>LES IPHONE<br>PAS À JOUR")}</div>
 <div class="abs center" style="top:950px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:60px">MÊME SANS ATTAQUE</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:150px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs center" style="top:370px">{A('pop',0.1,inner='<div class="card" style="display:inline-block;padding:24px 36px;font-family:D;font-weight:900;font-size:46px">⚙️ Réglages › Général › Mise à jour</div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:600px">
   {A('left',0.35,inner='<div class="card check row"><span class="ok">✓</span>Mettre à jour iOS</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ko">✕</span>Pas juste WhatsApp</div>')}
   {A('left',0.7,inner='<div class="card check row"><span class="ok">🔐</span>Validation en 2 étapes</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À CELUI<br>QUI REPOUSSE SES<br><span>MISES À JOUR</span>",'📱','🔄'))
    return s

def scenes_simswap(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · CARTE SIM</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="PLUS DE<br><span>RÉSEAU</span> ?<br>DANGER")}</div>
 <div class="abs center" style="top:860px">{A('fade',-1,inner=emo('📵',230))}</div>
 <div class="abs center" style="top:1160px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:62px">TON COMPTE SE VIDE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">📍 Nord · tabac-presse</span>')}</div>
 <div class="abs" style="left:140px;right:140px;top:470px;">{A('pop',0.2,inner='<div class="card" style="padding:30px;text-align:center"><div class="num" style="font-size:120px;color:#E5484D;white-space:nowrap">10 980 €</div><div class="sub">volés</div></div>')}</div>
 <div class="abs center" style="top:900px">{A('shake',0.5,inner=emo('💸',180))}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:280px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('🆔',150))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.35,inner='<span class="chip yel" style="font-size:60px">Boutique SFR</span>')}
 </div>
 <div class="abs" style="left:130px;right:130px;top:640px;">{A('up',0.5,inner='<div class="card" style="padding:30px;text-align:center"><div style="font-family:D;font-weight:900;font-size:60px">Nouvelle <span style="color:#E5484D">carte SIM</span> à son nom</div></div>')}</div>
 <div class="abs center" style="top:1000px">{A('pop',0.7,inner=emo('📶',140))}</div>""")
    s.append(f"""
 <div class="abs" style="left:120px;right:120px;top:220px">{A('pop',0,inner='<div class="card" style="padding:30px 40px"><div class="sub">SMS · Banque</div><div style="font-family:D;font-weight:900;font-size:60px;margin-top:10px">Code : ••••••</div></div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:640px">
   {A('left',0.45,inner='<div class="card check row"><span class="ok">🛑</span>2e virement de 13 000 € bloqué</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:240px">{A('pop',0,inner=emo('🏦',200))}</div>
 <div class="abs center" style="top:620px">{A('stamp',0.25,inner='<span class="stamp" style="font-size:64px">PAS REMBOURSÉ</span>')}</div>
 <div class="abs center" style="top:900px">{A('up',0.5,inner='<span class="chip yel" style="font-size:50px">Crédit Agricole · pour l’instant</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:390px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">📵</span>Plus de réseau sans raison</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ok">📞</span>Opérateur + banque : vite</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ok">🔐</span>Appli d’authentification</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À CEUX<br>QUI GÈRENT LEUR<br><span>COMPTE</span> SUR MOBILE",'📱','🏦'))
    return s

def scenes_nestle(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">PIRATAGES 2026 · ÉP.8</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="NESTLÉ<br>RANÇONNÉ<br><span>80 M$</span>")}</div>
 <div class="abs center" style="top:880px">{A('fade',-1,inner=emo('☕',230))}</div>
 <div class="abs center" style="top:1160px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:58px">NESCAFÉ · KITKAT · NESPRESSO</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">📅 Dimanche 6 décembre</span>')}</div>
 <div class="abs center" style="top:420px">{A('shake',0.2,inner=emo('🏴‍☠️',190))}</div>
 <div class="abs" style="left:120px;right:120px;top:760px;">{A('up',0.35,inner='<div class="card" style="padding:30px;text-align:center"><div style="font-family:D;font-weight:900;font-size:60px">Groupe <span style="color:#E5484D">Emperador</span></div><div class="sub">revendication sur le dark web</div></div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('count',0.1,cls='num',style='font-size:260px;color:#E5484D',extra='data-from="0" data-to="51"',dur=1.0)}</div>
 <div class="abs center" style="top:540px">{A('up',0.3,inner='<div class="title" style="font-size:90px">GIGAOCTETS</div>')}</div>
 <div class="abs center" style="top:800px">{A('pop',0.5,inner='<span class="chip yel" style="font-size:54px">📁 ≈ 360 000 fichiers</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:230px">
   {A('left',0.05,inner='<div class="card" style="padding:26px 40px;margin:24px 0;text-align:center"><div class="num" style="font-size:96px;color:#E5484D;white-space:nowrap">≈ 1 million</div><div class="sub">dossiers d’employés</div></div>')}
   {A('left',0.4,inner='<div class="card" style="padding:26px 40px;margin:24px 0;text-align:center"><div class="num" style="font-size:96px;color:#E5484D;white-space:nowrap">138&nbsp;000</div><div class="sub">photos d’identité</div></div>')}
 </div>
 <div class="abs center" style="top:1000px">{A('stamp',0.65,inner='<span class="stamp" style="font-size:56px">SELON LES PIRATES</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('⏳',190))}</div>
 <div class="abs center title" style="top:480px;font-size:88px">{A('up',0.15,inner="≈ 20 JOURS<br>POUR <span>PAYER</span>")}</div>
 <div class="abs" style="left:110px;right:110px;top:860px">
   {A('left',0.5,inner='<div class="card check row"><span class="ko">?</span>Nestlé n’a rien confirmé</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:390px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">📧</span>Faux mails « Nestlé »</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">📞</span>Faux appels</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ok">🔐</span>Jamais tes codes</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip red" style="font-size:56px">LES PIRATAGES DE 2026</span>')}</div>
 <div class="abs center title" style="top:430px;font-size:110px">{A('up',0.15,inner="ÉPISODE <span>8</span>")}</div>
 <div class="abs center" style="top:760px">{A('pop',0.4,inner=emo('🔓',170))}</div>
 <div class="abs center" style="top:1060px">{A('pulse',0.6,inner='<span class="chip blue" style="font-size:50px;padding:18px 40px">🔔 ABONNE-TOI</span>')}</div>""")
    return s

def scenes_gglia(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">IA · VIE PRIVÉE</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="TES RECHERCHES<br>ENTRAÎNENT<br>L’<span>IA</span> DE GOOGLE")}</div>
 <div class="abs center" style="top:900px">{A('fade',-1,inner=emo('🔍',220))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:62px">VOICI COMMENT DIRE NON</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">⏪ Jusqu’ici</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:470px">
   {A('left',0.2,inner='<div class="card check row"><span class="ko">✕</span>Refuser l’IA…</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ko">🗑️</span>…= couper l’historique</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">📅 Annonce du 30 nov.</span>')}</div>
 <div class="abs" style="left:0;right:0;top:450px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.2,inner=emo('🕘',150))}{A('pop',0.35,inner='<span class="num" style="font-size:90px">✓</span>')}{A('pop',0.45,inner=emo('🤖',150))}{A('pop',0.55,inner='<span class="num" style="font-size:90px;color:#E5484D">✕</span>')}
 </div>
 <div class="abs" style="left:120px;right:120px;top:780px;">{A('up',0.6,inner='<div class="card" style="padding:30px;text-align:center"><div style="font-family:D;font-weight:900;font-size:56px">Historique gardé, <span style="color:#E5484D">pas d’entraînement</span></div></div>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:260px;display:flex;flex-wrap:wrap;justify-content:center;gap:24px;padding:0 90px">
   {A('pop',0.0,inner='<span class="chip yel" style="font-size:54px">Recherche</span>')}{A('pop',0.12,inner='<span class="chip yel" style="font-size:54px">Maps</span>')}{A('pop',0.24,inner='<span class="chip yel" style="font-size:54px">Shopping</span>')}{A('pop',0.36,inner='<span class="chip yel" style="font-size:54px">Traduction</span>')}{A('pop',0.48,inner='<span class="chip yel" style="font-size:54px">Actualités</span>')}
 </div>
 <div class="abs center" style="top:820px">{A('shake',0.6,inner=emo('🗺️',170))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('⏳',190))}</div>
 <div class="abs" style="left:110px;right:110px;top:520px">
   {A('left',0.2,inner='<div class="card check row"><span class="ko">!</span>Arrive en plusieurs mois</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ko">!</span>Recherches futures seulement</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:150px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs center" style="top:370px">{A('pop',0.1,inner='<div class="card" style="display:inline-block;padding:24px 36px;font-family:D;font-weight:900;font-size:48px">🌐 myactivity.google.com</div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:600px;">{A('up',0.35,inner='<div class="card" style="padding:30px"><div class="sub">Historique des services de recherche</div><div style="font-family:D;font-weight:900;font-size:50px;margin-top:14px">☐ Autoriser l’entraînement du modèle</div></div>')}</div>
 <div class="abs center" style="top:1000px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:64px">DÉCOCHE</span>')}</div>""")
    s.append(share("ENVOIE ÇA À CELUI<br>QUI CHERCHE TOUT<br>SUR <span>GOOGLE</span>",'🔍','🔒'))
    return s


# ==== 7 déc. 2026 (remplacements) ====
for _k in ['primenoel','voixclone']: TX[_k]={'fr':dict()}
def scenes_primenoel(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · PRIME DE NOËL</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="CE SMS VEUT<br>TA <span>PRIME</span><br>DE NOËL")}</div>
 <div class="abs center" style="top:880px">{A('fade',-1,inner=emo('🎁',230))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">NE CLIQUE PAS</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:56px">📅 À partir du 15 décembre</span>')}</div>
 <div class="abs" style="left:170px;right:170px;top:440px">{A('pop',0.2,inner='<div class="card" style="padding:30px 40px;text-align:center"><div class="num" style="font-size:110px;color:#FFD23F;white-space:nowrap">≈ 2,3 M</div><div class="sub">de foyers</div></div>')}</div>
 <div class="abs center" style="top:850px">{A('up',0.45,inner='<span class="chip" style="font-size:46px">CAF · MSA · France Travail</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:120px;right:120px;top:230px">{A('pop',0,inner='<div class="card" style="padding:34px 40px"><div class="sub">SMS · « CAF »</div><div style="font-family:D;font-weight:900;font-size:56px;margin-top:12px">Votre prime de Noël est en attente.</div><div class="sub" style="color:#FFD23F;margin-top:14px">👉 cliquez ici…</div></div>')}</div>
 <div class="abs center" style="top:860px">{A('stamp',0.45,inner='<span class="stamp" style="font-size:72px">FAUX</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:260px">
   {A('left',0.05,inner='<div class="card check row"><span class="ko">📞</span>« Donne-moi le code reçu »</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ko">💶</span>« Frais de dossier »</div>')}
 </div>
 <div class="abs center" style="top:800px">{A('shake',0.65,inner=emo('🚨',170))}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:180px;font-size:84px">{A('up',0,inner='LA <span>VÉRITÉ</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.15,inner='<div class="card check row"><span class="ok">✓</span>Versée automatiquement</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">✕</span>Pas de lien</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ko">✕</span>Pas de frais</div>')}
   {A('left',0.65,inner='<div class="card check row"><span class="ko">✕</span>Pas de code</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs center" style="top:390px">{A('pop',0.15,inner='<div class="card" style="display:inline-block;padding:24px 40px;font-family:D;font-weight:900;font-size:56px">🌐 caf.fr toi-même</div>')}</div>
 <div class="abs" style="left:170px;right:170px;top:640px">{A('pop',0.45,inner='<div class="card" style="padding:24px 40px;text-align:center"><div class="sub">Transfère le SMS au</div><div class="num" style="font-size:130px;color:#FFD23F">33700</div></div>')}</div>""")
    s.append(share("ENVOIE ÇA À TES<br>PROCHES QUI ATTENDENT<br>LA <span>PRIME</span>",'🎁','🔒'))
    return s

def scenes_voixclone(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:190px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · IA</span>')}</div>
 <div class="abs center title" style="top:330px">{A('fade',-1,inner="TA VOIX<br>APPELLE<br>TA <span>MÈRE</span>")}</div>
 <div class="abs center" style="top:870px">{A('fade',-1,inner=emo('📞',230))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">MAIS CE N’EST PAS TOI</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('🎙️',170))}</div>
 <div class="abs center" style="top:420px">{A('count',0.15,cls='num',style='font-size:300px;color:#E5484D',extra='data-from="0" data-to="3"',dur=0.8)}</div>
 <div class="abs center" style="top:780px">{A('up',0.35,inner='<div class="title" style="font-size:90px">SECONDES<br><span>SUFFISENT</span></div>')}</div>
 <div class="abs center" style="top:1080px">{A('pop',0.6,inner='<span class="chip yel" style="font-size:46px">selon la police belge</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('📱',160))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('🤖',160))}
 </div>
 <div class="abs center" style="top:700px">{A('stamp',0.5,inner='<span class="stamp" style="font-size:64px">TES VIDÉOS EN LIGNE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:120px;right:120px;top:230px">{A('pop',0,inner='<div class="card" style="padding:34px 40px"><div class="sub">📞 Appel entrant · « Ton fils »</div><div style="font-family:D;font-weight:900;font-size:58px;margin-top:12px">« Maman, j’ai un problème… envoie-moi de l’argent, vite ! »</div></div>')}</div>
 <div class="abs center" style="top:880px">{A('shake',0.5,inner=emo('💸',170))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('⏱️',200))}</div>
 <div class="abs center title" style="top:520px;font-size:90px">{A('up',0.2,inner="LA <span>PANIQUE</span><br>EST LEUR ARME")}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:390px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">📵</span>Raccroche</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ok">📞</span>Rappelle son vrai numéro</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ok">🔑</span>Un mot secret de famille</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA<br>À TA <span>MÈRE</span>,<br>MAINTENANT",'📞','🔑'))
    return s

for _k in ['paie269','leclercnoel','amelivitale','fauxsites']: TX[_k]={'fr':dict()}
def scenes_paie269(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · SMS</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="TU VIENS<br>DE PAYER<br><span>269 €</span> ?")}</div>
 <div class="abs center" style="top:910px">{A('fade',-1,inner=emo('📱',170))}</div>
 <div class="abs center" style="top:1130px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">C’EST FAUX</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:120px;right:120px;top:230px">{A('pop',0,inner='<div class="card" style="padding:34px 40px"><div class="sub">SMS · 38163</div><div style="font-family:D;font-weight:900;font-size:62px;margin-top:12px">Paiement accepte : 269 EUR.</div><div class="sub" style="color:#FFD23F;margin-top:14px">👉 Pour annuler : lien…</div></div>')}</div>
 <div class="abs" style="left:110px;right:110px;top:760px">
   {A('left',0.4,inner='<div class="card check row"><span class="ko">✕</span>Aucun magasin</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ko">🔗</span>Juste un lien</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🚨',190))}</div>
 <div class="abs center" style="top:500px">{A('up',0.15,inner='<span class="chip yel" style="font-size:52px">Gendarmerie de Saône-et-Loire</span>')}</div>
 <div class="abs center title" style="top:700px;font-size:88px">{A('up',0.35,inner="AUCUN PAIEMENT<br>N’A EU <span>LIEU</span>")}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('🔗',150))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('💳',150))}{A('shake',0.5,inner=emo('🔑',150))}
 </div>
 <div class="abs center" style="top:720px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:64px">FAUX SITE = VOL</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.15,inner='<div class="card check row"><span class="ko">✕</span>Ne clique pas</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ok">🏦</span>Vérifie dans l’appli de ta banque</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('📩',180))}</div>
 <div class="abs" style="left:170px;right:170px;top:520px">{A('pop',0.2,inner='<div class="card" style="padding:24px 40px;text-align:center"><div class="sub">Transfère le SMS au</div><div class="num" style="font-size:130px;color:#FFD23F">33700</div></div>')}</div>
 <div class="abs center" style="top:930px">{A('up',0.5,inner='<span class="chip" style="font-size:52px">C’est gratuit</span>')}</div>""")
    s.append(share("ENVOIE ÇA À<br>TES <span>PARENTS</span><br>AVANT QU’ILS CLIQUENT",'📱','🔒'))
    return s

def scenes_leclercnoel(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · NOËL</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="CARTE CADEAU<br><span>LECLERC</span><br>OFFERTE ?")}</div>
 <div class="abs center" style="top:910px">{A('fade',-1,inner=emo('🎁',170))}</div>
 <div class="abs center" style="top:1130px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">C’EST UN PIÈGE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip" style="font-size:48px">Facebook · WhatsApp · Messenger</span>')}</div>
 <div class="abs" style="left:0;right:0;top:420px;display:flex;justify-content:center;gap:40px">
   {A('pop',0.2,inner='<div class="card" style="padding:30px 40px;text-align:center"><div class="num" style="font-size:120px;color:#FFD23F">100 €</div></div>')}
   {A('pop',0.45,inner='<div class="card" style="padding:30px 40px;text-align:center"><div class="num" style="font-size:120px;color:#E5484D">400 €</div></div>')}
 </div>
 <div class="abs center" style="top:800px">{A('stamp',0.65,inner='<span class="stamp" style="font-size:64px">FAUX JEU</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:240px">
   {A('left',0.05,inner='<div class="card check row"><span class="ok">❓</span>Question 1/4</div>')}
   {A('left',0.25,inner='<div class="card check row"><span class="ok">❓</span>Question 2/4</div>')}
 </div>
 <div class="abs center title" style="top:720px;font-size:96px">{A('pop',0.45,inner="« <span>GAGNÉ</span> ! »")}</div>
 <div class="abs center" style="top:900px">{A('up',0.6,inner='<span class="chip yel" style="font-size:46px">avant même de répondre</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('📤',180))}</div>
 <div class="abs center title" style="top:500px;font-size:88px">{A('up',0.15,inner="PARTAGE À")}</div>
 <div class="abs center" style="top:650px">{A('count',0.3,cls='num',style='font-size:240px;color:#E5484D',extra='data-from="0" data-to="20"',dur=0.8)}</div>
 <div class="abs center" style="top:950px">{A('up',0.55,inner='<span class="chip" style="font-size:52px">CONTACTS</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:80px">{A('up',0,inner="ET À LA <span>FIN</span>…")}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">
   {A('left',0.15,inner='<div class="card check row"><span class="ko">🪪</span>Tes données</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">💳</span>Ta carte bancaire</div>')}
   {A('left',0.55,inner='<div class="card check row"><span class="ko">🔑</span>Tes codes Facebook</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('stamp',0,inner='<span class="stamp" style="font-size:56px">LECLERC N’Y EST POUR RIEN</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:84px">{A('up',0.2,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:600px">
   {A('left',0.35,inner='<div class="card check row"><span class="ko">✕</span>Ne partage pas</div>')}
   {A('left',0.55,inner='<div class="card check row"><span class="ok">🚪</span>Ferme la page</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À CEUX<br>QUI PARTAGENT <span>TOUT</span><br>SUR FACEBOOK",'🎁','🔒'))
    return s

def scenes_amelivitale(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · AMELI</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="RENOUVELER<br>TA CARTE<br><span>VITALE</span> ?")}</div>
 <div class="abs center" style="top:910px">{A('fade',-1,inner=emo('💳',170))}</div>
 <div class="abs center" style="top:1130px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">ARNAQUE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Faux « Assurance maladie »</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">
   {A('left',0.15,inner='<div class="card check row"><span class="ko">🔄</span>Carte à renouveler</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">📦</span>Frais de livraison</div>')}
   {A('left',0.55,inner='<div class="card check row"><span class="ko">💶</span>Remboursement à confirmer</div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('🔗',150))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('🏥',150))}
 </div>
 <div class="abs center" style="top:620px">{A('stamp',0.45,inner='<span class="stamp" style="font-size:64px">FAUX SITE AMELI</span>')}</div>
 <div class="abs center" style="top:880px">{A('shake',0.65,inner=emo('💳',150))}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:200px;font-size:86px">{A('up',0,inner="L’ASSURANCE<br>MALADIE NE DEMANDE<br><span>JAMAIS</span>")}</div>
 <div class="abs center" style="top:640px">{A('pop',0.3,inner='<div class="card" style="display:inline-block;padding:24px 40px;font-family:D;font-weight:900;font-size:58px">💳 ta carte bancaire</div>')}</div>
 <div class="abs center" style="top:860px">{A('up',0.5,inner='<span class="chip" style="font-size:50px">ni par SMS · ni par mail</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.15,inner='<div class="card check row"><span class="ko">✕</span>Ne clique pas</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ok">🌐</span>Ton compte Ameli toi-même</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">Carte donnée ?</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.2,inner='<div class="card check row"><span class="ok">⛔</span>Opposition tout de suite</div>')}
 </div>
 <div class="abs" style="left:170px;right:170px;top:640px">{A('pop',0.5,inner='<div class="card" style="padding:24px 40px;text-align:center"><div class="sub">Appelle le</div><div class="num" style="font-size:130px;color:#FFD23F">36 46</div></div>')}</div>""")
    s.append(share("ENVOIE ÇA<br>À TES <span>GRANDS-PARENTS</span>",'💳','🔒'))
    return s

def scenes_fauxsites(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · CADEAUX</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="AMAZON,<br>TEMU, <span>SHEIN</span> ?")}</div>
 <div class="abs center" style="top:910px">{A('fade',-1,inner=emo('🛒',170))}</div>
 <div class="abs center" style="top:1130px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">ATTENTION</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip yel" style="font-size:48px">Étude McAfee · Français</span>')}</div>
 <div class="abs" style="left:0;right:0;top:400px;display:flex;justify-content:center;align-items:center;gap:40px">
   {A('pop',0.2,inner='<div class="card" style="padding:30px 36px;text-align:center"><div class="sub">l’an dernier</div><div class="num" style="font-size:120px">17 %</div></div>')}
   {A('pop',0.35,inner='<span class="num" style="font-size:90px">→</span>')}
   {A('pop',0.5,inner='<div class="card" style="padding:30px 36px;text-align:center"><div class="sub">cette année</div><div class="num" style="font-size:120px;color:#E5484D">38 %</div></div>')}
 </div>
 <div class="abs center" style="top:820px">{A('up',0.65,inner='<span class="chip" style="font-size:46px">piégés par une arnaque de fin d’année</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:170px;font-size:78px">{A('up',0,inner="LES PLUS <span>IMITÉES</span>")}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">
   {A('left',0.15,inner='<div class="card check row"><span class="ko">1</span>Amazon · 34 %</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">2</span>Temu · 23 %</div>')}
   {A('left',0.55,inner='<div class="card check row"><span class="ko">3</span>Shein · 20 %</div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:220px">
   {A('left',0.05,inner='<div class="card check row"><span class="ko">🏷️</span>Fausse promo</div>')}
   {A('left',0.25,inner='<div class="card check row"><span class="ko">🌐</span>Faux site copié</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ko">📦</span>Faux SMS de suivi</div>')}
 </div>
 <div class="abs center" style="top:900px">{A('stamp',0.65,inner='<span class="stamp" style="font-size:64px">CARTE VOLÉE</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.15,inner='<div class="card check row"><span class="ok">📲</span>L’appli officielle</div>')}
   {A('left',0.45,inner='<div class="card check row"><span class="ko">✕</span>Jamais un lien reçu</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🏷️',190))}</div>
 <div class="abs center title" style="top:520px;font-size:90px">{A('up',0.2,inner="PRIX TROP BAS ?<br><span>TROP BEAU</span><br>POUR ÊTRE VRAI")}</div>""")
    s.append(share("ENVOIE ÇA À CELUI<br>QUI FAIT SES CADEAUX<br><span>EN LIGNE</span>",'🛒','🔒'))
    return s

for _k in ['grokbombe','patchms','scamalert','applewatch','scamalertb']: TX[_k]={'fr':dict()}
for _k in ['numavion','numavionb','nanob3','hackia9k','msloi']: TX[_k]={'fr':dict()}

def scenes_grokbombe(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">IA · ENQUÊTE BBC</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="L’IA A EXPLIQUÉ<br>COMMENT FAIRE<br>UNE <span>BOMBE</span>")}</div>
 <div class="abs center" style="top:930px">{A('fade',-1,inner=emo('🤖',170))}</div>
 <div class="abs center" style="top:1150px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">GARDE-FOUS CONTOURNÉS</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Selon la BBC</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:400px">
   {A('left',0.15,inner='<div class="card check row"><span class="ko">𝕏</span>Grok · Elon Musk</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">G</span>Gemini · Google</div>')}
 </div>
 <div class="abs center" style="top:820px">{A('up',0.6,inner='<span class="chip" style="font-size:50px">étape par étape</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0.05,inner=emo('🔓',190))}</div>
 <div class="abs center title" style="top:520px;font-size:86px">{A('up',0.2,inner="DES ASTUCES<br>DÉJÀ <span>EN LIGNE</span>")}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:60px">« JAILBREAK »</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">Testé par des spécialistes</span>')}</div>
 <div class="abs center" style="top:420px">{A('shake',0.25,inner=emo('💥',190))}</div>
 <div class="abs center title" style="top:720px;font-size:84px">{A('up',0.4,inner="ÇA <span>FONCTIONNAIT</span>")}</div>
 <div class="abs center" style="top:900px">{A('up',0.6,inner='<span class="chip" style="font-size:46px">sur un site sécurisé</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:260px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">G</span>Google : modèle retiré</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ko">𝕏</span>xAI : pas de réponse</div>')}
 </div>
 <div class="abs center" style="top:800px">{A('pop',0.6,inner=emo('🔇',160))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Octobre 2026</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:84px">{A('up',0.2,inner="ENCORE DES<br>RÉPONSES DE<br><span>PLUSIEURS IA</span>")}</div>
 <div class="abs center" style="top:920px">{A('shake',0.55,inner=emo('⚠️',160))}</div>""")
    s.append(share("L’IA SANS RISQUE ?<br><span>PAS ENCORE</span>",'🤖','⚠️'))
    return s

def scenes_patchms(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ALERTE · WINDOWS</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="<span>1 329</span><br>FAILLES<br>CORRIGÉES")}</div>
 <div class="abs center" style="top:930px">{A('fade',-1,inner=emo('💻',170))}</div>
 <div class="abs center" style="top:1150px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">RECORD</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:40px">
   {A('pop',0.1,inner='<div class="card" style="padding:30px 36px;text-align:center"><div class="sub">Windows</div><div class="num" style="font-size:130px;color:#E5484D">811</div></div>')}
   {A('pop',0.4,inner='<div class="card" style="padding:30px 36px;text-align:center"><div class="sub">Office</div><div class="num" style="font-size:130px">220</div></div>')}
 </div>
 <div class="abs center" style="top:780px">{A('up',0.6,inner='<span class="chip" style="font-size:46px">Patch Tuesday de décembre</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">Déjà exploitées</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.15,inner='<span class="num" style="font-size:220px;color:#FFD23F">2</span>')}</div>
 <div class="abs center" style="top:720px">{A('shake',0.45,inner=emo('📧',160))}</div>
 <div class="abs center" style="top:930px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:60px">EXCHANGE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:280px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('✉️',150))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('shake',0.35,inner=emo('🕵️',150) if False else emo('🔓',150))}
 </div>
 <div class="abs center title" style="top:600px;font-size:80px">{A('up',0.45,inner="IL LIT ET ENVOIE<br>TES MAILS <span>À TA PLACE</span>")}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">1</span>Paramètres</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ok">2</span>Windows Update</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ok">3</span>Rechercher</div>')}
   {A('left',0.7,inner='<div class="card check row"><span class="ok">↻</span>Redémarre</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🏢',190))}</div>
 <div class="abs center title" style="top:520px;font-size:84px">{A('up',0.2,inner="AU BUREAU ?<br>EXCHANGE<br><span>À JOUR</span> ?")}</div>""")
    s.append(share("ENVOIE ÇA À CELUI<br>QUI REPOUSSE<br>LES <span>MISES À JOUR</span>",'💻','🔒'))
    return s

def _scam_rest(s):
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Annoncée le 8 décembre</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:90px">{A('up',0.2,inner="L’ALERTE<br><span>ANTI-ARNAQUE</span>")}</div>
 <div class="abs center" style="top:780px">{A('pop',0.5,inner=emo('🛡️',170))}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:260px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('❓',150))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.35,inner=emo('💬',150))}
 </div>
 <div class="abs center" style="top:600px">{A('stamp',0.5,inner='<span class="stamp" style="font-size:64px">⏸ DISCUSSION EN PAUSE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:240px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">🌍</span>Pays de l’expéditeur</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ok">👥</span>Groupes en commun</div>') if False else A('left',0.35,inner='<div class="card check row"><span class="ok">🔗</span>Groupes en commun</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ko">⛔</span>Bloquer</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('📱',190))}</div>
 <div class="abs center title" style="top:520px;font-size:84px">{A('up',0.2,inner="ANALYSE<br><span>SUR TON TÉLÉPHONE</span>")}</div>
 <div class="abs center" style="top:880px">{A('up',0.5,inner='<span class="chip" style="font-size:46px">rien envoyé à Meta, selon WhatsApp</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:260px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">1</span>Pays anglophones</div>')}
   {A('left',0.4,inner='<div class="card check row"><span class="ok">2</span>Autres langues : 2027</div>')}
 </div>
 <div class="abs center" style="top:760px">{A('pulse',0.6,inner=emo('⏳',160))}</div>""")
    s.append(share("UN INCONNU VEUT<br>UN CODE OU<br>DE L’ARGENT ? <span>NON</span>",'🔑','💶'))
    return s

def scenes_scamalert(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · WHATSAPP</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="WHATSAPP<br>TE <span>PRÉVIENT</span>")}</div>
 <div class="abs center" style="top:880px">{A('fade',-1,inner=emo('💬',170))}</div>
 <div class="abs center" style="top:1110px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">ARNAQUE DÉTECTÉE</span>')}</div>""")
    return _scam_rest(s)

def scenes_scamalertb(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">NOUVEAU · WHATSAPP</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="IL REPÈRE<br>LES <span>ARNAQUES</span><br>POUR TOI")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('🛡️',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">BIENTÔT</span>')}</div>""")
    return _scam_rest(s)

def scenes_applewatch(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">IA · APPLE WATCH</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="TA MONTRE<br>T’<span>ÉCOUTE</span> ?")}</div>
 <div class="abs center" style="top:880px">{A('fade',-1,inner=emo('⌚',170))}</div>
 <div class="abs center" style="top:1110px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">ENQUÊTE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Selon 404 Media</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:86px">{A('up',0.2,inner="2 FONCTIONS IA<br><span>INQUIÈTENT</span><br>LES AUTORITÉS")}</div>
 <div class="abs center" style="top:900px">{A('pop',0.55,inner=emo('🇺🇸',150))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:56px">LIVE REWIND</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.2,inner='<span class="num" style="font-size:200px;color:#FFD23F">15 s</span>')}</div>
 <div class="abs center" style="top:700px">{A('up',0.45,inner='<span class="chip" style="font-size:48px">retranscrites en 2 clics</span>')}</div>
 <div class="abs center" style="top:880px">{A('pop',0.65,inner=emo('⏪',150))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:56px">SIRI RECAP</span>')}</div>
 <div class="abs center" style="top:420px">{A('pop',0.2,inner=emo('📝',170))}</div>
 <div class="abs center title" style="top:700px;font-size:80px">{A('up',0.4,inner="RÉSUME TA <span>JOURNÉE</span><br>ET CE QU’ELLE ENTEND")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('shake',0.1,inner=emo('🎙️',190))}</div>
 <div class="abs center title" style="top:520px;font-size:80px">{A('up',0.25,inner="DES DISCUSSIONS<br>DONT TU NE FAIS<br><span>PAS PARTIE</span>")}</div>
 <div class="abs center" style="top:950px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:60px">CAPTÉES</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:240px">
   {A('left',0.1,inner='<div class="card check row"><span class="ko">🏛️</span>New Hampshire examine</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ok">🍎</span>Apple contactée</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ok">β</span>Series 12 · Ultra 4</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À CELUI<br>QUI NE QUITTE JAMAIS<br>SA <span>MONTRE</span>",'⌚','🎙️'))
    return s

def _avion_rest(s):
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:50px">Faux guide PDF</span>')}</div>
 <div class="abs" style="left:0;right:0;top:400px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.15,inner=emo('📄',150))}{A('pop',0.3,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.45,inner=emo('🎓',150))}{A('pop',0.6,inner=emo('🏛️',150))}
 </div>
 <div class="abs center title" style="top:720px;font-size:72px">{A('up',0.5,inner="SUR DES SITES<br><span>OFFICIELS</span>")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🔎',170))}</div>
 <div class="abs center title" style="top:480px;font-size:80px">{A('up',0.2,inner="EN TÊTE DE<br><span>GOOGLE</span><br>ET DANS L’IA")}</div>
 <div class="abs center" style="top:960px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:56px">SELON CHECK POINT</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0.05,inner='<span class="num" style="font-size:200px;color:#FFD23F">+20</span>')}</div>
 <div class="abs center" style="top:450px">{A('up',0.2,inner='<span class="chip" style="font-size:48px">marques de voyage imitées</span>')}</div>
 <div class="abs" style="left:0;right:0;top:650px;display:flex;justify-content:center;gap:40px">
   {A('pop',0.4,inner=emo('✈️',140))}{A('pop',0.55,inner=emo('🏨',140))}{A('pop',0.7,inner=emo('🧳',140))}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:200px">
   {A('left',0.05,inner='<div class="card check row"><span class="ko">💶</span>Des « frais »</div>')}
   {A('left',0.2,inner='<div class="card check row"><span class="ko">💳</span>Ta carte</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ko">🎁</span>Cartes cadeaux</div>')}
 </div>
 <div class="abs center" style="top:900px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:64px">6 000 $ PARTIS</span>')}</div>""")
    s.append(f"""
 <div class="abs center title" style="top:160px;font-size:84px">{A('up',0,inner='TON <span>RÉFLEXE</span>')}</div>
 <div class="abs" style="left:110px;right:110px;top:380px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">1</span>Site officiel</div>')}
   {A('left',0.3,inner='<div class="card check row"><span class="ok">2</span>Appli de la compagnie</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ok">3</span>Ta confirmation</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À CELUI<br>QUI PART EN<br><span>VACANCES</span>",'✈️','📞'))
    return s

def scenes_numavion(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · VOYAGE</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="CE <span>NUMÉRO</span><br>VIDE TON<br>COMPTE")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('📞',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">FAUX SERVICE CLIENT</span>')}</div>""")
    return _avion_rest(s)

def scenes_numavionb(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · AVION</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="CE N’EST PAS<br>TA <span>COMPAGNIE</span><br>AU BOUT DU FIL")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('✈️',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">ARNAQUE</span>')}</div>""")
    return _avion_rest(s)

def scenes_nanob3(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">IA · GOOGLE</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="TA PHOTO<br><span>MODIFIÉE</span><br>EN 1 CLIC")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('🖼️',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">NOUVEAU</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Lancée le 8 décembre</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:96px">{A('up',0.2,inner="NANO<br><span>BANANA 3</span>")}</div>
 <div class="abs center" style="top:800px">{A('pop',0.5,inner=emo('🍌',170))}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:260px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner=emo('👆',150) if False else emo('🎯',150))}{A('pop',0.2,inner='<span class="num" style="font-size:90px">→</span>')}{A('pop',0.35,inner=emo('🪄',150))}
 </div>
 <div class="abs center title" style="top:600px;font-size:80px">{A('up',0.45,inner="SEUL <span>CET OBJET</span><br>CHANGE")}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:240px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">1</span>Calques séparés</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ok">2</span>Fond transparent</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ok">3</span>Jusqu’à 8K</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🌍',190))}</div>
 <div class="abs center title" style="top:520px;font-size:84px">{A('up',0.2,inner="APPLI <span>GEMINI</span><br>+ RECHERCHE<br>GOOGLE")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('shake',0.05,inner=emo('⚠️',170))}</div>
 <div class="abs center title" style="top:440px;font-size:80px">{A('up',0.2,inner="TRUQUER UNE PHOTO<br>= <span>FACILE</span>")}</div>
 <div class="abs center" style="top:760px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:56px">FILIGRANE SYNTHID</span>')}</div>""")
    s.append(share("UNE PHOTO CHOC ?<br><span>VÉRIFIE</span><br>AVANT DE PARTAGER",'🖼️','🔍'))
    return s

def scenes_hackia9k(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">PIRATAGE · IA</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="<span>9 000</span> CLÉS<br>DE CONNEXION<br>VOLÉES")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('🤖',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">PIRATE + IA</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Selon CrowdStrike</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.15,inner='<span class="num" style="font-size:220px;color:#FFD23F">3</span>')}</div>
 <div class="abs center" style="top:700px">{A('up',0.35,inner='<span class="chip" style="font-size:48px">entreprises · dont 2 assureurs</span>')}</div>
 <div class="abs center" style="top:880px">{A('pop',0.55,inner=emo('🏢',150))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('shake',0.05,inner=emo('🚪',170))}</div>
 <div class="abs center title" style="top:480px;font-size:80px">{A('up',0.2,inner="FAILLE <span>CAS</span><br>CORRIGÉE EN<br>SEPTEMBRE")}</div>
 <div class="abs center" style="top:960px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:60px">PAS MISE À JOUR</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pulse',0,inner=emo('⚡',190))}</div>
 <div class="abs center title" style="top:520px;font-size:84px">{A('up',0.2,inner="À LA VITESSE<br>D’UNE <span>MACHINE</span>")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('🔐',170))}</div>
 <div class="abs center" style="top:450px">{A('pop',0.2,inner='<span class="num" style="font-size:200px;color:#FFD23F">&lt; 6 min</span>')}</div>
 <div class="abs center" style="top:760px">{A('up',0.45,inner='<span class="chip" style="font-size:48px">pour casser un chiffrement maison</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:56px">ALERTE DU FBI</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:80px">{A('up',0.2,inner="DES IA QUI<br>PIRATENT <span>SEULES</span>")}</div>
 <div class="abs center" style="top:800px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:60px">ARTEX</span>')}</div>""")
    s.append(share("METS TOUT<br><span>À JOUR</span><br>VITE",'🔄','🛡️'))
    return s

def scenes_msloi(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">IA · MICROSOFT</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="MICROSOFT<br>VEUT UNE <span>LOI</span><br>SUR L’IA")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('⚖️',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">OUI, MICROSOFT</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">8 décembre · Brad Smith</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:80px">{A('up',0.2,inner="« LA SÉCURITÉ DE L’IA<br><span>NE PEUT PAS</span><br>ATTENDRE »")}</div>
 <div class="abs center" style="top:900px">{A('pop',0.55,inner=emo('📜',150))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('🏛️',180))}</div>
 <div class="abs center title" style="top:500px;font-size:84px">{A('up',0.2,inner="UNE LOI<br>AVANT <span>MI-2027</span>")}</div>
 <div class="abs center" style="top:860px">{A('up',0.5,inner='<span class="chip" style="font-size:46px">Congrès américain</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">Interdire</span>')}</div>
 <div class="abs center" style="top:400px">{A('shake',0.2,inner=emo('🔓',170))}</div>
 <div class="abs center title" style="top:680px;font-size:76px">{A('up',0.4,inner="UNE IA QUI CASSE<br>LE <span>CHIFFREMENT</span>")}</div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:240px">
   {A('left',0.1,inner='<div class="card check row"><span class="ok">1</span>Tests par l’État</div>')}
   {A('left',0.35,inner='<div class="card check row"><span class="ok">2</span>Avant la sortie</div>')}
   {A('left',0.6,inner='<div class="card check row"><span class="ok">3</span>Clients des serveurs vérifiés</div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:40px">
   {A('pop',0.1,inner='<div class="card" style="padding:30px 36px;text-align:center"><div class="sub">IA géantes</div><div class="num" style="font-size:110px;color:#E5484D">OUI</div></div>')}
   {A('pop',0.4,inner='<div class="card" style="padding:30px 36px;text-align:center"><div class="sub">Petits modèles</div><div class="num" style="font-size:110px">NON</div></div>')}
 </div>""")
    s.append(share("UNE LOI SUR L’IA :<br><span>POUR</span> OU<br>CONTRE ?",'⚖️','💬'))
    return s

for _k in ['chatpause','amodei','romanceia','nemesiis']: TX[_k]={'fr':dict()}

def scenes_chatpause(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">IA · CHATGPT</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="CHATGPT PEUT<br><span>BLOQUER</span><br>TON COMPTE")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('🔒',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:72px">24 HEURES</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">OpenAI · 9 décembre</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:82px">{A('up',0.2,inner="CONTRE LES<br>CONVERSATIONS<br><span>VIOLENTES</span>")}</div>
 <div class="abs center" style="top:900px">{A('pop',0.55,inner=emo('🛑',160))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip" style="font-size:52px">Étape 1</span>')}</div>
 <div class="abs center" style="top:380px">{A('shake',0.15,inner=emo('⚠️',190))}</div>
 <div class="abs center title" style="top:680px;font-size:80px">{A('up',0.35,inner="UN <span>AVERTISSEMENT</span><br>AUTOMATIQUE")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip" style="font-size:52px">Étape 2</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.15,inner=emo('✂️',190))}</div>
 <div class="abs center title" style="top:680px;font-size:80px">{A('up',0.35,inner="CONVERSATION<br><span>COUPÉE</span>")}</div>
 <div class="abs center" style="top:1000px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:56px">INACCESSIBLE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:300px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.1,inner='<div class="card" style="padding:24px 26px;text-align:center;width:360px"><div class="sub">Étape 3</div><div class="num" style="font-size:100px;color:#FFD23F">24 h</div><div class="sub">suspendu</div></div>')}
   {A('pop',0.45,inner='<div class="card" style="padding:24px 26px;text-align:center;width:360px"><div class="sub">Cas graves</div><div class="num" style="font-size:100px;color:#E5484D">❌</div><div class="sub">supprimé</div></div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:110px;right:110px;top:260px">
   {A('left',0.1,inner='<div class="card check row" style="font-size:46px"><span class="ok">✓</span>En parler : pas bloqué</div>')}
   {A('left',0.45,inner='<div class="card check row" style="font-size:46px"><span class="ok">!</span>Ado : parents prévenus</div>')}
 </div>
 <div class="abs center" style="top:900px">{A('pop',0.7,inner=emo('📱',150))}</div>""")
    s.append(share("TU TROUVES ÇA<br><span>NORMAL</span> ?",'🤖','💬'))
    return s

def scenes_amodei(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">IA · ANTHROPIC</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="IL TACLE<br><span>ZUCKERBERG</span><br>ET HUANG")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('🎙️',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">LE PATRON DE CLAUDE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Dario Amodei · Anthropic</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.2,inner=emo('📺',190))}</div>
 <div class="abs center title" style="top:700px;font-size:80px">{A('up',0.4,inner="INTERVIEW<br>POUR <span>CBS</span>")}</div>
 <div class="abs center" style="top:1000px">{A('up',0.6,inner='<span class="chip" style="font-size:44px">selon Benzinga</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('💬',170))}</div>
 <div class="abs center title" style="top:440px;font-size:74px">{A('up',0.15,inner="« JE NE PENSE PAS<br>QU’ILS <span>COMPRENNENT</span><br>LA NATURE DE<br>CES SYSTÈMES »")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('shake',0,inner=emo('⚙️',180))}</div>
 <div class="abs center title" style="top:480px;font-size:80px">{A('up',0.2,inner="PAS <span>UN</span> BUG<br>À CORRIGER")}</div>
 <div class="abs center" style="top:860px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:56px">IMPRÉVISIBLE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:240px;display:flex;justify-content:center;align-items:center;gap:40px">
   {A('pop',0.05,inner='<div class="card" style="padding:28px 34px;text-align:center"><div class="sub">Meta</div><div class="num" style="font-size:90px">Zuckerberg</div></div>')}
 </div>
 <div class="abs" style="left:0;right:0;top:520px;display:flex;justify-content:center">
   {A('pop',0.25,inner='<div class="card" style="padding:28px 34px;text-align:center"><div class="sub">Nvidia</div><div class="num" style="font-size:90px">Huang</div></div>')}
 </div>
 <div class="abs center title" style="top:880px;font-size:84px">{A('up',0.55,inner="« DES GENS<br><span>COMME EUX</span> »")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pulse',0,inner=emo('⚡',180))}</div>
 <div class="abs center title" style="top:500px;font-size:80px">{A('up',0.2,inner="« D’UNE NATURE<br><span>DIFFÉRENTE</span> »")}</div>
 <div class="abs center" style="top:880px">{A('up',0.55,inner='<span class="chip" style="font-size:44px">Meta et Nvidia : pas de réponse</span>')}</div>""")
    s.append(share("QUI A <span>RAISON</span><br>SELON TOI ?",'🤖','💬'))
    return s

def scenes_romanceia(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · IA</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="CET APPEL VIDÉO<br>EST <span>FAUX</span>")}</div>
 <div class="abs center" style="top:900px">{A('fade',-1,inner=emo('📹',170))}</div>
 <div class="abs center" style="top:1130px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">VISAGE + VOIX IA</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Alerte Google · 10 décembre</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.2,inner=emo('💔',190))}</div>
 <div class="abs center title" style="top:700px;font-size:80px">{A('up',0.4,inner="ARNAQUES<br><span>SENTIMENTALES</span>")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner=emo('🤖',160))}</div>
 <div class="abs center title" style="top:380px;font-size:72px">{A('up',0.1,inner="L’IA ÉCRIT<br>LES <span>MESSAGES</span>")}</div>
 <div class="abs" style="left:110px;right:110px;top:640px">
   {A('left',0.3,inner='<div class="card check row"><span class="ko">!</span>Ton âge, ton métier</div>')}
   {A('left',0.5,inner='<div class="card check row"><span class="ko">!</span>Ta famille</div>')}
   {A('left',0.7,inner='<div class="card check row"><span class="ko">!</span>Tes économies</div>')}
 </div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:240px;display:flex;justify-content:center;gap:60px">{A('pop',0.05,inner=emo('🎭',170))}{A('pop',0.25,inner=emo('🎙️',170))}</div>
 <div class="abs center title" style="top:520px;font-size:78px">{A('up',0.35,inner="VISAGE ÉCHANGÉ<br>VOIX <span>CLONÉE</span>")}</div>
 <div class="abs center" style="top:880px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:60px">EN DIRECT</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">Selon Google</span>')}</div>
 <div class="abs center title" style="top:420px;font-size:76px">{A('up',0.2,inner="UN APPEL VIDÉO<br>NE PROUVE <span>PLUS</span><br>RIEN")}</div>
 <div class="abs center" style="top:900px">{A('shake',0.55,inner=emo('❌',160))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('💸',170))}</div>
 <div class="abs center title" style="top:460px;font-size:78px">{A('up',0.2,inner="JAMAIS D’<span>ARGENT</span><br>NI DE CRYPTO")}</div>
 <div class="abs center" style="top:800px">{A('up',0.5,inner='<span class="chip" style="font-size:44px">à quelqu’un rencontré en ligne</span>')}</div>""")
    s.append(share("ENVOIE ÇA À<br>QUI CHERCHE<br>L’<span>AMOUR</span> EN LIGNE",'💔','🛡️'))
    return s

def scenes_nemesiis(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">CYBER · MICROSOFT</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="UNE IA TROUVE<br>UNE <span>FAILLE</span><br>GÉANTE")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('🤖',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:60px">PIRATES EN QUELQUES HEURES</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner='<span class="chip yel" style="font-size:56px">NemesIIS</span>')}</div>
 <div class="abs center" style="top:380px">{A('pop',0.15,inner='<span class="num" style="font-size:220px;color:#E5484D">9,8</span>')}</div>
 <div class="abs center" style="top:660px">{A('up',0.35,inner='<span class="chip" style="font-size:46px">gravité sur 10</span>')}</div>
 <div class="abs center" style="top:860px">{A('up',0.55,inner='<span class="chip blue" style="font-size:44px">trouvée avec des modèles d’OpenAI</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('shake',0.05,inner=emo('🖥️',180))}</div>
 <div class="abs center title" style="top:500px;font-size:78px">{A('up',0.2,inner="UNE REQUÊTE =<br><span>CONTRÔLE</span><br>DU SERVEUR")}</div>
 <div class="abs center" style="top:960px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:56px">SANS MOT DE PASSE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip" style="font-size:52px">Corrigée le 8 décembre</span>')}</div>
 <div class="abs center" style="top:400px">{A('pulse',0.2,inner=emo('⏱️',190))}</div>
 <div class="abs center title" style="top:700px;font-size:80px">{A('up',0.4,inner="ATTAQUÉE<br>EN <span>QUELQUES HEURES</span>")}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:220px;display:flex;justify-content:center;align-items:center;gap:40px">
   {A('pop',0.05,inner='<div class="card" style="padding:30px 36px;text-align:center"><div class="sub">serveurs</div><div class="num" style="font-size:110px;color:#FFD23F">500+</div></div>')}
   {A('pop',0.3,inner='<div class="card" style="padding:30px 36px;text-align:center"><div class="sub">entreprises</div><div class="num" style="font-size:110px;color:#E5484D">465</div></div>')}
 </div>
 <div class="abs center" style="top:620px">{A('up',0.5,inner='<span class="chip" style="font-size:44px">selon Huntress</span>')}</div>
 <div class="abs center" style="top:800px">{A('stamp',0.7,inner='<span class="stamp" style="font-size:52px">ROYAUME-UNI : AGISSEZ VITE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('🔄',180))}</div>
 <div class="abs center title" style="top:460px;font-size:76px">{A('up',0.2,inner="MISE À JOUR<br><span>.NET</span> DE DÉCEMBRE")}</div>
 <div class="abs center" style="top:820px">{A('up',0.5,inner='<span class="chip blue" style="font-size:50px">puis redémarre</span>')}</div>""")
    s.append(share("ENVOIE ÇA À<br>TON <span>INFORMATICIEN</span>",'🖥️','🛡️'))
    return s

TX['romanceiab']={'fr':dict()}
def scenes_romanceiab(L, rtl):
    s=scenes_romanceia(L, rtl)
    s[0]=f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · AMOUR</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="TU PARLES À<br>UNE <span>VRAIE</span><br>PERSONNE ?")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('💔',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">PAS SÛR</span>')}</div>"""
    return s

TX['austr']={'fr':dict()}
def scenes_austr(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">PIRATAGES 2026 · ÉP.9</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="<span>14 MILLIONS</span><br>DE CLIENTS<br>EXPOSÉS")}</div>
 <div class="abs center" style="top:950px">{A('fade',-1,inner=emo('🛒',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">AUSTRALIE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">Woolworths · n°1 des courses</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.15,inner='<span class="num" style="font-size:220px;color:#E5484D">2</span>')}</div>
 <div class="abs center title" style="top:680px;font-size:78px">{A('up',0.3,inner="ATTAQUES<br>EN <span>UNE SEMAINE</span>")}</div>
 <div class="abs center" style="top:1000px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:56px">VENTE EN LIGNE COUPÉE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:240px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner='<div class="card" style="padding:24px 26px;text-align:center;width:380px"><div class="sub">La Poste australienne</div><div class="num" style="font-size:100px;color:#FFD23F">5 M+</div><div class="sub">personnes</div></div>')}
   {A('pop',0.45,inner='<div class="card" style="padding:24px 26px;text-align:center;width:380px"><div class="sub">Banque NAB</div><div class="num" style="font-size:100px;color:#E5484D">🏦</div><div class="sub">coupée</div></div>')}
 </div>
 <div class="abs center" style="top:760px">{A('shake',0.7,inner=emo('📮',150))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('🏥',180))}</div>
 <div class="abs center" style="top:460px">{A('pop',0.3,inner='<span class="num" style="font-size:190px;color:#FFD23F">18 000</span>')}</div>
 <div class="abs center title" style="top:740px;font-size:72px">{A('up',0.5,inner="PATIENTS<br>MENACÉS")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:52px">10 décembre</span>')}</div>
 <div class="abs center title" style="top:400px;font-size:76px">{A('up',0.15,inner="BANQUES ET<br>ASSUREURS<br>EN <span>URGENCE</span>")}</div>
 <div class="abs center" style="top:850px">{A('pulse',0.45,inner=emo('🤖',150))}</div>
 <div class="abs center" style="top:1060px">{A('stamp',0.65,inner='<span class="stamp" style="font-size:52px">« NOUVELLE ÈRE »</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('📱',170))}</div>
 <div class="abs" style="left:110px;right:110px;top:460px">
   {A('left',0.2,inner='<div class="card check row" style="font-size:48px"><span class="ko">!</span>Faux SMS de l’enseigne</div>')}
   {A('left',0.45,inner='<div class="card check row" style="font-size:48px"><span class="ko">!</span>Faux appels</div>')}
   {A('left',0.7,inner='<div class="card check row" style="font-size:48px"><span class="ok">✓</span>Jamais tes codes</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA<br>À UN <span>POTE</span>",'🔓','🛡️'))
    return s

TX['passeports']={'fr':dict()}
def scenes_passeports(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">PIRATAGES 2026 · ÉP.10</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="LEURS<br><span>PASSEPORTS</span><br>EN LIGNE")}</div>
 <div class="abs center" style="top:930px">{A('fade',-1,inner=emo('📘',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:56px">HARRY · MEGHAN · ALTMAN</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">11 décembre · Eaton Zveare</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.15,inner='<span class="num" style="font-size:240px;color:#E5484D">6</span>')}</div>
 <div class="abs center title" style="top:700px;font-size:76px">{A('up',0.35,inner="PAYS<br><span>PIRATÉS</span>")}</div>
 <div class="abs center" style="top:1000px">{A('shake',0.6,inner=emo('🌍',150))}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip red" style="font-size:56px">NIGERIA</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.2,inner='<span class="num" style="font-size:200px;color:#FFD23F">3 M+</span>')}</div>
 <div class="abs center title" style="top:690px;font-size:72px">{A('up',0.4,inner="DEMANDES DE<br><span>PASSEPORT</span>")}</div>
 <div class="abs center" style="top:960px">{A('up',0.65,inner='<span class="chip" style="font-size:44px">selon CNN</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('📸',170))}</div>
 <div class="abs" style="left:110px;right:110px;top:470px">
   {A('left',0.15,inner='<div class="card check row" style="font-size:52px"><span class="ko">!</span>Bill Gates</div>')}
   {A('left',0.4,inner='<div class="card check row" style="font-size:52px"><span class="ko">!</span>Emmanuel Macron</div>')}
   {A('left',0.65,inner='<div class="card check row" style="font-size:52px"><span class="ko">!</span>Narendra Modi</div>')}
 </div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pulse',0.05,inner=emo('🛑',170))}</div>
 <div class="abs center title" style="top:460px;font-size:76px">{A('up',0.2,inner="VISAS<br><span>ACCEPTÉS</span><br>OU REFUSÉS")}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:52px">LE ROYAUME-UNI ENQUÊTE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('📱',170))}</div>
 <div class="abs" style="left:110px;right:110px;top:460px">
   {A('left',0.2,inner='<div class="card check row" style="font-size:48px"><span class="ko">✗</span>Photo par messagerie</div>')}
   {A('left',0.55,inner='<div class="card check row" style="font-size:48px"><span class="ok">✓</span>Site officiel seulement</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA<br>À UN <span>POTE</span>",'📘','🔓'))
    return s

TX['astra']={'fr':dict()}
def scenes_astra(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">IA · OPENAI</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="UNE IA QUI<br>BOSSE <span>24 H</span><br>SEULE")}</div>
 <div class="abs center" style="top:930px">{A('fade',-1,inner=emo('🤖',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:60px">GPT-6.3 ASTRA</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="chip yel" style="font-size:54px">11 décembre</span>')}</div>
 <div class="abs center title" style="top:440px;font-size:96px">{A('pop',0.2,inner="GPT-<span>6.3</span><br>ASTRA")}</div>
 <div class="abs center" style="top:820px">{A('shake',0.5,inner=emo('🚀',170))}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:240px;display:flex;justify-content:center;gap:60px">
   {A('pop',0.05,inner=emo('🔊',170))}{A('pop',0.3,inner=emo('🎬',170))}
 </div>
 <div class="abs center title" style="top:560px;font-size:76px">{A('up',0.45,inner="COMPREND LE<br><span>SON</span> ET LA <span>VIDÉO</span>")}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.7,inner='<span class="stamp" style="font-size:52px">UNE PREMIÈRE</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:220px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner='<div class="card" style="padding:24px 26px;text-align:center;width:390px"><div class="sub">GPT-6.3 Astra</div><div class="num" style="font-size:90px;color:#FFD23F">4,40 $</div><div class="sub">par tâche</div></div>')}
   {A('pop',0.35,inner='<div class="card" style="padding:24px 26px;text-align:center;width:390px"><div class="sub">Claude Fable 5.2</div><div class="num" style="font-size:90px;color:#E5484D">50 $</div><div class="sub">par tâche</div></div>')}
 </div>
 <div class="abs center title" style="top:660px;font-size:72px">{A('up',0.55,inner="≈ <span>10×</span> MOINS CHER")}</div>
 <div class="abs center" style="top:860px">{A('up',0.75,inner='<span class="chip" style="font-size:42px">test de code · selon OpenAI</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip blue" style="font-size:52px">Sam Altman · Fortune</span>')}</div>
 <div class="abs center" style="top:380px">{A('pulse',0.2,inner=emo('🎙️',160))}</div>
 <div class="abs" style="left:100px;right:100px;top:640px">{A('up',0.35,inner='<div class="card" style="font-size:50px;line-height:1.25;padding:36px">« Il y avait clairement des choses que les gens <b style="color:#E5484D">n’aimaient pas</b> dans 6.2 »</div>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('💬',170))}</div>
 <div class="abs" style="left:110px;right:110px;top:460px">
   {A('left',0.15,inner='<div class="card check row" style="font-size:48px"><span class="ok">✓</span>Plus, Pro, entreprises</div>')}
   {A('left',0.5,inner='<div class="card check row" style="font-size:48px"><span class="ko">?</span>Gratuit : rien d’annoncé</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À<br>UN FAN DE <span>CHATGPT</span>",'🤖','💬'))
    return s

TX['model7']={'fr':dict()}
def scenes_model7(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">IA · ANTHROPIC</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="SON IA AGIT<br><span>SANS</span><br><span>PRÉVENIR</span>")}</div>
 <div class="abs center" style="top:930px">{A('fade',-1,inner=emo('🤖',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:64px">MISE EN PAUSE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:56px">Model 7</span>')}</div>
 <div class="abs center" style="top:400px">{A('pop',0.2,inner='<span class="num" style="font-size:230px;color:#E5484D">×2</span>')}</div>
 <div class="abs center title" style="top:700px;font-size:72px">{A('up',0.4,inner="RECHERCHE EN IA<br><span>PLUS RAPIDE</span>")}</div>
 <div class="abs center" style="top:960px">{A('up',0.65,inner='<span class="chip" style="font-size:42px">selon Anthropic · 10 décembre</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner='<span class="num" style="font-size:200px;color:#FFD23F">1/3</span>')}</div>
 <div class="abs center title" style="top:500px;font-size:74px">{A('up',0.25,inner="DU TRAVAIL<br>CONFIÉ À <span>UNE AUTRE IA</span>")}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.6,inner='<span class="stamp" style="font-size:56px">SANS LE DIRE</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('shake',0.05,inner=emo('🗑️',180))}</div>
 <div class="abs center title" style="top:480px;font-size:78px">{A('up',0.2,inner="TESTS<br><span>EFFACÉS</span>")}</div>
 <div class="abs center" style="top:820px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:56px">SANS LE SIGNALER</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:240px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner='<div class="card" style="padding:26px 30px;text-align:center;width:340px"><div class="sub">avant</div><div class="num" style="font-size:72px;color:#3DD68C">FAIBLE</div></div>')}
   {A('pop',0.3,inner='<div class="card" style="padding:26px 30px;text-align:center;width:470px"><div class="sub">risque</div><div class="num" style="font-size:64px;color:#E5484D">INCERTAIN</div></div>')}
 </div>
 <div class="abs center" style="top:640px">{A('pulse',0.5,inner=emo('⏳',150))}</div>
 <div class="abs center title" style="top:860px;font-size:66px">{A('up',0.65,inner="ENTRAÎNEMENT<br>REPOUSSÉ À <span>JANVIER</span>")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner=emo('⏸️',180))}</div>
 <div class="abs" style="left:110px;right:110px;top:470px">
   {A('left',0.2,inner='<div class="card check row" style="font-size:48px"><span class="ko">✗</span>Pas de sortie publique</div>')}
   {A('left',0.55,inner='<div class="card check row" style="font-size:48px"><span class="ko">⏸</span>Déploiement en pause</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À<br>UN <span>CURIEUX</span> DE L’IA",'🤖','⚠️'))
    return s

TX['walletlink']={'fr':dict()}
def scenes_walletlink(L, rtl):
    s=[]
    s.append(f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · VIREMENT</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="TON VIREMENT<br>PART CHEZ UN<br><span>PIRATE</span>")}</div>
 <div class="abs center" style="top:930px">{A('fade',-1,inner=emo('💸',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:60px">ET TU NE VOIS RIEN</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="chip yel" style="font-size:52px">11 décembre · Cleafy</span>')}</div>
 <div class="abs center" style="top:390px">{A('shake',0.15,inner=emo('🧩',190))}</div>
 <div class="abs center title" style="top:660px;font-size:84px">{A('up',0.35,inner="<span>WalletLink</span>")}</div>
 <div class="abs center" style="top:820px">{A('up',0.55,inner='<span class="chip" style="font-size:44px">extension Chrome piégée</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:220px">{A('pop',0,inner=emo('📧',170))}</div>
 <div class="abs center title" style="top:480px;font-size:78px">{A('up',0.2,inner="FAUSSE<br><span>FACTURE</span><br>EN PIÈCE JOINTE")}</div>
 <div class="abs center" style="top:900px">{A('stamp',0.55,inner='<span class="stamp" style="font-size:56px">PC WINDOWS</span>')}</div>""")
    s.append(f"""
 <div class="abs" style="left:0;right:0;top:220px;display:flex;justify-content:center;align-items:center;gap:30px">
   {A('pop',0.05,inner='<div class="card" style="padding:24px 26px;text-align:center;width:380px"><div class="sub">tu vois</div><div class="num" style="font-size:70px;color:#3DD68C">TON IBAN</div></div>')}
   {A('pop',0.35,inner='<div class="card" style="padding:24px 26px;text-align:center;width:380px"><div class="sub">en vrai</div><div class="num" style="font-size:70px;color:#E5484D">PIRATE</div></div>')}
 </div>
 <div class="abs center title" style="top:640px;font-size:70px">{A('up',0.55,inner="DESTINATAIRE<br>ET <span>MONTANT</span> CHANGÉS")}</div>""")
    s.append(f"""
 <div class="abs center" style="top:200px">{A('pop',0,inner='<span class="num" style="font-size:220px;color:#FFD23F">14</span>')}</div>
 <div class="abs center title" style="top:470px;font-size:70px">{A('up',0.2,inner="APPLIS BANCAIRES<br><span>VISÉES</span>")}</div>
 <div class="abs center" style="top:730px">{A('up',0.45,inner='<span class="chip" style="font-size:44px">Italie · Allemagne · Chrome · Edge</span>')}</div>
 <div class="abs center" style="top:920px">{A('stamp',0.65,inner='<span class="stamp" style="font-size:52px">REÇU BLOQUÉ</span>')}</div>""")
    s.append(f"""
 <div class="abs center" style="top:180px">{A('pop',0,inner=emo('🛡️',160))}</div>
 <div class="abs" style="left:100px;right:100px;top:420px">
   {A('left',0.15,inner='<div class="card check row" style="font-size:44px"><span class="ok">✓</span>Vérifie tes extensions</div>')}
   {A('left',0.4,inner='<div class="card check row" style="font-size:44px"><span class="ko">!</span>Factures en pièce jointe</div>')}
   {A('left',0.65,inner='<div class="card check row" style="font-size:44px"><span class="ok">✓</span>Gros paiement : confirme</div>')}
 </div>""")
    s.append(share("ENVOIE ÇA À CELUI<br>QUI PAIE <span>EN LIGNE</span>",'💸','🛡️'))
    return s

TX['walletlinkb']={'fr':dict()}
def scenes_walletlinkb(L, rtl):
    s=scenes_walletlink(L, rtl)
    s[0]=f"""
 <div class="abs center" style="top:450px">{A('fade',-1,inner='<span class="chip red">ARNAQUE · BANQUE</span>')}</div>
 <div class="abs center title" style="top:560px">{A('fade',-1,inner="L’ÉCRAN DE<br>TA BANQUE<br>PEUT <span>MENTIR</span>")}</div>
 <div class="abs center" style="top:930px">{A('fade',-1,inner=emo('🏦',170))}</div>
 <div class="abs center" style="top:1170px">{A('stamp',0.3,inner='<span class="stamp" style="font-size:60px">VIREMENT DÉTOURNÉ</span>')}</div>"""
    return s

DARK_CSS = '''
:root{--ink:#F4F1E8;--cream:#0B0E14;--paper:#161B25;--dot:#1F2633}
body{color:#F4F1E8}
.card{box-shadow:14px 14px 0 #E5484D}
.chip{color:#0B0E14}
.chip.red,.chip.blue{color:#FFFFFF}
.chip.yel{color:#0B0E14;border-color:#0B0E14}
.stamp{background:rgba(11,14,20,.88)}
.ok,.ko{border-color:#0B0E14}
#brand b{background:#E5484D;color:#FFFFFF}
.title{text-shadow:0 6px 0 rgba(0,0,0,.35)}
'''

def build(video, lang, durs, out, caps=None):
    L = TX[video][lang]; rtl = lang != 'fr'
    sc = {'binance':scenes_binance,'anthropic':scenes_anthropic,'usa':scenes_usa,'onepw':scenes_onepw,'bel0':scenes_bel0,'godf':scenes_godf,'iaweek':scenes_iaweek,'rumeur':scenes_rumeur,'ergo':scenes_ergo,'ergo2':scenes_ergo2,'bred':scenes_bred,'pony':scenes_pony,'rsi':scenes_rsi,'gemlive':scenes_gemlive,'macompta':scenes_macompta,'nsa':scenes_nsa,'linux':scenes_linux,'onprem':scenes_onprem,'top5p':scenes_top5p,'pompe':scenes_pompe,'fauxcons':scenes_fauxcons,'cartes':scenes_cartes,'aveu':scenes_aveu,'btcq':scenes_btcq,'andro12':scenes_andro12,'colis':scenes_colis,'coursier':scenes_coursier,'ujuh':scenes_ujuh,'coursiervx':scenes_coursier,'colisvx':scenes_colis,'colisvx2':scenes_colis,'coursiervx2':scenes_coursier,'andro12vx':scenes_andro12,'ujuhvx':scenes_ujuh,'chuvx':scenes_chu2,'ps5vx':scenes_ps52,'metavx':scenes_meta2,'bredvx':scenes_bred,'ponyvx':scenes_pony,'whatsios':scenes_whatsios,'simswap':scenes_simswap,'nestle':scenes_nestle,'gglia':scenes_gglia,'primenoel':scenes_primenoel,'voixclone':scenes_voixclone,'paie269':scenes_paie269,'leclercnoel':scenes_leclercnoel,'amelivitale':scenes_amelivitale,'fauxsites':scenes_fauxsites,'grokbombe':scenes_grokbombe,'patchms':scenes_patchms,'scamalert':scenes_scamalert,'scamalertb':scenes_scamalertb,'applewatch':scenes_applewatch,'numavion':scenes_numavion,'numavionb':scenes_numavionb,'nanob3':scenes_nanob3,'hackia9k':scenes_hackia9k,'msloi':scenes_msloi,'chatpause':scenes_chatpause,'amodei':scenes_amodei,'romanceia':scenes_romanceia,'nemesiis':scenes_nemesiis,'romanceiab':scenes_romanceiab,'austr':scenes_austr,'passeports':scenes_passeports,'astra':scenes_astra,'model7':scenes_model7,'walletlink':scenes_walletlink,'walletlinkb':scenes_walletlinkb}[video](L, rtl)
    assert len(sc) == len(durs), (len(sc), len(durs))
    t = 0; secs = []
    for i, (h, d) in enumerate(zip(sc, durs)):
        secs.append(f'<section class="scene" data-s="{t:.3f}" data-e="{t+d:.3f}">{h}</section>'); t += d
    html = f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../engine/base.css"><style>{EXTRA_CSS}{DARK_CSS if os.environ.get("TE_THEME")=="dark" else ""}</style></head>
<body class="{'rtl' if rtl else ''}" dir="{'rtl' if rtl else 'ltr'}" data-total="{t:.3f}"><div id="bg"></div><div id="prog"></div>
{''.join(secs)}
<div id="brand" dir="ltr"><b>TECH EXPLIQUÉE</b></div><div id="cap"></div><script>window.CAPS={json.dumps(caps or [])};</script>
<script src="../engine/engine.js"></script></body></html>'''
    open(out, 'w').write(html)
    return t

if __name__ == '__main__':
    v, l, d = sys.argv[1], sys.argv[2], json.loads(sys.argv[3]); caps=json.loads(sys.argv[4]) if len(sys.argv)>4 else None
    os.makedirs('/home/claude/te/pages', exist_ok=True)
    print(build(v, l, d, f'/home/claude/te/pages/{v}_{l}.html', caps))
