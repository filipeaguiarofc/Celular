# Filma as falas em 3D a 12 desenhos por segundo e renderiza só o que muda
# uso: python filmar.py <episódio> <saída> <tamanho %> <amostras> <textura.png> <falas separadas por vírgula, ou zoom> [previa]
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cenario import *; from juizes import BOCAS; import json, shutil, cenario; from bpy_extras.object_utils import world_to_camera_view as proj
EP,OUT,PCT,SPP,TEX,IDS=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),os.path.abspath(sys.argv[5]),sys.argv[6].split(','); MODO=(sys.argv+[''])[7] if len(sys.argv)>7 else ''; PREVIA=MODO=='previa'  # modos: previa | piscada (refaz só os quadros com pálpebra baixa)
T=json.load(open(EP+'/tempo.json')); F={f['id']:f for f in T['falas']}; CORTE={c['id']:c for c in T['cortes']}; FPS=12; os.makedirs(OUT,exist_ok=True)
GERAL=((0,-8.6,3.55),(0,-.2,2.78),50,None); MEDIO=((0,-5.9,3.05),(0,-.4,2.36),50,None)
CAM=dict(h1=((.42,-4.7,3.12),(.02,.6,2.74),50,2.8),h1b=GERAL,h2=MEDIO,h8=((0,-5.9,2.95),(0,-.4,2.10),50,None),j5=((0,-7.8,3.45),(0,-.2,2.86),50,None),
 j1=((-1.35,-3.6,3.80),(-1.66,2.3,4.02),56,2.6),j2=((-1.10,-1.7,4.02),(-1.42,2.3,4.10),56,2.2),j3=((-2.05,-3.3,3.55),(-1.62,2.3,4.02),56,2.6),j4=((-1.10,-1.7,4.02),(-1.42,2.3,4.10),56,2.2),
 m1=((.97,-3.45,3.70),(1.46,1.9,3.80),56,2.6),m4=((1.10,-2.1,3.85),(1.46,1.9,3.90),56,2.2),m6=((1.66,-3.4,3.55),(1.43,1.9,3.80),56,2.6))
