# Builders added 11.09.26 for the room renderings: kitchen cabinetry and appliances, the master bedroom pieces, the arched pair.
# Exec'd inside photoreal.py's namespace (box, cyl, sweep, material, R, ...), wall coordinates: x along the wall, y up, d out from the face.
import math as _m

MATS.setdefault('TOE', {'hex': '#2A2826', 'rough': 0.8, 'kind': 'paint'})
MATS.setdefault('STAINLESS', {'hex': '#B9B8B4', 'rough': 0.28, 'kind': 'metal', 'lin': [0.52, 0.51, 0.49], 'brushed': True})
MATS.setdefault('GRATE', {'hex': '#1C1C1C', 'rough': 0.45, 'kind': 'metal', 'lin': [0.03, 0.03, 0.03]})
MATS.setdefault('LED-STRIP', {'kind': 'lamp', 'emit': 2.2})   # 11.09.26 night: 6.0 blew out the shelves and darkened everything else

cab_mat = lambda: material(R('cabinet', 'CAB-01'), '-trim')
stone_mat = lambda: material(R('counter', 'STONE-TOP'))
metal_mat = lambda: material(R('metal', 'METAL-NICKEL'))


def _cab_depth(y0, y1, a=None):
    """The depth the drawing records on the call (11.09.26: the drawings now pass it); 24 in. when a call carries none."""
    return float((a or {}).get('depth') or 24.0)


def _prism(pts, d0, d1, mat, name='prism'):
    """Extrude a 2-D outline (wall x, y) from d0 to d1."""
    n = len(pts)
    v = [(x, y, d1) for x, y in pts] + [(x, y, d0) for x, y in pts]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    o = obj_from(v, f, mat, name)
    me = o.data; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    return o


def _bar_pull(cx, cy, length, vertical, d, metal=None):
    metal = metal or metal_mat()
    if vertical:
        cyl(cx, cy, d + 1.1, 0.25, length, 'y', metal, 'pull')
        for yy in (cy - length / 2 + 0.6, cy + length / 2 - 0.6): cyl(cx, yy, d + 0.55, 0.2, 1.1, 'd', metal, 'post')
    else:
        cyl(cx, cy, d + 1.1, 0.25, length, 'x', metal, 'pull')
        for xx in (cx - length / 2 + 0.6, cx + length / 2 - 0.6): cyl(xx, cy, d + 0.55, 0.2, 1.1, 'd', metal, 'post')


SHAKER = 1.375   # idd_kitchen.SHAKER: the slim shaker frame (owner 11.09.26 night)


def _frame(x0, y0, x1, y1, k, d0, d1, mat, nm):
    """A rectangular frame k wide: stiles full height, rails between them, so no two pieces overlap (overlapping coplanar faces
    render black with the bevel shader: the glass doors' black corners, 11.09.26)."""
    box(x0, x0 + k, y0, y1, d0, d1, mat, nm); box(x1 - k, x1, y0, y1, d0, d1, mat, nm)
    box(x0 + k, x1 - k, y0, y0 + k, d0, d1, mat, nm); box(x0 + k, x1 - k, y1 - k, y1, d0, d1, mat, nm)


def _inset_front(x0, y0, x1, y1, D, mat=None, glass=False, style='slim_shaker', r=0.125):
    """An inset door or drawer front in its face-frame opening, a dark 1/8 in. reveal round it, flush with the frame. A slim shaker
    front is a 1-3/8 in. frame with the panel 1/4 in. back, so its inside edges read as the shaker line."""
    mat = mat or cab_mat()
    if not glass:
        box(x0, x1, y0, y1, D - 0.02, D + 0.01, material('GAP'), 'reveal')
        k = SHAKER
        if style == 'slim_shaker' and x1 - x0 > 2 * (k + r) + 2 and y1 - y0 > 2 * (k + r) + 2:
            _frame(x0 + r, y0 + r, x1 - r, y1 - r, k, D + 0.01, D + 0.31, mat, 'shaker_frame')
            box(x0 + r + k, x1 - r - k, y0 + r + k, y1 - r - k, D + 0.01, D + 0.06, mat, 'shaker_panel')
        else:
            box(x0 + r, x1 - r, y0 + r, y1 - r, D + 0.01, D + 0.31, mat, 'front')
        return
    _frame(x0 + r, y0 + r, x1 - r, y1 - r, 1.75, D - 0.69, D + 0.31, mat, 'glass_frame')
    box(x0 + r + 1.75, x1 - r - 1.75, y0 + r + 1.75, y1 - r - 1.75, D - 0.3, D - 0.25, material('GLASS-CLEAR'), 'glass')


def _carcass(x, w, y0, y1, D, interior=False):
    if interior:   # a glass cabinet: the carcass is hollow, a painted interior with two shelves and a lit top; the sides stop 3/4 in.
        m = cab_mat()  # short of the face so the face frame owns the front (no shared faces)
        box(x, x + w, y0, y1, 0.0, 0.75, m, 'cab_back')
        box(x, x + 0.75, y0, y1, 0.75, D - 0.75, m, 'cab_side'); box(x + w - 0.75, x + w, y0, y1, 0.75, D - 0.75, m, 'cab_side')
        box(x + 0.75, x + w - 0.75, y0, y0 + 0.75, 0.75, D - 0.75, m, 'cab_bottom'); box(x + 0.75, x + w - 0.75, y1 - 0.75, y1, 0.75, D - 0.75, m, 'cab_top')
        for k in (1, 2):
            yy = y0 + (y1 - y0) * k / 3; box(x + 0.75, x + w - 0.75, yy - 0.25, yy + 0.25, 1.0, D - 1.5, material('GLASS-CLEAR'), 'shelf')
        box(x + 2, x + w - 2, y1 - 1.0, y1 - 0.8, 2.0, D - 2.0, material('LED-STRIP'), 'cab_led')
        return
    box(x, x + w, y0, y1, 0.0, D, cab_mat(), 'carcass')


def b_toe(a, ctx):
    # the kick in the cabinet finish, 3 in. back from the cabinet face (owner 11.09.26 PM: "the toe kicks need to match the cabinets")
    D = float(a.get('depth') or 24.0)
    # the run's toe leaves out the spans of undercounter appliances, which build their own toe round a grille: two toes on one face
    # z-fought into black triangles (owner 11.10.26)
    import __main__ as _M
    calls = (getattr(_M, 'V', None) or {}).get('calls', [])
    cut = sorted((c['args']['x'], c['args']['x'] + c['args']['w']) for c in calls if c.get('comp') == 'undercounter_appliance' and c.get('depth', 0) == 0)
    xs = a['x0']
    for c0, c1 in cut:
        if c1 <= xs or c0 >= a['x1']: continue
        if c0 - xs > 0.01: box(xs, c0, 0.0, 4.5, 0.0, D - 3.0, cab_mat(), 'toe')
        xs = max(xs, c1)
    if a['x1'] - xs > 0.01: box(xs, a['x1'], 0.0, 4.5, 0.0, D - 3.0, cab_mat(), 'toe')


def b_frame_opening(a, ctx):
    if ctx.get('depth', 0) != 0: return
    D = _cab_depth(a['y0'], a['y1'], a)
    box(a['x0'], a['x1'], a['y0'], a['y1'], 0.0, D - 0.02, cab_mat(), 'carcass')   # the box behind the opening (no face frame: fronts touch)
    _inset_front(a['x0'], a['y0'], a['x1'], a['y1'], D, style=a.get('style') or 'slim_shaker', r=0.0625)


def b_drawer_stack(a, ctx):
    x, w, n, top, bottom = a['x'], a['w'], a.get('n', 3), a.get('top', 34.75), a.get('bottom', 4.5); st_ = a.get('style', 'flat')
    D = _cab_depth(bottom, top, a); S = float(a.get('stile', 2.0)); r_ = float(a.get('reveal', 0.125))
    _carcass(x, w, bottom, top, D)
    inner = top - bottom - S * (n + 1)
    hs = [inner * 0.22] + [inner * (0.78 / (n - 1))] * (n - 1) if n > 1 else [inner]
    y = top - S
    for h in hs:
        _inset_front(x + S, y - h, x + w - S, y, D, style=st_, r=r_)
        _bar_pull(x + w / 2, y - h / 2, min(12.0, w * 0.4), False, D + 0.31)
        y -= h + S


