# Kit de modelagem procedural para o rascunho do Olimpo (Blender como módulo Python)
import bpy, bmesh, math, random, mathutils
from mathutils import Vector as V, Matrix as M, Euler
import warnings; warnings.filterwarnings('ignore')

def reset(w=1080, h=1920, rapido=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils; addon_utils.enable('cycles')
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = w, h
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.use_denoising = True
    s.cycles.max_bounces = 6; s.cycles.diffuse_bounces = 3; s.cycles.glossy_bounces = 3
    if rapido: s.cycles.max_bounces = 4; s.cycles.diffuse_bounces = 1; s.cycles.glossy_bounces = 3; s.cycles.transmission_bounces = 0; s.cycles.denoising_prefilter = 'FAST'; s.cycles.denoising_quality = 'BALANCED'; s.cycles.use_light_tree = False; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False
    s.render.image_settings.file_format = 'PNG'
    s.view_settings.view_transform = 'AgX'
    return s

_m = {}
def mat(n, c, r=.4, m=0, veins=None, emit=0, sheen=0, coat=0, bump=0, sss=0):
    if n in _m and n in bpy.data.materials: return bpy.data.materials[n]
    k = bpy.data.materials.new(n); k.use_nodes = True; t = k.node_tree; b = t.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*c, 1); b.inputs['Roughness'].default_value = r; b.inputs['Metallic'].default_value = m
    if emit: b.inputs['Emission Color'].default_value = (*c, 1); b.inputs['Emission Strength'].default_value = emit
    if sheen: b.inputs['Sheen Weight'].default_value = sheen
    if coat: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = .12
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.12, .09, .06)
    if veins:
        co = t.nodes.new('ShaderNodeTexCoord'); no = t.nodes.new('ShaderNodeTexNoise'); wv = t.nodes.new('ShaderNodeTexWave'); ra = t.nodes.new('ShaderNodeValToRGB')
        no.inputs['Scale'].default_value = 1.6; no.inputs['Detail'].default_value = 6
        wv.inputs['Scale'].default_value = veins[1]; wv.inputs['Distortion'].default_value = 14; wv.inputs['Detail'].default_value = 5; wv.inputs['Detail Scale'].default_value = 1.4
        t.links.new(co.outputs['Object'], wv.inputs['Vector']); t.links.new(wv.outputs['Fac'], ra.inputs['Fac'])
        e = ra.color_ramp.elements; e[0].position = 0; e[0].color = (*veins[0], 1); e[1].position = .16; e[1].color = (*c, 1)
        t.links.new(ra.outputs['Color'], b.inputs['Base Color'])
    if bump:
        no = t.nodes.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = bump[0]; no.inputs['Detail'].default_value = 4
        bp = t.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump[1]; bp.inputs['Distance'].default_value = .02
        co = t.nodes.new('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'], no.inputs['Vector'])
        t.links.new(no.outputs['Fac'], bp.inputs['Height']); t.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    _m[n] = 1; return k

def link(o, m=None, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if m: o.data.materials.append(m)
    if parent: o.parent = parent
    return o

def empty(loc=(0,0,0), rot=(0,0,0), sc=1, parent=None):
    o = bpy.data.objects.new('g', None); o.location = loc; o.rotation_euler = rot; o.scale = (sc,)*3
    bpy.context.scene.collection.objects.link(o)
    if parent: o.parent = parent
    return o

def smooth(me):
    for p in me.polygons: p.use_smooth = True

def xf(loc, sc=(1,1,1), rot=(0,0,0)):
    if not hasattr(sc, '__len__'): sc = (sc,)*3
    return M.Translation(V(loc)) @ Euler(rot).to_matrix().to_4x4() @ M.Diagonal((*sc, 1))

def add_sphere(bm, loc, sc, rot=(0,0,0), u=24, v=16): bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=1, matrix=xf(loc, sc, rot))
def add_box(bm, loc, sc, rot=(0,0,0)): bmesh.ops.create_cube(bm, size=1, matrix=xf(loc, sc, rot))
def add_cyl(bm, loc, r1, r2, d, rot=(0,0,0), seg=32): bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=d, matrix=xf(loc, 1, rot))
def add_cap(bm, a, b, ra, rb, n=8):  # cápsula cônica entre dois pontos
    a, b = V(a), V(b)
    for i in range(n+1):
        k = i/n; add_sphere(bm, a.lerp(b, k), ra+(rb-ra)*k, u=20, v=12)

def obj(bm, m, parent=None, shade=True, name='o'):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if shade: smooth(me)
    return link(bpy.data.objects.new(name, me), m, parent)

