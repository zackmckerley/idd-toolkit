# HD101 Stratford on 16th: stage functions, exec'd at the end of render/stages.py (PR_STAGES=this file), so they see photoreal's and
# stages.py's names (wbox, wcyl, material, R, ALL, DEP, WID, H, BUILDERS, LIGHTPLAN, Matrix, IN, ...). Room inches: X east from the
# kitchen's west wall face, Y north from the refrigerator stub's north face (Archi-Diem A-1.0 Y 797.4), Z up. Ground frame to room:
# X = (Xg - 329.28) / 1.5, Y = (797.4 - Yg) / 1.5.
import math as _mh

def _kx(Xg): return (Xg - 329.28) / 1.5
def _ky(Yg): return (797.4 - Yg) / 1.5

def tile_floor(x0, x1, y0, y1, ox, oy, mod=48.0, code='TL-01', joint=0.0625, holes=(), name='floor_tile'):
    """Tiles laid as pieces over the grout-coloured floor: joints at ox + k*mod and oy + k*mod (the floor finish plan's set-out),
    each tile 1/16 in. shy of the joint, cut at the room edges, skipped where `holes` (x0, x1, y0, y1) cover it."""
    m = material(code)
    xs = [ox + k * mod for k in range(int(_mh.floor((x0 - ox) / mod)), int(_mh.ceil((x1 - ox) / mod)) + 1)]
    ys = [oy + k * mod for k in range(int(_mh.floor((y0 - oy) / mod)), int(_mh.ceil((y1 - oy) / mod)) + 1)]
    n = 0
    for a, b in zip(xs, xs[1:]):
        for c, d in zip(ys, ys[1:]):
            ta, tb, tc, td = max(a + joint / 2, x0), min(b - joint / 2, x1), max(c + joint / 2, y0), min(d - joint / 2, y1)
            if tb - ta < 0.2 or td - tc < 0.2: continue
            if any(ta < h[1] and tb > h[0] and tc < h[3] and td > h[2] and ta >= h[0] and tb <= h[1] and tc >= h[2] and td <= h[3] for h in holes): continue
            wbox(ta, tb, tc, td, 0.01, 0.07, m, name); n += 1
    return n

def _window_in_x_wall(xf, y0, y1, sill, head, thick=8.0, frame='FRAME-WIN', name='win'):
    """A window in a west wall (inner face at X = xf, the wall running from xf - thick to xf): drywall returns, a dark frame, clear glass."""
    fr = material(frame); gl = material('GLASS-CLEAR'); wm = material(R('wall', 'PT-01'))
    wbox(xf - thick, xf - 0.0, y0 - 0.02, y0, sill, head, wm, name + '_ret'); wbox(xf - thick, xf, y1, y1 + 0.02, sill, head, wm, name + '_ret')
    if sill > 0: wbox(xf - thick, xf, y0, y1, sill - 0.02, sill, wm, name + '_stool')
    wbox(xf - thick, xf, y0, y1, head, head + 0.02, wm, name + '_head')
    wbox(xf - 5.0, xf - 3.0, y0, y0 + 1.75, sill, head, fr, name + '_frame'); wbox(xf - 5.0, xf - 3.0, y1 - 1.75, y1, sill, head, fr, name + '_frame')
    wbox(xf - 5.0, xf - 3.0, y0 + 1.75, y1 - 1.75, sill, sill + 2.0, fr, name + '_frame'); wbox(xf - 5.0, xf - 3.0, y0 + 1.75, y1 - 1.75, head - 1.75, head, fr, name + '_frame')
    wbox(xf - 4.1, xf - 3.9, y0 + 1.0, y1 - 1.0, sill + 1.0, head - 1.0, gl, name + '_glass')
    PORTALS.append(('X', xf - 4.0, y0 + 2, y1 - 2, sill + 2, head - 2))

def _x_wall(xf, y0, y1, holes, thick=8.0, name='wall_ext'):
    """A west wall's run from y0 to y1 (inner face X = xf), cut round holes (y0, y1, z0, z1)."""
    wm = material(R('wall', 'PT-01'))
    for r_ in subtract((y0, y1, 0.0, H), holes): wbox(xf - thick, xf, r_[0], r_[1], r_[2], r_[3], wm, name)