def _doors(x, w, y0, y1, n, glass, pulls, hinge='L', depth=None, style='flat', S=2.0, r=0.125):
    D = float(depth or 24.0)
    _carcass(x, w, y0, y1, D, interior=glass)
    if glass:   # the face frame around a glass cabinet: stiles full height, rails between, the center stile between the rails
        m = cab_mat()
        if S > 0.01:
            _frame(x, y0, x + w, y1, S, D - 0.75, D, m, 'ff')
            if n == 2: box(x + w / 2 - S / 2, x + w / 2 + S / 2, y0 + S, y1 - S, D - 0.75, D, m, 'ff')
        else:          # no face frame: a thin edge band round the hollow box behind the touching glass doors
            _frame(x, y0, x + w, y1, 0.75, D - 0.75, D, m, 'ff')
    dw = (w - (n + 1) * S) / n
    for i in range(n):
        dx = x + S + i * (dw + S)
        _inset_front(dx, y0 + S, dx + dw, y1 - S, D, glass=glass, style=style, r=r)
        if pulls:
            right = (i == 0 and n == 2) or (n == 1 and hinge == 'L')
            px = dx + dw - 2.2 if right else dx + 2.2
            # exactly where idd_kitchen draws it (owner 11.09.26 night: "door handles in the correct places per the drawing")
            py = (y0 + y1) / 2 if (y1 - y0) < 40 else (y0 + 36 if y1 > 60 else y0 + (y1 - y0) * 0.5)
            _bar_pull(px, py, 6.0, True, D + 0.31)


def b_door_pair_cab(a, ctx):
    _doors(a['x'], a['w'], a['y0'], a['y1'], 2, a.get('glass'), a.get('pulls', True), depth=a.get('depth'), style=a.get('style', 'flat'), S=float(a.get('stile', 2.0)), r=float(a.get('reveal', 0.125)))


def b_single_door_cab(a, ctx):
    _doors(a['x'], a['w'], a['y0'], a['y1'], 1, a.get('glass'), True, a.get('hinge', 'L'), depth=a.get('depth'), style=a.get('style', 'flat'), S=float(a.get('stile', 2.0)), r=float(a.get('reveal', 0.125)))


def b_sink_cab(a, ctx):
    x, w, bottom, top, front = a['x'], a['w'], a.get('bottom', 4.5), a.get('top', 34.75), a.get('front', 7.0)
    st_ = a.get('style', 'flat'); D = float(a.get('depth') or 24.0); S = float(a.get('stile', 2.0)); r_ = float(a.get('reveal', 0.125))
    _doors(x, w, bottom, top - front, 2, False, True, depth=D, style=st_, S=S, r=r_)
    _carcass(x, w, top - front, top, D); _inset_front(x + S, top - front + S / 2, x + w - S, top - S / 2, D, style=st_, r=r_)


def b_counter(a, ctx):
    top, slab, ov = a.get('top', 36.0), a.get('slab', 1.25), a.get('overhang', 0.0) or 0.0
    box(a['x0'] - ov, a['x1'] + ov, top - slab, top, 0.0, 25.5, stone_mat(), 'counter')


def b_splash_slab(a, ctx):
    if R('splash', None):
        # a stone splash (HD101: QZ-01 to the uppers): one 3/4 in. slab, cut round the windows set in it, with the receptacles on its face
        st = material(R('splash', 'STONE-TOP'))
        holes = [(c['args']['x'], c['args']['x'] + c['args']['w'], c['args']['sill'], c['args']['head']) for c in V.get('calls', [])
                 if c['comp'] == 'window' and c.get('depth', 0) == 0]
        for r_ in subtract((a['x0'], a['x1'], a['y0'], a['y1']), holes): box(r_[0], r_[1], r_[2], r_[3], 0.0, 0.75, st, 'splash')
        pm = material('PLATE-WHITE')
        for c in V.get('calls', []):
            if c['comp'] != 'outlet' or c.get('depth', 0) != 0: continue
            cx, cy = c['args']['cx'], c['args'].get('cy') or 18.0
            if not (a['x0'] <= cx <= a['x1'] and a['y0'] <= cy <= a['y1']): continue
            hz = c['args'].get('horizontal'); pw, ph = (4.5, 2.75) if hz else (2.75, 4.5)
            box(cx - pw / 2, cx + pw / 2, cy - ph / 2, cy + ph / 2, 0.75, 0.95, pm, 'plate')
            for (xx, yy) in (((cx, cy + 1.1), (cx, cy - 1.1)) if not hz else ((cx - 1.1, cy), (cx + 1.1, cy))):
                cyl(xx, yy, 1.02, 0.62, 0.14, 'd', pm, 'face')
        return
    b_tile_grid({'x0': a['x0'], 'x1': a['x1'], 'y0': a['y0'], 'y1': a['y1'], 'module': (12, 4), 'grout': 0.0625}, ctx)


def b_floating_shelf(a, ctx):
    fin = a.get('finish', 'stone')   # the drawing records it: stone, white oak to the floor (owner 11.10.26), or paint
    sm = stone_mat() if fin == 'stone' else (material(R('shelf', 'WD-SHELF')) if fin == 'wood' else cab_mat())
    box(a['x'], a['x'] + a['w'], a['y'], a['y'] + a.get('thick', 2.0), 0.0, 10.0, sm, 'shelf')
    box(a['x'] + 1, a['x'] + a['w'] - 1, a['y'] - 0.05, a['y'], 1.0, 2.0, material('LED-STRIP'), 'shelf_led')


def b_light_rail(a, ctx):
    """The light rail on the face of the uppers, LS2 tape behind it (11.09.26 night: without it the zone over the bar's top shelf read dark)."""
    h = a.get('h', 1.5); D = float(a.get('depth') or 25.0)
    box(a['x0'], a['x1'], a['y'] - h, a['y'], D - 1.0, D, cab_mat(), 'light_rail')
    if a.get('led', True): box(a['x0'] + 1, a['x1'] - 1, a['y'] - 0.06, a['y'] - 0.01, D - 4.0, D - 2.5, material('LED-STRIP'), 'rail_led')


def b_pot_filler(a, ctx):
    cx, y = a['cx'], a['y']; m = metal_mat()
    cyl(cx, y, 0.6, 1.4, 1.2, 'd', m, 'flange'); cyl(cx, y, 4.5, 0.5, 8.0, 'd', m, 'arm'); cyl(cx, y - 2.5, 8.5, 0.4, 5.0, 'y', m, 'spout')


def b_outlet_splash(a, ctx):
    b_outlet({'cx': a['cx'], 'cy': a.get('cy', 42.0), 'horizontal': True}, ctx)


