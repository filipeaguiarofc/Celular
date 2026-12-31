# Trilha, efeitos e mixagem, tudo sintetizado: python som.py <episódio> <saida.wav>
import sys, json, numpy as np, soundfile as sf, scipy.signal as sg, subprocess
EP,OUT=sys.argv[1],sys.argv[2]; SR=48000; T=json.load(open(EP+'/tempo.json')); E=json.load(open(EP+'/eventos.json')); N=int((T['dur']+.4)*SR); rng=np.random.default_rng(7)
t_=lambda d: np.arange(int(d*SR))/SR; ru=lambda d: rng.standard_normal(int(d*SR)); nz=lambda x: x/np.abs(x).max()
def filt(x,lo=None,hi=None,o=2): s=sg.butter(o,[lo,hi] if lo and hi else (lo or hi),'band' if lo and hi else 'high' if lo else 'low',fs=SR,output='sos'); return sg.sosfilt(s,x)
fx=np.zeros((N,2)); mus=np.zeros((N,2)); voz=np.zeros((N,2)); molhado=np.zeros(N)
def poe(b,x,t,g=1,pan=0,rev=0):
    i=int(t*SR); x=x[:max(0,N-i)]; b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.414; b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.414
    if rev: molhado[i:i+len(x)]+=x*g*rev
# --- efeitos
def trovao(d,forca=1):  # estalos + ronco médio (celular quase não toca abaixo de 300 Hz) + grave
    n=d+.9; t=t_(n); est=np.zeros(len(t))
    for q,g in((0,1),(.07,.8),(.19,.55),(.34,.4)): k=int(q*SR); u=t[:len(t)-k]; est[k:]+=filt(rng.standard_normal(len(u)),900,8000)*np.exp(-u*20)*g
    osc=np.interp(t,np.arange(0,n+.1,.045),rng.uniform(.45,1,len(np.arange(0,n+.1,.045)))); med=filt(ru(n),170,950,2)*osc*np.exp(-t*1.5); gra=filt(ru(n),None,150,3)*np.exp(-t*1.8)
    return np.tanh((nz(est)*1.0+nz(med)*1.15+nz(gra)*.7)*1.5)*forca
def baque(f0=95,f1=42,d=.45,ru_=.5): t=t_(d); return nz(np.sin(2*np.pi*np.cumsum(f1+(f0-f1)*np.exp(-t*28))/SR)*np.exp(-t*9)+ru_*filt(ru(d),200,2600)*np.exp(-t*38))
def carimbo(): t=t_(.25); return nz(baque(170,75,.25,.9)+.5*filt(ru(.25),1500,5000)*np.exp(-t*70))
def vento(d,sobe=1): t=t_(d); e=np.sin(np.pi*np.clip(t/d,0,1)**(1.6 if sobe else .6))**2; a=filt(ru(d),350,1300); b=filt(ru(d),1300,5200); k=t/d if sobe else 1-t/d; return nz((a*(1-k)+b*k)*e)
def plim(): t=t_(.5); return nz(sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((1318.5,1,9),(2637,.35,14),(3951,.12,20))))
def sino(f,d=1.2): t=t_(d); return nz(sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k) for m,a,k in((1,1,3.2),(2.76,.5,5),(5.4,.25,8),(8.9,.12,13))))
def pedra(d=.7): t=t_(d); return nz(filt(ru(d),60,420)*(1+.8*np.sign(np.sin(2*np.pi*19*t)))*np.sin(np.pi*t/d)**.5)
def coro(d=1.5):  # "aaah" celestial
    t=t_(d); x=sum(sg.sawtooth(2*np.pi*f*t*(1+.0035*np.sin(2*np.pi*5.1*t+p))+p) for f,p in((293.7,0),(294.9,2),(370,1),(440,3),(441.6,.6),(587.3,1.7)))
    y=sum(g*sg.sosfilt(sg.butter(2,[f*.88,f*1.12],'band',fs=SR,output='sos'),x) for f,g in((800,1),(1150,.7),(2900,.3))); return nz(y)*np.minimum(1,t/.18)
def grilo(): t=t_(.16); return nz(np.sin(2*np.pi*4300*t)*(.5+.5*sg.square(2*np.pi*42*t))*np.sin(np.pi*t/.16))
def boi(d=1.15):
    t=t_(d); f=118+34*np.sin(np.pi*np.clip(t/d*1.25,0,1))-18*(t/d); x=sg.sawtooth(2*np.pi*np.cumsum(f)/SR)+.10*ru(d); ab=np.clip(t/.30,0,1); y=sum(g*sg.sosfilt(sg.butter(2,[a*.8,a*1.2],'band',fs=SR,output='sos'),x) for a,g in((290,1.0),(720,.55),(1750,.10))); return nz(y*(.35+.65*ab))*np.sin(np.pi*np.clip(t/d,0,1))**.45
