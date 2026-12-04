import json,sys,os
PFX=os.environ.get('PFX','rsa')
sys.path.insert(0,'/home/claude/te');sys.path.insert(0,'.')
from caps import plan
from capsrc import cap
exec(open(f'{PFX}_script.py').read())
LR=json.load(open('lr.json' if PFX=='rsa' else f'lr_{PFX}.json')); AL=json.load(open('al.json' if PFX=='rsa' else f'al_{PFX}.json'))
for n,ps in CH:
    if n not in LR or n not in AL: continue
    starts=AL[n][1:]; gaps=LR[n]['gaps']; B=[]
    for t in starts:
        best=min(gaps,key=lambda g:abs(g[0]+g[1]-t))
        if abs(best[0]+best[1]-t)>1.0: print('WARN',n,t,best)
        B.append(best)
    paras=[p for p,_ in ps]
    durs,caps=plan([cap(p) for p in paras],LR[n]['dur'],B)
    json.dump(durs,open(f'/home/claude/te/prev/{PFX}_{n}_fr.dur.json','w'));json.dump(caps,open(f'/home/claude/te/prev/{PFX}_{n}_fr.caps.json','w'))
    print(n,[round(x,1) for x in durs])
