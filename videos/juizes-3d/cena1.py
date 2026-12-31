import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cenario import *
PCT,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset(); q=P(); m=mats(); gold=q['gold']
templo(m['templo'],gold)
T=mesa(m['mesa'],gold); maquete(T,1.0,q,m)
hercules(q)
jupiter(q); hermes(q)
# nuvens
for a in ((-1.55,2.6,2.05,1.25,3),(1.45,2.2,1.55,.95,5),(-2.6,1.2,.25,1.2,7),(2.5,1.0,.2,1.15,8),(-1.2,2.4,.35,1.3,9),(1.2,2.9,.4,1.3,11),(-4.2,7.5,8.2,1.6,12),(3.2,9,9.6,1.7,14),(0,-1.0,-.30,1.5,15),(-1.9,-1.2,-.25,1.1,16),(1.9,-1.4,-.25,1.1,17)): nuvem(a[:3],a[3],a[4],m['nuvem'])
atmosfera(); light('AREA',(0,-4.2,4.8),110,(1,.93,.82),1.2,(0,-.9,1.0))
pm=mat('peao_c',(.62,.60,.56),.35,coat=.4)
for i,(x,y) in enumerate(((-.78,-.10),(-.62,-.28),(-.90,-.34),(-.42,-.46),(-.70,-.55),(-.30,-.18))): peao(T,(x,y,1.09),pm,.92)
peao(T,(.02,-.62,1.09),m['verm'],1.25)
camera((-.06,-9.9,4.30),(-.06,.3,2.98),lens=44.5)
render(OUT,PCT,SPP)
