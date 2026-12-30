# Trilha e efeitos 100% sintetizados (sem amostras de terceiros)
import numpy as np, json, soundfile as sf, scipy.signal as sg, subprocess
SR=48000; T=json.load(open('tempo.json')); M=json.load(open('marcas.json')); D=T['dur']; N=int(D*SR)+SR
R=np.random.default_rng(3); mus=np.zeros((N,2)); fx=np.zeros((N,2)); vo=np.zeros(N)
def add(b,x,t,g=1,pan=0):
    i=int(t*SR); 
    if i<0: x=x[-i:]; i=0
    x=x[:max(0,N-i)]; b[i:i+len(x),0]+=x*g*np.sqrt((1-pan)/2)*1.2; b[i:i+len(x),1]+=x*g*np.sqrt((1+pan)/2)*1.2
tt=lambda d:np.arange(int(d*SR))/SR
bp=lambda x,a,b:sg.sosfilt(sg.butter(2,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,a:sg.sosfilt(sg.butter(2,a,'low',fs=SR,output='sos'),x)
hp=lambda x,a:sg.sosfilt(sg.butter(2,a,'high',fs=SR,output='sos'),x)
nz=lambda d:R.normal(0,1,int(d*SR))
_ks={}
def ks(f,d,br=.5,dec=.996):  # corda pinçada (Karplus-Strong via filtro IIR)
    k=(round(f,2),d,br,dec)
    if k in _ks: return _ks[k]
    P=int(SR/f-.5); e=np.zeros(int(d*SR)); b=lp(R.uniform(-1,1,P*3),500+9000*br)[P:2*P]; e[:P]=b/np.abs(b).max()
    a=np.zeros(P+2); a[0]=1; a[P]=-dec*.5; a[P+1]=-dec*.5
    y=sg.lfilter([1],a,e); y*=np.minimum(1,(len(y)-np.arange(len(y)))/(.02*SR)); _ks[k]=y; return y
mf=lambda m:440*2**((m-69)/12)
# ---- música: levada de samba leve, 104 bpm
BPM=104; S16=60/BPM/4; bar=S16*16
CH=[[45,(57,60,64,67)],[50,(57,60,66,69)],[43,(59,62,66,69)],[48,(55,59,64,67)],[53,(57,60,64,69)],[52,(56,59,62,68)],[45,(57,60,64,71)],[45,(57,60,64,69)]]
def shaker(a): 
    t=tt(.06); return hp(nz(.06),6000)*np.exp(-t*(70 if a else 110))*(.5 if a else .28)
def tamb(): 
    t=tt(.09); return (np.sin(2*np.pi*1150*t)*.5+np.sin(2*np.pi*1730*t)*.3+bp(nz(.09),1500,5000)*.3)*np.exp(-t*65)
def surdo(f=62): 
    t=tt(.4); return np.sin(2*np.pi*(f*t+7*(1-np.exp(-t*28))/6.28))*np.exp(-t*9)
def block(f): 
    t=tt(.07); return np.sin(2*np.pi*f*t)*np.exp(-t*70)
def level(t):  # arranjo acompanha o roteiro: (corda, baixo, percussão)
    if t<M['HIT']: return (0,.8,.0)      # suspense
    if t<M['T2']: return (0,0,0)
    if t<M['RING']: return (1,1,1)
    if t<M['T3']: return (0,0,0)
    if t<M['T3b']: return (.75,.9,.6)
    if t<M['QM']-.1: return (0,.8,.0)
    if t<M['T5']: return (0,0,0)
    if t<M['NO']: return (.8,.9,.7)
    if t<M['T6']: return (0,0,0)
    if t<M['ST']-.1: return (.75,.9,.6)
    if t<M['T7']: return (0,0,0)
    if t<M['OP']-.05: return (1,1,.9)
    if t<M['T10']: return (0,0,0)
    if t<D-1.6: return (.85,.9,.8)
    return (0,0,0)
TB=[0,3,6,8,11,14]; CV=[0,3,5,8,10,13]
t0=M['T2']%bar-bar; nb=int(D/bar)+2
for b in range(nb):
    root,ch=CH[b%8]
    for s in range(16):
        t=t0+b*bar+s*S16+(S16*.12 if s%2 else 0)
        if t<0 or t>D: continue
        c,ba,p=level(t); h=R.uniform(.85,1.1)
        if c and s in CV:
            for i,n in enumerate(ch): add(mus,ks(mf(n+12),.55 if s!=13 else .3,.35,.988),t+i*.007,.075*c*h,-.35)
        if c and s in(2,7,12) and b%2: add(mus,ks(mf(ch[(s+b)%4]+24),.5,.5,.985),t,.09*c,.45)
        if ba and s in(0,6,8,14): add(mus,lp(ks(mf(root-12+(7 if s in(6,14) else 0)),.7,.15,.995),900),t,.42*ba*h)
        if p:
            add(mus,shaker(s%4==0),t,.17*p*h,.3)
            if s in TB: add(mus,tamb(),t,.085*p*h,.5)
            if s in(4,12): add(mus,surdo(58),t,.30*p)
            if s in(0,8): add(mus,surdo(74),t,.13*p)
        if ba and not c and s%4==0: add(mus,block(1900 if s%8 else 1500),t,.12,.25)  # relógio de suspense
# acorde final
for i,n in enumerate((45,57,60,64,67,71,76)): add(mus,ks(mf(n+(0 if i==0 else 12)),2.2,.4,.997),D-1.55+i*.035,.16,-.3+i*.1)
# ---- efeitos
def whoosh(d=.4,a=500,b=3500):
    x=nz(d);t=np.linspace(0,1,len(x)); return bp(x,a,b)*np.sin(np.pi*t)**2
def rip(d=.38):
    x=hp(nz(d),1800);n=len(x);g=np.repeat(R.uniform(0,1,n//160+1)**2.2,160)[:n];t=np.linspace(0,1,n); return x*g*np.sin(np.pi*t**.7)
def thud(big=1):
    t=tt(.5); return np.sin(2*np.pi*(52*t+22*(1-np.exp(-t*35))/6.28*2))*np.exp(-t*11)*big+bp(nz(.5),200,1800)*np.exp(-t*60)*.9+bp(nz(.5),2000,7000)*np.exp(-t*130)*.35
def metal():
    t=tt(.7);y=sum(np.sin(2*np.pi*f*t+f)*np.exp(-t*d)*g for f,d,g in((183,9,.5),(311,12,.35),(527,16,.25),(871,22,.2),(1430,30,.14)))
    z=thud(.9); y[:len(z)]+=z; return y
def slide(d): 
    x=bp(nz(d),250,1400);t=np.linspace(0,1,len(x)); return x*(.3+t)*np.minimum(1,(1-t)*20)*(1+.4*np.sin(2*np.pi*38*tt(d)[:len(x)]))
def pop(f=500):
    t=tt(.12); return np.sin(2*np.pi*(f*t+f*1.6*t*t*3))*np.exp(-t*38)
def twang(m,d=.7): 
    y=ks(mf(m),d,.8,.993); return y
def buzz(d=.32):
    t=tt(d); return (sg.square(2*np.pi*158*t)*.4+np.sin(2*np.pi*316*t)*.5)*np.minimum(1,np.minimum(t,d-t)*60)*(1+.3*np.sin(2*np.pi*31*t))
def scratch(d=.5):
    t=tt(d); return bp(nz(d),1800,6500)*np.abs(np.sin(2*np.pi*9*t))**.7
def bell(m,d=1.2):
    t=tt(d);f=mf(m); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*8)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*18))*np.exp(-t*5)
add(fx,slide(.3),M['SLAM']-.3,.22); add(fx,metal(),M['SLAM']-.01,.5)
for i in range(7): add(fx,bp(nz(.035),900,5000)*np.exp(-tt(.035)*60),M['REC']+i*.045,.22,.2)
add(fx,whoosh(.25),M['HIT']-.24,.25); add(fx,thud(1.3),M['HIT']-.01,1.0)
for k in('T2','T3','T4','T5','T6','T7','T8','T9','T10'): add(fx,rip(),M[k]-.02,.30,.15); add(fx,whoosh(.4,300,2200),M[k],.14)
add(fx,whoosh(.3),M['NAME']-.2,.2); add(fx,twang(64),M['NAME'],.22)
t=M['T2']+.5
while t<M['RING']-.5: add(fx,bp(nz(.03),1200,4500)*np.exp(-tt(.03)*120),t,.13*R.uniform(.5,1),-.2); t+=R.uniform(.08,.22)
add(fx,buzz(),M['RING'],.17,.45); add(fx,buzz(.25),M['RING']+.4,.17,.45)
add(fx,twang(57,.9),M['T3']+.35,.3); add(fx,pop(420),M['POP'],.4,-.4)
add(fx,slide(.35),M['SL2']-.35,.25); add(fx,metal(),M['SL2']-.01,.6)
for k,m in(('X1',62),('X2',60)): add(fx,whoosh(.2,900,5000),M[k]-.02,.25); add(fx,twang(m,.6),M[k]+.1,.32)
add(fx,twang(69,.8),M['CK']+.15,.3)
for i,m in enumerate((57,60,63,66,69)): add(fx,twang(m,.5),M['QM']+i*.14,.2,-.3+i*.15)
add(fx,pop(260),M['QM']+.7,.5)
add(fx,scratch(.5),M['PR'],.28,-.2)
for d,m in((0,50),(.15,45)): add(fx,whoosh(.16,900,5000),M['NO']-.05+d,.3); add(fx,twang(m,.6),M['NO']+.03+d,.42)
add(fx,pop(600),M['ART'],.3)
for a,d in((M['M1'],.3),(M['M2'],2.1),(M['M3'],1.9),(M['M4'],2.6)): 
    x=bp(nz(d),2500,5200); add(fx,x*np.minimum(1,np.minimum(tt(d),d-tt(d))*20),a,.035)
add(fx,whoosh(.25),M['ST']-.24,.25); add(fx,thud(1.3),M['ST']-.01,1.0)
add(fx,twang(45,.6),M['ZZ'],.3); add(fx,pop(480),M['IN'],.35,-.5); add(fx,pop(620),M['SE'],.35,.5)
add(fx,whoosh(.3),M['C1'],.2); add(fx,whoosh(.3),M['C2'],.2)
add(fx,bell(76,.7),M['OU'],.13); add(fx,bell(81,.7),M['EE'],.13)
add(fx,slide(.3),M['OP'],.25); add(fx,twang(52,1),M['OP']+.35,.4); 
for i,m in enumerate((55,54,53,48)): add(fx,twang(m,.9 if i==3 else .3),M['NM']+.45+i*.13,.3)
add(fx,thud(.8),M['D'],.55); add(fx,pop(520),M['D']+.45,.5,-.2); add(fx,pop(700),M['D']+.53,.5,.2)
for i,m in enumerate((64,67,71,76)): add(fx,twang(m,.6),M['D']+.75+i*.09,.2)
add(fx,pop(900),M['TAP'],.4); add(fx,whoosh(.25),M['HUN']-.24,.25); add(fx,thud(1.2),M['HUN']-.01,.8); add(fx,pop(560),M['URL']+.05,.45); add(fx,twang(69,.6),M['URL']+.1,.2)
for i,m in enumerate((81,88)): add(fx,bell(m,1.2),M['TAP']+.05+i*.1,.16)
# ---- voz
for l in T['lines']:
    x,_=sf.read(f"voz/{l['id']}.wav"); x=sg.resample_poly(x,2,1); x=hp(x,85); x=x/np.sqrt(np.mean(x[np.abs(x)>.02]**2))*.13
    x=x+.35*hp(x,3000); g=np.sqrt(lp(x**2,25).clip(1e-8)); x=x*np.minimum(1,(.13/g)**.45)
    if l['v']=='santa': x=.45*bp(x,280,5000)*1.3+.65*x
    i=int(l['t0']*SR); vo[i:i+len(x)]+=x
e=np.sqrt(lp(vo**2,6).clip(0)); duck=1/(1+13*e)
v2=np.stack([vo,vo],1); 
ir=nz(.25)*np.exp(-tt(.25)*26); rv=lambda z:sg.fftconvolve(z,ir)[:N]*.012   # sala pequena
mix=v2*1.35+mus*.62*duck[:,None]+fx*.5+np.stack([rv(vo+fx[:,0]),rv(vo+fx[:,1])],1)
mix=np.tanh(mix*1.1)*.9; mix=mix[:int(D*SR)]; mix[-2400:]*=np.linspace(1,0,2400)[:,None]
sf.write('mix_raw.wav',mix,SR); print('pico',np.abs(mix).max())