def b_pro_range(a, ctx):
    """48 in. dual-fuel professional range, built like the real thing: brushed stainless body and front frame, two oven doors
    (30 + 18) with framed dark glass and tubular handles on round brackets, a control rail of eight knobs with bezels, six
    sealed burners under continuous cast-iron grates and a griddle at the right, a vented kick and a low island backguard."""
    x, w, h = a['x'], a.get('w', 48.0), a.get('h', 36.0)
    ss = material('STAINLESS'); ci = material('GRATE'); gl = material('OVEN-GLASS'); gap = material('GAP')
    D = 27.0
    box(x + 0.06, x + w - 0.06, 4.5, h - 1.0, 0.5, D - 0.5, ss, 'range_body')
    box(x + 0.06, x + w - 0.06, 0.0, 4.5, 0.5, D - 2.5, gap, 'range_toe')
    for i in range(10): box(x + 4 + i * (w - 8) / 10, x + 4 + i * (w - 8) / 10 + 2.6, 1.2, 3.4, D - 2.55, D - 2.45, ss, 'kick_vent')
    rail_y = h - 6.0
    box(x + 0.3, x + w - 0.3, rail_y, h - 1.0, D - 0.5, D + 0.6, ss, 'control_rail')
    for i in range(8):
        kx = x + 4.5 + (w - 9) * i / 7
        cyl(kx, rail_y + 2.5, D + 0.75, 1.15, 0.3, 'd', ss, 'bezel'); cyl(kx, rail_y + 2.5, D + 1.6, 0.85, 1.5, 'd', ss, 'knob')
        box(kx - 0.08, kx + 0.08, rail_y + 2.6, rail_y + 3.3, D + 2.32, D + 2.38, gap, 'knob_pointer')
    split = x + 30.0
    for (d0, d1) in ((x + 0.5, split - 0.25), (split + 0.25, x + w - 0.5)):
        box(d0, d1, 5.0, rail_y - 0.6, D - 0.5, D + 0.6, ss, 'oven_door')
        box(d0 + 3.0, d1 - 3.0, 9.5, rail_y - 9.0, D + 0.6, D + 0.64, gl, 'oven_window')
        for (p0, p1, q0, q1) in ((d0 + 2.6, d1 - 2.6, 9.1, 9.5), (d0 + 2.6, d1 - 2.6, rail_y - 9.0, rail_y - 8.6), (d0 + 2.6, d0 + 3.0, 9.1, rail_y - 8.6), (d1 - 3.0, d1 - 2.6, 9.1, rail_y - 8.6)):
            box(p0, p1, q0, q1, D + 0.6, D + 0.7, ss, 'window_frame')
        hy = rail_y - 4.0
        cyl((d0 + d1) / 2, hy, D + 2.4, 0.55, d1 - d0 - 5.0, 'x', ss, 'handle')
        for hx in (d0 + 3.0, d1 - 3.0): cyl(hx, hy, D + 1.5, 0.45, 1.9, 'd', ss, 'handle_bracket')
    box(x, x + w, h - 1.0, h, 0.5, D - 0.5, ss, 'cooktop')
    gw = (w - 2.0) * 2.0 / 3.0; gx0 = x + 1.0
    for i in range(6):                                   # sealed burners: black caps on brass-tone bases under the grates
        bx_ = gx0 + gw / 6.0 + (i % 3) * gw / 3.0; bz = 7.0 if i < 3 else 20.0
        cyl(bx_, h + 0.5, bz, 2.3, 1.0, 'y', ss, 'burner_base'); cyl(bx_, h + 1.05, bz, 1.6, 0.4, 'y', ci, 'burner_cap')
    for k in range(3):                                   # continuous cast-iron grates, three sections, bars both ways
        g0 = gx0 + k * gw / 3.0 + 0.2; g1 = gx0 + (k + 1) * gw / 3.0 - 0.2
        for zz in (2.0, 13.5, 25.0): box(g0, g1, h + 1.6, h + 2.2, zz - 0.3, zz + 0.3, ci, 'grate_bar')
        for xx in (g0 + 0.3, (g0 + g1) / 2, g1 - 0.3): box(xx - 0.3, xx + 0.3, h + 1.6, h + 2.2, 1.7, 25.3, ci, 'grate_bar')
    box(gx0 + gw + 0.4, x + w - 1.0, h + 0.2, h + 0.9, 2.0, 25.0, ss, 'griddle')
    box(x, x + w, h, h + 3.0, 0.5, 2.0, ss, 'backguard')


def b_hood_breast(a, ctx):
    x, w, y0, Hh, dp = a['x'], a['w'], a['y0'], a['H'], float(a.get('depth') or 27.0)
    # a rectangular breast exactly as drawn: straight sides, no taper, floor of the breast at the hood bottom, up to the ceiling
    m = stone_mat() if a.get('style') == 'stone' else material(R('hood', 'HOOD-PLASTER'))
    box(x, x + w, y0, Hh, 0.0, dp, m, 'hood_breast')
    box(x + 3, x + w - 3, y0 - 0.02, y0 + 0.02, 3.0, dp - 3.0, material('GAP'), 'hood_liner')


def b_waterfall(a, ctx):   # the island is built whole by the kitchen staging
    return


def b_chair_rail(a, ctx):
    y, h = a['y'], a.get('h') or T.get('cap', 2.5) if isinstance(T, dict) else 2.5
    box(a['x0'], a['x1'], y, y + (h or 2.5), 0.0, 1.0, trim_mat(), 'chair_rail')


