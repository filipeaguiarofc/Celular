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

def hercules(q, loc=(0,1.15,2.28), hr=(.10,0,.03), look=(-.05,-.25), lid=(.20,.33), brow=((.31,-.02),(.22,.04)), mouth=(.19,.13)):
    gold=q['gold']; g=empty(loc); h=empty((0,-.02,.65),hr,parent=g)
    rosto('her',q,h,mouth=mouth,look=look,lid=lid,brow=brow); cachos(h,q['her']['hair'],'her'); barba(h,q['her']['hair'],'her'); louro(h,gold,z=.34,r=.565)
    corpo('her',q,g,sh=1.0,ry=.62); sk=q['her']['skin']
    def bracos(bm):
        for x,e,p in ((-1,(-1.22,-.42,-1.02),(-.80,-1.28,-1.13)),(1,(1.24,-.42,-1.02),(.80,-1.28,-1.13))):
            add_sphere(bm,(x*.93,-.02,-.36),(.27,.26,.28)); add_cap(bm,(x*.98,-.06,-.45),e,.205,.165,8); add_sphere(bm,(x*1.10,-.24,-.70),(.20,.23,.22)); add_cap(bm,e,p,.165,.105,8); add_sphere(bm,(x*1.10,-.68,-1.03),(.15,.19,.15))
    sculpt(bracos,sk,g,vox=.022,it=4,name='bracos')
    for x in (-1,1): mao(g,sk,(x*.76,-1.38,-1.14),(.2,0,x*.45),1.25)
    return g

def atmosfera():
    s=bpy.context.scene; s.view_settings.look='AgX - Medium High Contrast'
    sky(top=(.05,.19,.50),mid=(.30,.55,.82),low=(1.0,.70,.42),strength=.62)
    light('AREA',(-5,-6,8),1250,(1,.84,.64),2.2,(0,1,2.4)); light('AREA',(6,-4,4.5),230,(.50,.70,1),4,(0,1,2.4)); light('AREA',(3.0,4.0,7.5),900,(1,.66,.34),2,(0,1.2,2.8)); light('AREA',(-3.2,4.0,6.5),420,(1,.72,.42),2,(-1,2,3.4))