def _portals():
    for p in [q for q in PORTALS if q and q[0] == 'X']:
        _, xg, y0, y1, z0, z1 = p
        # facing into the room (+X): the light's -Z turned to +X by -90 degrees about Y; its local X is then up, local Y along the wall
        ld = bpy.data.lights.new('portal', 'AREA'); ld.shape = 'RECTANGLE'; ld.size = (z1 - z0) * IN; ld.size_y = (y1 - y0) * IN
        ld.cycles.is_portal = True
        o = bpy.data.objects.new('portal', ld); bpy.context.collection.objects.link(o)
        o.location = (xg * IN, (y0 + y1) / 2 * IN, (z0 + z1) / 2 * IN); o.rotation_euler = (0, _mh.radians(-90), 0)
    PORTALS[:] = [q for q in PORTALS if not (q and q[0] == 'X')]

def _with_view_roles(view_title):
    global roles
    keep = dict(roles)
    r_ = dict(room['roles'])
    for pat, ov in room.get('views', {}).items():
        if fnmatch.fnmatch(view_title.upper(), pat): r_.update(ov)
    roles = r_
    return keep

def fluted_wall(xf, y0, y1, doors=(), mod=1.5, head=96.0, code='CB-02'):
    """WP-01 (A-5.1): fluted white oak veneer floor to ceiling on an east-facing... on a wall whose face is X = xf facing west: a 3/4 in.
    backing, rounded flutes on a 1-1/2 in. module, flush doors on concealed hinges shown by their 1/8 in. reveals (doors 05 and 06)."""
    m = material(code, '-flute'); gap = material('GAP')
    wbox(xf - 0.75, xf, y0, y1, 0.0, H, m, 'flute_back')
    yy = y0 + 0.2
    while yy + mod - 0.2 < y1:
        wcyl(xf - 0.75, yy + mod / 2, H / 2, mod * 0.42, H - 0.2, 'z', m, 'flute', n=12); yy += mod
    for (a_, b_) in doors:
        for yk in (a_, b_): wbox(xf - 1.45, xf - 0.7, yk - 0.0625, yk + 0.0625, 0.0, head, gap, 'door_reveal')
        wbox(xf - 1.45, xf - 0.7, a_, b_, head - 0.0625, head + 0.0625, gap, 'door_reveal')

def slider_07(yF):
    """Slider 07 (A-1.0, A-5.0): the family room's north wall, a 20'-0" opening (A-1.0 X 357.72 to 573.60) to the covered terrace,
    10'-0" head, three panels in dark frames (finish not scheduled: PLACEHOLDER), clear glass; the terrace beyond under its roof (A-1.0:
    covered terrace about 9'-6" deep to the pool side), exterior pavers, the party wall to the east with the outdoor kitchen counter."""
    wm = material(R('wall', 'PT-01')); fr = material('FRAME-WIN'); gl = material('GLASS-CLEAR')
    x0, x1 = _kx(357.72), _kx(573.60); T_ = 8.0
    world_box(-12.0, x0, yF, yF + T_, 0.0, H, wm, 'wall_north'); world_box(x1, WID + 12.0, yF, yF + T_, 0.0, H, wm, 'wall_north')
    world_box(x0, x1, yF, yF + T_, H - 0.01, H + 4.0, wm, 'wall_north_head')
    pw = (x1 - x0) / 3.0
    for k in range(3):
        a_, b_ = x0 + k * pw, x0 + (k + 1) * pw; dy = 1.5 + (k % 2) * 2.25          # alternate tracks
        wbox(a_, a_ + 2.5, yF + dy, yF + dy + 2.0, 0.0, H - 0.5, fr, 'slider_stile'); wbox(b_ - 2.5, b_, yF + dy, yF + dy + 2.0, 0.0, H - 0.5, fr, 'slider_stile')
        wbox(a_ + 2.5, b_ - 2.5, yF + dy, yF + dy + 2.0, 0.0, 3.5, fr, 'slider_rail'); wbox(a_ + 2.5, b_ - 2.5, yF + dy, yF + dy + 2.0, H - 3.0, H - 0.5, fr, 'slider_rail')
        wbox(a_ + 2.5, b_ - 2.5, yF + dy + 0.9, yF + dy + 1.1, 3.5, H - 3.0, gl, 'slider_glass')
    wbox(x0, x1, yF + 0.5, yF + 7.5, H - 0.5, H, fr, 'slider_head'); wbox(x0, x1, yF + 0.5, yF + 7.5, -0.5, 0.0, fr, 'slider_sill')
    ld = bpy.data.lights.new('portal', 'AREA'); ld.shape = 'RECTANGLE'; ld.size = (x1 - x0 - 4) * IN; ld.size_y = (H - 6) * IN; ld.cycles.is_portal = True
    o = bpy.data.objects.new('portal', ld); bpy.context.collection.objects.link(o)
    o.location = ((x0 + x1) / 2 * IN, (yF + 4.0) * IN, H / 2 * IN); o.rotation_euler = (_mh.radians(-90), 0, 0)   # local -Z to -Y: facing into the room
    # the covered terrace (A-1.0: to Y 118.68 at the pool edge), pavers, its roof, the party wall with the outdoor kitchen
    yT = _ky(118.68); pv = material('PAVER') if 'PAVER' in MATS else material('TL-01')
    world_box(-12.0, WID + 12.0, yF + T_, yT, -6.0, -0.5, pv, 'terrace_floor')
    world_box(-12.0, WID + 12.0, yF + T_, yT, H + 2.0, H + 14.0, wm, 'terrace_roof')
    world_box(-12.0, WID + 12.0, yT - 10.0, yT, H - 10.0, H + 2.0, wm, 'terrace_beam')
    world_box(WID + 0.001, WID + 10.0, yF + T_, yT, -6.0, H + 14.0, wm, 'party_wall')
    st = material(R('counter', 'QZ-01')); bk = material('METAL-BLACK'); ss = material('STAINLESS')
    wbox(WID - 26.0, WID, yF + 30.0, yF + 126.0, -0.5, 35.0, material('CB-02', '-trim'), 'bbq_base'); wbox(WID - 27.0, WID, yF + 30.0, yF + 126.0, 35.0, 36.25, st, 'bbq_top')
    wbox(WID - 24.0, WID - 2.0, yF + 70.0, yF + 106.0, 36.25, 38.0, ss, 'bbq_grill')

