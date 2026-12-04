import json,sys
sys.path.insert(0,'/home/claude/te');sys.path.insert(0,'.')
from caps import plan
from capsrc import cap
exec(open('rsa_script.py').read())
LR=json.load(open('lr.json'))
out={}
for n,ps in CH:
    if n not in LR: continue
    paras=[p for p,_ in ps]; d=LR[n]['dur']; g=LR[n]['gaps']
    if 'force' in LR[n]: g=LR[n]['force']
    durs,_=plan(paras,d,g)
    # boundaries = cumulative midpoints
    b=[];t=0
    for x in durs[:-1]: t+=x; b.append(round(t,2))
    out[n]=b
    _,caps=plan([cap(p) for p in paras],d,[[round(x-0.2,2),0.4] for x in b] if False else g)
print(json.dumps(out))
