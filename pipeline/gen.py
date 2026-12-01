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

EXTRA_CSS = '''
.alarm{background:rgba(229,72,77,0);transition:none;pointer-events:none}
.alarm.on{background:rgba(229,72,77,.28);outline:10px solid #E5484D}
.dots{display:inline-grid;grid-template-columns:repeat(10,44px);gap:12px}
.dots i{width:44px;height:44px;border-radius:50%;background:#FBF9F3;border:5px solid #1B1B1B;display:block}
.dots i.on{background:#2F4FE0}
'''

def build(video, lang, durs, out):
    L = TX[video][lang]; rtl = lang != 'fr'
    sc = {'binance':scenes_binance,'anthropic':scenes_anthropic,'usa':scenes_usa}[video](L, rtl)
    assert len(sc) == len(durs), (len(sc), len(durs))
    t = 0; secs = []
    for i, (h, d) in enumerate(zip(sc, durs)):
        secs.append(f'<section class="scene" data-s="{t:.3f}" data-e="{t+d:.3f}">{h}</section>'); t += d
    html = f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../engine/base.css"><style>{EXTRA_CSS}</style></head>
<body class="{'rtl' if rtl else ''}" dir="{'rtl' if rtl else 'ltr'}" data-total="{t:.3f}"><div id="bg"></div><div id="prog"></div>
{''.join(secs)}
<div id="brand" dir="ltr"><b>TECH EXPLIQUÉE</b></div>
<script src="../engine/engine.js"></script></body></html>'''
    open(out, 'w').write(html)
    return t

if __name__ == '__main__':
    v, l, d = sys.argv[1], sys.argv[2], json.loads(sys.argv[3])
    os.makedirs('/home/claude/te/pages', exist_ok=True)
    print(build(v, l, d, f'/home/claude/te/pages/{v}_{l}.html'))
