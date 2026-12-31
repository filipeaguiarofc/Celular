# Quadro de explicação: a decisão vira portões sobre a mesa
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cenario import *
PCT,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
s=reset(); q=P(); m=mats(); gold=q['gold']; templo(m['templo'],gold); T=mesa(m['mesa'],gold)
lathe([(1.36,0),(1.36,.05),(1.335,.065)],m['terra'],T,seg=96,loc=(0,0,1.0)); lathe([(1.28,.065),(1.28,.08),(1.27,.085)],m['grama'],T,seg=96,loc=(0,0,1.0)); Z=1.085
hercules(q,hr=(.34,0,.02),look=(0,-.85),lid=(.30,.30),brow=((.24,.10),(.24,.10)),mouth=(.12,.07))
pedra=mat('pedra',(.80,.77,.71),.45); branco=mat('letra_b',(.95,.94,.90),.5); esc=mat('letra_e',(.05,.04,.04),.5)
def portao(x,rot,topo,porta,aberto):
    g=empty((x,-.02 if x==0 else -.14,Z),(0,0,rot),parent=T); W,H=.50,.80
    for k in (-1,1): coluna((k*W/2,0,0),H,.052,pedra,g)
    bevel(shape(lambda b:add_box(b,(0,0,H+.16),(W+.17,.15,.34)),pedra,g,shade=False),.012); text(topo,.128,esc,(0,-.078,H+.16),parent=g,font=ANTON,ext=.004,bev=.001,ls=.86)
    d=empty((-W/2+.055,0,0),(0,0,1.42 if aberto else 0),parent=g); c=m['verde'] if aberto else m['verm']
    bevel(shape(lambda b:add_box(b,((W-.11)/2,0,H/2-.02),(W-.11,.035,H-.10)),c,d,shade=False),.008)
    if not aberto: text(porta,.25,branco,((W-.11)/2,-.020,H/2+.06),parent=d,font=ANTON,ext=.006,bev=.001)
    else:
        text(porta,.27,mat('sim',(.10,.85,.25),.4,emit=1.2),(.03,-.09,.46),parent=g,font=ANTON,ext=.01,bev=.001); l=light('POINT',(x,-.9+.30,Z+.45),9,(.45,1,.55)); l.data.shadow_soft_size=.1
portao(-.64,.24,'MESMO\nCONTEXTO?','NÃO',False); portao(0,0,'SEM\nLIDERANÇA?','NÃO',False); portao(.64,-.24,'PROGRESSÃO\nCOM 1/6?','SIM',True)
peao(T,(.0,-.98,Z),m['verm'],1.35)
pl=empty((0,-1.60,.93),(.0,0,0),parent=T); bevel(shape(lambda b:add_box(b,(0,-.03,0),(1.30,.05,.20)),gold,pl,shade=False),.012); text('LEI 15.402/2026',.125,esc,(0,-.058,0),parent=pl,font=CINZEL,ext=.003,bev=.0008)
for a in ((-1.9,3.2,2.2,1.3,3),(1.9,3.0,1.8,1.2,5),(-2.4,1.6,.3,1.2,7),(2.4,1.4,.3,1.2,8),(0,-1.2,-.35,1.5,15),(-1.9,-1.2,-.25,1.1,16),(1.9,-1.4,-.25,1.1,17)): nuvem(a[:3],a[3],a[4],m['nuvem'])
atmosfera(); light('AREA',(-.6,-4.6,3.8),120,(1,.93,.84),1.0,(0,-.9,1.4)); camera((0,-6.7,2.95),(0,-.35,1.95),lens=52,fstop=5.0)
bpy.context.scene.camera.data.dof.focus_distance=5.75
render(OUT,PCT,SPP)
