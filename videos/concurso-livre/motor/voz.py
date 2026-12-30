# Dublagem brasileira (vozes neurais pt-BR da Microsoft). Grava em blocos e separa por fala.
import hashlib,json,re,os,asyncio,subprocess,sys,numpy as np,soundfile as sf,scipy.signal as sg,edge_tts
SR=24000; R=json.load(open('roteiro.json')); BY={l['id']:l for l in R}
NARR=sys.argv[1] if len(sys.argv)>1 else 'pt-BR-FranciscaNeural'
G=[['h1','h2'],['a1','a2'],['b1','b2'],['b3'],['c1','c2','c3'],['c4'],['d1','d2'],['e1'],['e2','e3'],['e4'],['f1','f2','f3'],['g1'],['g2','g3'],['i1','i2'],['j1','j2','j3']]
# voz, ritmo, tom, fator de timbre (reamostragem: <1 mais grave e encorpado)
CAST={'dora':(NARR,'+6%','+0Hz',1.0),'santa':('pt-BR-AntonioNeural','+13%','+4Hz',.90),'alex':('pt-BR-AntonioNeural','+0%','+0Hz',1.03)}
os.makedirs('voz',exist_ok=True)
def parts(t):
    d,s=[],[]
    for w in re.findall(r'\{[^}]*\}\S*|\S+',t):
        m=re.match(r'\{(.*)\|(.*)\}',w); d.append(m[1] if m else w); s.append(m[2] if m else w)
    return d,s
async def syn(k,g):
    v,rate,pitch,ff=CAST[BY[g[0]]['v']]; rate=BY[g[0]].get('rate',rate); txt=' '.join(' '.join(parts(BY[i]['t'])[1]) for i in g)
    os.makedirs('cache',exist_ok=True); h='cache/'+hashlib.md5((txt+v+rate+pitch).encode()).hexdigest()
    if os.path.exists(h+'.json'): b=open(h+'.mp3','rb').read(); ws=json.load(open(h+'.json'))
    else:
     for n in range(4):
        try:
            b=b'';ws=[]
            async for m in edge_tts.Communicate(txt,v,rate=rate,pitch=pitch,boundary='WordBoundary',proxy=os.environ.get('HTTPS_PROXY')).stream():
                if m['type']=='audio': b+=m['data']
                else: ws.append((m['text'],m['offset']/1e7,(m['offset']+m['duration'])/1e7))
            break
        except Exception as e:
            if n==3: raise
            await asyncio.sleep(2)
    open(h+'.mp3','wb').write(b); json.dump(ws,open(h+'.json','w'))
    p=subprocess.run(['ffmpeg','-loglevel','error','-i','-','-f','f32le','-ac','1','-ar',str(SR),'-'],input=b,capture_output=True).stdout
    x=np.frombuffer(p,np.float32).astype(float)
    if ff!=1: x=sg.resample_poly(x,1000,int(1000*ff)); ws=[(w,a/ff,c/ff) for w,a,c in ws]
    return g,x,ws
async def main(): return await asyncio.gather(*[syn(k,g) for k,g in enumerate(G)])
out=[];t=.35
for g,x,ws in asyncio.run(main()):
    j=0;spans=[]
    for i in g:
        d,s=parts(BY[i]['t']);w=[]
        for dd,ss in zip(d,s):
            n=len(ss.split(' ')); exp=re.sub(r'[^\wà-úÀ-Ú-]','',ss.split(' ')[0]).lower(); assert ws[j][0].lower().strip('.,')==exp,(i,exp,ws[j])
            w.append([dd,ws[j][1],ws[j+n-1][2]]); j+=n
        spans.append((i,w))
    assert j==len(ws),(g,ws[j:])
    en=np.sqrt(np.convolve(x**2,np.ones(240)/240,'same'))
    for q,(i,w) in enumerate(spans):
        lo=0 if q==0 else int((spans[q-1][1][-1][2]+w[0][1])/2*SR); hi=len(x) if q==len(spans)-1 else int((w[-1][2]+spans[q+1][1][0][1])/2*SR)
        a=np.where(en[lo:hi]>.006)[0]; lo2=max(lo,lo+a[0]-480); hi2=min(hi,lo+a[-1]+1200); y=x[lo2:hi2].copy(); f=240; y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f)
        sf.write(f'voz/{i}.wav',y,SR); env=[float(np.sqrt(np.mean(y[k:k+800]**2))) for k in range(0,len(y),800)]; mx=max(env)
        out.append(dict(id=i,v=BY[i]['v'],t0=round(t,3),t1=round(t+len(y)/SR,3),words=[[d,round(t+max(0,a-lo2/SR),3),round(t+c-lo2/SR,3)] for d,a,c in w],env=[round(e/mx,2) for e in env]))
        t+=len(y)/SR+BY[i]['gap']
json.dump(dict(lines=out,dur=round(t,3)),open('tempo.json','w'),ensure_ascii=False,indent=0)
for o in out: print(o['id'],o['t0'],o['t1'],[w[0] for w in o['words']][:3])
print('dur',t)
