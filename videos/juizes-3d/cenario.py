# Cenário: estúdio-templo, mesa redonda e maquete de Brasília
from juizes import *
import os; FT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fontes', '')
CINZEL = FT+'cinzel-latin-900-normal.ttf'; ANTON = FT+'anton-latin-400-normal.ttf'

def coluna(loc, h=5.2, r=.34, m=None, par=None):
    g = empty(loc, parent=par); fl = lambda a, z: 1-.055*abs(math.sin(10*a))
    n = 14; prof = [(r*(1-.16*(i/n)**1.4), .22+(h-.55)*i/n) for i in range(n+1)]
    lathe(prof, m, g, seg=160, fold=fl)
    lathe([(r*1.32,0),(r*1.34,.05),(r*1.30,.11),(r*1.12,.13),(r*1.16,.18),(r*1.05,.23)], m, g, seg=64)
    lathe([(r*.86,h-.36),(r*.92,h-.32),(r*.88,h-.30),(r*1.18,h-.17),(r*1.2,h-.14)], m, g, seg=64)
    bevel(shape(lambda b: add_box(b, (0,0,h-.07), (r*2.55,r*2.55,.14)), m, g, shade=False), .015); return g

def nuvem(loc, sc=1, seed=1, m=None, flat=.62, par=None):
    r = random.Random(seed)
    def b(bm):
        for i in range(13):
            x = r.uniform(-1,1); add_sphere(bm, (x, r.uniform(-.35,.35), r.uniform(0,.35)*(1-abs(x))), r.uniform(.28,.52)*(1.15-.55*abs(x)), u=16, v=12)
    o = sculpt(b, m, par, vox=.055, it=3, name='nuvem'); o.location = loc; o.scale = (sc, sc*.85, sc*flat*1.25); return o

def templo(mm, gold, nome='PLANTÃO DO OLIMPO', y=4.6):
    g = empty((0,y,0))
    for x in (-3.6,-2.16,2.16,3.6): coluna((x,0,.3), 5.3, .36, mm, g)
    for x in (-.72,.72): coluna((x,1.6,.3), 5.3, .30, mm, g)
    for i,(w,z) in enumerate(((9.6,.0),(9.2,.1),(8.8,.2))): bevel(shape(lambda b: add_box(b, (0,.6,z+.05), (w,3.4+(2-i)*.4,.1)), mm, g, shade=False), .015)
    bevel(shape(lambda b: add_box(b, (0,.4,5.92), (8.7,1.7,.64)), mm, g, shade=False), .02)
    bevel(shape(lambda b: add_box(b, (0,.35,6.30), (9.1,2.0,.14)), mm, g, shade=False), .02)
    bm = bmesh.new(); W, H = 4.5, 1.75
    for yy, k in ((-.62,1),(1.2,1)):
        pass
    a = [bm.verts.new((x,-.55,z)) for x,z in ((-W,6.37),(W,6.37),(0,6.37+H))]; c = [bm.verts.new((v.co.x,1.2,v.co.z)) for v in a]
    bm.faces.new(a); bm.faces.new(c[::-1]); [bm.faces.new((a[(i+1)%3],a[i],c[i],c[(i+1)%3])) for i in range(3)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); obj(bm, mm, g, shade=False)
    for s in (-1,1):
        L = math.hypot(W,H); t = math.atan2(H,W); o = shape(lambda b: add_box(b, (0,0,0), (L+.35,2.0,.16)), mm, g, shade=False); o.location = (s*W/2,.3,6.37+H/2+.10); o.rotation_euler = (0,s*t,0); bevel(o, .02)
    text(nome, .385, mat('letra',(.07,.035,.015),.35,.6), (0,-.50,5.92), parent=g, font=CINZEL, ext=.035, bev=.008, sp=1.02)
    return g