def stage_hd101_kitchen():
    """Island (ID-221 views 3 and 4, placed by island_place), the stools the seating view draws, the three P1 pendants at the RCP's
    J-boxes, the refrigerator stub wall, the west wall north into the family room (window 03) and south into the dining room (window 02,
    6'-0" x 10'-0"), floors and ceilings beyond, and the TL-01 48 x 48 floor at the ID-101 set-out."""
    global roles
    rec = next((c['args'] for v in ALL for c in v.get('calls', []) if c['comp'] == 'island_place'), None)
    assert rec, 'no island_place call in the views'
    ISL_X, ISL_L, CABD, TOPD, TOFF, WF, TT = rec['x'], rec['length'], rec['cab_depth'], rec['top_depth'], rec['top_offset'], rec['waterfall'], rec['top_t']
    yN = DEP - rec['from_north']; yS = yN - ISL_L
    keep = _with_view_roles('ISLAND - WORKING FACE (WEST)')
    st = material(R('counter', 'QZ-01')); cab = material(R('cabinet', 'CB-02'), '-trim')
    tx0, tx1 = ISL_X - TOFF, ISL_X - TOFF + TOPD
    wbox(tx0, tx1, yS + WF, yN - WF, 36.0 - TT, 36.0, st, 'island_top')
    wbox(tx0, tx1, yS, yS + WF, 0.0, 36.0, st, 'waterfall'); wbox(tx0, tx1, yN - WF, yN, 0.0, 36.0, st, 'waterfall')
    back = ISL_X + CABD
    wbox(back, back + 0.75, yS + WF + 0.75, yN - WF - 0.75, 4.0, 36.0 - TT, cab, 'island_back_panel')        # seating face, 3 slab panels
    for k in (1, 2):                                                                                       # 1/8 in. joints between the panels
        yy = yS + 2.0 + k * (ISL_L - 4.0) / 3
        wbox(back + 0.70, back + 0.76, yy - 0.0625, yy + 0.0625, 4.0, 36.0 - TT, material('GAP'), 'panel_joint')
    wbox(back - 3.0, back - 2.5, yS + WF + 0.75, yN - WF - 0.75, 0.0, 4.0, cab, 'island_toe_seat')
    M = Matrix.Translation((back * IN, yN * IN, 0)) @ Matrix.Rotation(_mh.radians(-90), 4, 'Z')
    for v in ALL:
        if v['view'].startswith('ISLAND - WORKING'):
            before = set(bpy.data.objects)
            for c in v['calls']:
                if c['depth'] != 0 or c['comp'] in ('counter', 'waterfall', 'miter_corner', 'island_place', 'sink_undermount_front'): continue
                fn = BUILDERS.get(c['comp'])
                if fn: fn(c['args'], c)
            for o in set(bpy.data.objects) - before: o.matrix_world = M @ o.matrix_world
    # sink (A6, 32 x 18 workstation, stainless) and a matte black pull-down faucet behind it
    sk = next((c['args'] for v in ALL if v['view'].startswith('ISLAND - WORKING') for c in v['calls'] if c['comp'] == 'sink_cab' and c['depth'] == 0))
    yc = yN - (sk['x'] + sk['w'] / 2)
    ssm = material('STAINLESS'); bk = material(R('metal', 'METAL-BLACK'))
    wbox(tx0 + 4.0, tx0 + 22.0, yc - 16.0, yc + 16.0, 35.94, 36.005, ssm, 'sink_bowl')
    wbox(tx0 + 5.0, tx0 + 21.0, yc - 15.0, yc + 15.0, 35.80, 35.95, material('GAP'), 'sink_well')
    fxX = tx0 + 24.5
    wcyl(fxX, yc, 36.75, 1.2, 1.5, 'z', bk, 'faucet_base'); wcyl(fxX, yc, 36 + 8.5, 0.6, 15.0, 'z', bk, 'faucet_riser')
    wcyl(fxX - 4.0, yc, 51.5, 0.55, 8.0, 'x', bk, 'faucet_arm'); wcyl(fxX - 8.0, yc, 49.5, 0.75, 4.0, 'z', bk, 'faucet_head')
    roles = keep
    # stools (by owner, staging) from the seating view
    keep = _with_view_roles('ISLAND - SEATING FACE (EAST)')
    M2 = Matrix.Translation(((back + 0.75) * IN, yS * IN, 0)) @ Matrix.Rotation(_mh.radians(90), 4, 'Z')
    for v in ALL:
        if v['view'].startswith('ISLAND - SEATING'):
            before = set(bpy.data.objects)
            for c in v['calls']:
                if c['depth'] == 0 and c['comp'] == 'counter_stool': BUILDERS['counter_stool'](c['args'], c)
            for o in set(bpy.data.objects) - before: o.matrix_world = M2 @ o.matrix_world
    roles = keep
    # P1 pendants (allowance: matte black stem, clear glass globe, warm lamp) at the RCP's J-boxes, 30 in. over the top
    MATS.setdefault('GLOBE-OPAL', {'kind': 'lamp', 'emit': 2.0})
    for l_ in (LIGHTPLAN or []):
        if l_['type'] != 'pendant_hd': continue
        X, Y = l_['X'], l_['Y']; zb = 66.0
        wcyl(X, Y, (H + zb + 10) / 2, 0.25, H - zb - 10, 'z', bk, 'pendant_stem'); wcyl(X, Y, H - 0.4, 2.5, 0.8, 'z', bk, 'pendant_canopy')
        wsphere(X, Y, zb + 5.0, 5.0, material('GLOBE-OPAL'), 'pendant_globe'); wcyl(X, Y, zb + 10.2, 1.2, 1.0, 'z', bk, 'pendant_cap')
        wpoint(X, Y, zb + 5.0, 10.0, 2.0)
    # the refrigerator's stub wall (A-1.0: 24 in. deep, Y 797.4 to 804.6)
    wm = material(R('wall', 'PT-01'))
    wbox(0.0, 24.0, -4.8, -0.001, 0.0, H, wm, 'stub_wall')
    # the west wall beyond the kitchen: north into the family room (to the slider face, A-1.0 Y 291.12), south into the dining room
    yF = _ky(291.12); yD = _ky(984.5)
    w03a = (_ky(560.52), _ky(506.52)); w03b = (_ky(367.56), _ky(313.56)); w02 = (_ky(948.48), _ky(840.60))
    _x_wall(0.0, DEP + 6.0, yF, [(w03a[0], w03a[1], 30.0, H), (w03b[0], w03b[1], 30.0, H)], name='wall_family')
    _window_in_x_wall(0.0, w03a[0], w03a[1], 30.0, H, name='win03a'); _window_in_x_wall(0.0, w03b[0], w03b[1], 30.0, H, name='win03b')
    _x_wall(0.0, yD, -6.0, [(w02[0], w02[1], 0.0, H)], name='wall_dining')
    _window_in_x_wall(0.0, w02[0], w02[1], 0.0, H, name='win02')
    _portals()
    # floors and ceilings beyond the kitchen's own (which run 12 in. past its edges), closing walls out of view
    fl = material(R('floor', 'GROUT-TL')); cl = material(R('ceiling', 'PT-CEIL'))
    world_box(-12.0, WID + 12.0, DEP + 12.0, yF, -2.0, 0.0, fl, 'floor_family'); world_box(-12.0, WID + 12.0, yD, -12.0, -2.0, 0.0, fl, 'floor_dining')
    world_box(-12.0, WID + 12.0, DEP + 12.0, yF, H, H + 4.0, cl, 'ceiling_family'); world_box(-12.0, WID + 12.0, yD, -12.0, H, H + 4.0, cl, 'ceiling_dining')
    slider_07(yF)
    world_box(WID + 0.001, WID + 6.0, DEP + 6.0, yF, 0.0, H, wm, 'wall_family_east')
    fluted_wall(WID, max(DEP + 0.5, _ky(579.6)), yF, doors=[(_ky(572.88), _ky(515.88)), (_ky(375.00), _ky(318.12))])
    world_box(WID + 0.001, WID + 6.0, yD, -6.0, 0.0, H, wm, 'wall_dining_east')
    world_box(-12.0, WID + 12.0, yD - 6.0, yD, 0.0, H, wm, 'wall_living_closed')
    # TL-01 48 x 48 at the ID-101 set-out: joints at X = 65.6 + 48k (a tile centred on the open plan), Y = 1.52 + 48k (a full tile at slider 07)
    n = tile_floor(-6.0, WID, yD, yF, _kx(463.68 - 36.0), _ky(291.12) - 48.0 * 7, holes=[(tx0, tx1, yS, yN)])
    print('HD101 kitchen stage: island', round(ISL_L, 2), 'x', TOPD, 'at X', tx0, '| floor tiles', n)

