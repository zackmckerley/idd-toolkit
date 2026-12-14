"""2191 SW 23rd St (HD103): kitchen and scullery designed elevations, layout B (owner picks 12.13 to 12.14.26).
    python3 hd103/keyplan_1214.py ; python3 hd103/build_ke_1214.py OUT.pdf
Owner picks: range wall 1A (30" fridge + 18" freezer columns, 36" induction range), two-tone (white oak flush slabs below and on the tall
wall, light matte lacquer uppers), stone-clad hood, 11'-0" ceiling ("I believe": VERIFY), island to the kitchen edge with the sink on the
range CL, 8'-0" stone table at 30" off the island's north end (layout B, same stone as the island).
Plan numbers are scaled from FOR's 12.11.26 first floor raster (36.98 px/ft at 400 dpi), good to about 2". Inches, floor = 0."""
import sys, os, math
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read(); src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.14.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'KITCHEN AND SCULLERY')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'").replace("LAY = sys.argv[1]; OUTPDF = sys.argv[2]", "LAY = '/home/claude/hd103_fridge'; OUTPDF = sys.argv[1]")
exec(src)
import idd_elevations as E, idd_components as C, idd_kitchen as KC
from idd_components import _rect, _line, _poly, _ellipse, shadow, HEAVY, OUTLINE, MED, FINE, LIGHT, PALE
MIDG = (0.4, 0.4, 0.4)

# ------------------------------------------------------------------ plan (ft, FOR lot origin), from keyplan_1214.py
KW, KS, KE, KN = 20.80, 18.56, 35.93, 36.00
FR_TOP = 36.07                              # FOR's fridge north edge = west window jamb
WRUN_D = 26.5                               # west run, wall to counter edge (x 20.80 to 23.00, scaled 26.4)
SRUN_D = 27.5                               # south run, wall to counter edge (y 18.56 to 20.85)
ISL = (27.00, 36.00 - 139.0 / 12, 31.00, 36.00)   # island top x0, y0, x1, y1 (11'-7" x 4'-0", 139" exactly)
TBL = (27.25, 36.00, 30.75, 44.00)          # table 3'-6" x 8'-0"
NICHE = (35.93, 30.62, 38.05, 35.66)
WIN_S = (22.47, 35.93); WIN_MULL = 29.10    # kitchen strip window, x (pier to partition), mullion
SC = (36.27, 18.56, 44.95, 28.30)           # scullery clear: west, south (= the kitchen's, one exterior wall; scaled 18.60), east faces, pantry front
SC_N = 30.30                                # scullery north wall (pantry back)
SC_OPEN = (20.95, 24.08)                    # opening in the partition (y)
TOWER = (23.18, 26.15); TOWER_D = 25.0      # oven tower (y), east run depth (scaled 25.08)
SC_SRUN = 20.70                             # scullery south run counter edge (y)
SC_WIN = (36.27, 43.36)                     # scullery strip window (x)
# ------------------------------------------------------------------ the range wall, inches from the south wall (y KS), north
RWL = dict(L=210.0, corner=SRUN_D, fill1=30.5, mw1=60.5, dr=84.75, r0=109.0, r1=145.0, z0=160.5, z1=178.5, f1=208.5, ep=210.0)
RWL['rcl'] = (RWL['r0'] + RWL['r1']) / 2                 # 127.0
RWL['hood'] = (RWL['rcl'] - 21.0, RWL['rcl'] + 21.0)       # 106 to 148
RCL_Y = KS + RWL['rcl'] / 12                            # 29.143: the island sink sits on it
# ------------------------------------------------------------------ heights (in.)
H = 132.0            # 11'-0" ceiling, owner 12.14.26 "I believe": VERIFY with FOR
CT = 36.0; SL = 1.25; BT = CT - SL; TOE = 4.0
IT = 2.0             # island and table stone, 2" mitered edge
UB = 54.0; US = 84.0 # uppers: bottom (18" over the counter), split between the two rows = the column split
HOOD_B = 66.0        # 30" over the cooktop
SILL, HEAD = 72.0, 102.0    # strip window scaled from FOR's sketch elevation (estimate): VERIFY
DOOR_H = 96.0        # scullery opening head: VERIFY
TBL_H = 30.0
OUT_Y = 44.0         # splash outlets, CL
UPD = 13.0           # upper depth
def i(ft): return round(ft * 48.0) / 4.0          # plan ft to inches, to the 1/4" (plan is scaled, good to about 2")
ftin = E.ftin

