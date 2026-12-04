import json,sys,os,re
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/te/long')
PFX=os.environ.get('PFX','rsa'); exec(open(f'/home/claude/te/long/{PFX}_script.py').read())
CHL=CHL if 'CHL' in dir() else {'intro':'','ch1':'1 · COMMENT MARCHE RSA','ch2':'2 · LA MENACE QUANTIQUE','ch3':'3 · CE QUE L’IA A TROUVÉ','ch4':'4 · LE VRAI DANGER','ch5':'5 · LA PARADE','ch6':'6 · POURQUOI PAS ENCORE','outro':'EN RÉSUMÉ'}
GAP=0.0
def nrev(s):
    k=s['k']
    return {'bul':len(s.get('items',[])),'flow':len(s.get('items',[])),'vs':2,'vs2':2,'math':1,'stamp':1}.get(k,0)
mode=sys.argv[1]  # 'preview' or 'full'
out='/home/claude/te/long/frames'; os.makedirs(out,exist_ok=True)
events=[]  # (t, slide, rv, op, cap, chap)
T=0.0
timing={}
for name,ps in CH:
    if mode!='preview' and not os.path.exists(f'/home/claude/te/prev/{PFX}_{name}_fr.dur.json'): continue
    if mode=='preview':
        durs=[6.0]*len(ps); caps=[]
    else:
        durs=json.load(open(f'/home/claude/te/prev/{PFX}_{name}_fr.dur.json')); caps=json.load(open(f'/home/claude/te/prev/{PFX}_{name}_fr.caps.json'))
    t=T
    for (p,s),d in zip(ps,durs):
        n=nrev(s)
        ev=[(t,0,0.0)]+[(t+0.06,0,0.5),(t+0.12,0,1.0)]
        ev[-1]=(t+0.12,1 if n else 0,1.0) if n else ev[-1]
        for i in range(1 if n else 0,n): ev.append((t+d*(0.08+0.62*i/n),i+1,1.0))
        for (et,rv,op) in ev: events.append([et,s,rv,op,name])
        t+=d
    timing[name]=(T,t)
    for c in caps: events.append([T+c[0],None,'cap',c[2],name]); events.append([T+c[1],None,'cap','',name])
    T=t+GAP
total=T-GAP
events.sort(key=lambda e:e[0])
# walk events building states
states=[];cur={'s':None,'rv':0,'op':1.0,'cap':'','chap':''}
for e in events:
    t=e[0]
    if e[2]=='cap': cur['cap']=e[3]
    else: cur['s'],cur['rv'],cur['op'],cur['chap']=e[1],e[2],e[3],CHL[e[4]]
    if states and abs(states[-1][0]-t)<1e-6: states[-1]=(t,dict(cur))
    else: states.append((t,dict(cur)))
lst=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('file:///home/claude/te/long/slides.html');pg.wait_for_timeout(500)
    for i,(t,st) in enumerate(states):
        if st['s'] is None: continue
        nxt=states[i+1][0] if i+1<len(states) else total
        d=max(nxt-t,1/30)
        pg.evaluate('([s,rv,op,cap,chap,prog])=>show(s,rv,op,cap,chap,prog)',[st['s'],st['rv'],st['op'],st['cap'],st['chap'],t/total])
        f=f'{out}/f{i:05d}.jpg';pg.screenshot(path=f,type='jpeg',quality=90)
        lst.append((f,d))
        if mode=='preview' and len(lst)>400: break
    b.close()
with open(f'{out}/list.txt','w') as fh:
    for f,d in lst: fh.write(f"file '{f}'\nduration {d:.4f}\n")
    fh.write(f"file '{lst[-1][0]}'\n")
json.dump({'total':total,'timing':timing},open(f'{out}/meta.json','w'))
print(len(lst),'images',round(total,2),'s')