# atuação: (palavra, pose). r = cabeça (baixar, tombar, virar); o = olhar; s = sobrancelha (altura, brava); p = pálpebra; b = braço
P_=lambda r=(0,0,0),o=(0,0),s=(0,0),p=0,b=(0,0,0): (*r,*o,*s,*b,p)
OUVE=dict(her=[(0,P_((.05,0,0),(0,0)))],jup=[(0,P_((.24,.05,.22),(.45,-.5)))],hem=[(0,P_((.18,-.10,-.18),(-.55,-.45)))])
ACT=dict(
 h1=dict(her=[(0,P_((.05,0,-.16),(-.05,.05),(.03,0))),(4,P_((.00,.05,.10),(.10,.05),(.04,-.1))),(8,P_((.10,-.05,-.08),(-.10,.1),(-.01,.1))),(11,P_((.02,.08,.16),(.15,.05),(.03,-.1))),(12,P_((.17,0,0),(0,.20),(-.035,.25))),(16,P_((-.03,0,0),(0,.05),(.05,-.1)))],
   jup=[(0,P_((.24,.05,.22),(.45,-.5))),(12,P_((.08,-.10,.12),(.55,-.35),(-.02,.15),1)),(16,P_((.02,-.12,.20),(.55,-.3),(.05,-.2)))],hem=[(0,P_((.18,-.10,-.18),(-.55,-.45))),(8,P_((.05,.08,-.22),(-.60,-.35),(.04,-.1)))]),
 h2=dict(her=[(0,P_((-.05,0,0),(0,.1),(.04,0))),(1,P_((.30,0,0),(0,-.75),(-.02,.15)))]),
 h8=dict(her=[(0,P_((.22,0,-.05),(0,-.7),(.02,0))),(1,P_((.02,.05,.08),(0,.05),(.04,-.1))),(2,P_((.04,-.05,-.10),(0,.05),(.02,0))),(3,P_((-.05,.05,.04),(0,.05),(.05,-.15))),(4,P_((.10,0,0),(0,.05),(.0,.1))),(5,P_((.02,0,.05),(0,.05),(.03,-.1)))]),
 j1=dict(jup=[(0,P_((.05,0,.22),(.30,-.05),(-.02,.12))),(4,P_((-.06,-.07,.08),(0,.05),(.03,.05),0,(.0,-.06,0))),(5,P_((.10,.05,.14),(.05,.1),(-.03,.2),0,(.0,.06,0))),(6,P_((.18,.08,.10),(0,.15),(-.05,.35),0,(.22,.18,0))),(7,P_((-.02,-.10,.20),(.1,.05),(.03,.05),0,(0,-.04,0)))]),
 j2=dict(jup=[(0,P_((.05,.0,.10),(.02,.02),(.01,-.12))),(2,P_((.09,.03,.10),(.02,.05),(.0,-.02)))]),
 j3=dict(jup=[(0,P_((-.08,.05,.02),(-.25,.35),(.05,-.15),0,(0,-.06,0))),(3,P_((-.10,.08,-.05),(-.35,.4),(.06,-.2),1,(0,-.10,0))),(4,P_((.10,-.04,.0),(-.1,.08),(-.03,.2),0,(.12,.08,0))),(7,P_((.14,.04,-.05),(-.1,.12),(-.04,.3),0,(.20,.18,0)))]),
 j4=dict(jup=[(0,P_((.02,-.04,.30),(.55,.0),(.06,-.35))),(1,P_((.20,.05,.10),(0,.18),(-.05,.35)))]),
 j5=dict(jup=[(0,P_((.12,.05,.26),(.45,-.35),(.05,-.2))),(1,P_((-.05,-.05,.05),(.1,-.1),(.02,.1),0,(.1,.15,0))),(4,P_((.02,.06,.12),(.2,-.1),(.05,-.2),0,(0,-.05,0)))],
   her=[(0,P_((.04,0,0),(0,.05))),(1,P_((.02,-.08,-.30),(-.55,.35),(.05,-.2))),(4,P_((.12,.04,.0),(0,.1),(-.02,.1),1))],hem=[(0,P_((.10,-.10,-.20),(-.55,-.3))),(4,P_((.0,.12,-.10),(-.5,.0),(.05,-.2)))]),
 m1=dict(hem=[(0,P_((.02,-.08,-.24),(-.35,-.05),(.03,-.1))),(2,P_((.06,.08,-.06),(.45,-.15),(.02,0),0,(-.25,-.18,0))),(6,P_((.04,-.06,-.16),(-.05,.05),(-.01,.1),0,(-.05,-.05,0))),(10,P_((-.03,.05,-.10),(-.05,.05),(.05,-.15))),(12,P_((.10,-.04,-.14),(-.05,.12),(.0,.1),0,(-.30,-.15,0)))]),
 m4=dict(hem=[(0,P_((.04,.10,-.20),(-.40,.05),(.04,-.3))),(3,P_((.0,.06,-.12),(-.15,.05),(.05,-.3))),(6,P_((.10,-.04,-.12),(-.05,.12),(.02,-.1),1))]),
 m6=dict(hem=[(0,P_((.0,-.06,-.04),(-.05,.05),(.04,-.1))),(3,P_((-.05,.05,-.10),(-.05,.05),(.05,-.15))),(4,P_((.12,.12,-.02),(-.1,.15),(-.01,.1),1,(-.2,-.2,0))),(9,P_((.14,.14,.02),(-.1,.18),(.02,.1),0,(-.25,-.25,0))),(12,P_((-.02,-.05,-.08),(.40,-.2),(.06,-.3),0,(-.30,-.2,0)))]))
