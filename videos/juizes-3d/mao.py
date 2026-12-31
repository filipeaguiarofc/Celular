# Mão de bronze do Hércules com fundo transparente, para entrar na pintura
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from juizes import *
PCT,SPP,OUT=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; ANG=math.radians(float(sys.argv[4]) if len(sys.argv)>4 else 40); PX=(int(sys.argv[5]),int(sys.argv[6])) if len(sys.argv)>6 else (1300,110)  # direção do dedo e pixel da ponta
s=reset(1400,1400); s.render.film_transparent=True; s.render.image_settings.color_mode='RGBA'; s.view_settings.look='AgX - Medium High Contrast'; q=P()
g=empty((0,0,0),(0,-ANG,0))
def b(bm):
    add_cap(bm,(-1.7,0,-.04),(-.45,0,-.02),.31,.29,10); add_sphere(bm,(0,.02,-.02),(.58,.27,.47)); add_sphere(bm,(-.10,-.16,.16),(.34,.20,.26))
    for a,c,r0,r1 in (((.40,-.02,.27),(.92,-.05,.33),.165,.150),((.92,-.05,.33),(1.32,-.05,.32),.150,.128),((1.32,-.05,.32),(1.62,-.04,.285),.128,.105)): add_cap(bm,a,c,r0,r1,7)
    add_sphere(bm,(.92,-.05,.335),(.165,.16,.162)); add_sphere(bm,(1.32,-.05,.322),(.138,.135,.137))
    for j,z in enumerate((.03,-.20,-.40)):
        k=.06*j; add_cap(bm,(.40-k,.0,z),(.84-k,-.12,z),.150-.008*j,.146-.008*j,6); add_cap(bm,(.84-k,-.12,z),(.74-k,-.38,z),.146-.008*j,.136-.008*j,5); add_cap(bm,(.74-k,-.38,z),(.40-k,-.40,z),.134-.008*j,.120-.008*j,5)
    add_cap(bm,(-.28,-.20,.24),(.14,-.46,.20),.185,.160,7); add_cap(bm,(.14,-.46,.20),(.54,-.56,.05),.158,.125,7)
sculpt(b,q['her']['skin'],g,vox=.018,it=5,name='mao'); curve([(-.62,-.30,-.02),(-.62,-.20,.20),(-.62,.0,.30),(-.62,.22,.18),(-.62,.30,-.04),(-.62,.18,-.24),(-.62,0,-.32),(-.62,-.22,-.22)],.055,q['gold'],g,cyc=True)
manga(g,q['robe'],(-5.2,0,-.05),(-.95,0,-.03),r0=.62,r1=.60,trim=q['gold'])
sky(top=(.05,.19,.50),mid=(.30,.55,.82),low=(1.0,.70,.42),strength=.75); light('AREA',(-4,-6,6),900,(1,.86,.68),2,(0,0,0)); light('AREA',(5,-3,-2),160,(.55,.72,1),3,(0,0,0)); light('AREA',(-1,4,5),500,(1,.66,.34),2,(0,0,0))
tip=V((1.72*math.cos(ANG)-.285*math.sin(ANG),0,1.72*math.sin(ANG)+.285*math.cos(ANG)))
c=camera((0,-12,0),(0,0,0)); c.data.type='ORTHO'; c.data.ortho_scale=1400/240; u=1/240; c.location=(tip.x-(PX[0]-700)*u,-12,tip.z-(700-PX[1])*u)
render(OUT,PCT,SPP)