def mesa(mm, gold, loc=(0,-.9,0), r=1.62, z=1.0):
    g = empty(loc)
    lathe([(r*.96,z-.17),(r,z-.14),(r,z-.03),(r*.985,z)], mm, g, seg=128); lathe([(r*1.004,z-.12),(r*1.012,z-.105),(r*1.012,z-.065),(r*1.004,z-.05)], gold, g, seg=128)
    lathe([(.62,0),(.64,.08),(.50,.12),(.40,.20),(.36,.5),(.42,z-.3),(.66,z-.18)], mm, g, seg=96, fold=lambda a,zz: 1-.03*abs(math.sin(12*a)))
    return g

def maquete(par, z, q, m):  # Praça dos Três Poderes em miniatura
    g = empty((0,0,z), parent=par)
    lathe([(1.30,0),(1.30,.055),(1.275,.07)], m['terra'], g, seg=96); lathe([(1.22,.07),(1.22,.085),(1.21,.09)], m['grama'], g, seg=96)
    c = empty((0,.42,.09), parent=g)  # Congresso
    B = lambda loc, sc, mm=m['branco'], w=.006, p=c: bevel(shape(lambda b: add_box(b, loc, sc), mm, p, shade=False), w, 2)
    B((0,0,.06), (1.25,.34,.045)); B((0,0,.02), (1.16,.26,.05), m['vidro'])
    for s in (-1,1): B((s*.055,.03,.42), (.062,.17,.70));
    B((0,.03,.40), (.07,.07,.05))
    for s in (-1,1): B((s*.0245,.03,.42), (.004,.15,.68), m['vidro'], .001)
    bm = half(lambda b: add_sphere(b, (-.36,0,.082), (.135,.135,.095), u=40, v=24), (0,0,.082), (0,0,-1)); obj(bm, m['branco'], c)
    lathe([(.07,.082),(.12,.10),(.165,.135),(.19,.175),(.178,.177),(.15,.14),(.10,.112),(.02,.105)], m['branco'], c, seg=64, loc=(.36,0,0))
    t = empty((.60,-.42,.09), (0,0,-.5), parent=g)  # STF
    B((0,0,.02), (.52,.40,.03), p=t); B((0,0,.135), (.30,.20,.20), m['vidro'], p=t); B((0,0,.245), (.50,.36,.028), p=t)
    for i in range(5):
        for s in (-1,1):
            x = -.20+i*.10; curve([(x,s*.175,.235),(x,s*.150,.16),(x,s*.172,.08),(x,s*.190,.03)], .0085, m['branco'], t, taper=[1.5,.7,.8,1.3])
    return g

def peao(par, loc, m, sc=1):
    return lathe([(r*sc,z*sc) for r,z in ((.075,0),(.08,.012),(.074,.03),(.05,.045),(.036,.09),(.030,.14),(.044,.155),(.030,.168),(.045,.185),(.057,.215),(.052,.25),(.034,.272),(.006,.28))], m, par, seg=40, loc=loc)

def mats():
    return dict(templo=mat('templo', (.80,.74,.65), .55, veins=((.52,.45,.38), .22)), mesa=mat('mesa', (.80,.78,.74), .16, veins=((.30,.31,.36), .8), coat=.6),
        terra=mat('terra', (.42,.13,.055), .8), grama=mat('grama', (.13,.30,.07), .85, bump=(60,.5)), branco=mat('branco', (.88,.88,.86), .4), vidro=mat('vidro', (.03,.06,.09), .08, coat=1),
        nuvem=mat('nuvem', (.95,.92,.90), .9, sss=.3), verm=mat('verm', (.62,.03,.03), .3, coat=.6), verde=mat('verde', (.04,.42,.13), .3, coat=.6), papel=mat('papel', (.86,.80,.68), .8), autos=mat('autos', (.70,.20,.30), .7))