BOIL=[.45,.92,1.07,1.0]
def quadros(i):  # lista de poses (uma por desenho) de cada personagem
    f=F[i[:2]]; c=CORTE[i]; n=max(1,round((c['b']-c['a'])*FPS)); fala=dict(h='her',j='jup',m='hem')[i[0]]; seq=[]; L={}
    for w in cenario.ATORES: L[w]=[((-99 if k==0 else round((f['w'][k][1]-c['a'])*FPS)-1),p) for k,p in ACT[i[:2]].get(w,OUVE[w])]
    pis={w:set() for w in L}
    for j,w in enumerate(L):
        r=random.Random(i+w); t=r.uniform(6,20)
        while t<n: pis[w].update((int(t),int(t)+1,int(t)+2)); t+=r.uniform(24,42)
    ant=[0,0]
    for q in range(n):
        t=c['a']+q/FPS; k=int((t-f['t0'])*24); e=max(f['env'][max(0,k):k+2] or [0]) if f['t0']-.04<=t<=f['t1'] else 0; cen=any(z['t0']<=t<z['t1'] for z in f['cen'])
        b=0 if e<.10 else 1 if e<.34 else 2 if e<.68 else 3; b=[1,3,2,3][q%4] if cen else b
        if b and ant==[b,b]: b=b-1
        ant=[ant[1],b]; fr={}
        for w,ks in L.items():
            j=max([x for x in range(len(ks)) if ks[x][0]<=q] or [0]); p1=ks[j][1]; p0=ks[j-1][1] if j else p1; u=BOIL[min(3,max(0,q-ks[j][0]))] if j else 1
            v=[a+(z-a)*u for a,z in zip(p0[:10],p1[:10])]; pal=p1[10]
            if q in pis[w]: pal=2 if q-1 in pis[w] and q+1 in pis[w] else max(1,pal)
            if w==fala: v[0]+=.045*(0 if e<.3 else .5 if e<.7 else 1)
            if cen and w==fala: v[0]+=.03*(-1)**q; v[8]+=.08*(-1)**q
            fr[w]=(b if w==fala else 0,pal,*[round(x/.01)*.01 for x in v[:3]],*[round(x/.05)*.05 for x in v[3:5]],*[round(x/.01)*.01 for x in v[5:7]],*[round(x/.02)*.02 for x in v[7:]])
        gv=0 if i not in('h8','j5') else 1.0 if i=='j5' else (lambda u: u*u*(3-2*u))(min(1,q/8))
        seq.append((tuple(sorted(fr.items())),round(gv,3)))
    return seq,L
s=reset(rapido=True); q=P(); m=mats(); gold=q['gold']; templo(m['templo'],gold); TT=mesa(m['mesa'],gold); VASO=anfora(TT,TEX); fala={x[-1] if x[0]=='x' else x[0] for x in IDS}; um=(BOCAS[0],)
R.seed(4); hercules(q,hr=(0,0,0),lid=(.22,.30),brow=((.28,.02),(.24,.05)),bocas=BOCAS if 'h' in fala else um); jupiter(q,hr=(0,0,0),bocas=BOCAS if 'j' in fala else um); hermes(q,hr=(0,0,0),bocas=BOCAS if 'm' in fala else um)
for a in ((-1.55,2.6,2.05,1.25,3),(1.45,2.2,1.55,.95,5),(-2.4,1.4,.3,1.2,7),(2.4,1.2,.3,1.2,8),(-1.2,2.4,.35,1.3,9),(1.2,2.9,.4,1.3,11),(0,-1.1,-.32,1.5,15),(-1.9,-1.2,-.25,1.1,16),(1.9,-1.4,-.25,1.1,17),(-3.4,7.5,6.0,1.5,12),(3.0,8,7.0,1.6,14)): nuvem(a[:3],a[3],a[4],m['nuvem'])
atmosfera(); light('AREA',(-1.4,-5.0,3.6),150,(1,.93,.84),1.2,(0,-.9,1.7)); s.render.use_persistent_data=True; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=94; AT=cenario.ATORES; cam=camera(*CAM['h1'][:3])
def enquadra(c): l,to,lens,fs=c; cam.location=l; cam.rotation_euler=(V(to)-V(l)).to_track_quat('-Z','Y').to_euler(); cam.data.lens=lens; cam.data.dof.use_dof=bool(fs); cam.data.dof.focus_distance=(V(to)-V(l)).length-(.45 if l[1]>-4 else .1); cam.data.dof.aperture_fstop=fs or 8
def aplica(k):
    for w,v in k[0]: AT[w].pose(v[0],v[1],v[5:7],v[2:5],v[7:9],(0,0,0),v[9:12])
    VASO.rotation_euler=(0,0,k[1]*math.pi); bpy.context.view_layer.update()
