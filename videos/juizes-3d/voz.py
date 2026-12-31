# Vozes em português e tempo de cada palavra: python voz.py <pasta do episódio> <pasta dos modelos>
import sys, os, re, json, hashlib, asyncio, subprocess, difflib, unicodedata, warnings, numpy as np, soundfile as sf, scipy.signal as sg; warnings.filterwarnings('ignore')
EP,MOD=os.path.abspath(sys.argv[1]),os.path.abspath(sys.argv[2]); SR=24000; R=json.load(open(f'{EP}/roteiro.json')); os.makedirs(f'{EP}/voz',exist_ok=True)
CA='/root/.ccr/ca-bundle.crt'
if os.path.exists(CA): import certifi; certifi.where=lambda: CA
import edge_tts, sherpa_onnx as so; from kokoro_onnx import Kokoro
# motor, voz, ritmo, timbre (<1 = mais grave e encorpado)
ELENCO=dict(her=('edge','pt-BR-AntonioNeural','+10%',.95),jup=('kokoro','pm_santa',1.16,.84),hem=('edge','en-US-BrianMultilingualNeural','+20%',1.05))
RITMO=dict(h1='+12%',h2='+0%',h7='+13%',h3='+13%',h5='+12%',h8='+3%',j2=1.05,m4='+10%',m5='+26%',m6='+16%')
# silêncio máximo depois de cada sinal, em segundos: o Hermes fala emendado. Atenção: palavra sozinha numa frase ("Barrado!") sai em inglês nas vozes multilíngues; ligue à frase anterior com dois-pontos
PAUSA=dict(hem={',':.05,':':.20,'.':.17,'!':.17,'?':.17,'...':.42,'':.12})
CENSURA=dict(j1=('TROVAO','porcaria'),j4=('TROVAO','porcaria'),m6=('PLIM','oito a três'))  # a palavra é falada de verdade e o som entra por cima
def partes(l):
    t=l['t']
    if l['id'] in CENSURA: k,w=CENSURA[l['id']]; t=t.replace(f'[{k}]','{['+k+']|'+w+'}')
    m=re.findall(r'\{([^|}]*)\|([^}]*)\}(\S*)|(\S+)',t); return [(a+c if a else d,(b+c) if a else d) for a,b,c,d in m]
