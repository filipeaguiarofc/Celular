# Os três juízes: Júpiter (mármore), Hércules (bronze), Hermes (metal polido)
from kit import *
R = random.Random(4)

def P():
    return dict(
        jup=dict(skin=mat('marmore', (.84,.82,.78), .34, veins=((.42,.43,.48), .55), sss=.15), hair=mat('marmore_b', (.90,.89,.87), .5)),
        her=dict(skin=mat('bronze', (.56,.27,.10), .30, 1, bump=(9,.06)), hair=mat('bronze_b', (.13,.06,.03), .36, 1)),
        hem=dict(skin=mat('prata', (.60,.76,.86), .30, 1), hair=mat('azul', (.02,.16,.36), .28, 1)),
        gold=mat('ouro', (1.0,.62,.18), .22, 1), robe=mat('toga', (.012,.012,.018), .42, sheen=.35), white=mat('linho', (.86,.85,.82), .7),
        eye=mat('olho', (.93,.91,.86), .12, coat=1), pup=mat('pupila', (.01,.01,.015), .08, coat=1), dark=mat('boca', (.10,.012,.015), .5),
        teeth=mat('dente', (.92,.90,.84), .25), tongue=mat('lingua', (.55,.10,.10), .4))

def half(bm_build, co, no):  # corta por plano e fecha
    bm = bmesh.new(); bm_build(bm)
    g = bm.verts[:]+bm.edges[:]+bm.faces[:]
    r = bmesh.ops.bisect_plane(bm, geom=g, plane_co=co, plane_no=no, clear_outer=True)
    e = [x for x in r['geom_cut'] if isinstance(x, bmesh.types.BMEdge)]
    if e: bmesh.ops.edgeloop_fill(bm, edges=e)
    return bm

BOCAS = ((.15,.035),(.17,.075),(.17,.115),(.155,.17))  # fechada, pequena, média, aberta
def rosto(who, q, par, mouth=(.17,.13), look=(0,0), lid=(.35,.35), lidtilt=0, brow=((.27,0),(.27,0)), low=0, bocas=None):
    K = q[who]; sk = K['skin']; broad = {'jup':1.0,'her':1.04,'hem':.93}[who]
    def cr(bm):
        add_sphere(bm, (0,.03,.08), (.50*broad,.50,.52)); add_sphere(bm, (0,-.10,-.24), (.40*broad,.38,.32))
        if who == 'her': add_sphere(bm, (0,-.24,-.40), (.27,.22,.16))
        else: add_sphere(bm, (0,-.27,-.42), (.17,.16,.13))
        for s in (-1,1):
            k_ = .80 if who == 'hem' else 1; add_sphere(bm, (s*.25,-.33*(1.04 if who == 'hem' else 1),-.14), (.15*k_,.13*k_,.13*k_)); add_sphere(bm, (s*.17,-.43,.23), (.17,.08*k_,.06), (0,s*.12,0))
            add_sphere(bm, (s*.50*broad,.02,-.02), (.07,.11,.15), (0,0,s*.35)); add_sphere(bm, (s*.075,-.53,-.10), (.05,.06,.045))
        add_cap(bm, (0,-.47,.20), (0,-.60,-.07), .055, .085)
        add_cyl(bm, (0,.05,-.62), .27*broad, .24*broad, .5)
    h = sculpt(cr, sk, par, vox=.018, it=9 if who == 'hem' else 5, name='cranio_'+who); L = list(bocas or [mouth]); base = h.data.copy()
    for i, (w, hh) in enumerate(L):  # boca escavada de verdade; no boneco animado, uma cabeça por posição
        o = h if i == 0 else link(bpy.data.objects.new('cranio_'+who, base.copy()), None, par); P_ = [o]; mz = -.27
        if hh > 0:
            bm = half(lambda b: add_sphere(b, (0,-.42,mz), (w,.26,hh), u=32, v=24), (0,0,mz+hh*.30), (0,0,1)); c = obj(bm, q['dark'], par)
            b = o.modifiers.new('b','BOOLEAN'); b.object = c; b.solver = 'EXACT'; b.material_mode = 'TRANSFER'; c.hide_render = True; c.display_type = 'WIRE'
            t = half(lambda b: add_sphere(b, (0,-.33,mz), (w*.98,.215,hh*1.0), u=32, v=24), (0,0,mz+hh*.30), (0,0,1))
            g = t.verts[:]+t.edges[:]+t.faces[:]; bmesh.ops.bisect_plane(t, geom=g, plane_co=(0,0,mz+hh*.30-.045), plane_no=(0,0,-1), clear_outer=True); P_.append(obj(t, q['teeth'], par))
            P_.append(shape(lambda b: add_sphere(b, (0,-.30,mz-hh*.75), (w*.62,.18,hh*.42)), q['tongue'], par))
            if bocas:
                bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me; bpy.data.objects.remove(c)
        if bocas:
            for k in P_: k['boca'] = i
    ez = .06
    for i, s in enumerate((-1,1)):
        e = (s*.195*broad, -.405, ez); r = .142
        shape(lambda b: add_sphere(b, e, r, u=32, v=24), q['eye'], par)
        o = shape(lambda b: add_sphere(b, (0,0,0), (.066,.066,.028), u=32, v=16), q['pup'], par); o['olho'] = (*e, r, s, 0)
        k = shape(lambda b: add_sphere(b, (0,0,0), (.016,.016,.01)), q['eye'], par); k['olho'] = (*e, r, s, 1); olhar((o,k), look)
        for st, L_ in enumerate((lid[i],.60,.93) if bocas else (lid[i],)):
            n = V((s*lidtilt*(st == 0), -.15, 1)).normalized()
            bm = half(lambda b: add_sphere(b, e, r*(1.09+.004*st), u=32, v=24), V(e)+V((0,0,r*(1-2*L_))), -n); o = obj(bm, sk, par)
            if bocas: o['palp'] = st
        if low: bm = half(lambda b: add_sphere(b, e, r*1.07, u=32, v=24), V(e)-V((0,0,r*(1-2*low))), n); obj(bm, sk, par)
        bz, bt = brow[i]; a = [(s*.05,-.545,ez+bz-.02-bt*.6), (s*.16,-.575,ez+bz+.015-bt*.1), (s*.27,-.52,ez+bz+.02+bt*.4), (s*.37,-.40,ez+bz-.03+bt*.8)]
        o = curve(a, .042 if who=='hem' else .05, q['white'] if who=='hem' else K['hair'], par, taper=[.9,1.1,.95,.35]); o['sobr'] = (s, s*.21, -.53, ez+bz)
    return h