def sculpt(build, m, parent=None, vox=.02, it=6, name='s'):  # une formas como argila
    bm = bmesh.new(); build(bm); o = obj(bm, m, None, name=name)
    r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; r.use_smooth_shade = True
    if it: s = o.modifiers.new('s', 'SMOOTH'); s.iterations = it; s.factor = .6
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); smooth(me)
    o.modifiers.clear(); old = o.data; o.data = me; bpy.data.meshes.remove(old)
    if parent: o.parent = parent
    return o

def shape(f, m, parent=None, **k):
    bm = bmesh.new(); f(bm); return obj(bm, m, parent, **k)

def curve(pts, r, m, parent=None, taper=None, res=8, cyc=False):
    c = bpy.data.curves.new('c', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 5; c.use_fill_caps = True; c.resolution_u = res
    s = c.splines.new('NURBS'); s.points.add(len(pts)-1); s.use_endpoint_u = True; s.order_u = 4; s.use_cyclic_u = cyc
    for i, p in enumerate(pts): s.points[i].co = (*p, 1); s.points[i].radius = taper[i] if taper else 1
    return link(bpy.data.objects.new('c', c), m, parent)

_f = {}
def text(s, sz, m, loc=(0,0,0), rot=(math.pi/2,0,0), parent=None, font=None, ext=.02, bev=.004, al='CENTER', ls=1, sp=1):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = sz; c.extrude = ext; c.bevel_depth = bev; c.align_x = al; c.align_y = 'CENTER'; c.space_line = ls; c.space_character = sp
    if font: _f.setdefault(font, None); c.font = bpy.data.fonts.load(font, check_existing=True)
    o = link(bpy.data.objects.new('t', c), m, parent); o.location = loc; o.rotation_euler = rot; return o

def lathe(prof, m, parent=None, seg=64, fold=None, loc=(0,0,0), ry=1, name='l'):  # prof: [(raio,z)]
    bm = bmesh.new(); rings = []
    for r, z in prof:
        ring = []
        for i in range(seg):
            a = 2*math.pi*i/seg; k = fold(a, z) if fold else 1
            ring.append(bm.verts.new((r*k*math.cos(a), r*k*ry*math.sin(a), z)))
        rings.append(ring)
    for A, B in zip(rings, rings[1:]):
        for i in range(seg): bm.faces.new((A[i], A[(i+1)%seg], B[(i+1)%seg], B[i]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1]); o = obj(bm, m, parent, name=name); o.location = loc; return o

def bevel(o, w=.02, n=3):
    b = o.modifiers.new('b', 'BEVEL'); b.width = w; b.segments = n; b.limit_method = 'ANGLE'; b.angle_limit = math.radians(40)
    return o

def light(kind, loc, e, col=(1,1,1), size=2, to=(0,0,1.5), spread=None):
    l = bpy.data.lights.new('l', kind); l.energy = e; l.color = col
    if kind == 'AREA': l.size = size
    if kind == 'SUN': l.angle = size
    o = bpy.data.objects.new('l', l); o.location = loc; bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = (V(to)-V(loc)).to_track_quat('-Z', 'Y').to_euler(); return o

def camera(loc, to, lens=45, fstop=None, roll=0):
    c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); o.location = loc; c.lens = lens
    o.rotation_euler = (V(to)-V(loc)).to_track_quat('-Z', 'Y').to_euler(); o.rotation_euler.rotate_axis('Z', roll)
    bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o
    if fstop: c.dof.use_dof = True; c.dof.focus_distance = (V(to)-V(loc)).length; c.dof.aperture_fstop = fstop
    return o

def sky(top=(.10,.28,.55), mid=(.55,.72,.85), low=(1.0,.78,.55), strength=1):
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; t = w.node_tree; bg = t.nodes['Background']
    co = t.nodes.new('ShaderNodeTexCoord'); sep = t.nodes.new('ShaderNodeSeparateXYZ'); ra = t.nodes.new('ShaderNodeValToRGB'); mp = t.nodes.new('ShaderNodeMapRange')
    t.links.new(co.outputs['Generated'], sep.inputs[0]); t.links.new(sep.outputs['Z'], mp.inputs['Value'])
    mp.inputs['From Min'].default_value = -.15; mp.inputs['From Max'].default_value = .75
    t.links.new(mp.outputs[0], ra.inputs['Fac']); e = ra.color_ramp.elements
    e[0].position = .08; e[0].color = (*low, 1); e[1].position = .85; e[1].color = (*top, 1); n = e.new(.36); n.color = (*mid, 1)
    t.links.new(ra.outputs['Color'], bg.inputs['Color']); bg.inputs['Strength'].default_value = strength

def render(path, pct=33, spp=12):
    import time; s = bpy.context.scene; s.render.resolution_percentage = pct; s.cycles.samples = spp; s.render.filepath = path
    t = time.time(); bpy.ops.render.render(write_still=True); print(f'>> {path.split("/")[-1]} {time.time()-t:.1f}s', flush=True)