# ------------------------------------------------------------------ drawing helpers (flush slab cabinetry, gola channel, no pulls)
def grain(v, x0, y0, x1, y1, n=None):
    """White oak (WD-1): light grain lines along the long side of the slab (vertical on doors, horizontal on drawers)."""
    w, h = x1 - x0, y1 - y0
    if h >= w:
        n = n or max(2, int(w // 7))
        for k in range(n):
            gx = x0 + w * (k + 0.5) / n
            _poly(v, [(gx + 0.6 * math.sin(t * 0.9 + k), y0 + 1.5 + (h - 3) * t / 10) for t in range(11)], FINE, PALE, close=False)
    else:
        n = n or max(1, int(h // 5))
        for k in range(n):
            gy = y0 + h * (k + 0.5) / n
            _poly(v, [(x0 + 1.5 + (w - 3) * t / 12, gy + 0.5 * math.sin(t * 0.8 + k)) for t in range(13)], FINE, PALE, close=False)
def slab(v, x0, y0, x1, y1, oak=True):
    _rect(v, x0 + 0.0625, y0 + 0.0625, x1 - 0.0625, y1 - 0.0625, MED)
    if oak: grain(v, x0 + 0.5, y0 + 0.5, x1 - 0.5, y1 - 0.5)
def gola(v, x0, x1, y):
    """Integrated handle channel (MT-1 bronze anodized), 1-1/4" high, recessed: drawn as a band."""
    _rect(v, x0, y - 1.25, x1, y, FINE, MIDG, fill=(0.86, 0.86, 0.86))
def toe(v, x0, x1): _rect(v, x0, 0, x1, TOE, FINE, MIDG, fill=(0.92, 0.92, 0.92))
def drawers(v, x0, x1, n=3, top=BT, oak=True):
    """Gola drawer stack: a channel at the top and between drawers, fronts below each channel."""
    toe(v, x0, x1)
    hs = {3: (7.5, 10.5, 11.5), 2: (12.0, 17.5), 1: (29.5,)}[n]
    total = top - TOE; scale = total / (sum(hs) + 1.25 * n); y = top
    for h in hs:
        gola(v, x0, x1, y); y -= 1.25
        slab(v, x0, y - h * scale, x1, y, oak); y -= h * scale
def doors(v, x0, x1, y0, y1, n=1, oak=True):
    w = (x1 - x0) / n
    for k in range(n): slab(v, x0 + k * w, y0, x0 + (k + 1) * w, y1, oak)
def base_doors(v, x0, x1, n=2, oak=True, top=BT):
    toe(v, x0, x1); gola(v, x0, x1, top); doors(v, x0, x1, TOE, top - 1.25, n, oak)
def panel_app(v, x0, x1, top=BT, oak=True):
    """Panel-ready undercounter appliance (dishwasher, trash): one oak slab under the channel."""
    toe(v, x0, x1); gola(v, x0, x1, top); slab(v, x0, TOE, x1, top - 1.25, oak)
def filler(v, x0, x1, top=BT, tall=False):
    """3" oak filler at a corner: the channel runs across it on a base run; full height beside a tall unit."""
    toe(v, x0, x1)
    if tall: slab(v, x0, TOE, x1, H)
    else: gola(v, x0, x1, top); slab(v, x0, TOE, x1, top - 1.25)
def drawer_door(v, x0, x1, top=BT):
    """Base with one top drawer and a door below (beside a dishwasher whose open door would hit lower drawers)."""
    toe(v, x0, x1); gola(v, x0, x1, top); slab(v, x0, top - 8.5, x1, top - 1.25)
    gola(v, x0, x1, top - 8.5); slab(v, x0, TOE, x1, top - 9.75)
def counter(v, x0, x1, top=CT, t=SL):
    _rect(v, x0, top - t, x1, top, OUTLINE, fill=(1, 1, 1)); shadow(v, x0, x1, top - t)
def stone(v, x0, y0, x1, y1, seams=()): C.stone_slab(v, x0, x1, y0, y1, seams)
def uppers_at(v, xs, y0=UB, y1=H, split=US):
    """Light matte lacquer uppers (PL-1), push latch, two rows to the ceiling, an LED channel under. xs: bay edges (aligned with the bases)."""
    for a_, b_ in zip(xs, xs[1:]):
        slab(v, a_, y0, b_, split, oak=False); slab(v, a_, split, b_, y1, oak=False)
    _line(v, (xs[0] + 1, y0 - 0.6), (xs[-1] - 1, y0 - 0.6), FINE, LIGHT, '[1.5 1.5] 0')
def edge_channel(v, x0, x1, latch):
    """Integrated full-height edge pull channel (MT-1) at the latch side of a tall door: a recessed band, not an applied bar."""
    px = x1 - 1.25 if latch == 'R' else x0
    _rect(v, px, TOE, px + 1.25, H, FINE, MIDG, fill=(0.86, 0.86, 0.86))
def column(v, x0, x1, top=84.0, hinge='L'):
    """Panel-ready column or pantry bay: an oak door from the toe to 84", an oak door over it to the ceiling; full-height edge channel at the latch side."""
    toe(v, x0, x1); slab(v, x0, TOE, x1, top); slab(v, x0, top, x1, H)
    edge_channel(v, x0, x1, 'R' if hinge == 'L' else 'L')
def window(v, x0, x1, sill, head, mullions=()):
    """Aluminum strip window (FOR), no casing: drywall return."""
    _rect(v, x0, sill, x1, head, OUTLINE, fill=(1, 1, 1)); _rect(v, x0 + 1.5, sill + 1.5, x1 - 1.5, head - 1.5, FINE, MIDG)
    for m in mullions: _rect(v, m - 1.0, sill, m + 1.0, head, MED, fill=(1, 1, 1))
    for k in range(int((x1 - x0) // 30)):
        gx = x0 + 10 + k * 30; _line(v, (gx, head - 6), (gx + 12, sill + 6), FINE, PALE)
def cut_end(v, x, H_, side):
    w = 4.0; x0 = x - w if side == 'L' else x
    _rect(v, x0, 0, x0 + w, H_, 0.6, fill=(0.35, 0.35, 0.35))
def floor_ceiling(v, L, H_, ceiling=True):
    _line(v, (-8, 0), (L + 8, 0), 1.2)
    if ceiling: _line(v, (0, H_), (L, H_), 0.9)
def chair(v, cx, facing='R'):
    """Dining chair, N.I.C., dashed."""
    sx0, sx1 = cx - 9, cx + 9; seat = 18.0
    _rect(v, sx0, seat - 1.5, sx1, seat, FINE, LIGHT, dashes='[2 1.5] 0')
    bx = sx0 if facing == 'R' else sx1
    _line(v, (bx, seat), (bx, 33), FINE, LIGHT, '[2 1.5] 0')
    for lx in (sx0 + 1, sx1 - 1): _line(v, (lx, 0), (lx, seat - 1.5), FINE, LIGHT, '[2 1.5] 0')
def outlet(v, cx, cy=OUT_Y): C.outlet(v, cx, cy, horizontal=True)
def popup(v, cx):
    """Pop-up receptacle in the stone top (raised position dashed)."""
    _rect(v, cx - 2.0, CT, cx + 2.0, CT + 3.5, FINE, MIDG, dashes='[1 1] 0'); _line(v, (cx - 2.4, CT), (cx + 2.4, CT), MED)
SECT = (0.86, 0.86, 0.86)
def base_profile(v, wall, front, splash_to=None):
    """A perpendicular base run in section: carcass with the 3" x 4" toe notch at the front, the 1-1/4" top, the splash on its wall on edge."""
    d = 1 if front > wall else -1
    face = front - d * 1.0                                   # top overhangs the door face 1"
    pts = [(wall, 0), (face - d * 3.0, 0), (face - d * 3.0, TOE), (face, TOE), (face, BT), (wall, BT)]
    _poly(v, pts, OUTLINE, fill=SECT)
    _rect(v, min(wall, front), BT, max(wall, front), CT, OUTLINE, fill=(1, 1, 1))
    if splash_to: _rect(v, min(wall, wall + d), CT, max(wall, wall + d), splash_to, OUTLINE, fill=(1, 1, 1))
def upper_profile(v, wall, depth=UPD):
    d = 1 if depth > 0 else -1
    _rect(v, min(wall, wall + depth), UB, max(wall, wall + depth), H, OUTLINE, fill=SECT)
    _line(v, (min(wall, wall + depth), US), (max(wall, wall + depth), US), MED)
    _line(v, (wall + depth - d * 0.75, UB), (wall + depth - d * 0.75, H), FINE, MIDG)
def tall_profile(v, wall, front):
    d = 1 if front > wall else -1
    pts = [(wall, 0), (front - d * 3.0, 0), (front - d * 3.0, TOE), (front, TOE), (front, H), (wall, H)]
    _poly(v, pts, OUTLINE, fill=SECT); _line(v, (front - d * 0.75, TOE), (front - d * 0.75, H), FINE, MIDG)
def label(v, x, y, s, size=7.0): v.text(v.X(x), v.Y(y), s, size, MIDG, align='c')

def split(a, b, n):
    """n equal bays from a to b, every bay to the 1/8" and the last one takes the remainder, so the string closes."""
    w = round((b - a) / n * 8) / 8
    return [a + k * w for k in range(n)] + [b]
def q(p): return round(p * 16) / 16

TAGS = []                                  # (view, x_in, y_in, code): drawn after the view so tags sit on top
def tag(v, x, y, code): TAGS.append((v, x, y, code))
def flush_tags(sh):
    for v, x, y, code in TAGS:
        X, Y = v.X(x), v.Y(y)
        if code.startswith('A'):
            r = 7.5; sh.p.draw_circle(fitz.Point(X, Y), r, color=INK, fill=(1, 1, 1), width=0.6)
            sh.text(X, Y + 2.5, code, 7.0, INK, align='c', raw=True)
        else: sh.tag(X, Y, code)
    TAGS.clear()

# ------------------------------------------------------------------ the views (each returns notes)
def v_range_wall(v):
    """1: kitchen west, the range wall, looking west. x from the south wall (y KS) north."""
    g = RWL; L = g['L']; r0, r1, rcl = g['r0'], g['r1'], g['rcl']; z0, z1, f1 = g['z0'], g['z1'], g['f1']; h0, h1 = g['hood']
    # stone: splash under the uppers, behind the range to the hood, full height from the hood to the freezer, the hood cladding
    stone(v, 0, CT, h0, UB); stone(v, h0, CT, h1, HOOD_B); stone(v, h1, CT, z0, H)
    # the south run in section, then the filler and the base run north
    base_profile(v, 0, g['corner'], UB)
    filler(v, g['corner'], g['fill1'])
    panel_app(v, g['fill1'], g['mw1']); _rect(v, g['fill1'] + 2.0, BT - 1.25 - 15.5, g['mw1'] - 2.0, BT - 1.25, FINE, MIDG)   # microwave drawer
    _rect(v, g['fill1'] + 4.0, BT - 4.5, g['mw1'] - 4.0, BT - 2.6, FINE, MIDG)
    drawers(v, g['mw1'], g['dr']); drawers(v, g['dr'], r0)
    counter(v, g['corner'], r0); counter(v, r1, z0)
    KC.pro_range(v, r0, 36.0, 36.0, burners=4, griddle=False)
    drawers(v, r1, z0)
    # hood, stone clad, to the ceiling
    _rect(v, h0, HOOD_B, h1, H, OUTLINE, fill=(1, 1, 1)); stone(v, h0, HOOD_B, h1, H)
    _line(v, (h0, HOOD_B), (h1, HOOD_B), HEAVY); shadow(v, h0, h1, HOOD_B)
    _rect(v, rcl - 18.0, HOOD_B + 0.6, rcl + 18.0, HOOD_B + 2.0, FINE, MIDG)                   # 36" liner edge
    KC.pot_filler(v, rcl - 8.0, 58.0)
    # uppers aligned with the bases below, from the south wall to the hood
    ux = [0, g['fill1'], g['mw1'], g['dr'], h0]; uppers_at(v, ux)
    # columns, freezer then fridge, both hinged north (pulls on the south edges), the exposed end panel
    column(v, z0, z1, hinge='R'); column(v, z1, f1, hinge='R')
    _rect(v, f1, 0, L, H, OUTLINE); slab(v, f1, 0, L, H)
    outlet(v, (r1 + z0) / 2 + 2.0)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); _line(v, (L, 0), (L, H), OUTLINE)
    # tags
    tag(v, 72.6, 20, 'WD-1'); tag(v, 45, 90, 'PL-1'); tag(v, 95, 45, 'ST-1'); tag(v, rcl, 100, 'ST-1')
    tag(v, (g['fill1'] + g['mw1']) / 2, 18, 'A5'); tag(v, rcl, 20, 'A3'); tag(v, rcl + 12, 76, 'A4'); tag(v, rcl - 8, 62.5, 'A9')
    tag(v, (z0 + z1) / 2, 60, 'A2'); tag(v, (z1 + f1) / 2, 60, 'A1')
    # dimensions
    hp = [q(p) for p in (0, g['corner'], g['fill1'], g['mw1'], g['dr'], r0, r1, z0, z1, f1, L)]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_h(0, L, v.Y(H) - 12, [q(p) for p in ux + [h1, z0]])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, OUT_Y, UB, HOOD_B, US, H])
    v.dim_v(0, H, v.X(L) + 42, [0, H])
    return [f'RANGE 36" ON CL {ftin(rcl)} FROM THE SOUTH WALL = ISLAND SINK CL. HOOD 42" WIDE, 24" DEEP, 30" OVER THE COOKTOP, CLAD IN ST-1 TO THE CEILING; ST-1 FULL HEIGHT FROM THE HOOD TO THE FREEZER.',
            f'LANDING NORTH OF THE RANGE {ftin(z0 - r1)}, ONE SPLASH OUTLET. PLUG MOLD UNDER THE UPPERS ELSEWHERE. UPPERS PUSH LATCH, BAYS ALIGNED WITH THE BASES EXCEPT AT THE HOOD (42" HOOD OVER THE 36" RANGE).',
            f'FREEZER 18" + FRIDGE 30" COLUMNS ON A DUAL INSTALLATION KIT, BOTH HINGED NORTH, 1-1/2" WD-1 END PANEL AT THE WINDOW JAMB; COLUMN DOORS TO 7\'-0", OAK DOORS OVER.',
            f'SOUTH RUN IN SECTION AT LEFT: CORNER IS DEAD SPACE, {ftin(g["fill1"] - g["corner"])} FILLER ON EACH RUN SO DRAWERS CLEAR.']

def v_window_wall(v):
    """2: kitchen south, the window wall, looking south. x from the partition (east) west."""
    L = i(KE - KW)                                   # 181.5
    w1 = i(KE - WIN_S[0]); wm = i(KE - WIN_MULL)
    front = L - WRUN_D; f0 = front - 3.0
    stone(v, 0, CT, L, SILL, seams=(wm,))
    xs = split(0, f0, 5)
    for a_, b_ in zip(xs, xs[1:]): drawers(v, a_, b_)
    filler(v, f0, front); counter(v, 0, front)
    window(v, 0, w1, SILL, HEAD, (wm,))
    base_profile(v, L, front); upper_profile(v, L, -UPD)
    outs = [20.0, 62.0, 104.0, 146.0]
    for ox in outs: outlet(v, ox)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, 20, 20, 'WD-1'); tag(v, 40, 54, 'ST-1'); tag(v, 120, 117, 'PT-1')
    hp = [q(p) for p in xs + [front, L]]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_h(0, L, v.Y(H) - 12, [0, q(wm), q(w1), q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, OUT_Y, SILL, HEAD, H]); v.dim_v(0, H, v.X(L) + 42, [0, H])
    return [f'STRIP WINDOW SILL {ftin(SILL)}, HEAD {ftin(HEAD)}: SCALED FROM FOR\'S SKETCH ELEVATION, VERIFY.',
            f'ST-1 SPLASH FULL HEIGHT TO THE SILL, NO UPPERS; COUNTER AND SPLASH SEAM ON THE WINDOW MULLION. 4 SPLASH OUTLETS AT {ftin(OUT_Y)} CL.',
            'WEST RUN IN SECTION AT RIGHT: DEAD CORNER BEHIND IT, 3" FILLER. SEE 1/ID-241.']

def v_bar_wall(v):
    """3: kitchen east, looking east. x from the kitchen edge (north, y KN) south."""
    L = i(KN - KS)                                   # 209.25
    n0, n1 = i(KN - NICHE[3]), i(KN - NICHE[1])     # the niche, 60-1/2" wide, 25-1/2" deep, floor to ceiling
    o0, o1 = i(KN - SC_OPEN[1]), i(KN - SC_OPEN[0])
    s0 = L - SRUN_D
    cx0 = n1 - 25.5                                   # bar tower: 3/4" gables, 24" openings
    # niche: stone back and two lit stone shelves over the counter, drawers below
    stone(v, n0, CT, cx0, H)
    for sy in (54.0, 72.0): KC.floating_shelf(v, n0, cx0 - n0, sy, 2.0, 'stone'); _line(v, (n0 + 1, sy - 0.7), (cx0 - 1, sy - 0.7), FINE, LIGHT, '[1.5 1.5] 0')
    drawers(v, n0, cx0, 2); counter(v, n0, cx0); outlet(v, (n0 + cx0) / 2, 44.0)
    # tower: wine refrigerator (glass door), cups drawer, coffee system, doors over
    g0, g1 = cx0 + 0.75, n1 - 0.75
    _rect(v, cx0, 0, n1, H, OUTLINE); _rect(v, cx0, 0, g0, H, FINE); _rect(v, g1, 0, n1, H, FINE)
    _rect(v, g0, 0, g1, 34.0, OUTLINE, fill=(1, 1, 1))
    for gx in range(1, int((g1 - g0) // 1.5)): _line(v, (g0 + gx * 1.5, 0.8), (g0 + gx * 1.5, 3.2), FINE, MIDG)        # toe grille
    _rect(v, g0 + 1.5, 5.0, g1 - 1.5, 32.5, MED, fill=(1, 1, 1)); _rect(v, g0 + 3.0, 6.5, g1 - 3.0, 31.0, FINE, MIDG, fill=(0.93, 0.95, 0.97))
    for sy in (12.5, 19.0, 25.5):
        _line(v, (g0 + 3.5, sy), (g1 - 3.5, sy), FINE, LIGHT)
        for bx in range(4): _ellipse(v, g0 + 6.0 + bx * 4.0, sy + 1.6, 1.5, 1.5, FINE, LIGHT)
    _line(v, (g0 + 2.2, 14), (g0 + 2.2, 26), OUTLINE)                                                                 # pull, hinged right
    slab(v, g0, 34.0, g1, 42.0)                                                                                      # cups drawer
    _rect(v, g0, 42.0, g1, 61.75, MED); _rect(v, g0 + 2.0, 43.0, g1 - 2.0, 60.75, MED, fill=(0.95, 0.95, 0.95))     # coffee system
    _rect(v, g0 + 4.0, 46.0, g1 - 4.0, 50.0, FINE, MIDG); _ellipse(v, (g0 + g1) / 2, 55.0, 2.0, 2.0, FINE)
    slab(v, g0, 61.75, g1, US); slab(v, g0, US, g1, H)
    _line(v, (n0, 0), (n0, H), OUTLINE); _line(v, (n1, 0), (n1, H), OUTLINE)
    # opening to the scullery, pocket door
    _rect(v, o0, 0, o1, DOOR_H, OUTLINE, fill=(0.97, 0.97, 0.97)); _line(v, (o0, DOOR_H), (o1, DOOR_H), HEAVY)
    pw = o1 - o0
    _line(v, (o0 - pw, DOOR_H + 2), (o0, DOOR_H + 2), FINE, LIGHT, '[3 2] 0'); label(v, o0 - pw / 2, DOOR_H + 5, 'POCKET')
    label(v, (o0 + o1) / 2, 48, 'SCULLERY')
    # the south run in section
    base_profile(v, L, s0, SILL)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, n0 + 10, 20, 'WD-1'); tag(v, n0 + 14, 100, 'ST-1'); tag(v, (g0 + g1) / 2, 20, 'A10'); tag(v, (g0 + g1) / 2, 52, 'A11')
    tag(v, (n1 + o0 - pw) / 2, 118, 'PT-1')
    hp = [q(p) for p in (0, n0, cx0, n1, o0, o1, s0, L)]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, 54.0, 72.0, DOOR_H, H]); v.dim_v(0, H, v.X(L) + 42, [0, H])
    return [f'COFFEE AND WINE BAR IN FOR\'S WINE NICHE: {ftin(n1 - n0)} WIDE, 25-1/2" DEEP, FLOOR TO CEILING. TOWER {ftin(n1 - cx0)} (24" OPENINGS).',
            'STONE BACK, TWO LIT ST-1 SHELVES, ONE SPLASH OUTLET. COFFEE SYSTEM (A11) NEEDS WATER AND 120V; WINE REFRIGERATOR (A10) 120V ONLY.',
            f'THE WALL NORTH OF THE OPENING HOLDS THE POCKET DOOR (VERIFY): NOTHING HUNG ON IT. TRIMLESS JAMB, {ftin(s0 - o1)} RETURN TO THE COUNTER END.']

def island_common(v, mirror):
    """Island (11'-7") and table (8'-0") seen side-on, 60" view. mirror=False: the working face looking east (north at left)."""
    T = i(TBL[3] - TBL[1]); IL = i(ISL[3] - ISL[1])
    if not mirror: t0, t1, s0, s1 = 0.0, T, T, T + IL
    else: s0, s1, t0, t1 = 0.0, IL, IL, IL + T
    # table: 2" stone top on a steel subframe and bronze plate legs 14" in from each end
    _rect(v, t0, TBL_H - IT, t1, TBL_H, OUTLINE, fill=(1, 1, 1)); shadow(v, t0, t1, TBL_H - IT)
    _rect(v, t0 + 8.0, TBL_H - IT - 1.5, t1 - 8.0, TBL_H - IT, FINE, MIDG, dashes='[2 1.5] 0')
    for lx in (t0 + T / 3, t1 - T / 3): _rect(v, lx - 0.75, 0, lx + 0.75, TBL_H - IT, MED, fill=(0.55, 0.55, 0.55))
    seats = [t0 + T * f for f in (1 / 6, 1 / 2, 5 / 6)]
    for cx in seats: chair(v, cx, 'R' if not mirror else 'L')
    # island: 2" waterfalls, 2" top
    for wx in (s0, s1 - IT): _rect(v, wx, 0, wx + IT, CT, OUTLINE, fill=(1, 1, 1))
    _rect(v, s0, CT - IT, s1, CT, OUTLINE, fill=(1, 1, 1)); shadow(v, s0 + IT, s1 - IT, CT - IT)
    return T, IL, s0, s1, t0, t1

ISL_S_IN = round((ISL[1] - KS) * 12 * 4) / 4          # island south end, inches north of the kitchen south wall (70.25)
SINK_FROM_N = 139.0 - (RWL['rcl'] - ISL_S_IN)          # sink CL from the island's north end (82.25)
POPS = (18.0, 50.0, 112.0, 130.0)                      # 4 pop-ups (NEC 2020 210.52(C)(2): 46 SF island), from the north end, back half, clear of the sink

def v_island_work(v):
    """1: island working face and table, looking east (north at left)."""
    T, IL, s0, s1, t0, t1 = island_common(v, False)
    top = CT - IT; cl = s0 + SINK_FROM_N
    sb = (cl - 21.0, cl + 21.0); bowl = (cl - 18.0, cl + 18.0)
    a = s0 + IT; tr = sb[0] - 18.0; m = (a + tr) / 2; dw1 = sb[1] + 24.0
    drawers(v, a, m, top=top); drawers(v, m, tr, top=top)
    panel_app(v, tr, sb[0], top=top)
    base_doors(v, sb[0], sb[1], 2, top=top)
    _rect(v, bowl[0], top - 10.0, bowl[1], top, FINE, MIDG, dashes='[2 1.5] 0')                     # bowl, hidden
    KC.sink_undermount_front(v, bowl[0], 36.0, top=CT)
    panel_app(v, sb[1], dw1, top=top); drawers(v, dw1, s1 - IT, 1, top=top)
    _line(v, (cl, top - 12.0), (cl, CT + 24.0), FINE, MIDG, '[6 2 1 2] 0'); label(v, cl, CT + 26.0, 'SINK CL = RANGE CL')
    _line(v, (cl, CT - IT), (cl, CT), MED)                                                           # top seam on the sink CL
    for px in POPS: popup(v, s0 + px)
    floor_ceiling(v, s1, 60, ceiling=False)
    tag(v, (a + m) / 2, 16, 'WD-1'); tag(v, s0 + 50, CT + 9, 'ST-1'); tag(v, t0 + 16, TBL_H + 6, 'ST-1'); tag(v, t0 + T / 3, 12, 'MT-1')
    tag(v, (tr + sb[0]) / 2, 18, 'A8'); tag(v, sb[0] + 9, 18, 'A7'); tag(v, (sb[1] + dw1) / 2, 18, 'A6')
    hp = [q(p) for p in (s0, a, m, tr, sb[0], sb[1], dw1, s1 - IT, s1)]
    v.dim_h(0, s1, v.Y(0) + 16, hp); v.dim_h(0, s1, v.Y(0) + 28, [t0, t1, s1])
    v.dim_h(0, s1, v.Y(0) + 40, [0, q(s1)])
    v.dim_v(0, 60, v.X(s1) + 28, [0, TOE, CT - IT, CT]); v.dim_v(0, 60, v.X(t0) - 16, [0, TBL_H - IT, TBL_H], side='l')
    return [f'WORKING FACE (FACING THE RANGE). ISLAND {ftin(IL)} x 4\'-0", ST-1 2" MITERED TOP, WATERFALL ENDS. ORDER FROM THE TABLE END: DRAWERS, TRASH, SINK, DISHWASHER, TOWEL PULL-OUT.',
            f'36" WORKSTATION SINK IN A 42" BASE ON THE RANGE CL ({ftin(SINK_FROM_N)} FROM THE NORTH END). TOP SEAMED ON THE SINK CL (FRONT AND BACK RAILS ONLY) UNLESS A JUMBO SLAB COVERS {ftin(IL)}.',
            f'FOUR POP-UP OUTLETS LISTED FOR COUNTERTOP USE, BACK HALF OF THE TOP (DASHED): NEC 2020 210.52(C)(2), 46 SF. ASK THE AHJ IF THE TABLE COUNTS AS A WORK SURFACE.',
            f'TABLE {ftin(T)} x 3\'-6" x 30" H, ST-1 2" TOP ON A STEEL SUBFRAME, MT-1 PLATE LEGS {ftin(T / 3)} IN FROM THE ENDS, BETWEEN SEATS. CHAIRS N.I.C.']

def v_island_back(v):
    """2: island back face and table, looking west (south at left)."""
    T, IL, s0, s1, t0, t1 = island_common(v, True)
    top = CT - IT; a, b = s0 + IT, s1 - IT; xs = split(a, b, 4); w = xs[1] - xs[0]
    for a_, b_ in zip(xs, xs[1:]): drawers(v, a_, b_, top=top)
    for px in POPS: popup(v, s1 - px)
    _line(v, (s1 - SINK_FROM_N, CT - IT), (s1 - SINK_FROM_N, CT), MED)
    floor_ceiling(v, t1, 60, ceiling=False)
    tag(v, a + w / 2, 16, 'WD-1'); tag(v, s0 + 50, CT + 9, 'ST-1'); tag(v, t1 - T / 3, 12, 'MT-1')
    hp = sorted(set(q(p) for p in [s0] + xs + [s1, t1]))
    v.dim_h(0, t1, v.Y(0) + 16, hp); v.dim_h(0, t1, v.Y(0) + 28, [0, q(t1)])
    v.dim_v(0, 60, v.X(t1) + 28, [0, TBL_H - IT, TBL_H]); v.dim_v(0, 60, v.X(0) - 16, [0, TOE, CT - IT, CT], side='l')
    return [f'BACK FACE (FACING THE BAR): FOUR {ftin(w)} DRAWER STACKS, GOLA CHANNEL, NO STOOLS. TOP DRAWERS SHORTENED UNDER THE POP-UPS.',
            f'{ftin(round((KE - ISL[2]) * 12))} FROM THE ISLAND TO THE EAST WALL; OPEN FLOOR EAST OF THE TABLE.']

# scullery, inches
SCL = dict(L=i(SC[2] - SC[0]))                                     # 104.25 east-west
SCL['pantry'] = split(1.5, SCL['L'] - TOWER_D - 3.0, 3)                     # three pantry bays, then a 3" filler, then the east run's corner
SCL['pf'] = SCL['L'] - TOWER_D                                     # pantry filler east edge = east run counter edge (79)
SN = dict(L=i(SC_N - SC[1]), pf=i(SC_N - SC[3]),                  # north-south from the north wall: 140.5, pantry front 24
          t0=i(SC_N - TOWER[1]), t1=i(SC_N - TOWER[0]), c1=i(SC_N - SC_SRUN))
SS = dict(corner=TOWER_D, dw=(TOWER_D + 3.0, TOWER_D + 27.0), sink=(TOWER_D + 27.0, TOWER_D + 60.0))   # sink wall from the east

def v_pantry(v):
    """1: scullery north, the pantry, looking north (west at left)."""
    L = SCL['L']; xs = SCL['pantry']; pf = SCL['pf']
    filler(v, 0, xs[0], tall=True)                                         # 1-1/2" at the west wall so the first door opens past 90
    for k, (a_, b_) in enumerate(zip(xs, xs[1:])): column(v, a_, b_, hinge=('L', 'R', 'R')[k])
    filler(v, xs[-1], pf, tall=True)
    # the east run in section, the north wall in the corner: stone splash, lift-up upper end panel
    stone(v, pf, CT, L, UB); base_profile(v, L, pf); upper_profile(v, L, -UPD)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, (xs[0] + xs[1]) / 2, 20, 'WD-1'); tag(v, (pf + L - UPD) / 2, 45, 'ST-1')
    hp = [q(p) for p in [0] + xs + [pf, L - UPD, L]]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, UB, US, H])
    return [f'PANTRY {ftin(pf)} x 2\'-0": 1-1/2" FILLER, THREE WD-1 BAYS, ROLL-OUT SHELVES BELOW 4\'-0", 3" FILLER. THE EAST RUN\'S COUNTER RUNS INTO THE CORNER TO THE NORTH WALL:',
            f'FOR\'S PANTRY FRONT THERE IS BLOCKED BY THE EAST RUN. CORNER UPPER (IN SECTION AT RIGHT): LIFT-UP DOOR 4\'-6" TO 7\'-0", FIXED PANEL OVER; BASE BELOW IS DEAD.']