def olhar(P_, look, palp=0):
    for o in P_:
        x, y, z, r, s, brilho = o['olho']; d = V((look[0]*.55+s*-.05, -1, look[1]*.55)).normalized()
        o.location = V((x,y,z))+((d+V((-.13,0,-.05 if palp else .15))).normalized()*(r+.008) if brilho else d*(r-.018)); o.rotation_euler = d.to_track_quat('Z','Y').to_euler()

def gira(o, piv, rot, mais=(0,0,0)):  # gira o objeto em torno de um ponto
    e = Euler(rot); o.rotation_euler = e; o.location = V(piv)-e.to_matrix()@V(piv)+V(mais)

class Ator:  # boneco: cabeça, olhos, boca, sobrancelhas, um braço
    def __init__(s, g, h, braco=None, piv=(0,0,0)): s.g, s.h, s.b, s.piv = g, h, braco, piv; s.o = list(h.children_recursive); s.loc = V(g.location); s.rg = tuple(g.rotation_euler)
    def pose(s, boca=0, palp=0, look=(0,0), rot=(0,0,0), sobr=(0,0), corpo=(0,0,0), braco=(0,0,0)):
        olhar([o for o in s.o if 'olho' in o], look, palp); s.h.rotation_euler = rot; s.g.location = s.loc+V(corpo)
        for o in s.o:
            if 'boca' in o: o.hide_render = o['boca'] != boca
            elif 'palp' in o: o.hide_render = o['palp'] != palp
            elif 'olho' in o: o.hide_render = palp == 2 or (palp == 1 and o['olho'][5] > 0)  # nada atravessa a pálpebra
            elif 'sobr' in o: k = o['sobr']; gira(o, k[1:], (0,-k[0]*sobr[1],0), (0,0,sobr[0]))
        if s.b: gira(s.b, s.piv, braco)

