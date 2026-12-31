# Retratos 3D com fundo transparente para a marca da série
# uso: python marca/retratos.py <saída> <pixels> <amostras> <textura.png> <retratos separados por vírgula>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from cenario import *; from juizes import BOCAS, gira; import cenario
OUT,PX,SPP,TEX,IDS=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),os.path.abspath(sys.argv[4]),sys.argv[5].split(','); os.makedirs(OUT,exist_ok=True)
s=reset(rapido=True); q=P(); m=mats(); gold=q['gold']
for n in q['robe'].node_tree.nodes:  # toga preta de verdade: a do vídeo clareia com a luz de frente
    if n.type=='BSDF_PRINCIPLED':
        for l in list(n.inputs['Base Color'].links): q['robe'].node_tree.links.remove(l)
        n.inputs['Base Color'].default_value=(.0035,.0035,.006,1); n.inputs['Sheen Weight'].default_value=0; n.inputs['Roughness'].default_value=.42; n.inputs['Specular IOR Level'].default_value=.28
templo(m['templo'],gold); TT=mesa(m['mesa'],gold); VASO=anfora(TT,TEX)
R.seed(4); hercules(q,hr=(0,0,0),lid=(.38,.07),brow=((.28,.02),(.24,.05)),bocas=BOCAS); jupiter(q,hr=(0,0,0),bocas=BOCAS); hermes(q,hr=(0,0,0),bocas=BOCAS); AT=cenario.ATORES
def jabo(bm):  # gravata de renda, que o vaso escondia no vídeo (mesmo caimento das outras togas)
    def yy(z):
        for (z0,r0),(z1,r1) in (((0,.36),(-.12,.72)),((-.12,.72),(-.24,.94)),((-.24,.94),(-.42,1.0)),((-.42,1.0),(-3,1.0))):
            if z1<=z<=z0: return -(r0+(r1-r0)*(z-z0)/(z1-z0))*.62
    for i in range(12):
        z=-.10-i*.060
        for k in range(5): x=(k-2)/2; add_sphere(bm,(x*(.075+.015*i),yy(z)-.030-(.016 if k%2 else 0),z+(.010 if k%2 else 0)),(.036+.004*i,.034,.036),u=16,v=10)
atmosfera(); light('AREA',(-1.4,-5.0,3.6),150,(1,.93,.84),1.2,(0,-.9,1.7)); light('AREA',(-2.6,4.2,5.2),420,(1,.97,.90),1.4,(0,1.1,3.1)); light('AREA',(2.8,4.0,4.6),300,(1,.92,.80),1.4,(0,1.1,3.0))  # contraluz: descola o cabelo escuro do fundo
s.render.film_transparent=True; s.render.resolution_x=s.render.resolution_y=PX; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA'
sculpt(jabo,q['white'],AT['her'].g,vox=.008,it=1,name='jabo')
def rosto_(w,boca=0,palp=0,look=(0,.05),rot=(.02,0,0),sob=((0,0),(0,0))):  # sob = (altura, brava) da sobrancelha de cada lado: x negativo, x positivo
    a=AT[w]; a.pose(boca,palp,look,rot)
    for o in a.o:
        if w=='her' and 'olho' in o and o['olho'][5]>0 and o['olho'][0]<0:  # olho semicerrado: brilho mais baixo, para não atravessar a pálpebra
            x,y,z,r,l,_=o['olho']; d=V((look[0]*.55-l*.05,-1,look[1]*.55)).normalized(); o.location=V((x,y,z))+(d+V((-.13,0,-.04))).normalized()*(r+.008)
        if 'sobr' in o: k=o['sobr']; h,b=sob[0] if k[0]<0 else sob[1]; gira(o,k[1:],(0,-k[0]*b,0),(0,0,h))
RET=dict(
 a=('her',dict(boca=0,palp=0,look=(.0,.04),rot=(.05,.07,-.12),sob=((-.050,.34),(.050,-.26)))),
 b=('her',dict(boca=0,palp=1,look=(.0,.05),rot=(.05,.07,-.12),sob=((-.045,.30),(.085,-.22)))),
 c=('her',dict(boca=0,palp=0,look=(.0,.0),rot=(.12,-.05,.10),sob=((-.05,.36),(-.05,.36)))),
 d=('her',dict(boca=0,palp=0,look=(.45,.02),rot=(.03,-.07,-.20),sob=((-.03,.22),(.08,-.25)))),
 j=('jup',dict(boca=0,palp=0,look=(.0,.05),rot=(.06,-.05,.10),sob=((-.05,.35),(-.05,.35)))),
 h=('hem',dict(boca=0,palp=0,look=(.0,.05),rot=(.02,.06,-.05),sob=((.0,.05),(.06,-.2)))))
for i in IDS:
    w,p=RET[i]; rosto_(w,**p); bpy.context.view_layer.update(); eu={AT[w].g.name}|{o.name for o in AT[w].g.children_recursive}
    for o in s.objects:
        if o.type in('MESH','CURVE','FONT'): o.visible_camera=o.name in eu
    c=AT[w].h.matrix_world.translation; cam=camera((c.x+.10,c.y-6.4,c.z+.12),(c.x,c.y,c.z-(.17 if w=='her' else .05)),112 if w=='her' else 85); s.camera=cam; render(f'{OUT}/{i}.png',100,SPP)