def v_oven_wall(v):
    """2: scullery east, looking east (north at left), from the north wall to the south wall."""
    g = SN; L = g['L']; pf, t0, t1, c1 = g['pf'], g['t0'], g['t1'], g['c1']; f0 = c1 - 3.0
    stone(v, pf, CT, t0, UB); stone(v, t1, CT, L, UB)
    tall_profile(v, 0, pf)                                                  # the pantry in section
    drawers(v, pf, t0); drawer_door(v, t1, f0); filler(v, f0, c1)
    base_profile(v, L, c1, UB)                                              # the south run in section (splash stops under the upper)
    counter(v, pf, t0); counter(v, t1, c1)
    ux = [t1, f0, L]; uppers_at(v, [pf, t0]); uppers_at(v, ux)
    # oven tower: drawer, wall oven, steam oven, lift-up flap, doors over
    toe(v, t0, t1); slab(v, t0, TOE, t1, 24.0)
    ox0, ox1 = (t0 + t1) / 2 - 15.0, (t0 + t1) / 2 + 15.0
    for y0, y1, lab in ((24.0, 53.0, 'A12'), (54.0, 72.0, 'A13')):
        _rect(v, t0, y0, t1, y1, MED, fill=(0.97, 0.97, 0.97)); _rect(v, ox0, y0 + 0.5, ox1, y1 - 0.5, OUTLINE, fill=(1, 1, 1))
        _rect(v, ox0 + 3, y0 + 3, ox1 - 3, y1 - 6, FINE, MIDG); _line(v, (ox0 + 4, y1 - 3), (ox1 - 4, y1 - 3), MED)
        tag(v, (t0 + t1) / 2, (y0 + y1) / 2 - 1.5, lab)
    slab(v, t0, 53.0, t1, 54.0); slab(v, t0, 72.0, t1, US); slab(v, t0, US, t1, H)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, (pf + t0) / 2, 18, 'WD-1'); tag(v, (t1 + f0) / 2, 92, 'PL-1'); tag(v, (pf + t0) / 2, 45, 'ST-1')
    hp = [q(p) for p in (0, pf, t0, t1, f0, c1, L)]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, 24.0, CT, UB, 72.0, US, H]); v.dim_v(0, H, v.X(L) + 42, [0, H])
    return [f'OVEN TOWER {ftin(t1 - t0)} (FOR): 30" WALL OVEN AT 2\'-0" AFF WITH A 30" STEAM OR SPEED OVEN OVER (TOP AT 6\'-0"), LIFT-UP FLAP, OAK DOORS TO THE CEILING.',
            'PANTRY AND SOUTH RUN IN SECTION. COUNTERS EACH SIDE OF THE TOWER, PLUG MOLD UNDER THE UPPERS. SOUTH OF THE TOWER: TOP DRAWER, DOOR BELOW HINGED NORTH (THE OPEN DISHWASHER DOOR REACHES IT), 3" FILLER.']

