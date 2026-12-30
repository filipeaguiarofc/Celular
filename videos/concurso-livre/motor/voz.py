import json,re,sys,soundfile as sf,os
from kok import *
R=json.load(open('roteiro.json')); os.makedirs('voz',exist_ok=True)
FIX=json.load(open('fix.json')) if os.path.exists('fix.json') else {}
def fx(p):
    for a,b in FIX.items(): p=p.replace(a,b)
    return p
out=[];t=0.35
for L in R:
    parts=re.findall(r'\{[^}]*\}\S*|\S+',L['t']); disp=[];spk=[]
    for w in parts:
        m=re.match(r'\{(.*)\|(.*)\}(\S*)',w)
        if m: disp.append(m[1]);spk.append(m[2])
        else: disp.append(w);spk.append(w)
    # vírgula depois de pausa mantém prosódia; fonema por frase
    p=fx(ph(' '.join(spk))); pw=p.split(' ')
    sw=' '.join(spk).split(' ')
    if len(pw)!=len(sw): print('!! contagem',L['id'],len(pw),len(sw),p)
    o,_=None,None
    ids=[tok[c] for c in p if c in tok]
    r=S.run(None,{'tokens':np.array([[0]+ids+[0]],np.int64),'style':VO[V[L['v']]][len(ids)],'speed':np.array([L['s']],np.float32)})
    x=np.asarray(r[0]).ravel(); d=np.asarray(r[1]).ravel(); 
    c=np.concatenate([[0],np.cumsum(d)])/d.sum()*len(x)/24000
    # tempo de cada palavra
    k=1;tw=[];st=k
    for ch in p:
        if ch not in tok: continue
        if ch==' ': tw.append((c[st],c[k])); st=k+1
        k+=1
    tw.append((c[st],c[k]))
    # corta silencio
    e=np.abs(x)>0.012; i0=max(0,np.argmax(e)-600); i1=min(len(x),len(x)-np.argmax(e[::-1])+1800); x=x[i0:i1]; off=i0/24000
    words=[];j=0
    for dw,s in zip(disp,spk):
        n=len(s.split(' ')); a=tw[min(j,len(tw)-1)][0]; b=tw[min(j+n-1,len(tw)-1)][1]; j+=n
        words.append([dw,round(t+max(0,a-off),3),round(t+max(0,b-off),3)])
    f=f"voz/{L['id']}.wav"; sf.write(f,x,24000)
    fr=800; env=[float(np.sqrt(np.mean(x[i:i+fr]**2))) for i in range(0,len(x),fr)]; mx=max(env)
    out.append(dict(id=L['id'],v=L['v'],t0=round(t,3),t1=round(t+len(x)/24000,3),words=words,env=[round(q/mx,2) for q in env],ph=p))
    t+=len(x)/24000+L['gap']
json.dump(dict(lines=out,dur=round(t,3)),open('tempo.json','w'),ensure_ascii=False,indent=0)
for o in out: print(o['id'],o['t0'],o['t1'],o['ph'])
print('dur',t)
