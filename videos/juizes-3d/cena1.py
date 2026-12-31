import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cenario import *
PCT,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset(); q=P(); m=mats(); gold=q['gold']
templo(m['templo'],gold)
T=mesa(m['mesa'],gold); maquete(T,1.0,q,m)
hercules(q)
# --- Júpiter no alto, à esquerda, sobre a nuvem
g=empty((-1.42,2.35,3.55),(0,0,.12)); h=empty((0,-.02,.62),(.22,.05,.12),parent=g)
rosto('jup',q,h,mouth=(.13,.09),look=(.35,-.35),lid=(.32,.32),lidtilt=-.35,brow=((.21,.10),(.21,.10))); cachos(h,q['jup']['hair'],'jup'); barba(h,q['jup']['hair'],'jup'); louro(h,gold,z=.36,r=.60)
corpo('jup',q,g,sh=.86); manga(g,q['robe'],(-.70,-.05,-.30),(-.98,-.55,.30),trim=gold); mao(g,q['jup']['skin'],(-1.03,-.66,.44),(.35,0,.2),1.15); raio(g,gold,(-1.05,-.80,.62),(.1,.35,.1),1.0)
manga(g,q['robe'],(.68,-.05,-.36),(.52,-.72,-.78),trim=gold); mao(g,q['jup']['skin'],(.42,-.86,-.80),(1.0,0,-.6),1.1)
# --- Hermes flutuando à direita
g=empty((1.40,1.95,3.30),(.05,-.16,-.16)); h=empty((0,-.02,.60),(.16,-.10,-.08),parent=g)
rosto('hem',q,h,mouth=(.18,.11),look=(-.45,-.25),lid=(.34,.18),low=.12,brow=((.22,.02),(.31,-.02))); capacete(h,q)
corpo('hem',q,g,sh=.72); manga(g,q['robe'],(.60,-.05,-.30),(.80,-.62,-.02),r0=.17,r1=.24,trim=gold); mao(g,q['hem']['skin'],(.84,-.74,.10),(.2,0,-.2),1.05)
ph=empty((.84,-.86,.26),(.15,0,-.25),parent=g); bevel(shape(lambda b:add_box(b,(0,0,0),(.24,.035,.48)),mat('fone',(.02,.02,.025),.2,coat=1),ph,shade=False),.02); shape(lambda b:add_box(b,(0,.019,0),(.21,.003,.44)),mat('tela',(.25,.65,1),.3,emit=3),ph,shade=False)
manga(g,q['robe'],(-.58,-.05,-.36),(-.50,-.70,-.66),r0=.17,r1=.24,trim=gold); mao(g,q['hem']['skin'],(-.46,-.84,-.66),(1.1,0,.5),1.0,'aberta')
# nuvens
for a in ((-1.55,2.6,2.05,1.25,3),(1.45,2.2,1.55,.95,5),(-2.6,1.2,.25,1.2,7),(2.5,1.0,.2,1.15,8),(-1.2,2.4,.35,1.3,9),(1.2,2.9,.4,1.3,11),(-4.2,7.5,8.2,1.6,12),(3.2,9,9.6,1.7,14),(0,-1.0,-.30,1.5,15),(-1.9,-1.2,-.25,1.1,16),(1.9,-1.4,-.25,1.1,17)): nuvem(a[:3],a[3],a[4],m['nuvem'])
atmosfera(); light('AREA',(0,-4.2,4.8),110,(1,.93,.82),1.2,(0,-.9,1.0))
pm=mat('peao_c',(.62,.60,.56),.35,coat=.4)
for i,(x,y) in enumerate(((-.78,-.10),(-.62,-.28),(-.90,-.34),(-.42,-.46),(-.70,-.55),(-.30,-.18))): peao(T,(x,y,1.09),pm,.92)
peao(T,(.02,-.62,1.09),m['verm'],1.25)
camera((-.06,-9.9,4.30),(-.06,.3,2.98),lens=44.5)
render(OUT,PCT,SPP)