def v_sink_wall(v):
    """3: scullery south, the window wall, looking south (east at left)."""
    L = SCL['L']; w0 = i(SC[2] - SC_WIN[1]); c = SS['corner']; d0, d1 = SS['dw']; s0, s1 = SS['sink']; cl = (s0 + s1) / 2
    stone(v, 0, CT, L, SILL)
    base_profile(v, 0, c); upper_profile(v, 0, UPD)
    filler(v, c, c + 3.0); panel_app(v, d0, d1); base_doors(v, s0, s1, 2); drawers(v, s1, L)
    counter(v, c, L)
    _rect(v, cl - 15.0, BT - 9.0, cl + 15.0, BT, FINE, MIDG, dashes='[2 1.5] 0'); KC.sink_undermount_front(v, cl - 15.0, 30.0)
    window(v, w0, L, SILL, HEAD)
    outs = [14.0, 48.0, 96.0]
    for ox in outs: outlet(v, ox)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, (s1 + L) / 2, 18, 'WD-1'); tag(v, 36, 56, 'ST-1'); tag(v, cl, 62.0, 'A14'); tag(v, (d0 + d1) / 2, 18, 'A15')
    hp = [q(p) for p in (0, c, d0, d1, s1, L)]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, OUT_Y, SILL, HEAD, H])
    return [f'30" SINK IN A 33" BASE UNDER THE STRIP WINDOW, DISHWASHER EAST OF IT, CLEAR OF THE DOORWAY. SINK CL {ftin(cl)} FROM THE EAST WALL.',
            'DISHWASHER AT THE CORNER: 3" STANDING ROOM BESIDE IT (NKBA 21"). NO SPOT ON THIS WALL MEETS IT WITHOUT BLOCKING THE DOOR: OWNER TO ACCEPT.',
            f'ST-1 SPLASH TO THE SILL (VERIFY), 3 SPLASH OUTLETS AT {ftin(OUT_Y)} CL. EAST RUN IN SECTION AT LEFT, 3" FILLER.']

