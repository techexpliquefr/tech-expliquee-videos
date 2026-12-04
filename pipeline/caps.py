import json,sys,re
def plan(paras,dur,gaps):
    w=[len(p) for p in paras];tot=sum(w);cum=0;used=set();B=[]
    if len(gaps)==len(paras)-1: B=[tuple(x) for x in gaps]
    for i in ([] if B else range(len(paras)-1)):
        cum+=w[i];exp=cum/tot*dur
        c=[(abs((s+d/2)-exp)-1.5*d,j) for j,(s,d) in enumerate(gaps) if j not in used and abs((s+d/2)-exp)<4]
        j=min(c)[1];used.add(j);B.append(tuple(gaps[j]))
    B.sort()

    starts=[0.0]+[s+d for s,d in B]; ends=[s for s,d in B]+[dur]
    sc=[0.0]+[round(s+d/2,3) for s,d in B]+[round(dur+0.7,3)]
    durs=[round(sc[i+1]-sc[i],3) for i in range(len(paras))]
    caps=[]
    for p,a,b in zip(paras,starts,ends):
        words=p.split();chunks=[];cur=[]
        for x in words:
            if cur and (len(' '.join(cur+[x]))>18): chunks.append(' '.join(cur));cur=[]
            cur.append(x)
        if cur: chunks.append(' '.join(cur))
        L=sum(len(c) for c in chunks);t=a
        for c in chunks:
            d=(b-a)*len(c)/L;caps.append([round(t,3),round(t+d,3),c.upper()]);t+=d
    return durs,caps
if __name__=='__main__':
    k=sys.argv[1];E=json.load(open('ep.json'));G=json.load(open('gaps_ep.json'))
    d,c=plan(E[k],G[k]['dur'],G[k]['gaps']);print(json.dumps(d));json.dump(c,open(f'prev/{k}.caps.json','w'));json.dump(d,open(f'prev/{k}.dur.json','w'))