def na_tela(w):  # o ator aparece neste enquadramento?
    p=[proj(s,cam,o.matrix_world@V(c)) for o in AT[w].o+(list(AT[w].b.children_recursive) if AT[w].b else []) if o.type in('MESH','CURVE') and not o.hide_render for c in o.bound_box]; p=[q for q in p if q.z>0]
    return bool(p) and min(q.x for q in p)<1 and max(q.x for q in p)>0 and min(q.y for q in p)<1 and max(q.y for q in p)>0
tup=lambda a: tuple(map(tup,a)) if isinstance(a,(list,tuple)) else a
def caixa(i,k):  # área da tela ocupada pelo que se mexe
    P2=[]
    for w,v in k[0]:
        if w not in VIS: continue
        for o in AT[w].o+(list(AT[w].b.children_recursive) if AT[w].b else []):
            if o.type in('MESH','CURVE') and not o.hide_render: P2+=[proj(s,cam,o.matrix_world@V(c)) for c in o.bound_box]
    if i=='h8' and k[1]<1: P2+=[proj(s,cam,o.matrix_world@V(c)) for o in VASO.children for c in o.bound_box]
    return min(p.x for p in P2),max(p.x for p in P2),min(p.y for p in P2),max(p.y for p in P2)
for i in IDS:
    if i[0]=='x':
        w=dict(h='her',j='jup',m='hem')[i[1]]; s.render.resolution_x=s.render.resolution_y=360; s.render.film_transparent=True; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'; eu={AT[w].g.name}|{o.name for o in AT[w].g.children_recursive}; vis={}
        for o in s.objects:
            if o.type in('MESH','CURVE','FONT') and o.name not in eu: vis[o.name]=o.visible_camera; o.visible_camera=False
        c=AT[w].h.matrix_world.translation; enquadra(((c.x+.25,c.y-5.2,c.z+.10),(c.x,c.y,c.z+.10),85,None))
        for n,(b,p) in enumerate(((0,0),(1,0),(2,0),(3,0),(0,2))): AT[w].pose(b,p,(.05,.05),(.02,0,.10),(.02,0),(0,0,0),(0,0,0)); bpy.context.view_layer.update(); render(f'{OUT}/{i}_{n}.png',100,16)
        for n,v in vis.items(): s.objects[n].visible_camera=v
        s.render.film_transparent=False; s.render.resolution_x,s.render.resolution_y=1080,1920; s.render.image_settings.file_format='JPEG'; s.render.image_settings.color_mode='RGB'; s.render.image_settings.quality=94; continue
    if i=='zoom':
        N=round((CORTE['zoom']['b']-CORTE['zoom']['a']+.17)*24); enquadra(MEDIO); aplica((tuple((w,(0,0,*(.26 if w=='her' else .24,0,0),0,-.7,0,0,0,0,0)) for w in AT),0)); a,b=V(MEDIO[0]),V((-.034,-3.05,1.90)); ta,tb=V(MEDIO[1]),V((-.034,-1.4,1.80))
        for k in range(N+1): u=(k/N)**1.9; l=a.lerp(b,u); cam.location=l; cam.rotation_euler=(ta.lerp(tb,min(1,u*1.25))-l).to_track_quat('-Z','Y').to_euler(); cam.keyframe_insert('location',frame=k); cam.keyframe_insert('rotation_euler',frame=k)
        s.render.use_motion_blur=not PREVIA; s.render.motion_blur_shutter=.45
        for k in ((0,N//2,N-1) if PREVIA else range(N)): s.frame_set(k); render(f'{OUT}/zoom_{k:02d}.jpg',PCT,SPP)
        s.render.use_motion_blur=False; cam.animation_data_clear(); continue
    seq,L=quadros(i); enquadra(CAM[i]); aplica(seq[0]); VIS={w for w in AT if na_tela(w)}; ini=dict(seq[0][0]); seq=[(tuple((w,v if w in VIS else ini[w]) for w,v in k[0]),k[1]) for k in seq]; un=list(dict.fromkeys(seq)); print(f'== {i}: {len(seq)} desenhos, {len(un)} únicos',flush=True)
    if PREVIA:
        for j,t in enumerate(sorted({min(len(seq)-1,max(0,k+4)) for ks in L.values() for k,_ in ks})): aplica(seq[t]); render(f'{OUT}/pv_{i}_{j}.jpg',PCT,SPP)
        continue
    cx=[];bo=[]
    for k in un:
        aplica(k); cx.append(caixa(i,k)); w=dict(h='her',j='jup',m='hem')[i[0]]; M_=AT[w].h.matrix_world; a,b=(proj(s,cam,M_@V((x,-.52,-.29))) for x in (-.2,.2)); bo.append([round((a.x+b.x)/2,4),round(1-(a.y+b.y)/2,4),round(abs(b.x-a.x),4),round(-(b.y-a.y),4)])
    X,Y=round(1080*PCT/100),round(1920*PCT/100); g=.02; x0,x1=max(0,int((min(c[0] for c in cx)-g)*X)),min(X,int((max(c[1] for c in cx)+g)*X)+1); y0,y1=max(0,int((min(c[2] for c in cx)-g*.6)*Y)),min(Y,int((max(c[3] for c in cx)+g*.6)*Y)+1)
    reg=[x0,Y-y1,x1-x0,y1-y0]; velho={}
    if os.path.exists(f'{OUT}/{i}.json'):  # já filmado antes: aproveita os quadros de mesma pose (ex.: quando só a voz mudou)
        a=json.load(open(f'{OUT}/{i}.json')); o=a['reg']; g=f'{OUT}/antes'; os.makedirs(g,exist_ok=True); serve='poses' in a and (a['w'],a['h'])==(X,Y) and o[0]<=reg[0] and o[1]<=reg[1] and o[0]+o[2]>=reg[0]+reg[2] and o[1]+o[3]>=reg[1]+reg[3]
        for n in range(len(a['boca'])):
            v=f'{i}_{n:03d}.jpg'
            if os.path.exists(f'{OUT}/{v}'): os.replace(f'{OUT}/{v}',f'{g}/{v}')
            if serve and os.path.exists(f'{g}/{v}'): velho[tup(a['poses'][n])]=f'{g}/{v}'
        if serve: reg=o; x0,x1,y0,y1=o[0],o[0]+o[2],Y-o[1]-o[3],Y-o[1]
        for n,k in enumerate(un):
            if k in velho: shutil.copy(velho[k],f'{OUT}/{i}_{n:03d}.jpg')
        print(f'   reaproveitados {sum(k in velho for k in un)} de {len(un)}',flush=True)
    json.dump(dict(fps=FPS,w=X,h=Y,reg=reg,seq=[un.index(k) for k in seq],boca=bo,poses=un),open(f'{OUT}/{i}.json','w'))
    s.render.use_border=False; aplica(un[0]); velho or render(f'{OUT}/{i}_base.jpg',PCT,SPP); s.render.use_border=True; s.render.use_crop_to_border=True; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=x0/X,x1/X,y0/Y,y1/Y
    for n,k in enumerate(un):
        if os.path.exists(f'{OUT}/{i}_{n:03d}.jpg') and not (MODO=='piscada' and any(v[1] for _,v in k[0])): continue
        aplica(k); render(f'{OUT}/{i}_{n:03d}.jpg',PCT,SPP)
    s.render.use_border=False
print('FIM',','.join(IDS),flush=True)