ATORES = {}
def hercules(q, loc=(0,1.15,2.28), hr=(.10,0,.03), look=(-.05,-.25), lid=(.20,.33), brow=((.31,-.02),(.22,.04)), mouth=(.19,.13), bocas=None):
    gold=q['gold']; g=empty(loc); h=empty((0,-.02,.65),hr,parent=g)
    rosto('her',q,h,mouth=mouth,look=look,lid=lid,brow=brow,bocas=bocas); cachos(h,q['her']['hair'],'her'); barba(h,q['her']['hair'],'her'); louro(h,gold,z=.34,r=.565)
    corpo('her',q,g,sh=1.0,ry=.62); sk=q['her']['skin']
    def bracos(bm):
        for x,e,p in ((-1,(-1.22,-.42,-1.02),(-.80,-1.28,-1.13)),(1,(1.24,-.42,-1.02),(.80,-1.28,-1.13))):
            add_sphere(bm,(x*.93,-.02,-.36),(.27,.26,.28)); add_cap(bm,(x*.98,-.06,-.45),e,.205,.165,8); add_sphere(bm,(x*1.10,-.24,-.70),(.20,.23,.22)); add_cap(bm,e,p,.165,.105,8); add_sphere(bm,(x*1.10,-.68,-1.03),(.15,.19,.15))
    sculpt(bracos,sk,g,vox=.022,it=4,name='bracos')
    for x in (-1,1): mao(g,sk,(x*.76,-1.38,-1.14),(.2,0,x*.45),1.25)
    ATORES['her']=Ator(g,h); return g

def jupiter(q, loc=(-1.42,2.35,3.55), hr=(.22,.05,.12), look=(.35,-.35), mouth=(.13,.09), bocas=None):
    gold=q['gold']; g=empty(loc,(0,0,.12)); h=empty((0,-.02,.62),hr,parent=g)
    rosto('jup',q,h,mouth=mouth,look=look,lid=(.32,.32),lidtilt=-.35,brow=((.21,.10),(.21,.10)),bocas=bocas); cachos(h,q['jup']['hair'],'jup'); barba(h,q['jup']['hair'],'jup'); louro(h,gold,z=.36,r=.60)
    corpo('jup',q,g,sh=.86); b=empty(parent=g); manga(b,q['robe'],(-.70,-.05,-.30),(-.98,-.55,.30),trim=gold); mao(b,q['jup']['skin'],(-1.03,-.66,.44),(.35,0,.2),1.15); raio(b,gold,(-1.05,-.80,.62),(.1,.35,.1),1.0)
    manga(g,q['robe'],(.68,-.05,-.36),(.52,-.72,-.78),trim=gold); mao(g,q['jup']['skin'],(.42,-.86,-.80),(1.0,0,-.6),1.1); ATORES['jup']=Ator(g,h,b,(-.70,-.05,-.30)); return g

def hermes(q, loc=(1.40,1.95,3.30), hr=(.16,-.10,-.08), look=(-.45,-.25), mouth=(.18,.11), bocas=None):
    gold=q['gold']; g=empty(loc,(.05,-.16,-.16)); h=empty((0,-.02,.60),hr,parent=g)
    rosto('hem',q,h,mouth=mouth,look=look,lid=(.34,.18),low=.12,brow=((.22,.02),(.31,-.02)),bocas=bocas); capacete(h,q)
    corpo('hem',q,g,sh=.72); b=empty(parent=g); manga(b,q['robe'],(.60,-.05,-.30),(.80,-.62,-.02),r0=.17,r1=.24,trim=gold); mao(b,q['hem']['skin'],(.84,-.74,.10),(.2,0,-.2),1.05)
    ph=empty((.84,-.86,.26),(.15,0,-.25),parent=b); bevel(shape(lambda b:add_box(b,(0,0,0),(.24,.035,.48)),mat('fone',(.02,.02,.025),.2,coat=1),ph,shade=False),.02); shape(lambda b:add_box(b,(0,.019,0),(.21,.003,.44)),mat('tela',(.25,.65,1),.3,emit=3),ph,shade=False); bevel(shape(lambda b:add_box(b,(-.05,-.022,.16),(.10,.02,.10)),mat('lente',(.05,.05,.06),.25,coat=1),ph,shade=False),.012); shape(lambda b:[add_sphere(b,(x,-.032,z),(.017,.008,.017),u=16,v=10) for x,z in ((-.072,.182),(-.028,.182),(-.072,.138))],mat('vidro_l',(.10,.16,.24),.05,coat=1),ph); text('H',.16,gold,(0,-.021,-.05),parent=ph,font=CINZEL,ext=.003,bev=.001)
    manga(g,q['robe'],(-.58,-.05,-.36),(-.50,-.70,-.66),r0=.17,r1=.24,trim=gold); mao(g,q['hem']['skin'],(-.46,-.84,-.66),(1.1,0,.5),1.0,'aberta'); ATORES['hem']=Ator(g,h,b,(.60,-.05,-.30)); return g