def v_scullery_west(v):
    """4: scullery west, looking west (south at left), the opening from the kitchen, to the north wall."""
    L = SN['L']; c1 = i(SC_SRUN - SC[1]); o0, o1 = i(SC_OPEN[0] - SC[1]), i(SC_OPEN[1] - SC[1]); pf = L - SN['pf']
    base_profile(v, 0, c1, SILL)
    _rect(v, o0, 0, o1, DOOR_H, OUTLINE, fill=(0.97, 0.97, 0.97)); _line(v, (o0, DOOR_H), (o1, DOOR_H), HEAVY)
    pw = o1 - o0
    _line(v, (o1, DOOR_H + 2), (o1 + pw, DOOR_H + 2), FINE, LIGHT, '[3 2] 0'); label(v, o1 + pw / 2, DOOR_H + 5, 'POCKET')
    label(v, (o0 + o1) / 2, 48, 'KITCHEN')
    tall_profile(v, L, pf)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, (o1 + pw + pf) / 2, 118, 'PT-1')
    hp = [q(p) for p in (0, c1, o0, o1, pf, L)]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, CT, DOOR_H, H])
    return [f'POCKET DOOR SLIDES NORTH INTO THIS WALL (VERIFY WITH FOR): NOTHING HUNG ON IT. TRIMLESS JAMB, {ftin(o0 - c1)} RETURN TO THE COUNTER END.',
            'SOUTH RUN AND PANTRY IN SECTION.']

