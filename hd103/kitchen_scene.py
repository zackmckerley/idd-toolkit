"""HD103 kitchen and scullery, rev 4: Blender Cycles review renders built from krev_1215.geom() (exported to geom.json).
    rendervenv/bin/python kitchen_scene.py VIEW W H SAMPLES OUT.png     VIEW: hero | wide | east | scullery
Inches, X east from the west wall face, Y north from the south wall face, Z up. Stone is the generated ST-03-INSPO slab (placeholder)."""
import bpy, bmesh, json, math, os, sys
from mathutils import Vector
A = '/home/claude/hd103_render/assets'; SLAB = '/home/claude/idd-toolkit/render/assets/slabs/ST-03-INSPO'
G = json.load(open('/home/claude/hd103_render/geom.json')); IN = 0.0254
KW, KS, KE = G['KW'], G['KS'], G['KE']
X = lambda x: (x - KW) * 12; Y = lambda y: (y - KS) * 12
TD, CD, LINT, H = G['TD'] * 12, G['CD'] * 12, G['LINT'], 132.0
RW = X(KE); WT = 4.08
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene

# ---------------------------------------------------------------- materials
def bsdf(name, col=(0.8, 0.8, 0.8), rough=0.5, metal=0.0, emit=None, es=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = es
    return m
def lin(c): return tuple(((v / 255) / 12.92 if v / 255 < 0.04045 else ((v / 255 + 0.055) / 1.055) ** 2.4) for v in c)
def imgmat(name, folder, size_in, tint=None, rough=None, mirror_y=None, bump=0.6, soft=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); s = 1 / (size_in * IN); mp.inputs['Scale'].default_value = (s, s, s)
    src = tc.outputs['Object']
    if mirror_y is not None:
        sx = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(src, sx.inputs[0]); sub = nt.nodes.new('ShaderNodeMath'); sub.operation = 'SUBTRACT'; sub.inputs[1].default_value = mirror_y * IN
        ab = nt.nodes.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; cb = nt.nodes.new('ShaderNodeCombineXYZ')
        nt.links.new(sx.outputs['Y'], sub.inputs[0]); nt.links.new(sub.outputs[0], ab.inputs[0]); nt.links.new(sx.outputs['X'], cb.inputs['X']); nt.links.new(ab.outputs[0], cb.inputs['Y']); nt.links.new(sx.outputs['Z'], cb.inputs['Z']); src = cb.outputs[0]
    nt.links.new(src, mp.inputs['Vector'])
    def tex(fn, cs):
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = bpy.data.images.load(os.path.join(folder, fn)); t.image.colorspace_settings.name = cs; t.projection = 'BOX'; t.projection_blend = 0.1
        nt.links.new(mp.outputs[0], t.inputs['Vector']); return t
    d = tex('Diffuse.jpg', 'sRGB'); out = d.outputs['Color']
    if tint:
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.0; mx.inputs['B'].default_value = (*tint, 1)
        nt.links.new(out, mx.inputs['A']); out = mx.outputs['Result']
    if soft:
        mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MIX'; mx.inputs['Factor'].default_value = soft[1]; mx.inputs['B'].default_value = (*soft[0], 1)
        nt.links.new(out, mx.inputs['A']); out = mx.outputs['Result']
    nt.links.new(out, b.inputs['Base Color'])
    if rough is not None: b.inputs['Roughness'].default_value = rough
    elif os.path.exists(os.path.join(folder, 'Rough.jpg')): nt.links.new(tex('Rough.jpg', 'Non-Color').outputs['Color'], b.inputs['Roughness'])
    if bump and os.path.exists(os.path.join(folder, 'nor_gl.jpg')):
        nm = nt.nodes.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = bump; nt.links.new(tex('nor_gl.jpg', 'Non-Color').outputs['Color'], nm.inputs['Color']); nt.links.new(nm.outputs[0], b.inputs['Normal'])
    return m
OAK = imgmat('oak', A + '/oak_veneer_01', 40, tint=(0.46, 0.40, 0.36), rough=0.45, soft=((0.105, 0.066, 0.043), 0.62))
OAKD = bsdf('oak_dark', lin((62, 46, 34)), 0.6)
CREAM = (0.56, 0.45, 0.35)                                             # honed beige limestone from the inspiration image
def limestone(name, base, rough=0.55):
    """Honed beige limestone as in the inspiration photo: mottled and lightly pitted, no veins."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); n1 = nt.nodes.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = 5.0; n1.inputs['Detail'].default_value = 6.0; n1.inputs['Roughness'].default_value = 0.62
    n2 = nt.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 90.0; n2.inputs['Detail'].default_value = 2.0
    r1 = nt.nodes.new('ShaderNodeValToRGB'); r1.color_ramp.elements[0].position = 0.30; r1.color_ramp.elements[0].color = (*[v * 0.80 for v in base], 1); r1.color_ramp.elements[1].position = 0.72; r1.color_ramp.elements[1].color = (*[min(1, v * 1.10) for v in base], 1)
    r2 = nt.nodes.new('ShaderNodeValToRGB'); r2.color_ramp.elements[0].position = 0.30; r2.color_ramp.elements[0].color = (0.78, 0.78, 0.78, 1); r2.color_ramp.elements[1].position = 0.45; r2.color_ramp.elements[1].color = (1, 1, 1, 1)
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.0
    nt.links.new(tc.outputs['Object'], n1.inputs['Vector']); nt.links.new(tc.outputs['Object'], n2.inputs['Vector']); nt.links.new(n1.outputs['Fac'], r1.inputs['Fac']); nt.links.new(n2.outputs['Fac'], r2.inputs['Fac'])
    nt.links.new(r1.outputs['Color'], mx.inputs['A']); nt.links.new(r2.outputs['Color'], mx.inputs['B']); nt.links.new(mx.outputs['Result'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.08; nt.links.new(n2.outputs['Fac'], bp.inputs['Height']); nt.links.new(bp.outputs['Normal'], b.inputs['Normal'])
    return m
STONE = limestone('stone', CREAM)
STONE_BM = STONE; PLASTER = limestone('plaster', (0.62, 0.53, 0.42), rough=0.85); LEATHER = bsdf('leather', lin((112, 56, 28)), 0.42); KSTEEL = bsdf('blacksteel', lin((30, 28, 28)), 0.4, 1.0)
SCPAINT = bsdf('scpaint', lin((228, 216, 196)), 0.6); GLASS = bsdf('glass', (0.9, 0.93, 0.93), 0.03); GLASS.node_tree.nodes['Principled BSDF'].inputs['Transmission Weight'].default_value = 1.0
FAB = imgmat('fabric', A + '/rough_linen', 24, soft=((0.20, 0.165, 0.125), 0.85), rough=0.85)
PAINT = bsdf('paint', lin((232, 224, 210)), 0.6); CEIL = bsdf('ceil', lin((236, 230, 218)), 0.7)
BRONZE = bsdf('bronze', lin((92, 70, 50)), 0.38, 1.0); STEEL = bsdf('steel', lin((170, 170, 172)), 0.3, 1.0)
BLACK = bsdf('blackglass', (0.012, 0.012, 0.014), 0.06); FRAME = bsdf('frame', lin((60, 56, 52)), 0.45, 0.6)
LED = bsdf('led', (1, 0.8, 0.6), 0.5, emit=(1.0, 0.78, 0.55), es=14.0); LENS = bsdf('lens', (1, 1, 1), 0.5, emit=(1.0, 0.86, 0.70), es=9.0)
WINE = bsdf('wine', lin((90, 28, 34)), 0.25); GLOW = bsdf('glow', (1, 0.8, 0.6), 0.5, emit=(1.0, 0.75, 0.5), es=2.2)
def floor_mat():
    m = bpy.data.materials.new('limestone'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); s = 1 / (96 * IN); mp.inputs['Scale'].default_value = (s, s, s)
    br = nt.nodes.new('ShaderNodeTexBrick'); br.offset = 0.5; br.inputs['Color1'].default_value = (*lin((222, 214, 200)), 1); br.inputs['Color2'].default_value = (*lin((214, 206, 192)), 1)
    br.inputs['Mortar'].default_value = (*lin((176, 168, 154)), 1); br.inputs['Scale'].default_value = 1.0; br.inputs['Mortar Size'].default_value = 0.0015; br.inputs['Brick Width'].default_value = 0.5; br.inputs['Row Height'].default_value = 0.25
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], br.inputs['Vector']); nt.links.new(br.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.35
    return m
FLOOR = imgmat('floorwood', A + '/oak_veneer_01', 72, tint=(0.70, 0.58, 0.47), rough=0.42, soft=((0.30, 0.20, 0.135), 0.5))          # light oak floor, as in the inspiration image
LACQ = bsdf('lacquer', lin((146, 128, 110)), 0.5)

# ---------------------------------------------------------------- geometry helpers
def obj(bm, mat, name):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); S.collection.objects.link(o); me.materials.append(mat); return o
def box(x0, x1, y0, y1, z0, z1, mat, name='b'):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector(((x0 + x1) / 2 + v.co.x * abs(x1 - x0), (y0 + y1) / 2 + v.co.y * abs(y1 - y0), (z0 + z1) / 2 + v.co.z * abs(z1 - z0))) * IN
    return obj(bm, mat, name)
def cyl(cx, cy, z0, z1, r, mat, n=32, axis='z', name='c'):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r, depth=z1 - z0)
    for v in bm.verts:
        p = v.co.copy()
        if axis == 'z': c = Vector((cx + p.x, cy + p.y, (z0 + z1) / 2 + p.z))
        elif axis == 'x': c = Vector(((z0 + z1) / 2 + p.z, cx + p.x, cy + p.y))      # cx, cy = y, z ; z0, z1 = x range
        else: c = Vector((cx + p.x, (z0 + z1) / 2 + p.z, cy + p.y))                   # axis y: cx, cy = x, z ; z0, z1 = y range
        v.co = c * IN
    o = obj(bm, mat, name)
    for p in o.data.polygons: p.use_smooth = True
    return o
RV = 0.0625; SOF = 119.5                                                                               # cabinets stop under a 1 ft drywall band (owner 12.15)
def front(nx, face, a0, a1, z0, z1, out, mat=None):
    """Cabinet front 3/4 in. thick with a 1/16 in. reveal all round. nx: axis the front is normal to; out: +1 faces +axis."""
    mat = mat or OAK; f0, f1 = (face - 0.75, face) if out > 0 else (face, face + 0.75)
    if nx == 'x': box(f0, f1, a0 + RV, a1 - RV, z0 + RV, z1 - RV, mat, 'front')
    else: box(a0 + RV, a1 - RV, f0, f1, z0 + RV, z1 - RV, mat, 'front')
def pull(nx, face, a, z0, z1, out):
    f0, f1 = (face, face + 1.1) if out > 0 else (face - 1.1, face)
    if nx == 'x': box(f0, f1, a - 0.25, a + 0.25, z0, z1, BRONZE, 'pull')
    else: box(a - 0.25, a + 0.25, f0, f1, z0, z1, BRONZE, 'pull')
def drawers(nx, face, a0, a1, out, n=3, z0=4.0, z1=34.75):
    h = (z1 - z0) / n
    for i in range(n): front(nx, face, a0, a1, z0 + i * h, z0 + (i + 1) * h, out)
def counter_with_sink(x0, x1, y0, y1, sx0, sx1, sy0, sy1, z0, z1, mat):
    box(x0, sx0, y0, y1, z0, z1, mat, 'ctr'); box(sx1, x1, y0, y1, z0, z1, mat, 'ctr'); box(sx0, sx1, y0, sy0, z0, z1, mat, 'ctr'); box(sx0, sx1, sy1, y1, z0, z1, mat, 'ctr')
    d = z1 - 9.0
    box(sx0, sx1, sy0, sy1, d - 0.3, d, STEEL, 'basin')
    for a in ((sx0 - 0.3, sx0, sy0, sy1), (sx1, sx1 + 0.3, sy0, sy1), (sx0, sx1, sy0 - 0.3, sy0), (sx0, sx1, sy1, sy1 + 0.3)): box(a[0], a[1], a[2], a[3], d, z1 - 0.05, STEEL, 'basin')
def faucet(x, y, z, dx, dy):
    cyl(x, y, z, z + 14, 0.5, FRAME, 16); box(min(x, x + dx * 7) - 0.4, max(x, x + dx * 7) + 0.4, min(y, y + dy * 7) - 0.4, max(y, y + dy * 7) + 0.4, z + 13.2, z + 14, FRAME, 'spout')
    box(x + dx * 7 - 0.4, x + dx * 7 + 0.4, y + dy * 7 - 0.4, y + dy * 7 + 0.4, z + 10.5, z + 13.2, FRAME, 'spout')
def rbox(x0, x1, y0, y1, z0, z1, mat, r=0.9, name='rb'):
    o = box(x0, x1, y0, y1, z0, z1, mat, name); md = o.modifiers.new('bev', 'BEVEL'); md.width = r * IN; md.segments = 4
    for p in o.data.polygons: p.use_smooth = True
    return o
def chair(cx, cy, face):
    """Cognac leather chair on black steel legs, 18 in. wide; face = side the back is on (N, S, E, W)."""
    rbox(cx - 9, cx + 9, cy - 9, cy + 9, 16.4, 18.6, LEATHER, 0.9, 'seat')
    bx = {'N': (cx - 9, cx + 9, cy + 7.6, cy + 9.4), 'S': (cx - 9, cx + 9, cy - 9.4, cy - 7.6), 'E': (cx + 7.6, cx + 9.4, cy - 9, cy + 9), 'W': (cx - 9.4, cx - 7.6, cy - 9, cy + 9)}[face]
    rbox(*bx, 20.0, 32.5, LEATHER, 0.8, 'back')
    for sx in (-7.8, 7.8):
        for sy in (-7.8, 7.8): cyl(cx + sx, cy + sy, 0, 16.6, 0.32, KSTEEL, 10)
    bs = {'N': [(-7.8, 7.8), (7.8, 7.8)], 'S': [(-7.8, -7.8), (7.8, -7.8)], 'E': [(7.8, -7.8), (7.8, 7.8)], 'W': [(-7.8, -7.8), (-7.8, 7.8)]}[face]
    for sx, sy in bs: cyl(cx + sx, cy + sy, 16.4, 21.0, 0.32, KSTEEL, 10)
def spot(x, y, energy=22.0, z=131.6):
    cyl(x, y, z, z + 0.3, 1.75, LENS, 20)
    l = bpy.data.lights.new('dl', 'SPOT'); l.energy = energy; l.spot_size = math.radians(70); l.spot_blend = 0.6; l.shadow_soft_size = 0.04; l.color = (1.0, 0.84, 0.68)
    o = bpy.data.objects.new('dl', l); o.location = Vector((x, y, z - 0.6)) * IN; S.collection.objects.link(o)

# ---------------------------------------------------------------- shell
yJ = Y(G['JAMB']); FO0, FO1 = Y(G['FOYER'][0]), Y(G['FOYER'][1]); WW0, WW1 = Y(G['WIN_W'][0]), Y(G['WIN_W'][1]); NN = 470.0
SC0, SC1 = X(G['SCUL'][0]), X(G['SCUL'][2]); SCN = Y(G['SCUL'][3]); O0, O1 = Y(G['OPEN'][0]), Y(G['OPEN'][1])
R0 = Y(G['ewall'][0]); R1 = Y(G['NICHE'][3]); RX = X(G['NICHE'][2]); PANX = X(G['pan_x'])
box(-8, 310, -8, NN + 8, -4, 0, FLOOR, 'floor'); box(-8, 310, -8, NN + 8, H, H + 4, CEIL, 'ceiling')
# west wall with the dining windows
box(-8, 0, -8, WW0, 0, H, PAINT); box(-8, 0, WW1, NN, 0, H, PAINT); box(-8, 0, WW0, WW1, 0, 6, PAINT); box(-8, 0, WW0, WW1, 108, H, PAINT)
for i in range(5): yy = WW0 + (WW1 - WW0) * i / 4; box(-4.5, -2.5, yy - 0.9, yy + 0.9, 6, 108, FRAME, 'mull')
box(-4.5, -2.5, WW0, WW1, 6, 7.5, FRAME); box(-4.5, -2.5, WW0, WW1, 106.5, 108, FRAME)
# south wall: strip window sill 72, head 96, from the tower to the east wall; scullery window
sw0 = X(G['win_w']); sw1 = X(G['win_e']) if 'win_e' in G else RW; swm = X(G['win_m']) if 'win_m' in G else (sw0 + sw1) / 2
box(-8, sw0, -8, 0, 0, H, PLASTER); box(sw0, sw1, -8, 0, 0, 72, PLASTER); box(sw0, sw1, -8, 0, 96, H, PLASTER)          # south wall: limestone-tone plaster, floor to ceiling
if sw1 < RW: box(sw1, RW, -8, 0, 0, H, PLASTER)                                                                         # rev 15: plaster at the east end too
for xx in (sw0 + 0.9, swm, sw1 - 0.9): box(xx - 0.9, xx + 0.9, -4.5, -2.5, 72, 96, FRAME, 'mull')
box(sw0, sw1, -4.5, -2.5, 72, 73.2, FRAME); box(sw0, sw1, -4.5, -2.5, 94.8, 96, FRAME)
scw0, scw1 = X(G['SC_WIN'][0]), X(G['SC_WIN'][1])
box(RW, 310, -8, 0, 0, 72, SCPAINT); box(RW, 310, -8, 0, 96, H, SCPAINT); box(RW, scw0, -8, 0, 72, 96, SCPAINT); box(scw1, 310, -8, 0, 72, 96, SCPAINT)
for xx in (scw0 + 0.9, scw1 - 0.9): box(xx - 0.9, xx + 0.9, -4.5, -2.5, 72, 96, FRAME, 'mull')
box(scw0, scw1, -4.5, -2.5, 72, 73.2, FRAME); box(scw0, scw1, -4.5, -2.5, 94.8, 96, FRAME)
# east wall of the kitchen: scullery opening, recess, foyer opening
EW = RW + WT
box(RW, EW, 0, O0, 0, H, PAINT); box(RW, EW, O0, O1, 96, H, PAINT); box(RW, EW, O1, R0 - 4, 0, H, PAINT); box(RW, EW, R1, yJ, 0, H, PAINT); box(RW, EW, FO1, NN, 0, H, PAINT)
box(RW, RX + 4, R0 - 4, R0, 0, H, PAINT); box(RX, RX + 4, R0 - 4, R1 + 4, 0, H, PAINT)                 # recess walls
box(EW, EW + 0.15, 0, O0, 0, H, SCPAINT); box(EW, EW + 0.15, O1, R0 - 4, 0, H, SCPAINT); box(EW, EW + 0.15, O0, O1, 96, H, SCPAINT)          # scullery side of the opening wall, matched paint; the opening is plain drywall
# scullery, pantry, powder room mass, foyer stand-in
box(SC1, 310, -8, SCN + 24, 0, H, PLASTER); box(PANX, SC1, SCN + 24, yJ, 0, H, PAINT, 'beyond_powder'); box(EW, PANX, R1 + 4, yJ, 0, H, PAINT)
box(300, 310, yJ, FO1, 0, H, PAINT, 'beyond_foyer_e'); box(EW, 215, FO1, FO1 + 8, 0, H, PAINT); box(285, 310, FO1, FO1 + 8, 0, H, PAINT); box(215, 285, FO1, FO1 + 8, 108, H, PAINT)
box(-8, 20, NN, NN + 8, 0, H, PAINT); box(160, 310, NN, NN + 8, 0, H, PAINT); box(20, 160, NN, NN + 8, 108, H, PAINT); box(20, 160, NN, NN + 8, 0, 6, PAINT)

# ---------------------------------------------------------------- west wall: towers, hearth, broom closet
y = lambda k, i=0: Y(G[k][i])
p0, p1, o1_, a0, a1 = y('pantry'), y('pantry', 1), y('ovens', 1), y('alcove'), y('alcove', 1)
rs, re_, f0, f1, z1_, nb, b0, b1 = y('range'), y('range', 1), y('fridge'), y('fridge', 1), y('freezer', 1), y('nblock', 1), y('broom'), y('broom', 1)
one = G.get('one_unit', False); os_ = G.get('oven_stile', 0.0); hn = Y(G['hood_n']) if 'hood_n' in G else a1      # rev 16 on (option E): one 36 in. fridge, framed ovens, pantry cabinet
for u0, u1 in ((0, a0), (a1, b1)):
    box(0, TD - 0.8, u0 + 0.8, u1 - 0.8, 4, 120, OAKD, 'carcass')
cab0 = nb if one else z1_                                                                              # south edge of the tall cabinet north of the fridge (broom closet before rev 16, pantry after)
for u0, u1 in [(0, p0), (o1_, a0), (a1, f0)] + ([(z1_, nb)] if one and b1 - nb > 1 else []): box(0, TD, u0, u1, 4, 120, OAK, 'endpanel')
box(0, TD - 3, 0, rs, 0, 4, OAK, 'toe_s'); box(0, TD - 3, re_, b1, 0, 4, OAK, 'toe_n'); box(0, TD - 0.5, b1, b1 + 0.5, 0, 120, OAKD, 'reveal')
box(0, TD, b1 + 0.5, Y(G['fin'][1]), 0, H, PAINT, 'fin')                                               # drywall return at the north end
talls = ([(p0, p1)] if p1 - p0 > 1 else []) + ([] if one else [(f0, f1)]) + ([(f1, z1_)] if z1_ - f1 > 1 else []) + ([(cab0, b1)] if b1 - cab0 > 1 else [])
for u0, u1 in talls:
    front('x', TD, u0, u1, 4, 84, 1); front('x', TD, u0, u1, 84, SOF, 1)
if p1 - p0 > 1: pull('x', TD, p1 - 3, 30, 54, 1)
if z1_ - f1 > 1: pull('x', TD, f1 + 2, 30, 54, 1)
if one:                                                                                                # French door fridge over two freezer drawers
    fm = (f0 + f1) / 2
    for u0, u1 in ((f0, fm), (fm, f1)): front('x', TD, u0, u1, 34, 84, 1); front('x', TD, u0, u1, 84, SOF, 1)
    front('x', TD, f0, f1, 4, 19, 1); front('x', TD, f0, f1, 19, 34, 1)
    pull('x', TD, fm - 2.2, 44, 68, 1); pull('x', TD, fm + 2.2, 44, 68, 1)
    for zz in (16.5, 31.5): box(TD, TD + 1.1, f0 + 9, f1 - 9, zz, zz + 0.5, BRONZE, 'pull')
    if b1 - cab0 > 1: pull('x', TD, cab0 + 2, 30, 54, 1)
else: pull('x', TD, f0 + 2, 30, 54, 1)
if os_ > 0:                                                                                            # 30 in. ovens between 3 in. stiles, speed oven head on the hood line
    om = (p1 + o1_) / 2; front('x', TD, p1, o1_, 4, 24, 1)
    for u0, u1 in ((p1, om), (om, o1_)): front('x', TD, u0, u1, LINT, SOF, 1)
    for u0, u1 in ((p1, p1 + os_), (o1_ - os_, o1_)): front('x', TD, u0, u1, 24, LINT, 1)
    ovs, ov0, ov1 = ((24, 53), (54, LINT)), p1 + os_, o1_ - os_
else:
    front('x', TD, p1, o1_, 4, 18, 1); front('x', TD, p1, o1_, 66, 84, 1); front('x', TD, p1, o1_, 84, SOF, 1)
    ovs, ov0, ov1 = ((18, 47), (48, 66)), p1 + 1.5, o1_ - 1.5
for zz0, zz1 in ovs:                                                                                   # wall oven, speed oven
    box(TD - 1.2, TD - 0.2, ov0, ov1, zz0, zz1, STEEL, 'oven'); box(TD - 0.25, TD, ov0 + 1.5, ov1 - 1.5, zz0 + 2, zz1 - 5, BLACK, 'ovenglass')
    box(TD, TD + 1.6, ov0 + 2.5, ov1 - 2.5, zz1 - 3.4, zz1 - 2.6, STEEL, 'ovenbar')
# hearth: back wall, lacquer hood cabinets, counters, drawers, range
box(0, 0.75, a0, a1, 36, LINT, STONE, 'backwall'); box(0, TD - 0.8, a0, hn, LINT + 0.02, 120, LACQ, 'hoodcarcass')                                                # greige lacquer hood cabinets (owner 12.15)
side = [(a0, (a0 + rs) / 2), ((a0 + rs) / 2, rs)] if rs - a0 > 30 else [(a0, rs)]                        # a pair of doors each side once a side passes 30 in.
for u0, u1 in side + [(rs, re_)] + [(re_ + (u0 - a0), re_ + (u1 - a0)) for u0, u1 in side]: front('x', TD, u0, u1, LINT, SOF, 1, LACQ)
box(6, 24, rs - 2, re_ + 2, LINT - 0.04, LINT + 0.3, FRAME, 'liner'); box(1.5, 2.5, a0 + 4, hn - 4, LINT - 0.3, LINT + 0.02, LED, 'lintel_led')
for u0, u1 in ((a0, rs), (re_, a1)):
    box(0, TD - 1.8, u0 + 0.05, u1 - 0.05, 4, 34.7, OAKD, 'carcass'); box(0, TD, u0, u1, 34.75, 36, STONE, 'counter'); drawers('x', TD - 1.0, u0, u1, 1)
box(0, 26.5, rs + 0.1, re_ - 0.1, 0, 35.6, STEEL, 'range'); box(0, 27, rs + 0.1, re_ - 0.1, 35.6, 36.2, BLACK, 'cooktop'); box(26.5, 26.75, rs + 3, re_ - 3, 7, 26, BLACK, 'rangeglass')
box(26.5, 28.5, rs + 3, re_ - 3, 28.6, 29.4, STEEL, 'rangebar')
for i in range(4): cyl(rs + 6 + i * 8, 33, 26.5, 27.6, 0.9, STEEL, 16, 'x')
# ---------------------------------------------------------------- island, table, chairs, pendant
ix0, iy0, ix1, iy1 = X(G['isl'][0]), Y(G['isl'][1]), X(G['isl'][2]), Y(G['isl'][3]); rc = Y(G['rcl'])
counter_with_sink(ix0, ix1, iy0, iy1, ix0 + 3, ix0 + 21, rc - 16.5, rc + 16.5, 33, 36, STONE)
box(ix0, ix1, iy0, iy0 + 2, 0, 33, STONE, 'waterfall'); box(ix0, ix1, iy1 - 2, iy1, 0, 33, STONE, 'waterfall')
OV = G.get('overhang', 1.0) * 12                                                                       # stool overhang on the east side (15 in. from rev 17)
box(ix0 + 1.5, ix1 - OV - 1.2, iy0 + 2, iy1 - 2, 4, 33, OAKD, 'carcass'); box(ix0 + 3, ix1 - OV - 3, iy0 + 3, iy1 - 3, 0, 4, BRONZE, 'plinth')
for xx in (ix0 + 2.2, ix1 - OV - 2.6): box(xx, xx + 0.4, iy0 + 5, iy1 - 5, 3.5, 3.9, LED, 'plinth_led')
wf = ix0 + 0.6
front('x', wf, y('pull'), y('pull', 1), 4, 32.6, -1); front('x', wf, y('dw'), y('dw', 1), 4, 32.6, -1); front('x', wf, y('sinkbase'), rc, 4, 32.6, -1); front('x', wf, rc, y('sinkbase', 1), 4, 32.6, -1)
front('x', wf, y('trash'), y('trash', 1), 4, 32.6, -1); drawers('x', wf, y('drawS'), y('drawS', 1), -1, z1=32.6)
box(ix1 - OV - 1.2, ix1 - OV - 0.5, iy0 + 2, iy1 - 2, 4, 33, OAK, 'reedback')
faucet(ix0 + 23.5, rc, 36, -1, 0)
for sx_, sy_ in G['stools']:                                                                           # three counter stools
    cx, cy = ix1 + 2.0, Y(sy_); rbox(cx - 7.5, cx + 7.5, cy - 7.5, cy + 7.5, 24.0, 26.6, LEATHER, 1.0, 'stoolseat'); rbox(cx + 5.6, cx + 7.4, cy - 7.5, cy + 7.5, 27.4, 33.0, LEATHER, 0.8, 'stoolback')
    for sx in (-6.4, 6.4):
        for sy2 in (-6.4, 6.4): cyl(cx + sx, cy + sy2, 0, 24.2, 0.32, KSTEEL, 10)
    for sy2 in (-6.4, 6.4): cyl(cx + 6.4, cy + sy2, 24.0, 28.0, 0.32, KSTEEL, 10); box(cx - 6.4, cx + 6.4, cy + sy2 - 0.25, cy + sy2 + 0.25, 8.0, 8.5, KSTEEL, 'rung')
cyl(rc, 52, 0.75, 1.8, 1.3, FRAME, 20, 'x'); box(1.8, 2.6, rc - 0.4, rc + 10, 51.6, 52.4, FRAME, 'potfiller'); box(1.8, 2.6, rc + 9.2, rc + 10, 49.4, 51.6, FRAME, 'potfiller')
tx0, ty0, tx1, ty1 = X(G['tbl'][0]), Y(G['tbl'][1]), X(G['tbl'][2]), Y(G['tbl'][3]); dx, dy, dr = X(G['drum'][0]), Y(G['drum'][1]), G['drum'][2] * 12
box(tx0, tx1, ty0, ty1, 28, 30, STONE, 'table'); cyl(dx, dy, 0, 28, dr - 0.8, STONE, 48)
for i in range(24): a = 2 * math.pi * i / 24; cyl(dx + (dr - 0.8) * math.cos(a), dy + (dr - 0.8) * math.sin(a), 0, 28, 0.95, STONE, 10)
for cx in (tx0 + 12, tx0 + 36): chair(cx, ty1 + 6 - 9.5, 'N')
for cy in (ty0 + 12, ty0 + 36): chair(tx1 + 6 - 9.5, cy, 'E')
def arealight(x, y, z, sx, sy, energy):
    l = bpy.data.lights.new('al', 'AREA'); l.shape = 'RECTANGLE'; l.size = sx * IN; l.size_y = sy * IN; l.energy = energy; l.color = (1.0, 0.82, 0.62)
    o = bpy.data.objects.new('al', l); o.location = Vector((x, y, z)) * IN; S.collection.objects.link(o)
for a_, b_ in G['linears']:                                                                            # two slim linear pendants, undersides at 6'-0"
    xc, l0, l1 = ix0 + 24, Y(a_), Y(b_); box(xc - 1, xc + 1, l0, l1, 72, 74.5, BRONZE, 'linear'); box(xc - 0.6, xc + 0.6, l0 + 1, l1 - 1, 71.9, 72.0, LENS, 'linear_lens')
    for yy in (l0 + 5, l1 - 5): cyl(xc, yy, 74.5, H, 0.15, BRONZE, 8)
    arealight(xc, (l0 + l1) / 2, 71.5, 1.5, l1 - l0 - 2, 22)
# dining table for 8 (staging), chairs half way in
dcx, dcy = X(G['dining_cx']), Y(G['dining_cy'])
box(dcx - 54, dcx + 54, dcy - 21, dcy + 21, 28.2, 30, OAK, 'dining')
for sx in (-48, 48):
    for sy in (-16, 16): box(dcx + sx - 1.5, dcx + sx + 1.5, dcy + sy - 1.5, dcy + sy + 1.5, 0, 28.2, OAK, 'dleg')
for k in range(4):
    cx = dcx - 54 + 13.5 * (2 * k + 1); chair(cx, dcy - 21 - 0.5, 'S'); chair(cx, dcy + 21 + 0.5, 'N')
# ---------------------------------------------------------------- south and east walls: wainscot and stone band
# east wall is plain drywall each side of the scullery door (owner 12.15)
# ---------------------------------------------------------------- east recess: cabinets, coffee and bar, wine column
c0, c1, w0, w1, e0, e1 = y('coffee'), y('coffee', 1), y('wine'), y('wine', 1), y('ewall'), y('ewall', 1)
box(RW + 0.8, RX, R0, R1, 4, 120, OAKD, 'carcass')
em = (e0 + e1) / 2
for u0, u1 in ((e0, em), (em, e1)):
    front('x', RW, u0, u1, 84, SOF, -1); box(RW + 0.1, RW + 0.4, u0 + 1.3, u1 - 1.3, 5.3, 82.7, GLASS, 'dglass')
    for a_ in ((u0 + 0.1, u0 + 1.3, 4, 84), (u1 - 1.3, u1 - 0.1, 4, 84), (u0 + 1.3, u1 - 1.3, 4, 5.3), (u0 + 1.3, u1 - 1.3, 82.7, 84)): box(RW, RW + 0.75, a_[0], a_[1], a_[2], a_[3], BRONZE, 'dframe')
    for k_ in range(5):
        zz_ = 4.5 + k_ * 15.7
        if k_: box(RW + 2, RX - 1, u0 + 1.0, u1 - 1.0, zz_, zz_ + 0.4, GLASS, 'dshelf'); box(RX - 2.2, RX - 1.6, u0 + 3, u1 - 3, zz_ + 14.6, zz_ + 14.8, LED, 'dled')
        cyl((RW + RX) / 2 + 2, (u0 + u1) / 2, zz_ + 0.5, zz_ + 0.5 + (7.5 if (k_ + (u0 > e0)) % 2 else 3.2), 2.1 if (k_ + (u0 > e0)) % 2 else 4.2, STONE if k_ % 2 else OAKD, 24)
box(RX - 0.9, RX - 0.1, e0, e1, 4, 84, OAK, 'dback'); DISP = (RW + 13, (e0 + e1) / 2, 82.5, 8, e1 - e0 - 6); pull('x', RW, em - 2, 30, 54, -1); pull('x', RW, em + 2, 30, 54, -1)
cm = (c0 + c1) / 2
for u0, u1 in ((c0, cm), (cm, c1)): front('x', RW, u0, u1, 84, SOF, -1)
drawers('x', RW, c0, c1, -1, n=2, z1=34.75)
box(RW + 0.8, RX - 0.1, c0 + 0.75, c1 - 0.75, 36, 84, PAINT, 'coffee_void').hide_render = True
box(RX - 1.6, RX - 0.85, c0, c1, 36, 84, STONE, 'coffee_back'); box(RW, RX - 0.85, c0, c0 + 0.75, 36, 84, OAK, 'cheek'); box(RW, RX - 0.85, c1 - 0.75, c1, 36, 84, OAK, 'cheek'); box(RW, RX - 0.85, c0, c1, 83.2, 84, OAK, 'coffee_top')
box(RW, RX - 0.85, c0 + 0.75, c1 - 0.75, 34.75, 36, STONE, 'coffee_ctr')
for zz in (66, 76):
    box(RX - 11, RX - 1.6, c0 + 0.75, c1 - 0.75, zz, zz + 1.5, OAK, 'shelf'); box(RX - 3.2, RX - 2.6, c0 + 3, c1 - 3, zz - 0.25, zz - 0.02, LED, 'shelf_led')
box(RX - 18, RX - 3, cm - 3, cm + 11, 36, 52, STEEL, 'espresso'); box(RX - 18.2, RX - 18, cm - 1, cm + 9, 40, 44, BLACK, 'espresso_face')
# carve the coffee bay out of the carcass: rebuild the carcass in three pieces
for o in [o for o in S.collection.objects if o.name.startswith('coffee_void')]: bpy.data.objects.remove(o)
for o in [o for o in S.collection.objects if o.name.startswith('carcass') and abs(o.data.vertices[0].co.x / IN - (RW + 0.8)) < 30 and min(v.co.x for v in o.data.vertices) / IN > RW]: bpy.data.objects.remove(o)
box(RW + 0.8, RX, e0, e1, 84, SOF, OAKD, 'carcass'); box(RW + 0.8, RX, e0, e0 + 0.75, 4, 84, OAK, 'dside'); box(RW + 0.8, RX, e1 - 0.75, e1, 4, 84, OAK, 'dside'); box(RW + 0.8, RX, c0, c1, 4, 34.7, OAKD, 'carcass'); box(RW + 0.8, RX, c0, c1, 84, SOF, OAKD, 'carcass'); box(RW + 3, RX, R0, R1, 0, 4, OAK, 'toe_e'); box(RX - 0.85, RX, c0, c1, 34.7, 84, OAKD, 'carcass')
box(RW, RW + 0.75, w0 - 0.25, w0, 0, H, OAK, 'divider'); front('x', RW, w0, w1, 84, SOF, -1)
box(RW + 1.5, RX, w0, w1, 4, 84, BLACK, 'winebox').hide_render = True
box(RX - 1, RX, w0, w1, 4, 84, BLACK, 'wine_back'); box(RW + 0.2, RW + 1.4, w0, w0 + 1.5, 4, 84, BLACK, 'wine_stile'); box(RW + 0.2, RW + 1.4, w1 - 1.5, w1, 4, 84, BLACK, 'wine_stile')
box(RW + 0.2, RW + 1.4, w0, w1, 4, 5.5, BLACK, 'wine_rail'); box(RW + 0.2, RW + 1.4, w0, w1, 82.5, 84, BLACK, 'wine_rail'); box(RW + 1.5, RX - 1, w0, w0 + 0.4, 4, 84, BLACK); box(RW + 1.5, RX - 1, w1 - 0.4, w1, 4, 84, BLACK)
box(RW + 1.5, RX - 1, w0, w1, 83.4, 83.6, GLOW, 'wine_glow')
zz = 9.0
while zz < 80:
    box(RW + 2.5, RX - 2, w0 + 1.6, w1 - 1.6, zz, zz + 0.5, OAKD, 'rack')
    for k in range(6): cyl(w0 + 3.4 + k * 3.5, zz + 2.1, RW + 3.0, RW + 15, 1.5, WINE, 14, 'x')
    zz += 7.5
box(RW - 1.1, RW, w0 + 2, w0 + 2.6, 34, 66, STEEL, 'wine_pull')
# ---------------------------------------------------------------- scullery
sy = lambda k, i=0: X(G[k][i])
t0, t1, tr0, tr1, s0, s1, d0, d1, dr0, dr1 = sy('sc_tray'), sy('sc_tray', 1), sy('sc_trash'), sy('sc_trash', 1), sy('sc_sink'), sy('sc_sink', 1), sy('sc_dw'), sy('sc_dw', 1), sy('sc_draw'), sy('sc_draw', 1)
box(SC0, SC1, 0, CD - 1.8, 4, 34.75, OAKD, 'carcass'); box(SC0, SC1, 0, CD - 4, 0, 4, OAKD, 'toe')
counter_with_sink(SC0, SC1, 0, CD, s0 + 3, s1 - 3, 4.5, 21.5, 34.75, 36, STONE)
box(SC0, SC1, 0, 0.75, 36, 72, STONE, 'splash')
ff = CD - 1.0
front('y', ff, t0, t1, 4, 34.75, 1, LACQ); front('y', ff, tr0, tr1, 4, 34.75, 1, LACQ); front('y', ff, s0, (s0 + s1) / 2, 4, 34.75, 1, LACQ); front('y', ff, (s0 + s1) / 2, s1, 4, 34.75, 1, LACQ); front('y', ff, d0, d1, 4, 34.75, 1, LACQ); front('y', ff, dr0, dr1, 4, 34.75, 1, LACQ)
faucet((s0 + s1) / 2, 2.6, 36, 0, 1)
box(PANX, SC1, SCN + 0.8, SCN + 24, 4, H, OAKD, 'carcass')
n = 4; pw = (SC1 - PANX) / n
for i in range(n):
    front('y', SCN, PANX + i * pw, PANX + (i + 1) * pw, 4, 84, -1, LACQ); front('y', SCN, PANX + i * pw, PANX + (i + 1) * pw, 84, SOF, -1, LACQ)
    pull('y', SCN, PANX + (i + 1) * pw - 2 if i % 2 == 0 else PANX + i * pw + 2, 30, 54, -1)
box(EW, PANX + 0.15, R0 - 4.15, R0 - 4, 0, H, SCPAINT, 'recess_back'); box(PANX, PANX + 0.15, R0 - 4, SCN, 0, H, SCPAINT, 'recess_back')      # scullery faces of the recess box, as skins: the recess itself stays hollow
# ---------------------------------------------------------------- lights (downlights are assumed: no ceiling plan yet)
box(0, TD + 0.05, 0, Y(G['fin'][1]), 120, H, PAINT, 'band_w'); box(RW - 0.05, RX, R0, R1, 120, H, PAINT, 'band_e'); box(PANX, SC1, SCN - 0.05, SCN + 24, 120, H, SCPAINT, 'band_p')      # drywall bands
for k_ in range(5):                                                                                    # display cabinet: a light under each shelf, in each bay (light does not pass the glass shelves in this renderer)
    for u_ in ((e0 + em) / 2, (em + e1) / 2): arealight(RW + 11, u_, 4.5 + k_ * 15.7 + 14.4, 7, (e1 - e0) / 2 - 5, 5)
for x_, y_ in G['DL']: spot(X(x_), Y(y_), 30.0)                                                        # downlights from the lighting plan (krev_1215.lights)
arealight((TD + RW) / 2, 3.5, 131, RW - TD - 10, 2.0, 45); arealight((SC0 + SC1) / 2, 3.5, 131, SC1 - SC0 - 10, 2.0, 30); arealight(SC1 - 3.5, (CD + SCN) / 2, 131, 2.0, SCN - CD - 10, 40)      # wall wash at the south window heads
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes['Background']
env = nt.nodes.new('ShaderNodeTexEnvironment'); env.image = bpy.data.images.load(A + '/garden_nook_2k.hdr'); mp = nt.nodes.new('ShaderNodeMapping'); tc = nt.nodes.new('ShaderNodeTexCoord')
mp.inputs['Rotation'].default_value = (0, 0, math.radians(float(os.environ.get('ENVROT', '200')))); nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], env.inputs[0]); nt.links.new(env.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = float(os.environ.get('SKY', '1.4'))
sun = bpy.data.lights.new('sun', 'SUN'); sun.energy = float(os.environ.get('SUN', '1.2')); sun.angle = math.radians(1.2); so = bpy.data.objects.new('sun', sun); S.collection.objects.link(so)
so.rotation_euler = (math.radians(58), 0, math.radians(-68))                                                   # from the west-southwest, 32 degrees up

# ---------------------------------------------------------------- cameras
VIEWS = {'foyer': ((172, 236, 60), (10, 92, 50), 24, 0.0), 'corner': ((172, 14, 60), (0, 112, 52), 22, 0.0), 'detail': ((68, 124, 58), (0, 80, 58), 26, 0.0),
         'east': ((104, Y(G['ewall'][0] / 2 + G['NICHE'][3] / 2), 60), (RW, Y(G['ewall'][0] / 2 + G['NICHE'][3] / 2), 60), 19, 0.03), 'scullery2': ((SC0 + 5, 78, 60), (SC1 - 6, 20, 60), 16, -0.10), 'scullery': (((SC0 + SC1) / 2 + 6, 108, 60), ((SC0 + SC1) / 2 + 6, 0, 60), 17, -0.02)}
def render(view, w, h, samples, out):
    loc, tgt, lens, shift = VIEWS[view]
    cam = bpy.data.cameras.new('cam'); cam.lens = lens; cam.sensor_width = 36; cam.shift_y = shift; cam.clip_start = 0.05
    co = bpy.data.objects.new('cam', cam); S.collection.objects.link(co); co.location = Vector(loc) * IN
    d = Vector(tgt) - Vector(loc); co.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler(); S.camera = co
    S.render.engine = 'CYCLES'; c = S.cycles; c.samples = samples; c.use_denoising = True; c.max_bounces = 6; c.diffuse_bounces = 4; c.glossy_bounces = 4; c.caustics_reflective = False; c.caustics_refractive = False
    c.sample_clamp_indirect = 8.0; c.use_adaptive_sampling = True; c.adaptive_threshold = 0.03
    S.render.resolution_x, S.render.resolution_y = w, h; S.render.threads_mode = 'AUTO'
    S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = float(os.environ.get('EXPO', '-0.25'))
    S.render.filepath = out; S.render.image_settings.file_format = 'PNG'; bpy.ops.render.render(write_still=True); print('saved', out)
if __name__ == '__main__':
    v, w, h, s, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    render(v, w, h, s, out)