def anfora(par, tex, loc=(0,0,1.0), sc=1):  # vaso com a pintura do julgado; o centro da arte fica de frente
    g = empty(loc, sc=sc, parent=par); K = [(.135,.06),(.20,.16),(.33,.36),(.45,.60),(.50,.80),(.485,.95),(.40,1.07),(.26,1.15),(.17,1.19)]
    Q = [K[0]]+K+[K[-1]]; perfil = []
    for a,b,c,d in zip(Q,Q[1:],Q[2:],Q[3:]):
        for k in range(10):
            t = k/10; perfil.append(tuple(.5*(2*b[i]+(c[i]-a[i])*t+(2*a[i]-5*b[i]+4*c[i]-d[i])*t*t+(3*b[i]-a[i]-3*c[i]+d[i])*t**3) for i in (0,1)))
    perfil.append(K[-1]); L = [0]
    for a,b in zip(perfil,perfil[1:]): L.append(L[-1]+math.dist(a,b))
    seg = 192; bm = bmesh.new(); uv = bm.loops.layers.uv.new('uv')
    an = [[bm.verts.new((r*math.cos(t),r*math.sin(t),z)) for t in (math.pi/2+2*math.pi*i/seg for i in range(seg+1))] for r,z in perfil]
    for j in range(len(perfil)-1):
        for i in range(seg):
            f = bm.faces.new((an[j][i],an[j][i+1],an[j+1][i+1],an[j+1][i]))
            for l,(u,v) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[uv].uv = (u/seg, L[v]/L[-1])
    k = mat('ceramica', (.7,.35,.15), .34, coat=.35); nt = k.node_tree; im = nt.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(tex); nt.links.new(im.outputs['Color'], nt.nodes['Principled BSDF'].inputs['Base Color'])
    obj(bm, k, g, name='anfora'); vz = mat('verniz', (.012,.009,.008), .18, coat=.8)
    lathe([(.24,0),(.25,.03),(.22,.055),(.13,.065)], vz, g, seg=96); lathe([(.175,1.18),(.14,1.24),(.132,1.34),(.15,1.42),(.225,1.455),(.235,1.50),(.215,1.52),(.15,1.49)], vz, g, seg=96)
    for s in (-1,1): curve([(s*.13,0,1.37),(s*.30,0,1.43),(s*.47,0,1.36),(s*.48,0,1.18),(s*.41,0,1.04)], .036, vz, g)
    return g

def atmosfera():
    s=bpy.context.scene; s.view_settings.look='AgX - Medium High Contrast'
    sky(top=(.05,.19,.50),mid=(.30,.55,.82),low=(1.0,.70,.42),strength=.62)
    light('AREA',(-5,-6,8),1250,(1,.84,.64),2.2,(0,1,2.4)); light('AREA',(6,-4,4.5),230,(.50,.70,1),4,(0,1,2.4)); light('AREA',(3.0,4.0,7.5),900,(1,.66,.34),2,(0,1.2,2.8)); light('AREA',(-3.2,4.0,6.5),420,(1,.72,.42),2,(-1,2,3.4))