def cachos(par, m, who):
    def b(bm):
        n = 150 if who == 'jup' else 170; g = math.pi*(3-math.sqrt(5))
        for i in range(n):
            z = 1-2*(i+.5)/n; rr = math.sqrt(1-z*z); x, y = rr*math.cos(i*g), rr*math.sin(i*g)
            if y < -.30 and z < .60: continue
            if who == 'her' and z < -.30: continue
            if who == 'jup' and (z < -.72 or (y < -.05 and z < .25)): continue
            if who == 'her' and y < 0 and z < .22: continue
            k = 1.03 if who == 'her' else 1.10; s = (.082 if who == 'her' else .115)*R.uniform(.85,1.2)
            add_sphere(bm, (x*.52*k, .03+y*.52*k, .08+z*.54*k), s, u=14, v=10)
        add_sphere(bm, (0,.10,.12), (.50,.47,.52))
    return sculpt(b, m, par, vox=.017, it=2, name='cabelo')

def barba(par, m, who):
    def b(bm):
        if who == 'jup':
            for j in range(7):
                z = -.20-j*.105; A = math.radians(112-j*13); n = max(3, int(13-j*1.4))
                for i in range(n):
                    a = -A+2*A*i/(n-1); rad = .47-.018*j+(.05 if j > 2 else 0)
                    if j < 2 and abs(a) < math.radians(33): continue
                    x, y = math.sin(a)*rad*(1-.05*j), -math.cos(a)*rad*(.98+.03*j)+.02
                    add_sphere(bm, (x,y,z+R.uniform(-.02,.02)-(.05 if abs(a)<.3 else 0)), (.095,.09,.105) if j < 5 else (.085,.085,.11), u=14, v=10)
            add_sphere(bm, (0,-.30,-.62), (.22,.16,.26))
        else:
            for j in range(3):
                z = -.22-j*.10; A = math.radians(105-j*16); n = 21-j*3
                for i in range(n):
                    a = -A+2*A*i/(n-1); rad = .425-.012*j
                    if j < 2 and abs(a) < math.radians(29): continue
                    add_sphere(bm, (math.sin(a)*rad*1.02,-math.cos(a)*rad*1.04-.02*j,z), .060, u=12, v=8)
            for i in range(9): add_sphere(bm, (-.2+i*.05,-.40+abs(i-4)*.012,-.53), .058, u=12, v=8)
    o = sculpt(b, m, par, vox=.015, it=2, name='barba')
    s = 1.0 if who == 'jup' else .62
    for k in (-1,1): curve([(k*.015,-.60,-.165),(k*.10*s,-.62,-.175),(k*.23*s,-.55,-.24),(k*.34*s,-.44,-.30 if who=='jup' else -.27)], .052 if who=='jup' else .036, m, par, taper=[.7,1.25,1.0,.25])
    return o

def louro(par, gold, z=.33, r=.535, tilt=-.10):
    g = empty((0,.02,z), (tilt,0,0), parent=par)
    def b(bm):
        for s in (-1,1):
            for i in range(9):
                a = math.radians(14+i*17); x, y = s*math.sin(a)*r, -math.cos(a)*r
                for k in (-1,1): add_sphere(bm, (x*1.02,y*1.02,k*.052+.01), (.024,.085,.036), (k*.55, .25*s, -s*a+math.pi/2*0+s*math.radians(90)), u=12, v=8)
    shape(b, gold, g); return g

def capacete(par, q):
    g = empty((0,.02,.20), (-.12,0,0), parent=par); K = q['hem']
    lathe([(.535,.0),(.545,.05),(.52,.18),(.44,.31),(.30,.41),(.12,.455),(.01,.46)], K['hair'], g)
    lathe([(.50,.0),(.66,-.035),(.68,-.015),(.66,.005),(.52,.055)], q['gold'], g)
    for s in (-1,1):
        w = empty((s*.52,.03,.10), (0,0,s*-.18), parent=g)
        for i,(L,a) in enumerate(((.62,62),(.60,46),(.52,30),(.42,14),(.30,-2))):
            t = math.radians(a); d = V((s*math.cos(t),.18,math.sin(t)))
            o = shape(lambda b: add_sphere(b, (0,0,0), (.030,.075,L/2), u=16, v=14), q['white'], w); o.location = d*(L/2)+V((0,.035*i,-.02*i)); o.rotation_euler = d.to_track_quat('Z','Y').to_euler()
        shape(lambda b: add_sphere(b, (0,0,.02), (.10,.12,.12)), q['gold'], w)
    # fones sem fio
    for s in (-1,1): shape(lambda b: (add_sphere(b, (s*.505,-.075,-.05), .046), add_cap(b, (s*.51,-.095,-.06), (s*.50,-.125,-.20), .024, .019)), q['white'], par)