# ------------------------------------------------------------------ sheets
K12 = E.SCALES['1/2']; K34 = E.SCALES['3/4']; K1 = E.SCALES['1']
DX0, DX1 = FR.x0 + 14, TB_X - 14
DY0, DY1 = FR.y0 + 12, FR.y1 - 12
def put_view(sh, cell, num, title, fn, L, H_, k, scale_label, left_dim=False):
    E.title_bar(sh.p, sh.font, 'cg', cell, num, title, scale_label)
    x0, y0, x1, y1 = cell
    wall = {'room': 'KITCHEN', 'view': title, 'length': L, 'ceiling': H_}
    ox = x0 + (x1 - x0 - L * k - 70) / 2 + (30 if left_dim else 12)
    oy = y1 - 58
    assert oy - H_ * k > y0 + 60, ('no room for the notes', title, oy - H_ * k - y0)
    assert ox + L * k + 66 < x1 and ox - (40 if left_dim else 10) > x0, ('view wider than its cell', title)
    v = E.ElevationView(sh.p, sh.font, 'cg', (ox, oy), k, wall)
    notes = fn(v)
    ny = y0 + 32
    for n in notes:
        for ln in wrap(n, x1 - x0 - 24, 7.4): sh.text(x0 + 12, ny, ln, 7.4, INK, raw=True); ny += 10.4
    assert ny < oy - H_ * k - 4, ('notes run into the view', title, ny, oy - H_ * k)
    flush_tags(sh)
    return v

doc = fitz.open()
SHEETS = []
# ---- ID-240: key plan, appliance schedule, finishes, NKBA check
sh = S(doc); sh.frame2(['KITCHEN AND SCULLERY', 'KEY PLAN AND SCHEDULES'], 'ID-240', '3/8" = 1\'-0"')
KP = os.path.join(LAY, 'kp_raw.png'); kim = Image.open(KP)
PX, PY0 = 19.6, 46.8                                  # the raster's top-left in plan ft
PTF = 27.0                                            # 3/8" = 1'-0": 27 pt per ft
kw, kh = kim.width / 36.98 * PTF, kim.height / 36.98 * PTF
KX, KY = DX0 + 10, DY0 + 40
sh.text(KX, KY - 12, 'KEY PLAN: KITCHEN AND SCULLERY, LAYOUT B (ON FOR\'S 12.11.26 FIRST FLOOR)', 10.5, INK, bold=True, raw=True)
jp = os.path.join(LAY, 'kp_raw.jpg'); kim.convert('RGB').save(jp, quality=92)
sh.p.insert_image(fitz.Rect(KX, KY, KX + kw, KY + kh), filename=jp)
sh.p.draw_rect(fitz.Rect(KX, KY, KX + kw, KY + kh), color=(0.6, 0.6, 0.6), width=0.5)
def kp(xft, yft): return (KX + (xft - PX) * PTF, KY + (PY0 - yft) * PTF)
# elevation markers: (x ft, y ft, view, sheet, direction)
MARKS = [(24.9, 22.6, 1, 'ID-241', 'W'), (33.0, 22.2, 2, 'ID-241', 'S'), (33.6, 27.3, 3, 'ID-241', 'E'),
         (25.2, 34.4, 1, 'ID-242', 'E'), (33.4, 33.0, 2, 'ID-242', 'W'),
         (39.3, 26.9, 1, 'ID-243', 'N'), (41.9, 26.5, 2, 'ID-243', 'E'), (40.4, 21.9, 3, 'ID-243', 'S'), (37.7, 25.7, 4, 'ID-243', 'W')]
