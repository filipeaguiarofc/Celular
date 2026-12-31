# Plano 3D dos três juízes com o vaso, e closes para os comentários
# uso: python cena3.py <todos|jup|hem> <tamanho %> <amostras> <prefixo de saída> <textura.png>   (sai um quadro por posição de boca)
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cenario import *
import juizes; from bpy_extras.object_utils import world_to_camera_view as proj
QUEM,PCT,SPP,OUT,TEX=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],os.path.abspath(sys.argv[5])
s=reset(); q=P(); m=mats(); gold=q['gold']; templo(m['templo'],gold); T=mesa(m['mesa'],gold); anfora(T,TEX)
BOCA=((.15,.035),(.17,.10),(.155,.165))
def variantes(f,**k):  # mesma escultura (mesma semente), só a boca muda
    v=[]
    for b in BOCA: juizes.R.seed(4); g=f(q,mouth=b,**k); O=[g]+list(g.children_recursive); v.append([(o,o.hide_render) for o in O])
    return v
if QUEM=='todos': V3=variantes(hercules,hr=(.16,0,.03),look=(.02,-.35),lid=(.22,.30),brow=((.30,-.02),(.24,.06))); jupiter(q,hr=(.30,.05,.20),look=(.45,-.6)); hermes(q,hr=(.24,-.10,-.16),look=(-.55,-.5))
if QUEM=='jup': V3=variantes(jupiter,hr=(.06,.06,.16),look=(.10,.0)); hercules(q); hermes(q)
if QUEM=='hem': V3=variantes(hermes,hr=(.04,-.06,-.14),look=(-.10,.02)); hercules(q); jupiter(q)
for a in ((-1.55,2.6,2.05,1.25,3),(1.45,2.2,1.55,.95,5),(-2.4,1.4,.3,1.2,7),(2.4,1.2,.3,1.2,8),(-1.2,2.4,.35,1.3,9),(1.2,2.9,.4,1.3,11),(0,-1.1,-.32,1.5,15),(-1.9,-1.2,-.25,1.1,16),(1.9,-1.4,-.25,1.1,17),(-3.4,7.5,6.0,1.5,12),(3.0,8,7.0,1.6,14)): nuvem(a[:3],a[3],a[4],m['nuvem'])
atmosfera(); light('AREA',(-1.4,-5.0,3.6),150,(1,.93,.84),1.2,(0,-.9,1.7))
if QUEM=='todos': camera((0,-8.6,3.55),(0,-.2,2.78),lens=50); alvo=V((0,1.0,2.93)); raio_=.70
if QUEM=='jup': camera((-.95,-2.3,3.95),(-1.38,2.3,4.02),lens=56,fstop=2.2); alvo=V((-1.42,2.2,4.17)); raio_=.80
if QUEM=='hem': camera((.95,-2.4,3.75),(1.45,1.9,3.86),lens=56,fstop=2.2); alvo=V((1.42,1.8,3.90)); raio_=.80
bpy.context.view_layer.update(); c=s.camera
for i,v in enumerate(V3):
    for w in V3:
        for o,h in w: o.hide_render = h if w is v else True
    if i:  # só o rosto muda: renderiza o recorte e o resto vem do primeiro quadro
        P_=[proj(s,c,alvo+V((x,0,z))) for x in (-raio_,raio_) for z in (-raio_,raio_)]; s.render.use_border=True; s.render.image_settings.color_mode='RGBA'
        s.render.border_min_x,s.render.border_max_x=max(0,min(p.x for p in P_)),min(1,max(p.x for p in P_)); s.render.border_min_y,s.render.border_max_y=max(0,min(p.y for p in P_)),min(1,max(p.y for p in P_))
    render(f'{OUT}-{QUEM}-{i}.png',PCT,SPP)
