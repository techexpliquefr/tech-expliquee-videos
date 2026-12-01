import sys, subprocess
sys.path.insert(0, '/home/claude/te')
from gen import BRIEF, gauge
C = {
 'binance': {
  'fr': ('ARNAQUE · CRYPTO', 'UN ENTRETIEN<br>À <span>6 MILLIARDS&nbsp;$</span>', 'PIÈGE'),
  'ar': ('احتيال · كريبتو', 'مقابلة عمل<br>بـ<span>6 مليارات $</span>', 'فخّ'),
  'darija': ('نصبة · كريبتو', 'أونترفيو<br>بـ<span>6 دلمليار $</span>', 'فخ'),
 },
 'anthropic': {
  'fr': ('IA · ACTU', 'IL FREINE<br><span>SA PROPRE&nbsp;IA</span>&nbsp;?!', 'STOP'),
  'ar': ('ذكاء اصطناعي · أخبار', 'يفرمل<br><span>ذكاءه الخاص</span>؟!', 'توقّف'),
  'darija': ('الذكاء الاصطناعي · أخبار', 'فرّن<br><span>الذكاء ديالو</span>؟!', 'حبس'),
 }}
for v, langs in C.items():
    for l, (chip, title, stamp) in langs.items():
        rtl = l != 'fr'
        art = BRIEF.replace('width="300" height="260"', 'width="420" height="364"') if v == 'binance' else gauge().replace('class="a" data-a="needle"', 'style="transform:rotate(-70deg);transform-origin:300px 300px"').replace('width="600" height="360"', 'width="640" height="384"')
        html = f'''<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="../engine/base.css"></head>
<body class="{'rtl' if rtl else ''}" dir="{'rtl' if rtl else 'ltr'}"><div id="bg"></div>
<div id="brand" dir="ltr" style="top:90px;font-size:44px"><b>TECH EXPLIQUÉE</b></div>
<div class="abs center" style="top:250px"><span class="chip {'red' if v=='binance' else 'blue'}" style="font-size:56px">{chip}</span></div>
<div class="abs center title" style="top:420px;font-size:{118 if not rtl else 130}px">{title}</div>
<div class="abs center" style="top:{760 if not rtl else 820}px"><span style="display:inline-block;font-family:D;font-weight:900;font-size:{150 if v=='binance' else 118}px;letter-spacing:4px;padding:10px 56px;border:12px solid #1B1B1B;border-radius:28px;box-shadow:16px 16px 0 #1B1B1B;background:{'#F0B90B' if v=='binance' else '#FBF9F3'};color:#1B1B1B;transform:rotate(-3deg)">{'BINANCE' if v=='binance' else 'ANTHROPIC'}</span></div>
<div class="abs center" style="top:{1090 if v=='binance' else 1110}px">{art}</div>
<div class="abs center" style="top:1520px"><span class="stamp" style="transform:rotate(-8deg);display:inline-block;font-size:130px">{stamp}</span></div>
</body></html>'''
        p = f'/home/claude/te/pages/cover_{v}_{l}.html'
        open(p, 'w').write(html)
        subprocess.run(['timeout', '60', 'google-chrome', '--headless=new', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files',
                        '--window-size=1080,1920', f'--screenshot=/home/claude/te/out/couverture-{v}-{l}.png', 'file://' + p], stderr=subprocess.DEVNULL)
from PIL import Image
out = Image.new('RGB', (270 * 6, 480), 'white'); i = 0
for v in C:
    for l in C[v]:
        out.paste(Image.open(f'/home/claude/te/out/couverture-{v}-{l}.png').resize((270, 480)), (i * 270, 0)); i += 1
out.save('/home/claude/te/prev/covers.png')