for x, y, n, s_, d in MARKS:
    cx, cy = kp(x, y); sh.elev_marker(cx, cy, n, s_, d, r=13.0)
ax, ay = KX + 18, KY + kh + 14                       # north arrow below the plan, clear of the linework
sh.p.draw_line(fitz.Point(ax, ay + 30), fitz.Point(ax, ay + 10), color=INK, width=1.1)
sh.p.draw_polyline([fitz.Point(ax - 5, ay + 16), fitz.Point(ax, ay + 4), fitz.Point(ax + 5, ay + 16)], color=INK, fill=INK, width=0.7, closePath=True)
sh.text(ax + 10, ay + 22, 'N', 9.0, INK, bold=True, raw=True)
assert ay + 34 < DY1
# right column: schedules
RX = KX + kw + 30; RW = DX1 - RX; y = KY - 12
def table(title, cols, rows, y, sz=7.6, pitch=11.2):
    sh.text(RX, y, title, 10.0, INK, bold=True, raw=True); y += 16
    xs = [RX]
    for w_ in cols[:-1]: xs.append(xs[-1] + w_)
    for r_i, r in enumerate(rows):
        lines = [wrap(c, (cols[j] if j < len(cols) else RW) - 6, sz) for j, c in enumerate(r)]
        hgt = max(len(l) for l in lines)
        for j, l in enumerate(lines):
            for q, t in enumerate(l): sh.text(xs[j], y + q * pitch, t, sz, INK, bold=(r_i == 0), raw=True)
        y += hgt * pitch + 3
        sh.p.draw_line(fitz.Point(RX, y - 9), fitz.Point(RX + RW, y - 9), color=(0.75, 0.75, 0.75), width=0.3)
    return y + 8
APPL = [('TAG', 'ITEM', 'BASIS OF DESIGN', 'WHERE, SERVICES'),
        ('A1', 'FRIDGE COLUMN 30", PANEL READY, HINGED NORTH', 'THERMADOR FREEDOM T30IR905SP OR EQUAL', 'RANGE WALL, 120V; DUAL INSTALL KIT WITH A2; 90 DEG DOOR STOP (DINING CHAIR)'),
        ('A2', 'FREEZER COLUMN 18", PANEL READY, ICE MAKER, HINGED NORTH', 'THERMADOR FREEDOM T18IF905SP OR EQUAL', 'RANGE WALL, 120V, WATER'),
        ('A3', 'RANGE 36", INDUCTION', 'WOLF, THERMADOR OR MIELE, MODEL TBD', 'RANGE WALL, 240V PER MFR'),
        ('A4', 'HOOD LINER 36" (MATCH THE RANGE) IN A 42" ST-1 HOOD, 24" DEEP', 'MATCH A3, BLOWER TBD', 'DUCT OUT THE WEST WALL, VERIFY; MAKE-UP AIR OVER 400 CFM'),
        ('A5', 'MICROWAVE DRAWER 30"', 'WOLF OR EQUAL', 'RANGE WALL, 120V'),
        ('A6', 'DISHWASHER 24", PANEL READY', 'MIELE OR EQUAL', 'ISLAND, 120V GFCI, WATER, DRAIN'),
        ('A7', 'SINK 36" UNDERMOUNT WORKSTATION IN A 42" BASE, FAUCET, DISPOSAL', 'TBD', 'ISLAND, ON THE RANGE CL'),
        ('A8', 'TRASH PULL-OUT 18", DOUBLE BIN', 'TBD', 'ISLAND, NORTH OF THE SINK'),
        ('A9', 'POT FILLER, WALL MOUNT', 'MATCH A7 FAUCET', 'RANGE WALL, CL 4\'-10" AFF'),
        ('A10', 'WINE REFRIGERATOR 24", GLASS DOOR', 'TBD', 'BAR TOWER, 120V ONLY'),
        ('A11', 'BUILT-IN COFFEE SYSTEM 24"', 'MIELE OR EQUAL', 'BAR TOWER, 120V, WATER (PLUMBED)'),
        ('A12', 'WALL OVEN 30", BOTTOM AT 2\'-0" AFF', 'MATCH A3', 'SCULLERY TOWER, 240V'),
        ('A13', 'STEAM OR SPEED OVEN 30"', 'MATCH A3', 'SCULLERY TOWER, 240V, WATER IF PLUMBED'),
        ('A14', 'SINK 30" UNDERMOUNT IN A 33" BASE, FAUCET, DISPOSAL', 'TBD', 'SCULLERY, UNDER THE WINDOW'),
        ('A15', 'DISHWASHER 24", PANEL READY', 'MIELE OR EQUAL', 'SCULLERY, EAST OF THE SINK, 120V GFCI, WATER, DRAIN')]
y = table('APPLIANCES AND FIXTURES', [34, 190, 170, 160], APPL, y)
FIN = [('CODE', 'FINISH', 'WHERE'),
       ('WD-1', 'WHITE OAK, FLUSH SLAB, RIFT CUT, MATTE', 'BASE CABINETS, ISLAND, TALL WALL, PANTRY, OVEN TOWER, BAR'),
       ('PL-1', 'LIGHT MATTE LACQUER, FLUSH SLAB, PUSH LATCH', 'UPPERS (KITCHEN AND SCULLERY)'),
       ('ST-1', 'STONE SLAB (ONE STONE THROUGHOUT)', 'COUNTERS 1-1/4", ISLAND AND TABLE 2" MITERED, SPLASHES, HOOD, BAR BACK AND SHELVES'),
       ('MT-1', 'BRONZE, BRUSHED', 'GOLA CHANNELS, COLUMN EDGE PULLS, TABLE LEGS'),
       ('PT-1', 'PAINT, WALLS AND CEILING', 'MATCH FOR\'S INTERIOR PALETTE'),
       ('OUTLETS', 'GFCI DUPLEX IN THE SPLASH (DRAWN), 4 POP-UPS LISTED FOR COUNTERTOP USE IN THE ISLAND, PLUG MOLD UNDER UPPERS', 'EVERY COUNTER SPACE 12" OR WIDER, NEC 210.52(C)')]
y = table('FINISHES', [44, 230, 280], FIN, y)
import math as _m
_fr = (23.0, KS + (RWL['z1'] + RWL['f1']) / 24); _rg = (23.0, RCL_Y); _sk = (ISL[0], RCL_Y)
_l1 = (_fr[1] - _rg[1]) * 12; _l2 = (_sk[0] - _rg[0]) * 12; _l3 = _m.hypot(_fr[0] - _sk[0], _fr[1] - _sk[1]) * 12
_sb0 = ISL_S_IN + 139.0 - SINK_FROM_N - 18.0                 # bowl edges, inches from the kitchen south wall
NK = [('GUIDELINE', 'REQUIRED', 'MEASURED'),
      ('Range aisle (counter edge to island)', '42" ONE COOK, 48" TWO', ftin((ISL[0] - 23.0) * 12)),
      ('Island to the south counter', '42"', ftin(round((ISL[1] - 20.85) * 48) / 4)),
      ('Island to the east wall', '36" WALKWAY', ftin(round((KE - ISL[2]) * 12))),
      ('Work triangle (fridge, sink, range)', '12\' TO 26\', LEGS 4\' TO 9\'', f'{ftin(sum(round(l_ * 2) / 2 for l_ in (_l1, _l2, _l3)))}: {ftin(round(_l1 * 2) / 2)}, {ftin(round(_l2 * 2) / 2)}, {ftin(round(_l3 * 2) / 2)}'),
      ('Landing beside the range', '12" AND 15"', f'{ftin(RWL["z0"] - RWL["r1"])} NORTH, {ftin(RWL["r0"] - RWL["corner"])} SOUTH'),
      ('Landing at the fridge', '15" BESIDE OR WITHIN 48" ACROSS', 'ISLAND ' + ftin((ISL[0] - 23.0) * 12) + ' ACROSS'),
      ('Landing at the sink', '24" AND 18"', f'{ftin((ISL_S_IN + 139.0) - (_sb0 + 36.0))} NORTH, {ftin(_sb0 - ISL_S_IN)} SOUTH'),
      ('Behind seated diners (table)', '36" CHAIRS, 44" TO WALK PAST', f'OPEN FLOOR EAST, {ftin(round((TBL[0] - KW) * 12))} WEST'),
      ('Scullery DW standing space', '21" BESIDE THE DW', '3" (CORNER): OWNER TO ACCEPT'),
      ('Counter outlets (NEC 2020 210.52(C))', 'NO POINT ON A WALL LINE OVER 24" FROM ONE; ISLAND 1 + 1 PER 18 SF OVER 9 SF', 'SPLASH OUTLETS + PLUG MOLD; ISLAND 46 SF: 4 POP-UPS')]