def mao(par, m, loc, rot=(0,0,0), sc=1, kind='punho'):
    g = empty(loc, rot, sc, par)
    def b(bm):
        add_sphere(bm, (0,0,0), (.115,.085,.12))
        for i in range(4):
            x = -.085+i*.057
            if kind == 'punho': add_cap(bm, (x,-.05,.075), (x,-.10,-.02), .036, .036, 4); add_cap(bm, (x,-.10,-.02), (x,-.03,-.06), .034, .03, 3)
            else: add_cap(bm, (x,0,.09), (x*1.25,-.02,.235-abs(i-1.4)*.025), .034, .028, 5)
        if kind == 'punho': add_cap(bm, (-.11,-.03,-.01), (-.02,-.135,.03), .038, .033, 5)
        else: add_cap(bm, (-.10,0,-.01), (-.19,-.03,.09), .038, .030, 5)
    sculpt(b, m, g, vox=.012, it=2, name='mao'); return g

def corpo(who, q, par, sh=.80, H=2.2, ry=.70):
    f = lambda a, z: 1+.030*min(1,-z/1.0)*math.sin(11*a+z*1.3)+.016*min(1,-z)*math.sin(23*a-z*2)
    prof = [(.20,.02),(.30,-.03),(sh*.72,-.12),(sh*.94,-.24),(sh,-.42),(sh*.98,-.75),(sh*.94,-1.2),(sh*1.02,-1.7),(sh*1.16,-H)][::-1]
    lathe(prof, q['robe'], par, seg=160, fold=f, ry=ry)
    # gola dourada e peitilho
    o = lathe([(.27,-.02),(.34,-.06),(.36,-.02),(.31,.03),(.26,.03)], q['gold'], par, ry=.92); o.rotation_euler = (.12,0,0)
    def jab(bm):
        def yy(z): 
            for (z0,r0),(z1,r1) in (((0,.36),(-.12,.72)),((-.12,.72),(-.24,.94)),((-.24,.94),(-.42,1.0)),((-.42,1.0),(-2,1.0))):
                if z1 <= z <= z0: return -(r0+(r1-r0)*(z-z0)/(z1-z0))*sh*ry
        for i in range(9):
            z = -.09-i*.066
            for s in (-1,0,1): add_sphere(bm, (s*(.030+.009*i), yy(z)-.012-(.020 if s==0 else 0), z), (.052+.004*i,.032,.052), u=14, v=10)
    if who != 'her': sculpt(jab, q['white'], par, vox=.012, it=2)

def manga(par, m, a, b, r0=.20, r1=.27, trim=None):  # manga larga de toga
    a, b = V(a), V(b); d = b-a; L = d.length; o = empty(a, d.to_track_quat('Z','Y').to_euler(), parent=par)
    lathe([(r0*.6,-.10),(r0,0),(r0*1.02,L*.4),(r1,L*.92),(r1*1.02,L),(r1*.80,L*.97)], m, o, seg=72, fold=lambda t,z: 1+.05*max(0,z/L)*math.sin(7*t))
    if trim: lathe([(r1*.99,L*.93),(r1*1.045,L*.94),(r1*1.045,L*1.0),(r1*.98,L*1.01)], trim, o, seg=72, fold=lambda t,z: 1+.05*max(0,z/L)*math.sin(7*t))

def raio(par, gold, loc, rot=(0,0,0), sc=1):
    g = empty(loc, rot, sc, par); pts = [(-.05,.62),(.17,.62),(.06,.20),(.22,.20),(-.10,-.66),(.01,-.08),(-.17,-.08)]
    bm = bmesh.new(); f = [bm.verts.new((x,-.045,z)) for x,z in pts]; k = [bm.verts.new((x,.045,z)) for x,z in pts]; n = len(pts)
    bm.faces.new(f); bm.faces.new(k[::-1])
    for i in range(n): bm.faces.new((f[(i+1)%n], f[i], k[i], k[(i+1)%n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); o = obj(bm, gold, g, shade=False); bevel(o, .016, 2); return g