def b_arched_door_pair(a, ctx):
    """A pair under a semicircular head: arched casing swept over the jambs, leaves cut to the arch with a raised panel each,
    wall spandrels closing the corners of the rectangular hole above the spring line, vertical pulls at the meeting stiles."""
    x, w, spring = a['x'], a['w'], a['spring']; r = w / 2.0; cx = x + r; apex = spring + r
    cs = a.get('cs') or T['casing']; wm = wall_mat(); tm = trim_mat(); dm = material(R('door', 'PT-01-SATIN'), '-trim')
    def arcpts(rad, a0, a1, n=28):
        return [(cx + rad * _m.cos(_m.radians(a0 + (a1 - a0) * i / n)), spring + rad * _m.sin(_m.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    # spandrels (the wall hole is cut to the rectangle up to the apex)
    _prism([(x, spring), (x, apex + 0.01)] + arcpts(r, 90, 180, 20)[:-1], -6.0, 0.0, wm, 'wall_spandrel')
    _prism([(x + w, apex + 0.01), (x + w, spring)] + arcpts(r, 0, 90, 20), -6.0, 0.0, wm, 'wall_spandrel')
    # jamb lining in the wall thickness: legs and the arched soffit
    box(x - 0.01, x + 0.75, 0, spring, -5.5, 0.0, dm, 'jamb'); box(x + w - 0.75, x + w + 0.01, 0, spring, -5.5, 0.0, dm, 'jamb')
    pts = arcpts(r, 180, 0, 28)
    for p, q in zip(pts[:-1], pts[1:]):
        v = [(p[0], p[1], 0.0), (q[0], q[1], 0.0), (q[0], q[1], -5.5), (p[0], p[1], -5.5)]
        obj_from(v, [(0, 1, 2, 3), (3, 2, 1, 0)], dm, 'jamb_arch')
    # casing over the jambs and the arch
    sweep([(x, 0.0)] + [(x, spring)] + arcpts(r, 180, 0, 28)[1:-1] + [(x + w, spring), (x + w, 0.0)], casing_profile(cs), tm, 'casing')
    # the leaves
    st = 4.5; rb = 9.0; rt = 4.5; fd = -0.25; back = fd - 1.75
    def top(px, rad): return spring + _m.sqrt(max(0.0, rad * rad - (px - cx) ** 2))
    for (x0, x1, left) in ((x + 0.06, cx - 0.03, True), (cx + 0.03, x + w - 0.06, False)):
        ang0 = _m.degrees(_m.acos(max(-1, min(1, (x1 - cx) / r)))); ang1 = _m.degrees(_m.acos(max(-1, min(1, (x0 - cx) / r))))
        outline = [(x0, 0.5), (x1, 0.5)] + [(cx + (r - 0.06) * _m.cos(_m.radians(ang0 + (ang1 - ang0) * i / 20)), spring + (r - 0.06) * _m.sin(_m.radians(ang0 + (ang1 - ang0) * i / 20))) for i in range(21)]
        _prism(outline, back, fd, dm, 'leaf')
        rp = r - rt; p0, p1 = x0 + st, x1 - st
        a0_ = _m.degrees(_m.acos(max(-1, min(1, (p1 - cx) / rp)))); a1_ = _m.degrees(_m.acos(max(-1, min(1, (p0 - cx) / rp))))
        path = [(p0, rb), (p1, rb)] + [(cx + rp * _m.cos(_m.radians(a0_ + (a1_ - a0_) * i / 16)), spring + rp * _m.sin(_m.radians(a0_ + (a1_ - a0_) * i / 16))) for i in range(17)]
        sweep(path, [(q, d + fd - 0.5) for q, d in sticking_profile()], dm, 'sticking', closed=True)
        _prism(path, fd - 0.75, fd - 0.5, dm, 'panel')
        px = x1 - 2.2 if left else x0 + 2.2
        _bar_pull(px, 40.0, 12.0, True, fd, metal_mat())
    box(x, x + w, 0.0, apex, back - 0.05, back, material('GAP'), 'doorback')


def b_bed_king(a, ctx):
    cx, hb_w, hb_h, w, top = a['cx'], a.get('hb_w', 76), a.get('hb_h', 54), a.get('w', 76), a.get('top', 25)
    up = material(R('upholstery', 'FAB-HEADBOARD')); lin = material(R('bedding', 'FAB-BEDDING'))
    soft_wall = lambda x0, x1, y0, y1, d0, d1, mat, rad, nm: _soft(x0, x1, y0, y1, d0, d1, mat, rad, nm)
    soft_wall(cx - hb_w / 2, cx + hb_w / 2, 0.0, hb_h, 0.0, 4.0, up, 1.2, 'headboard')
    box(cx - w / 2 - 1, cx + w / 2 + 1, 3.0, 13.0, 4.0, 84.0, up, 'bed_base')                       # upholstered platform, 78 x 80
    for lx_ in (cx - w / 2 + 1, cx + w / 2 - 3):
        for ld_ in (6.0, 80.0): box(lx_, lx_ + 2.0, 0.0, 3.0, ld_, ld_ + 2.0, material('WOOD-FURN'), 'bed_leg')
    soft_wall(cx - w / 2, cx + w / 2, 13.0, top - 0.5, 4.0, 84.0, lin, 1.2, 'mattress')                         # king, 76 x 80 (owner 11.11.26: the bed read long)
    soft_wall(cx - w / 2 - 3.5, cx + w / 2 + 3.5, top - 0.5, top + 0.8, 30.0, 85.5, lin, 0.6, 'duvet')          # duvet over the lower two-thirds
    # the drop and the sides sit just inside the top's faces: equal faces z-fought (joints audit, 11.11.26)
    soft_wall(cx - w / 2 - 3.4, cx + w / 2 + 3.4, 15.0, top + 0.7, 84.2, 85.4, lin, 0.6, 'duvet_drop')        # a 10 in. drop: the base shows
    for sx in (-1, 1): soft_wall(cx + sx * (w / 2 + 2.2) - 0.65, cx + sx * (w / 2 + 2.2) + 0.65, 15.0, top + 0.7, 30.2, 85.2, lin, 0.6, 'duvet_side')
    for px in (cx - w / 4, cx + w / 4):
        soft_wall(px - 13, px + 13, top, top + 25.0, 4.5, 10.5, up, 3.5, 'euro_sham')                          # upright against the headboard
        soft_wall(px - 14, px + 14, top, top + 6.5, 11.0, 30.0, lin, 3.0, 'pillow')
    soft_wall(cx - w / 2 - 3.6, cx + w / 2 + 3.6, top + 0.3, top + 1.6, 64.0, 79.0, material('GARM-6'), 0.5, 'throw')


def b_nightstand(a, ctx):
    x, w, h, n = a['x'], a.get('w', 22), a.get('h', 28), a.get('drawers', 2)
    m = material(R('nightstand', 'WOOD-FURN'))
    box(x, x + w, 0.0, h, 1.0, 19.0, m, 'nightstand')
    for i in range(n):   # drawer fronts 5/8 in. proud with 1/8 in. reveals (a full-face black 'gap' read as black drawers, 11.11.26)
        y0 = 6 + i * (h - 8) / n; y1 = y0 + (h - 8) / n
        box(x + 1, x + w - 1, y0 + 0.0625, y1 - 0.0625, 19.0, 19.625, m, 'ns_front')
        _bar_pull(x + w / 2, (y0 + y1) / 2, 5.0, False, 19.625, material('METAL-BRASS'))
    if not a.get('lamp', True): return   # owner 11.11.26: no lamp where a sconce is drawn beside the bed
    # a lamp
    cyl(x + w / 2, h + 7, 10.0, 2.2, 14.0, 'y', material('CERAMIC-LAMP') if 'CERAMIC-LAMP' in MATS else material('PLATE-WHITE'), 'lamp_base')
    cyl(x + w / 2, h + 19, 10.0, 6.0, 9.0, 'y', material('LAMP'), 'lamp_shade', cap=True)
    lamp(x + w / 2, h + 19, 10.0, watts=6.0, radius=2.0)


def _bevel(o, w, seg=4):
    if o is None: return o
    bv = o.modifiers.new('bevel', 'BEVEL'); bv.width = w * IN; bv.segments = seg; bv.limit_method = 'NONE'
    for pg in o.data.polygons: pg.use_smooth = True
    return o


def b_bed_curved(a, ctx):
    """Owner's reference (11.11.26): a mocha velvet king with a rounded headboard that wraps forward at its ends and a thick
    rounded base rail the mattress sits down in; white bedding. 80 in. wide over a 76 x 80 mattress."""
    MATS.setdefault('FAB-VELVET-MOCHA', {'hex': '#6E5446', 'rough': 0.72, 'kind': 'fabric', 'texture': 'acg/Fabric062'})
    vel = material(R('upholstery', 'FAB-VELVET-MOCHA')); lin = material(R('bedding', 'FAB-BEDDING'))
    cx, top = a['cx'], 24.0; W = 80.0; x0, x1 = cx - W / 2, cx + W / 2; Hh, r = 52.0, 13.0
    pts = [(x0, 0.0), (x1, 0.0)] + [(x1 - r + r * math.cos(math.radians(t)), Hh - r + r * math.sin(math.radians(t))) for t in range(0, 91, 10)] \
          + [(x0 + r + r * math.cos(math.radians(t)), Hh - r + r * math.sin(math.radians(t))) for t in range(90, 181, 10)]
    _bevel(_prism(pts, 0.0, 7.0, vel, 'headboard'), 1.6)
    for xa in (x0, x1 - 6.0):                                             # the wings: the headboard wraps forward at its ends
        _soft(xa, xa + 6.0, 0.0, Hh - r - 2.0, 6.0, 15.0, vel, 2.8, 'headboard_wing')
    _soft(x0 + 0.5, x1 - 0.5, 0.0, 16.0, 7.0, 88.0, vel, 4.5, 'bed_base')  # the thick rounded rail
    _soft(cx - 37.5, cx + 37.5, 15.0, top - 0.4, 8.0, 86.0, lin, 1.5, 'mattress')
    dress_bed(cx, top, 7.5, 86.0, 76.0, lin)


def _cloth(o, scale_in=7.0, amp_in=1.6, sub=5, bevel_in=2.6, seed='cloth'):
    """Soft goods: subdivide flat, round the edges, smooth, then wrinkle with a cloud displacement (a slab with a bevel
    read as foam, owner 11.11.26)."""
    if o is None: return None
    m = o.modifiers.new('grid', 'SUBSURF'); m.subdivision_type = 'SIMPLE'; m.levels = m.render_levels = sub
    b = o.modifiers.new('round', 'BEVEL'); b.width = bevel_in * IN; b.segments = 5; b.limit_method = 'ANGLE'
    s_ = o.modifiers.new('smooth', 'SUBSURF'); s_.levels = s_.render_levels = 1
    tx = bpy.data.textures.get('TX-' + seed) or bpy.data.textures.new('TX-' + seed, 'CLOUDS')
    tx.noise_scale = scale_in * IN; tx.noise_depth = 2
    d = o.modifiers.new('wrinkle', 'DISPLACE'); d.texture = tx; d.strength = amp_in * IN; d.mid_level = 0.5
    for pg in o.data.polygons: pg.use_smooth = True
    return o


def soft_pillow(cx, cy, cd, w, h, t, tilt, mat, name='pillow', pinch=0.06, n=22):
    """A puffed pillow in wall-local inches: centre (cx, cy, cd), w along the wall, h up its face, t thick; tilt in degrees
    leans the top back toward the wall (0 stands upright, 90 lies flat). Edges pull in at mid-side the way a filled case
    does; the rim is a seam, the faces bulge."""
    th = math.radians(tilt); hu = (0.0, math.cos(th), -math.sin(th)); nv = (0.0, math.sin(th), math.cos(th))
    verts, idx = [], {}
    def vid(side, i, j):
        rim = i in (0, n) or j in (0, n)
        k = ('r', i, j) if rim else (side, i, j)
        if k in idx: return idx[k]
        u, v = -1 + 2 * i / n, -1 + 2 * j / n
        a = u * w / 2 * (1 - pinch * (1 - v * v)); b = v * h / 2 * (1 - pinch * (1 - u * u))
        c = 0.0 if rim else side * t / 2 * (max(0.0, 1 - u * u) ** 0.55) * (max(0.0, 1 - v * v) ** 0.55)
        verts.append((cx + a, cy + b * hu[1] + c * nv[1], cd + b * hu[2] + c * nv[2])); idx[k] = len(verts) - 1
        return idx[k]
    faces = []
    for i in range(n):
        for j in range(n):
            faces.append((vid(1, i, j), vid(1, i + 1, j), vid(1, i + 1, j + 1), vid(1, i, j + 1)))
            faces.append((vid(-1, i, j + 1), vid(-1, i + 1, j + 1), vid(-1, i + 1, j), vid(-1, i, j)))
    o = obj_from(verts, faces, mat, name, smooth=True)
    s_ = o.modifiers.new('smooth', 'SUBSURF'); s_.levels = s_.render_levels = 1
    return o


def dress_bed(cx, top, d_head, d_foot, mw, lin):
    """King bed dressing, owner 11.11.26 (blocky pillows and a slab duvet read as foam): three oat linen euro shams against
    the headboard, two white king pillows leaning on them, a mocha lumbar, a duvet draped over the sides and foot with a
    folded cuff, the sheet showing between the pillows and the cuff."""
    MATS.setdefault('FAB-LINEN-OAT', {'hex': '#D9CDB8', 'rough': 0.9, 'kind': 'fabric', 'texture': 'rough_linen'})
    oat = material('FAB-LINEN-OAT'); vel = material(R('upholstery', 'FAB-VELVET-MOCHA'))
    hw = mw / 2 + 1.2                                                        # the duvet hangs 1.2 in. past the mattress
    d0 = d_head + 37.0                                                       # where the duvet starts (cuff fold)
    _cloth(box(cx - hw, cx + hw, 17.5, top + 2.6, d0, d_foot + 1.4, lin, 'duvet'), bevel_in=3.4, seed='duvet')   # a down duvet, 2-1/2 in. lofted
    _cloth(box(cx - hw - 0.3, cx + hw + 0.3, top + 2.3, top + 4.4, d0 - 0.6, d0 + 12.0, lin, 'duvet_cuff'), amp_in=0.6,
           bevel_in=0.75, sub=4, seed='cuff')
    for k in (-1, 0, 1):                                                     # euro shams 26 x 26
        th = 12.0
        soft_pillow(cx + k * 25.0, top + 13 * math.cos(math.radians(th)) - 0.8,
                    d_head + 4.0 + 13 * math.sin(math.radians(th)), 26.0, 26.0, 7.5, th, oat, 'euro_sham')
    for k in (-1, 1):                                                        # king pillows 36 x 20
        th = 28.0
        soft_pillow(cx + k * 18.3, top + 10 * math.cos(math.radians(th)) - 1.2,
                    d_head + 13.5 + 10 * math.sin(math.radians(th)), 35.5, 20.0, 6.5, th, lin, 'pillow')
    th = 34.0                                                                # lumbar 14 x 30
    soft_pillow(cx, top + 7 * math.cos(math.radians(th)) - 1.0, d_head + 22.5 + 7 * math.sin(math.radians(th)),
                30.0, 14.0, 5.0, th, vel, 'lumbar')


def b_ns_linen(a, ctx):
    """Owner's reference (11.11.26): a linen-wrapped chest, rounded corners, light oak top and plinth, three drawers with
    knurled brass bar pulls. Width from the drawing (18 in. between the bed and the corner)."""
    MATS.setdefault('FAB-LINEN-NS', {'hex': '#D6C9B3', 'rough': 0.9, 'kind': 'fabric', 'texture': 'rough_linen'})
    MATS.setdefault('OAK-LIGHT', {'hex': '#C8A77C', 'rough': 0.4, 'kind': 'wood', 'texture': 'oak_veneer_01', 'tint': [1.15, 1.2, 1.3]})
    x, w, h = a['x'], a.get('w', 18), a.get('h', 26)
    ln = material('FAB-LINEN-NS'); oak = material('OAK-LIGHT'); br = material(R('metal', 'METAL-BRASS'))
    _soft(x + 0.5, x + w - 0.5, 0.0, 2.5, 1.0, 17.0, oak, 0.6, 'ns_plinth')
    _soft(x + 0.25, x + w - 0.25, 2.5, h - 1.25, 1.0, 17.6, ln, 1.4, 'ns_body')
    n = 3; fh = (h - 1.25 - 3.0) / n
    for i in range(n):
        y0 = 3.0 + i * fh; y1 = y0 + fh - 0.3
        _soft(x + 0.6, x + w - 0.6, y0, y1, 17.4, 18.2, ln, 0.9, 'ns_front')
        cy_ = (y0 + y1) / 2
        cyl(x + w / 2, cy_, 19.2, 0.22, min(7.0, w - 6), 'x', br, 'pull')
        for px in (x + w / 2 - min(7.0, w - 6) / 2 + 0.6, x + w / 2 + min(7.0, w - 6) / 2 - 0.6): cyl(px, cy_, 18.7, 0.18, 1.0, 'd', br, 'post')
    _soft(x - 0.25, x + w + 0.25, h - 1.25, h, 0.6, 18.8, oak, 0.5, 'ns_top')


def b_sconce_pleated(a, ctx):
    """Owner's reference (11.11.26): a sculptural polished-brass stem rising in front of an organic round backplate into a
    pleated, scalloped cream fabric shade. cy is the backplate centre (CL from the drawing); the shade sits above it."""
    MATS.setdefault('METAL-BRASS-POL', {'hex': '#C9A866', 'rough': 0.14, 'kind': 'metal'})
    m = material('METAL-BRASS-POL'); cx, cy = a['cx'], a['cy']; dS = 5.2
    cyl(cx, cy, 0.35, 2.4, 0.7, 'd', m, 'plate'); cyl(cx, cy, 0.85, 1.9, 0.35, 'd', m, 'plate_dome')
    cyl(cx, cy, (1.0 + dS) / 2, 0.32, dS - 1.0, 'd', m, 'arm')
    cyl(cx, cy + 1.5, dS, 0.3, 9.0, 'y', m, 'stem'); cyl(cx, cy - 3.6, dS, 0.18, 1.2, 'y', m, 'stem_tip')
    y0, y1, rb, rt, nf = cy + 6.0, cy + 15.0, 4.6, 3.1, 10
    verts = []; K = 80
    for (yy, rr) in ((y0, rb), (y1, rt)):
        for k in range(K):
            t = 2 * math.pi * k / K; rr_ = rr * (1.0 + 0.07 * math.cos(nf * t))
            verts.append((cx + rr_ * math.cos(t), yy, dS + rr_ * math.sin(t)))
    faces = [(k, (k + 1) % K, K + (k + 1) % K, K + k) for k in range(K)]
    sh_ = obj_from(verts, faces, material('LAMP'), 'shade', smooth=True); sh_.visible_shadow = False; sh_.visible_diffuse = False
    sol = sh_.modifiers.new('solid', 'SOLIDIFY'); sol.thickness = 0.06 * IN
    lamp(cx, (y0 + y1) / 2 - 1.0, dS, watts=0.6)


_b_bed_king0, _b_nightstand0 = b_bed_king, b_nightstand
def b_bed_any(a, ctx):
    return b_bed_curved(a, ctx) if R('bed_style', '') == 'curved_velvet' else _b_bed_king0(a, ctx)
def b_ns_any(a, ctx):
    return b_ns_linen(a, ctx) if R('ns_style', '') == 'linen_chest' else _b_nightstand0(a, ctx)


def _soft(x0, x1, y0, y1, d0, d1, mat, rad, nm):
    o = box(x0, x1, y0, y1, d0, d1, mat, nm)
    if o is None: return
    bv = o.modifiers.new('bevel', 'BEVEL'); bv.width = min(rad, (x1 - x0) / 2.2, (y1 - y0) / 2.2, (d1 - d0) / 2.2) * IN; bv.segments = 4; bv.limit_method = 'NONE'
    for pg in o.data.polygons: pg.use_smooth = True


def b_panel_wall(a, ctx):
    """Applied moulding panels: a dado cap at the target height, panels below and above, sized evenly between openings."""
    x0, x1, Hh, tgt = a['x0'], a['x1'], a['H'], a.get('target', 32.0) or 32.0
    tm = trim_mat(); base_h = T['base']; crown_d = T['crown']
    cap = tgt
    box(x0, x1, cap, cap + 2.25, 0.0, 1.25, tm, 'dado_cap')
    ops = [(o[0], o[1]) for o in (a.get('openings') or []) if isinstance(o, (list, tuple))]
    segs = subtract((x0, x1, 0, 1), [(o0 - 6, o1 + 6, 0, 1) for o0, o1 in ops]) if ops else [(x0, x1, 0, 1)]
    for (s0, s1, _, _) in segs:
        span = s1 - s0
        if span < 10: continue
        n = max(1, int(round(span / 30.0))); m = 3.0; pw = (span - m * (n + 1)) / n
        for i in range(n):
            px0 = s0 + m + i * (pw + m); px1 = px0 + pw
            for (py0, py1) in ((base_h + 3.0, cap - 3.0), (cap + 2.25 + 4.0, Hh - crown_d - 4.0)):
                if py1 - py0 < 6: continue
                sweep([(px0, py0), (px1, py0), (px1, py1), (px0, py1)], [(q, d) for q, d in sticking_profile(0.75, 0.6)], tm, 'panel_mold', closed=True)


def b_panel_drawn(a, ctx):
    """Wall panels exactly as the elevation draws them (owner 11.11.26: the wainscot must match the drawings): each panel's
    applied moulding from its outer rectangle inward by the drawn moulding width, and the chair rails as drawn."""
    tm = trim_mat()
    for x0, y0, x1, y1, mw in a.get('panels', []):
        prof = [(0, 0), (0, 0.25), (mw * 0.22, 0.55), (mw * 0.55, 0.62), (mw * 0.85, 0.35), (mw, 0.15), (mw, 0)]
        sweep([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], prof, tm, 'panel_mold', closed=True)
    for x0, x1, y0, y1 in a.get('rails', []):
        h_ = y1 - y0
        sweep([(x1, y1), (x0, y1)], [(0, 0), (0, 0.55), (h_ * 0.15, 0.95), (h_ * 0.85, 0.95), (h_, 0.55), (h_, 0)], tm, 'chair_rail')


def b_cabinet_lower(a, ctx):
    x, w, h, D = a['x'], a['w'], a.get('h', 30), a.get('depth')   # depth: a shallow built-in (the nook bookcase, 12 in.)
    _doors(x, w, a.get('toe', 3), h, a.get('doors', 2), False, a.get('pulls', True), depth=D)
    box(x - 0.5, x + w + 0.5, h, h + 1.25, 0.0, (D + 0.5) if D else 14.5, cab_mat(), 'cab_top')   # cabinetry colour (owner 11.11.26)


def b_shelves(a, ctx):
    x, w, y0, y1, n = a['x'], a['w'], a['y0'], a['y1'], a.get('n', 3)
    for i in range(1, n + 1):
        y = y0 + (y1 - y0) * i / (n + 1); box(x, x + w, y, y + a.get('thick', 1.0), 0.0, 12.0, cab_mat(), 'shelf')


COL_N = [0]


def b_drywall_column(a, ctx):
    """A drywall column floor to ceiling, its depth off the wall as the drawing records it, base and crown wrapped round its face."""
    x, w, dp = a['x'], a['w'], float(a.get('depth') or 26.0)
    COL_N[0] += 1; objs = []
    tm = trim_mat(); hb = T['base']; cd = T['crown']
    top = min(float(a.get('H') or H), H)   # a return that stops under a soffit records its own top; the soffit's crown covers it
    if a.get('finish') == 'millwork':   # clad as cabinetry: a flat panel in the cabinet finish on the runs' recessed toe
        objs += [box(x, x + w, 4.5, top, 0.0, dp, cab_mat(), 'column_panel'), box(x, x + w, 0.0, 4.5, 0.0, dp - 3.0, cab_mat(), 'toe')]
    else:
        objs += [box(x, x + w, 0.0, top, 0.0, dp, wall_mat(), 'wall_column'), box(x - 0.01, x + w + 0.01, 0.0, hb, dp, dp + 0.75, tm, 'column_base')]
    if top >= H - 1.0: objs.append(sweep([(x + w, H), (x, H)], [(q, d_ + dp) for q, d_ in crown_profile(cd, T['crown_proj'])], material(R('crown', R('trim', 'PT-01-SATIN')), '-trim'), 'column_crown'))
    for o in objs:
        if o is not None: o['col_id'] = COL_N[0]


def b_counter_stool(a, ctx):
    """Counter stool tucked at the seating edge: leather seat on a slim brass frame with a foot ring."""
    cx, seat = a['cx'], a.get('seat', 26.0); d = 13.0
    sm = material('BAG-1'); lm = material(R('metal', 'METAL-BRASS'))
    cyl(cx, seat - 1.2, d, 8.0, 2.5, 'y', sm, 'stool_seat')
    for (dx, dd) in ((-5.5, -5.5), (5.5, -5.5), (5.5, 5.5), (-5.5, 5.5)): cyl(cx + dx, (seat - 2.5) / 2, d + dd, 0.35, seat - 2.5, 'y', lm, 'stool_leg')
    for (dx, dd, ax, ln) in ((0, -5.5, 'x', 11.0), (0, 5.5, 'x', 11.0)): cyl(cx + dx, 9.0, d + dd, 0.3, ln, ax, lm, 'stool_ring')
    for dx in (-5.5, 5.5): cyl(cx + dx, 9.0, d, 0.3, 11.0, 'd', lm, 'stool_ring')


def b_veneer_door(a, ctx):
    """A veneer door in its face frame, glass with lit shelves behind when the drawing says glass; long pulls as drawn."""
    x, w, y0, y1 = a['x'], a['w'], a['y0'], a['y1']; D = float(a.get('depth') or 24.0); glass = a.get('glass')
    # paired doors share a 2 in. stile: each carcass takes half of it, so two boxes never overlap (coplanar overlapping faces with
    # the bevel shader render as black slots)
    S = float(a.get('stile', 2.0)); r_ = float(a.get('reveal', 0.125))
    if glass:
        _carcass(x, w, y0, y1, D, interior=True); _frame(x, y0, x + w, y1, max(S, 0.75), D - 0.75, D, cab_mat(), 'ff')
    else:
        _carcass(x, w, y0, y1, D)
    _inset_front(x + S, y0 + S, x + w - S, y1 - S, D, glass=glass, style=a.get('style', 'flat'), r=r_)
    px = x + w - S - 2.2 if a.get('hinge', 'L') == 'L' else x + S + 2.2
    if a.get('pull') == 'long': _bar_pull(px, 48.0, 36.0, True, D + 0.31)        # idd_kitchen: 30 to 66
    elif a.get('pull') == 'bar': _bar_pull(px, (y0 + y1) / 2, 6.0, True, D + 0.31)   # idd_kitchen: centred on the door


def b_filler_panel(a, ctx):
    D = float(a.get('depth') or 25.0)
    if a.get('toe_kick', True) and a['y0'] <= 0.01:   # the run's recessed toe runs through under it (owner 11.09.26 night)
        box(a['x'], a['x'] + a['w'], 4.5, a['y1'], 0.0, D, cab_mat(), 'filler_panel'); box(a['x'], a['x'] + a['w'], 0.0, 4.5, 0.0, D - 3.0, cab_mat(), 'toe')
    else:
        box(a['x'], a['x'] + a['w'], a['y0'], a['y1'], 0.0, D, cab_mat(), 'filler_panel')


def b_soffit(a, ctx):
    """Drywall over a cabinet run, flush with the cabinet face from the cabinet top to the ceiling, the crown on its face."""
    x0, x1, y0, dp = a['x0'], a['x1'], a['y0'], float(a.get('depth') or 24.0); cd = a.get('crown_drop') or T['crown']
    box(x0, x1, y0, H, 0.0, dp, wall_mat(), 'wall_soffit')
    sweep([(x1, H), (x0, H)], [(q, d_ + dp) for q, d_ in crown_profile(cd, T['crown_proj'])], material(R('crown', R('trim', 'PT-01-SATIN')), '-trim'), 'soffit_crown')


def b_undercounter_appliance(a, ctx):
    """Panel-ready undercounter appliance: 'beverage' a glass door in a slim panel frame with lit glass shelves and bottles behind;
    'ice' a shaker panel. Bar pull, a dark grille in the recessed toe."""
    x, w, top, bottom = a['x'], a['w'], a.get('top', 34.75), a.get('bottom', 4.5); D = float(a.get('depth') or 24.0)
    S = float(a.get('stile', 2.0)); r_ = float(a.get('reveal', 0.125)); SB = max(S, 0.75)   # the liner band behind touching fronts
    # the run's toe in the cabinet finish, framing the appliance's grille: a dark plate 1/2 in. back with vertical fins every 3/4 in.
    # (owner 11.10.26: slots laid on the toe face z-fought into black triangles). No two faces within 1/2 in. of each other.
    gx0, gx1, gz0, gz1 = x + 2.0, x + w - 2.0, 1.0, bottom - 1.0
    box(x, x + w, 0.0, gz0, 0.0, D - 3.0, cab_mat(), 'toe'); box(x, x + w, gz1, bottom, 0.0, D - 3.0, cab_mat(), 'toe')
    box(x, gx0, gz0, gz1, 0.0, D - 3.0, cab_mat(), 'toe_frame'); box(gx1, x + w, gz0, gz1, 0.0, D - 3.0, cab_mat(), 'toe_frame')
    gm = material('GRILLE'); box(gx0, gx1, gz0, gz1, 0.0, D - 3.5, gm, 'grille_plate')
    fx = gx0 + 0.5
    while fx < gx1 - 0.5:
        box(fx, fx + 0.12, gz0, gz1, D - 3.5, D - 3.15, gm, 'grille_fin'); fx += 0.75
    if a.get('kind') == 'beverage':
        m = cab_mat(); lm = material('CERAMIC-WHITE')
        box(x, x + w, bottom, top, 0.0, D - 22.0, m, 'bev_box')                       # the appliance body behind its liner
        box(x, x + SB, bottom, top, D - 22.0, D - 0.75, lm, 'bev_liner'); box(x + w - SB, x + w, bottom, top, D - 22.0, D - 0.75, lm, 'bev_liner')
        box(x + SB, x + w - SB, bottom, bottom + SB, D - 22.0, D - 0.75, lm, 'bev_liner'); box(x + SB, x + w - SB, top - SB, top, D - 22.0, D - 0.75, lm, 'bev_liner')
        box(x + SB, x + w - SB, bottom + SB, top - SB, D - 22.5, D - 22.0, lm, 'bev_liner')
        _frame(x, bottom, x + w, top, SB, D - 0.75, D, m, 'ff')
        for gy in (12.0, 19.0, 26.0):
            box(x + SB + 0.5, x + w - SB - 0.5, gy - 0.15, gy + 0.15, D - 21.0, D - 2.0, material('GLASS-CLEAR'), 'bev_shelf')
            for k in range(int((w - 2 * SB - 1) / 3.3)):
                cyl(x + SB + 2.0 + k * 3.3, gy + 1.6, D - 9.0, 1.45, 11.0, 'd', material('GLASS-DARK'), 'bottle')
        box(x + SB + 1, x + w - SB - 1, top - SB - 1.0, top - SB - 0.8, D - 20.0, D - 4.0, material('LED-STRIP'), 'bev_led')
        _inset_front(x + S, bottom + S, x + w - S, top - S, D, glass=True, r=r_)
        _bar_pull(x + w - S - 2.2, 22.0, 10.0, True, D + 0.31)          # idd_kitchen: 17 to 27
    else:
        _carcass(x, w, bottom, top, D)
        _inset_front(x + S, bottom + S, x + w - S, top - S, D, style=a.get('style', 'slim_shaker'), r=r_)
        _bar_pull(x + w / 2, top - S - 4.5, min(8.0, w * 0.5), False, D + 0.31)



def b_arched_cased_opening(a, *_):
    """The wall is cut to the apex (the capture records the opening so); this fills the spandrels back to the arc through the wall's
    6 in. and lays the 5 in. casing 3/4 in. proud on the room face, legs to the floor (owner 11.10.26: openings are seen through)."""
    import math
    x, w, sp, r, cs = a['x'], a['w'], a['spring'], a['r'], a.get('cs', 5.0)
    cx = x + w / 2; cy = sp - math.sqrt(r ** 2 - (w / 2) ** 2); apex = cy + r
    def arc(rr, xa, xb, k=36):
        a0 = math.atan2(math.sqrt(max(rr ** 2 - (xa - cx) ** 2, 0)), xa - cx); a1 = math.atan2(math.sqrt(max(rr ** 2 - (xb - cx) ** 2, 0)), xb - cx)
        return [(cx + rr * math.cos(a0 + (a1 - a0) * i / k), cy + rr * math.sin(a0 + (a1 - a0) * i / k)) for i in range(k + 1)]
    def prism(pts, d0, d1, mat, name):
        n = len(pts); verts = [(px, py, d1) for px, py in pts] + [(px, py, d0) for px, py in pts]
        faces = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
        o = obj_from(verts, faces, mat, name)
        import bmesh as _bm
        bm = _bm.new(); bm.from_mesh(o.data); _bm.ops.recalc_face_normals(bm, faces=bm.faces)
        _bm.ops.triangulate(bm, faces=[f_ for f_ in bm.faces if len(f_.verts) > 4]); bm.to_mesh(o.data); bm.free()
        return o
    inner = arc(r, x, x + w)
    top = apex + 1.0   # the capture cuts the hole 1 in. over the apex
    prism([(x, top), (x + w, top)] + inner[::-1], -6.0, 0.0, wall_mat(), 'arch_spandrel')
    sp_out = cy + math.sqrt((r + cs) ** 2 - (w / 2 + cs) ** 2)
    outer = arc(r + cs, x - cs, x + w + cs)
    prism([(x - cs, 0.0)] + outer + [(x + w + cs, 0.0), (x + w, 0.0)] + inner[::-1] + [(x, 0.0)], 0.0, 0.75, trim_mat(), 'arch_casing')


EXTRA_BUILDERS = {'arched_cased_opening': b_arched_cased_opening, 'undercounter_appliance': b_undercounter_appliance, 'soffit': b_soffit, 'filler_panel': b_filler_panel, 'veneer_door': b_veneer_door, 'drywall_column': b_drywall_column, 'counter_stool': b_counter_stool, 'toe': b_toe, 'frame_opening': b_frame_opening, 'drawer_stack': b_drawer_stack, 'door_pair_cab': b_door_pair_cab,
                  'single_door_cab': b_single_door_cab, 'sink_cab': b_sink_cab, 'counter': b_counter, 'splash_slab': b_splash_slab,
                  'floating_shelf': b_floating_shelf, 'light_rail': b_light_rail, 'pot_filler': b_pot_filler, 'outlet_splash': b_outlet_splash,
                  'pro_range': b_pro_range, 'hood_breast': b_hood_breast, 'waterfall': b_waterfall, 'arched_door_pair': b_arched_door_pair,
                  'bed_king': b_bed_any, 'nightstand': b_ns_any, 'panel_wall': b_panel_wall, 'panel_drawn': b_panel_drawn, 'cabinet_lower': b_cabinet_lower,
                  'shelves': b_shelves, 'chair_rail': b_chair_rail,
                  # line-drawing only, or built whole elsewhere
                  'rev_cloud': None, 'hammered': None, 'glazing': None, 'miter_corner': None, 'sink_undermount_front': None,
                  'data_jack': None, 'jib_door': None, 'arched_opening': None}


# ---------------------------------------------------------------- frameless slab kitchens and modern baths (HD101, 12.14.26)
MATS.setdefault('GLASS-BLACK', {'hex': '#0E0E0F', 'rough': 0.06, 'kind': 'ceramic'})
MATS.setdefault('METAL-BLACK', {'hex': '#1C1C1C', 'rough': 0.45, 'kind': 'metal', 'lin': [0.018, 0.018, 0.018]})

def b_induction_cooktop(a, ctx):
    """Black glass cooktop set in the counter: 1/4 in. proud, 21 in. deep, 1-1/2 in. from the splash."""
    x, w, top = a['x'], a.get('w', 36.0), a.get('top', 36.0)
    box(x, x + w, top, top + 0.25, 1.5, 22.5, material('GLASS-BLACK'), 'cooktop')
    for (cx, cd, r) in ((x + w * 0.27, 8.0, 4.5), (x + w * 0.27, 17.0, 3.5), (x + w * 0.73, 8.0, 3.5), (x + w * 0.73, 17.0, 4.5)):
        cyl(cx, top + 0.255, cd, r, 0.01, 'y', material('GLASS-DARK') if 'GLASS-DARK' in MATS else material('GAP'), 'zone')

def b_wall_oven_combo(a, ctx):
    """Combination wall oven in a 24 in. column: stainless doors 3/4 in. proud of the cabinet face, black glass windows, bar handles."""
    x, w, y0, h, sp = a['x'], a.get('w', 30.0), a.get('y0', 28.0), a.get('h', 42.0), a.get('split', 0.45)
    D = 24.0; y1 = y0 + h; ys = y1 - h * sp; ss = material('STAINLESS')
    box(x, x + w, y0, y1, 0.0, D, material('GAP'), 'oven_cavity')
    for (q0, q1) in ((ys, y1), (y0, ys)):
        box(x + 0.25, x + w - 0.25, q0 + 0.2, q1 - 0.2, D, D + 0.75, ss, 'oven_door')
        box(x + 4.0, x + w - 4.0, q0 + 3.0, q1 - 6.5, D + 0.75, D + 0.8, material('GLASS-BLACK'), 'oven_glass')
        cyl(x + w / 2, q1 - 3.9, D + 2.0, 0.45, w - 6.0, 'x', ss, 'oven_handle')
        for hx in (x + 4.0, x + w - 4.0): cyl(hx, q1 - 3.9, D + 1.35, 0.3, 1.3, 'd', ss, 'post')

def b_fridge_french(a, ctx):
    """Freestanding counter-depth French-door refrigerator, stainless, 27 in. deep with doors; vertical bar handles, freezer drawer."""
    x, w, h = a['x'], a.get('w', 36.0), a.get('h', 70.0)
    ss = material('STAINLESS'); gap = material('GAP'); D = 27.0; fz = round(h * 0.36, 2)
    box(x + 0.5, x + w - 0.5, 0.5, h - 0.5, 0.0, D - 2.0, ss, 'fridge_body')
    box(x, x + w / 2 - 0.1, fz + 0.15, h, D - 2.0, D, ss, 'fridge_door'); box(x + w / 2 + 0.1, x + w, fz + 0.15, h, D - 2.0, D, ss, 'fridge_door')
    box(x, x + w, 4.0, fz - 0.15, D - 2.0, D, ss, 'freezer_drawer'); box(x + 1.5, x + w - 1.5, 0.6, 3.6, D - 2.5, D - 2.2, material('GRILLE') if 'GRILLE' in MATS else gap, 'fridge_grille')
    for hx in (x + w / 2 - 1.6, x + w / 2 + 1.6):
        cyl(hx, (fz + 8 + h - 10) / 2, D + 1.6, 0.4, h - 10 - fz - 8, 'y', ss, 'fridge_handle')
    cyl(x + w / 2, fz - 3.5, D + 1.6, 0.4, w - 14.0, 'x', ss, 'freezer_handle')

def b_led_tape(a, ctx):
    """LED tape under a cabinet bottom, near the front of a 13 in. upper (lights the counter)."""
    box(a['x0'] + 1.0, a['x1'] - 1.0, a['y'] - 0.18, a['y'] - 0.04, 9.5, 10.5, material('LED-STRIP'), 'led_tape')

def b_slab_panel(a, ctx):
    box(a['x'], a['x'] + a['w'], a['y0'], a['y1'], 0.0, float(a.get('depth') or 24.0), cab_mat(), 'slab_panel')

def b_window_stool_stone(a, ctx):
    """The counter stone wrapping a window opening set in a stone splash: stool, jamb returns and head lining, in front of the frame."""
    x, w, sill, t = a['x'], a['w'], a['sill'], a.get('thick', 1.25)
    st = stone_mat()
    head = next((c['args']['head'] for c in V.get('calls', []) if c['comp'] == 'window' and abs(c['args']['x'] - x) < 0.5), sill + 18.0)
    box(x - 0.02, x + w + 0.02, sill - t, sill, -2.4, 0.76, st, 'stool')
    box(x - 0.02, x + 0.73, sill, head, -2.4, 0.0, st, 'jamb_stone'); box(x + w - 0.73, x + w + 0.02, sill, head, -2.4, 0.0, st, 'jamb_stone')
    box(x + 0.73, x + w - 0.73, head - 0.75, head, -2.4, 0.0, st, 'head_stone')

def b_faucet_single(a, ctx):
    cx, y, h = a['cx'], a['y'], a.get('h', 8.0); m = metal_mat()
    cyl(cx, y + h / 2, 3.0, 0.7, h, 'y', m, 'faucet_body'); cyl(cx, y + h - 0.6, 4.6, 0.45, 3.4, 'd', m, 'faucet_spout')
    cyl(cx, y + h + 0.5, 2.4, 0.22, 2.6, 'd', m, 'faucet_lever')

def b_vanity_floating(a, ctx):
    """Floating slab vanity in the vanity finish: the box, slab drawer fronts with 1/8 in. reveals, bar pulls, a stone top with
    undermount basins, LED under the box (recorded on the drawing as the dashed line)."""
    x, w, h, ctr, bh = a['x'], a['w'], a.get('h', 34.0), a.get('counter', 1.25), a.get('box_h', 14.0)
    D = 21.0; vm = material(R('vanity', 'VAN-01'), '-trim'); st = stone_mat(); gap = material('GAP')
    box(x, x + w, h - bh, h, 0.0, D - 0.75, vm, 'vanity_box')
    n = a.get('drawers', 2); dh = bh / n
    for i in range(n):
        y0 = h - bh + i * dh
        box(x, x + w, y0, y0 + dh, D - 0.77, D - 0.75, gap, 'reveal')
        box(x + 0.0625, x + w - 0.0625, y0 + 0.0625, y0 + dh - 0.0625, D - 0.75, D, vm, 'vanity_drawer')
        _bar_pull(x + w / 2, y0 + dh - 2.0, min(12.0, w * 0.25), False, D)
    box(x, x + w, h, h + ctr, 0.0, D + 0.5, st, 'vanity_top')
    for sc in (a.get('sink_centers') or [a.get('sink_center') if a.get('sink_center') is not None else x + w / 2]):
        box(sc - 8.5, sc + 8.5, h + ctr + 0.01, h + ctr + 0.035, 4.0, 16.5, material('PORCELAIN'), 'basin')   # a 1/32 in. insert on the top: never coplanar with it
    box(x + 1.0, x + w - 1.0, h - bh - 0.15, h - bh - 0.02, 2.0, D - 3.0, material('LED-STRIP'), 'vanity_led')

def b_tub_filler_floor(a, ctx):
    if a.get('owner') is False: return
    cx, h, reach, d = a['cx'], a.get('h', 38.0), a.get('reach', 8.0), a.get('toward', 1); m = metal_mat(); cd = 16.0
    cyl(cx, 0.25, cd, 2.0, 0.5, 'y', m, 'filler_base'); cyl(cx, h / 2, cd, 0.7, h, 'y', m, 'filler_riser')
    cyl(cx + d * reach / 2, h, cd, 0.55, reach, 'x', m, 'filler_spout'); cyl(cx + d * reach, h - 1.2, cd, 0.55, 2.4, 'y', m, 'filler_tip')
    cyl(cx - d * 1.4, h * 0.55 + 3.5, cd, 0.55, 7.0, 'y', m, 'filler_handshower')

def b_linear_drain(a, ctx):
    box(a['x'], a['x'] + a['w'], 0.0, 0.06, 1.0, 3.5, metal_mat(), 'linear_drain')

def b_shower_door_end(a, ctx):
    """Frameless front: a fixed panel and a swing door hinged on the wall at one end, no header, wall-mount hinges and a pull."""
    x, w, h, dw = a['x'], a['w'], a.get('h', 96), a.get('door_w', 26); at = a.get('door_at', 'L')
    gl = material('GLASS-CLEAR'); mt = metal_mat()
    dx0, dx1 = (x, x + dw) if at == 'L' else (x + w - dw, x + w)
    fx0, fx1 = (x + dw + 0.25, x + w) if at == 'L' else (x, x + w - dw - 0.25)
    box(fx0, fx1, 0.25, h, 0.0, 0.375, gl, 'fixed_glass'); box(dx0 + 0.25, dx1 - 0.25, 0.5, h - 0.5, 0.0, 0.375, gl, 'door_glass')
    hx = dx0 if at == 'L' else dx1
    for hy in (12.0, h - 12.0): box(hx - (0 if at == 'L' else 2.4), hx + (2.4 if at == 'L' else 0), hy - 1.5, hy + 1.5, -0.2, 0.6, mt, 'hinge')
    lx = dx1 - 2.8 if at == 'L' else dx0 + 2.8
    cyl(lx, 42, 1.4, 0.4, 12.0, 'y', mt, 'pull'); cyl(lx, 37, 0.7, 0.25, 1.4, 'd', mt, 'post'); cyl(lx, 47, 0.7, 0.25, 1.4, 'd', mt, 'post')

EXTRA_BUILDERS.update({'induction_cooktop': b_induction_cooktop, 'wall_oven_combo': b_wall_oven_combo, 'fridge_french': b_fridge_french,
                       'led_tape': b_led_tape, 'slab_panel': b_slab_panel, 'window_stool_stone': b_window_stool_stone,
                       'faucet_single': b_faucet_single, 'vanity_floating': b_vanity_floating, 'tub_filler_floor': b_tub_filler_floor,
                       'linear_drain': b_linear_drain, 'shower_door_end': b_shower_door_end,
                       'render_opening': None, 'island_place': None, 'stool_clear': None,
                       'freestanding_tub_end': None, 'vanity_end_floating': None})