def corda(f,d=1.6,br=.5):  # lira por Karplus-Strong
    p=int(SR/f); b=filt(rng.uniform(-1,1,p*3),None,2200+4200*br)[p:2*p]; n=int(d*SR); y=np.zeros(n+p); y[:p]=b
    a=np.zeros(p+2); a[0]=1; a[p]=-.4975; a[p+1]=-.4975; e=np.zeros(n); e[:p]=b; return nz(sg.lfilter([1],a,e))*np.exp(-t_(d)*1.3)
v1,v2,v3=E['v1'],E['v2'],E['v3']; F={f['id']:f for f in T['falas']}
for i,g in(('j1',1),('j4',1.15)):
    c=F[i]['cen'][0]; d=c['t1']-c['t0']; x=trovao(d,1); u=t_(len(x)/SR)[:len(x)]; x=x[:len(u)]*(np.exp(-np.maximum(0,u-d+.03)*9) if i=='j1' else 1); poe(fx,x,c['t0']-.05,.62*g,0,.30)
c=F['m6']['cen'][0]; [poe(fx,plim(),c['t0']+.02+k*.21,.42,.15,.12) for k in range(5)]
poe(fx,sino(196,1.8),E['vaso'],.22,0,.4); poe(fx,vento(.95),E['zoom'][0]-.05,.50,0,.15); poe(fx,baque(120,50,.4,.2),E['zoom'][1],.35)
for a in(v2['a'],v3['a']): poe(fx,vento(.42,0),a-.12,.30)
for a in[T['cortes'][k]['a'] for k in range(2,len(T['cortes'])) if T['cortes'][k]['id'] in('j3','m6','h8')]: poe(fx,vento(.30),a-.16,.16)
passo=lambda: nz(filt(ru(.07),300,1800)*np.exp(-t_(.07)*60))
for t in np.arange(v1['a']+.1,v1['para'],.25): poe(fx,passo(),t,.13,-.4)
for t in np.arange(v2['multidao'],v2['menos']+.5,.085): poe(fx,passo(),t+rng.uniform(0,.03),.07,rng.uniform(-.5,.3))
for t in np.arange(v3['corre'],v3['dedo']-.02,.09): poe(fx,passo(),t,.16,-.1)
poe(fx,carimbo(),v1['pedras'],.30,-.3); poe(fx,carimbo(),v1['pedras']+.22,.30,.3); poe(fx,vento(.16),v1['corta'],.35); poe(fx,baque(70,38,.4),v1['maior'],.35,-.2); poe(fx,sino(660,.7),v1['aumento'],.14,.1,.2); poe(fx,vento(.25),v1['distintos']-.06,.30)
for v in(v1,v2): poe(fx,baque(80,36,.7,.8),v['bate'],.85,.3,.35); poe(fx,carimbo(),v['bate']+.20,.65,.2,.12)
poe(fx,sino(880,.8),v2['desconto'],.13,0,.2); [poe(fx,carimbo(),v2[k],.26) for k in('fin','lid')]; poe(fx,sino(147,.9),v2['viu'],.20,0,.3); poe(fx,pedra(.8),v2['menos'],.20,.3)
[poe(fx,baque(130+k*12,80,.16,.4),v3['coluna']+k*.10,.22) for k in range(6)]; poe(fx,sino(784,.9),v3['um'],.18,0,.25)
poe(fx,pedra(.55),v3['abre'],.32,.3,.2); x=coro(max(.4,v3['dedo']-v3['abre']-.10)); x[-300:]*=np.linspace(1,0,300); poe(fx,x,v3['abre']+.10,.24,0,.25)
poe(fx,sino(233,.9),v3['dedo'],.42,0,.2); poe(fx,baque(110,45,.4),v3['dedo'],.70); poe(fx,carimbo(),v3['conta'],.35); poe(fx,carimbo(),v3['dias'],.60,0,.1)
poe(fx,vento(.5,0),E['placar']['a']-.1,.30); poe(fx,sino(196,1),E['placar']['igual'],.16,0,.2); poe(fx,carimbo(),E['recurso']+.05,.70,0,.15)
[poe(fx,grilo(),E['civil']+.10+k*.20,.17,.35,.1) for k in range(2)]; poe(fx,vento(.75),E['gira']-.05,.36,0,.1); poe(fx,boi(),E['boi'],.62,-.1,.35)
# --- lira em ré dórico, 104 bpm, com tambor; some nas pausas cômicas
B=60/104; esc=dict(D=[146.8,220,293.7,349.2,440],C=[130.8,196,261.6,329.6,392],G=[98,196,246.9,293.7,392],A=[110,220,261.6,329.6,440]); prog=['D','D','C','D','G','D','A','D']; K={}
cala=[(F['j1']['cen'][0]['t0']-.05,F['j1']['cen'][0]['t1']+.25),(F['j2']['t0']-.35,E['zoom'][0]),(F['j3']['t1'],v3['a']),(v3['abre'],F['m5']['t0']-.05),(F['m6']['cen'][0]['t0'],F['m6']['t1']+.1)]
n=0;t=.05
while t<T['dur']+.2:
    ac=esc[prog[(n//8)%8]]; k=[0,2,3,4,2,3,1,3][n%8]; f=ac[k]; f*=2 if (n%16 in(7,14)) else 1; key=(f,n%2)
    if key not in K: K[key]=corda(f,1.5,.35+.3*(n%2==0))
    if not any(a<=t<b for a,b in cala):
        poe(mus,K[key],t+rng.uniform(0,.008),.17 if n%8 else .24,-.25 if n%2 else .25,.10)
        if n%8 in(0,5): poe(mus,baque(120,62,.3,.12),t,.20)
        if n%8 in(3,6): poe(mus,nz(filt(ru(.05),2500,7000)*np.exp(-t_(.05)*80)),t,.035,.3)
    t+=B/2;n+=1
for j,f in enumerate((293.7,349.2,440,587.3,698.5,880)): poe(mus,corda(f,1.8,.7),E['gira']+.05+j*.07,.20,-.3+j*.12,.25)
for j,f in enumerate((146.8,293.7,370,440,587.3)): poe(mus,corda(f,2.4,.7),E['placa']+j*.02,.26,0,.3)
# --- vozes: presença, compressão e eco de templo
PAN=dict(her=0,jup=-.12,hem=.12)
for f in T['falas']:
    x,s=sf.read(f"{EP}/voz/{f['id']}.wav"); x=sg.resample_poly(x,SR,s); x=filt(x,75); x+=(.35 if f['q']=='her' else .60)*filt(x,2600,6500); 
    if f['q']=='jup': x+=.35*filt(x,90,220)
    e=np.sqrt(sg.lfilter([.0012],[1,-.9988],x**2)+1e-9); g=np.minimum(1,(.10/np.maximum(e,1e-4))**.45); x=x*np.where(e>.012,g,1); x=x/np.sqrt((x[np.abs(x)>.02]**2).mean())*.155
    poe(voz,np.tanh(x*1.15)/1.15,max(0,f['t0']-f.get('pre',0)),1.0,PAN[f['q']],.05 if f['cena'][:4] in('vaso','plac') else .11)
ir=rng.standard_normal((int(1.1*SR),2))*np.exp(-np.arange(int(1.1*SR))/SR*6.2)[:,None]; ir[:int(.012*SR)]=0; ir=np.stack([filt(ir[:,k],220,5200) for k in(0,1)],1); ir/=np.sqrt((ir**2).sum(0)); rv=np.stack([sg.fftconvolve(molhado,ir[:,k])[:N] for k in(0,1)],1)
env=np.abs(voz).max(1); env=sg.lfilter([.0004],[1,-.9996],env); duck=1/(1+9*np.clip(env/.10,0,1)); mix=voz+fx*.62+mus*(.25+.75*duck)[:,None]*.60+rv*.55
fim=int(.35*SR); mix[-fim:]*=np.linspace(1,0,fim)[:,None]; mix=np.tanh(mix*.9)/.9; sf.write(OUT+'.bruto.wav',mix[:int(T['dur']*SR)],SR)
m=json.loads('{'+subprocess.run(['ffmpeg','-hide_banner','-i',OUT+'.bruto.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr.split('{')[-1])
subprocess.run(['ffmpeg','-loglevel','error','-y','-i',OUT+'.bruto.wav','-af',f"loudnorm=I=-14:TP=-1.2:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}",'-ar','48000',OUT],check=True)
rms=lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); print('volume bruto',m['input_i'],'LUFS | voz',round(rms(voz[env>.02]),1),'efeitos+música sob a voz',round(rms((fx*.62+mus*(.25+.75*duck)[:,None]*.60)[env>.02]),1),'dB')