STAGES['hd101_kitchen'] = stage_hd101_kitchen


def stage_hd101_mbath():
    """Primary bath (ID-311): the shower behind its glass built from its own elevations (views 5 to 7) at its plan place, its floor
    (TL-02 12 x 24 sloped to the drain, drawn flat) and ceiling; the bath floor in TL-01 48 x 48 at the ID-101 set-out. Room inches:
    X east from the bath's west face (A-1.1 X 1119.72), Y north from its south face (A-1.1 Y 588.00)."""
    global V, roles
    V0, R0 = V, roles
    at = lambda name: next(i for i, v_ in enumerate(ALL) if v_['view'] == name)
    place = lambda X, Y, rot: Matrix.Translation((X * IN, Y * IN, 0)) @ Matrix.Rotation(_mh.radians(rot), 4, 'Z')
    ux = lambda Xu: (Xu - 1119.72) / 1.5; uy = lambda Yu: (588.0 - Yu) / 1.5
    SX0, SX1, SY1 = ux(1243.20), ux(1317.60), uy(509.16)
    for i_, v_ in enumerate(ALL):
        if v_['view'] == 'SHOWER - SOUTH': v_['thick'] = 0.5
    for nm, X, Y, rot in (('SHOWER - NORTH', SX0, SY1, 0), ('SHOWER - EAST', SX1, SY1, -90), ('SHOWER - SOUTH', SX1, 0.02, 180)):
        build_wall(at(nm), place(X, Y, rot), 60.0)
    V, roles = V0, R0
    fl = material(R('floor', 'GROUT-TL')); cl = material(R('ceiling', 'PT-CEIL'))
    world_box(WID + 12.0, SX1 + 6.0, -6.0, SY1 + 6.0, -2.0, 0.0, fl, 'shower_floor_base')
    world_box(WID + 12.0, SX1 + 6.0, -6.0, SY1 + 6.0, H, H + 4.0, cl, 'shower_ceiling')
    tile_floor(SX0 + 0.5, SX1, 0.02, SY1, SX0 + 0.5, 0.02, mod=24.0, code='TL-02', name='shower_tile')
    # the bath floor: joints at ID-101's level 2 set-out (a tile centred on the corridor, a full tile at slider 24)
    tile_floor(0.0, WID, 0.0, DEP, 36.76, 4.64)
    print('HD101 primary bath stage: shower', round(SX1 - SX0, 2), 'x', round(SY1, 2))

STAGES['hd101_kitchen'] = stage_hd101_kitchen
STAGES['hd101_mbath'] = stage_hd101_mbath