lim=lambda s: re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode())
async def edge(t,v,r):
    for n in range(4):
        try:
            b=b'';w=[]
            async for m in edge_tts.Communicate(t,v,rate=r,boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY')).stream():
                if m['type']=='audio': b+=m['data']
                else: w.append((m['text'],m['offset']/1e7,(m['offset']+m['duration'])/1e7))
            p=subprocess.run(['ffmpeg','-loglevel','error','-i','-','-f','f32le','-ac','1','-ar',str(SR),'-'],input=b,capture_output=True).stdout; return np.frombuffer(p,np.float32).astype(float),w
        except Exception:
            if n==3: raise
            await asyncio.sleep(2)
def enxuga(x,W,P,mx):  # encurta as pausas sem tocar nas palavras
    fim=np.cumsum([len(lim(p[1])) for p in P]); n=0; h=120; e=np.sqrt([(x[k:k+h]**2).mean() for k in range(0,len(x)-h,h)]); q=e<.02*np.percentile(e,98); W=[list(w) for w in W]; cort=[]
    for k in range(len(W)-1):
        n+=len(lim(W[k][0])); i=np.where(fim==n)[0]; s=re.search(r'[.,:!?]*$',P[i[0]][1])[0] if len(i) else ''; m=mx.get(s,mx['']); a,b=(int((W[j][1]+W[j][2])/2*SR/h) for j in(k,k+1)); r=mel=0
        for t in range(a,min(b,len(q))): r=r+1 if q[t] else 0; mel=max(mel,(r,t+1)) if mel else (r,t+1)
        if mel and mel[0]*h>m*SR+240: z=mel[1]*h; ini=z-mel[0]*h+int(m*SR*.55); cort.append((k,ini,ini+mel[0]*h-int(m*SR)))
    for k,a,b in reversed(cort):
        f=np.linspace(0,1,120); x=np.concatenate([x[:a-120],x[a-120:a]*(1-f)+x[b-120:b]*f,x[b:]]); d=(b-a)/SR; W[k][2]=min(W[k][2],a/SR)
        for w in W[k+1:]: w[1]-=d; w[2]-=d
    return x,W
K=None; d=MOD+'/sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/'; A=so.OfflineRecognizer.from_transducer(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',joiner=d+'joiner.int8.onnx',tokens=d+'tokens.txt',num_threads=4,model_type='nemo_transducer')
def ouvir(x):  # reconhece a fala e devolve (texto, tempo de cada letra)
    s=A.create_stream(); s.accept_waveform(SR,np.concatenate([np.zeros(SR//4),x,np.zeros(SR//4)]).astype('float32')); A.decode_stream(s); r=s.result; c=[]
    for k,(tk,t) in enumerate(zip(r.tokens,r.timestamps)):
        n=r.timestamps[k+1] if k+1<len(r.timestamps) else t+.16; L=lim(tk)
        for j,ch in enumerate(L): c.append((ch,t-.25+min(n-t,.24)*j/len(L)))
    return r.text.strip(),c
out=[];T=.15
for l in R:
    P=partes(l); fala=' '.join(p[1] for p in P); mt,v,r,f=ELENCO[l['q']]; r=RITMO.get(l['id'],r)
    os.makedirs(MOD+'/cache',exist_ok=True); H=MOD+'/cache/'+hashlib.md5(f'{fala}|{v}|{r}'.encode()).hexdigest()+'.npz'
    if os.path.exists(H): z=np.load(H,allow_pickle=True); x,W=z['x'],z['W'].tolist()
    else:
        if mt=='edge': x,W=asyncio.run(edge(fala,v,r))
        else: K=K or Kokoro(MOD+'/kokoro.onnx',MOD+'/kokoro-vozes.bin'); x,_=K.create(fala,voice=v,speed=r,lang='pt-br'); x=np.asarray(x,float); W=None
        np.savez(H,x=x,W=np.array(W,dtype=object))
    if W and l['q'] in PAUSA: x,W=enxuga(x,W,P,PAUSA[l['q']])
    if f!=1: x=sg.resample_poly(x,1000,int(1000*f)); W=W and [(w,a/f,b/f) for w,a,b in W]
    en=np.sqrt(np.convolve(x**2,np.ones(480)/480,'same')); at=np.where(en>.02*en.max())[0]; i0,i1=max(0,at[0]-360),min(len(x),at[-1]+1600); bru=x; x=x[i0:i1].copy(); q=300; x[:q]*=np.linspace(0,1,q); x[-q:]*=np.linspace(1,0,q); ganho=.13/np.sqrt((x**2)[np.abs(x)>.02].mean()); x*=ganho
    txt,C=ouvir(x); alvo=''.join(lim(p[1]) for p in P); ouv=''.join(c for c,_ in C); mt_=difflib.SequenceMatcher(None,alvo,ouv,autojunk=False); acerto=mt_.ratio()
    pos=[None]*len(alvo)
    for a,b,n in mt_.get_matching_blocks():
        for k in range(n): pos[a+k]=C[b+k][1]
    if acerto<.5: pos=[.05+(len(x)/SR-.12)*k/len(alvo) for k in range(len(alvo))]  # fala curta demais para o reconhecedor: divide por igual
    kn=[k for k,p in enumerate(pos) if p is not None]; pos=np.interp(range(len(alvo)),kn,[pos[k] for k in kn])
    if W:  # a Edge informa o tempo exato: casa por letras também
        J=''.join(lim(w) for w,_,_ in W); C2=[a+(b-a)*k/max(1,len(lim(w))) for w,a,b in W for k in range(len(lim(w)))]; assert J==alvo,(J,alvo); pos=np.array(C2)-i0/SR
    ws=[];k=0
    for p in P: n=len(lim(p[1])); a=pos[k]; k+=n; b=pos[k] if k<len(alvo) else len(x)/SR-.05; ws.append([p[0],round(float(a),3),round(float(max(a+.08,b)),3)])
    cen=[]
    if l['id'] in CENSURA:
        i=[i for i,p in enumerate(P) if p[0].startswith('[')][0]; a,b=ws[i][1]+(.05 if CENSURA[l['id']][0]=='TROVAO' else -.02),ws[i][2]; ia,ib=int(a*SR),int(b*SR)
        if l['id']=='j1': x=np.concatenate([x[:ia],np.zeros(int(.70*SR)),x[ib:]]); dl=.70-(b-a); b=a+.70; ws[i][2]=b; ws[i+1:]=[[w,s+dl,e+dl] for w,s,e in ws[i+1:]]
        else: D=1.15; x=np.concatenate([x[:ia],np.zeros(int(D*SR))]); b=a+D; ws[i][2]=b
        x[max(0,ia-120):ia]*=np.linspace(1,0,min(120,ia)); cen=[dict(tipo=CENSURA[l['id']][0],t0=round(a,3),t1=round(b,3))]
    # devolve o ataque da primeira consoante e o fim natural da última, sem mudar os tempos
    pr=min(i0,int(.09*SR)); cab=bru[i0-pr:i0+q]*ganho; cab[:240]*=np.linspace(0,1,240); po=0 if cen and cen[0]['t1']>len(x)/SR-.05 else min(len(bru)-i1,int(.12*SR)); rabo=bru[i1-q:i1+po]*ganho if po else x[-q:]; rabo=rabo*np.minimum(1,np.arange(len(rabo),0,-1)/max(1,po)) if po else rabo
    T+=l.get('antes',0); sf.write(f"{EP}/voz/{l['id']}.wav",np.concatenate([cab,x[q:-q],rabo]),SR)
    fixa=f"{EP}/tomadas/{l['id']}.wav"  # tomada escolhida à mão, com a mesma duração: substitui só o som
    if os.path.exists(fixa): y,_=sf.read(fixa); assert len(y)==len(x),(len(y),len(x)); sf.write(f"{EP}/voz/{l['id']}.wav",y,SR); pr=0
    h=SR//24; env=[float(np.sqrt((x[k:k+h]**2).mean())) for k in range(0,len(x),h)]; mx=np.percentile(env,96)
    o=dict(id=l['id'],pre=round(pr/SR,4),q=l['q'],cena=l['cena'],t0=round(T,3),t1=round(T+len(x)/SR,3),w=[[w,round(a+T,3),round(b+T,3)] for w,a,b in ws],env=[round(min(1,e/mx),2) for e in env],cen=[dict(c,t0=round(c['t0']+T,3),t1=round(c['t1']+T,3)) for c in cen]); out.append(o); T=o['t1']+l['gap']
    print(f"{o['id']} {o['t0']:6.2f}-{o['t1']:6.2f} {acerto:.0%} | {txt}",flush=True)
# cortes: cada fala em 3D é um plano; falas seguidas no vaso formam um plano só
Q={l['id']:l for l in R}; cor=[]
for k,o in enumerate(out):
    if cor and o['cena'][:4] in('vaso','plac') and cor[-1]['cena']==o['cena']: cor[-1]['b']=o['t1']; continue
    a=0 if k==0 else (out[k-1]['t1']+Q[out[k-1]['id']]['gap'] if Q[o['id']].get('antes') else o['t0']-.07)
    if cor: cor[-1]['b']=round(a,3)
    if o['cena']=='vaso1': cor.append(dict(cena='zoom',id='zoom',a=round(a,3),b=round(o['t0']-.04,3))); a=o['t0']-.04
    cor.append(dict(cena=o['cena'],id=o['id'],a=round(a,3)))
cor[-1]['b']=round(T,3)
for l in R:  # fala dividida em dois planos (ex.: abre de perto e corta para o trio)
    if 'divide' in l: i=[c['id'] for c in cor].index(l['id']); m=round(next(o for o in out if o['id']==l['id'])['w'][l['divide']][1]-.06,3); cor.insert(i+1,dict(cor[i],id=l['id']+'b',a=m)); cor[i]['b']=m; cor[i]['cena']='perto'
json.dump(dict(dur=round(T,3),cortes=cor,falas=out),open(f'{EP}/tempo.json','w'),ensure_ascii=False); print('duração',round(T,1))