y = table('NKBA CHECK (SCALED FROM FOR\'S PDF, ABOUT 2")', [230, 170, 170], NK, y)
NOTES = ['CHANGES FROM FOR 12.11.26 FOR DD: 36" INDUCTION RANGE (FOR 48"); 30" FRIDGE + 18" FREEZER COLUMNS (FOR ONE 36" UNIT) WITH AN END PANEL;',
         'ISLAND 4" EAST, LENGTHENED TO THE KITCHEN EDGE (11\'-7"), NO STOOLS; SINK ON THE RANGE CL; STONE TABLE OFF THE ISLAND',
         'REPLACES THE SEPARATE DINING TABLE; WINE NICHE BECOMES A COFFEE AND WINE BAR; STEAM OVEN OVER THE SCULLERY WALL OVEN;',
         'SCULLERY DISHWASHER MOVED EAST OF THE SINK, CLEAR OF THE DOORWAY (3" FROM THE CORNER: OWNER TO ACCEPT); PANTRY THREE BAYS, THE EAST RUN TURNS INTO THE CORNER.',
         'VERIFY WITH FOR: CEILING 11\'-0" (OWNER), STRIP WINDOW SILL AND HEAD (SCALED FROM THE SKETCH ELEVATION), DOOR HEADS 8\'-0",',
         'THE SCULLERY POCKET DOOR, THE HOOD DUCT ROUTE, AND ALL PLAN DIMENSIONS (SCALED FROM FOR\'S PDF, GOOD TO ABOUT 2").']
sh.text(RX, y + 2, 'NOTES', 10.0, INK, bold=True, raw=True); y += 18
for n in NOTES: sh.text(RX, y, n, 7.4, INK, raw=True); y += 10.6
assert y < DY1, ('ID-240 right column overflows', y, DY1)
assert KY + kh < DY1, ('key plan too tall', KY + kh)

# ---- ID-241: kitchen walls at 1/2"
sh = S(doc); sh.frame2(['KITCHEN', 'RANGE, WINDOW AND BAR WALLS'], 'ID-241', '1/2" = 1\'-0"')
cells = E.layout_cells((DX0, DY0, DX1, DY1), 2, 2)
put_view(sh, cells[0], '1', 'KITCHEN WEST: RANGE WALL', v_range_wall, RWL['L'], H, K12, '1/2" = 1\'-0"')
put_view(sh, cells[1], '2', 'KITCHEN SOUTH: WINDOW WALL', v_window_wall, i(KE - KW), H, K12, '1/2" = 1\'-0"')
put_view(sh, cells[2], '3', 'KITCHEN EAST: BAR AND SCULLERY OPENING', v_bar_wall, i(KN - KS), H, K12, '1/2" = 1\'-0"')
c = cells[3]; E.title_bar(sh.p, sh.font, 'cg', c, '', 'GENERAL', '1/2" = 1\'-0"')
gy = c[1] + 34
for n in ['ALL CABINETS FLUSH SLAB, NO PULLS: GOLA CHANNEL ON BASE AND ISLAND, PUSH LATCH ON UPPERS, EDGE PULL CHANNEL ON TALL DOORS.',
          'WD-1 WHITE OAK BELOW AND ON THE TALL WALL; PL-1 LIGHT LACQUER UPPERS; ST-1 ONE STONE FOR COUNTERS, SPLASHES, HOOD, ISLAND, TABLE.',
          '4" RECESSED TOE, 36" COUNTERS, UPPERS FROM 4\'-6" AFF TO THE CEILING IN TWO ROWS, LED UNDER THE UPPERS (DASHED).',
          'CEILING 11\'-0" PER OWNER, VERIFY WITH FOR BEFORE SHOP DRAWINGS: EVERY TALL DOOR AND UPPER ROW SCALES WITH IT.',
          'CORNERS: THE PERPENDICULAR RUN IS DRAWN IN SECTION (GREY); EACH CORNER IS DEAD SPACE WITH A 3" FILLER ON THE RUN THAT MEETS IT.',
          'OUTLETS: GFCI DUPLEX IN THE STONE SPLASH WHERE DRAWN (44" CL), PLUG MOLD UNDER THE UPPERS ELSEWHERE, FOUR POP-UPS IN THE ISLAND (NEC 2020).',
          'DIMENSIONS SCALED FROM FOR\'S 12.11.26 PLAN, GOOD TO ABOUT 2"; FIELD VERIFY. APPLIANCE TAGS (A1 TO A15) ON ID-240.']:
    for ln in wrap(n, c[2] - c[0] - 24, 8.0): sh.text(c[0] + 12, gy, ln, 8.0, INK, raw=True); gy += 11.5
    gy += 4

# ---- ID-242: island and table at 1"
sh = S(doc); sh.frame2(['KITCHEN', 'ISLAND AND TABLE'], 'ID-242', '1" = 1\'-0"')
cells = E.layout_cells((DX0, DY0, DX1, DY1), 1, 2)
LT = i(TBL[3] - TBL[1]) + i(ISL[3] - ISL[1])
put_view(sh, cells[0], '1', 'ISLAND WORKING FACE AND TABLE, LOOKING EAST', v_island_work, LT, 60, K1, '1" = 1\'-0"', left_dim=True)
put_view(sh, cells[1], '2', 'ISLAND BACK FACE AND TABLE, LOOKING WEST', v_island_back, LT, 60, K1, '1" = 1\'-0"', left_dim=True)

# ---- ID-243: scullery at 1/2"
sh = S(doc); sh.frame2(['SCULLERY', 'ELEVATIONS'], 'ID-243', '1/2" = 1\'-0"')
cells = E.layout_cells((DX0, DY0, DX1, DY1), 2, 2)
put_view(sh, cells[0], '1', 'SCULLERY NORTH: PANTRY', v_pantry, SCL['L'], H, K12, '1/2" = 1\'-0"')
put_view(sh, cells[1], '2', 'SCULLERY EAST: OVEN TOWER', v_oven_wall, SN['L'], H, K12, '1/2" = 1\'-0"')
put_view(sh, cells[2], '3', 'SCULLERY SOUTH: SINK WALL', v_sink_wall, SCL['L'], H, K12, '1/2" = 1\'-0"')
put_view(sh, cells[3], '4', 'SCULLERY WEST: OPENING', v_scullery_west, SN['L'], H, K12, '1/2" = 1\'-0"')

fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF), len(doc))
