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
RWL = dict(L=210.0, corner=SRUN_D, fill1=28.5, mw1=58.5, dr=93.5, r0=109.0, r1=145.0, z0=160.5, z1=178.5, f1=208.5, ep=210.0)
RWL['rcl'] = (RWL['r0'] + RWL['r1']) / 2                 # 127.0
RWL['hood'] = (RWL['rcl'] - 21.0, RWL['rcl'] + 21.0)       # 106 to 148
RCL_Y = KS + RWL['rcl'] / 12                            # 29.143: the island sink sits on it
# ------------------------------------------------------------------ heights (in.)
H = 132.0            # 11'-0" ceiling, owner 12.14.26 "I believe": VERIFY with FOR
CT = 36.0; SL = 1.25; BT = CT - SL; TOE = 4.0
IT = 2.0             # island and table stone, 2" mitered edge
UB = 54.0; US = 96.0 # uppers: bottom 18" over the counter, 42" lower row (3 shelves in reach), 36" lift-up row to the ceiling
COL = 84.0           # panel-ready column height (appliance)
HOOD_B = 66.0        # 30" over the cooktop
SILL, HEAD = 72.0, 96.0     # strip window: sill scaled from FOR's sketch (6'-0"); head set at 8'-0" to align with the upper line (FOR's sketch scales 8'-6"): ask FOR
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
    if True:                                        # vertical grain on every front, sequence matched through each stack (best practice for flush oak)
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
def swing(v, x0, y0, x1, y1, hinge):
    """Swing chevron: dashed lines from the latch-side corners to the middle of the hinge side."""
    hx, lx = (x0, x1) if hinge == 'L' else (x1, x0); ym = (y0 + y1) / 2
    for ly in (y0 + 0.6, y1 - 0.6): _line(v, (lx - (0.6 if hinge == 'L' else -0.6), ly), (hx + (0.6 if hinge == 'L' else -0.6), ym), FINE, LIGHT, '[2 1.5] 0')
def doors(v, x0, x1, y0, y1, n=1, oak=True, hinge='L'):
    w = (x1 - x0) / n
    hs = ('L', 'R') if n == 2 else (hinge,) * n
    for k in range(n):
        a_, b_ = x0 + k * w, x0 + (k + 1) * w
        slab(v, a_, y0, b_, y1, oak); swing(v, a_, y0, b_, y1, hs[k])
def base_doors(v, x0, x1, n=2, oak=True, top=BT, hinge='L'):
    toe(v, x0, x1); gola(v, x0, x1, top); doors(v, x0, x1, TOE, top - 1.25, n, oak, hinge)
def panel_app(v, x0, x1, top=BT, oak=True):
    """Panel-ready undercounter appliance (dishwasher, trash): one oak slab under the channel."""
    toe(v, x0, x1); gola(v, x0, x1, top); slab(v, x0, TOE, x1, top - 1.25, oak)
def filler(v, x0, x1, top=BT, tall=False):
    """3" oak filler at a corner: the channel runs across it on a base run; full height beside a tall unit."""
    toe(v, x0, x1)
    if tall: slab(v, x0, TOE, x1, H)
    else: gola(v, x0, x1, top); slab(v, x0, TOE, x1, top - 1.25)
def drawer_door(v, x0, x1, top=BT, hinge='L'):
    """Base with one top drawer and a door below."""
    toe(v, x0, x1); gola(v, x0, x1, top); slab(v, x0, top - 8.5, x1, top - 1.25)
    gola(v, x0, x1, top - 8.5); slab(v, x0, TOE, x1, top - 9.75); swing(v, x0, TOE, x1, top - 9.75, hinge)
def counter(v, x0, x1, top=CT, t=SL):
    _rect(v, x0, top - t, x1, top, OUTLINE, fill=(1, 1, 1)); shadow(v, x0, x1, top - t)
def stone(v, x0, y0, x1, y1, seams=()): C.stone_slab(v, x0, x1, y0, y1, seams)
def uppers_at(v, xs, y0=UB, y1=H, split=US, hinges=None):
    """Light matte lacquer uppers (PL-1), two rows of hinged doors to the ceiling (TIP-ON push latch, BLUMOTION soft close), an LED channel under.
    xs: bay edges aligned with the bases; a bay over 25-1/2" gets a pair opening from the middle; hinges: one per single bay."""
    for k, (a_, b_) in enumerate(zip(xs, xs[1:])):
        n = 2 if b_ - a_ > 25.5 else 1; hg = (hinges[k] if hinges else 'L')
        doors(v, a_, b_, y0, split, n, False, hg); doors(v, a_, b_, split, y1, n, False, hg)
    _line(v, (xs[0] + 1, y0 - 0.6), (xs[-1] - 1, y0 - 0.6), FINE, LIGHT, '[1.5 1.5] 0')
def edge_channel(v, x0, x1, latch):
    """Integrated full-height edge pull channel (MT-1) at the latch side of a tall door: a recessed band, not an applied bar."""
    px = x1 - 1.25 if latch == 'R' else x0
    _rect(v, px, TOE, px + 1.25, H, FINE, MIDG, fill=(0.86, 0.86, 0.86))
def column(v, x0, x1, top=COL, hinge='L'):
    """Panel-ready column or pantry bay: oak door to `top`; over a column, a 12" door to the 8'-0" line, then a door to the ceiling; edge channel at the latch side."""
    toe(v, x0, x1)
    ys = [TOE, top] + ([US] if top < US else []) + [H]
    for a_, b_ in zip(ys, ys[1:]): slab(v, x0, a_, x1, b_); swing(v, x0, a_, x1, b_, hinge)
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
def pullout(v, x0, x1, top=BT):
    """Full-height pull-out (oil and spice, towel): one front under the channel."""
    toe(v, x0, x1); gola(v, x0, x1, top); slab(v, x0, TOE, x1, top - 1.25)
def scribe(v, x0, x1, y0, y1, oak=True): _rect(v, x0, y0, x1, y1, MED); grain(v, x0, y0, x1, y1, 1) if oak else None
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
    st0 = h0 - (z0 - h1)                                          # stone strip south of the hood mirrors the one north of it
    # stone: splash under the uppers, full-height strips each side of the hood, behind the range, the hood cladding
    stone(v, 0, CT, st0, UB); stone(v, st0, CT, h0, H); stone(v, h0, CT, h1, HOOD_B); stone(v, h1, CT, z0, H)
    base_profile(v, 0, g['corner'], UB)                          # the south run in section (its blind corner pull-out: view 2)
    filler(v, g['corner'], g['fill1'])
    # microwave drawer: stainless (not panel ready)
    toe(v, g['fill1'], g['mw1']); gola(v, g['fill1'], g['mw1'], BT)
    _rect(v, g['fill1'], BT - 1.25 - 15.5, g['mw1'], BT - 1.25, OUTLINE, fill=(0.9, 0.9, 0.9)); _rect(v, g['fill1'] + 3.0, BT - 4.5, g['mw1'] - 3.0, BT - 3.0, FINE, MIDG)
    slab(v, g['fill1'], TOE, g['mw1'], BT - 1.25 - 15.5)
    drawers(v, g['mw1'], g['dr']); pullout(v, g['dr'], r0)
    counter(v, g['corner'], r0); counter(v, r1, z0)
    KC.pro_range(v, r0, 36.0, 36.0, burners=4, griddle=False)
    pullout(v, r1, z0)
    # hood, stone clad, to the ceiling
    _rect(v, h0, HOOD_B, h1, H, OUTLINE, fill=(1, 1, 1)); stone(v, h0, HOOD_B, h1, H)
    _line(v, (h0, HOOD_B), (h1, HOOD_B), HEAVY); shadow(v, h0, h1, HOOD_B)
    _rect(v, rcl - 18.0, HOOD_B + 0.6, rcl + 18.0, HOOD_B + 2.0, FINE, MIDG)
    KC.pot_filler(v, rcl - 8.0, 58.0)
    ux = [1.0, g['fill1'], g['mw1'], st0]; uppers_at(v, ux); scribe(v, 0, 1.0, UB, H, oak=False)
    column(v, z0, z1, hinge='L'); column(v, z1, f1, hinge='R')    # a pair opening from the middle
    _rect(v, f1, 0, L, H, OUTLINE); slab(v, f1, 0, L, H)
    outlet(v, (r1 + z0) / 2 + 2.0)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); _line(v, (L, 0), (L, H), OUTLINE)
    tag(v, (g['mw1'] + g['dr']) / 2, 20, 'WD-1'); tag(v, 44, 112, 'PL-1'); tag(v, 40, 45, 'ST-1'); tag(v, rcl, 100, 'ST-1')
    tag(v, (g['fill1'] + g['mw1']) / 2, 12, 'A5'); tag(v, rcl, 20, 'A3'); tag(v, rcl + 12, 76, 'A4'); tag(v, rcl - 8, 62.5, 'A9')
    tag(v, (z0 + z1) / 2, 60, 'A2'); tag(v, (z1 + f1) / 2, 60, 'A1')
    hp = [q(p) for p in (0, g['corner'], g['fill1'], g['mw1'], g['dr'], r0, r1, z0, z1, f1, L)]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_h(0, L, v.Y(H) - 12, [0] + [q(p) for p in ux + [h0, h1, z0]])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, OUT_Y, UB, HOOD_B, COL, US, H])
    v.dim_v(0, H, v.X(L) + 42, [0, H])
    return [f'RANGE 36" ON CL {ftin(rcl)} FROM THE SOUTH WALL = ISLAND SINK CL, CENTERED IN A SYMMETRIC BAY: {ftin(r0 - g["dr"])} PULL-OUT, RANGE, {ftin(z0 - r1)} PULL-OUT BELOW; {ftin(h0 - st0)} ST-1 STRIP, 42" x 24" ST-1 HOOD, {ftin(z0 - h1)} STRIP ABOVE.',
            f'EVERYDAY DISHES AND GLASSES IN THE UPPERS HERE, BEHIND THE ISLAND DISHWASHER; POTS IN THE {ftin(g["dr"] - g["mw1"])} DRAWERS; UTENSILS SOUTH OF THE RANGE, OILS AND SPICES NORTH. MICROWAVE DRAWER STAINLESS.',
            'UPPERS: 42" ROW AND 36" TOP ROW (FROM A STEP), TIP-ON BLUMOTION, PAIRS OVER 25-1/2". COLUMN PAIR OPENS FROM THE MIDDLE, 12" DOORS CARRY THE 8\'-0" LINE, 1-1/2" END PANEL AT THE JAMB.']

def v_window_wall(v):
    """2: kitchen south, the window wall, looking south. x from the partition (east) west."""
    L = i(KE - KW)                                   # 181.5
    w1 = i(KE - WIN_S[0]); wm = i(KE - WIN_MULL)
    front = L - WRUN_D; f0 = front - 3.0
    stone(v, 0, CT, L, SILL, seams=(wm,))
    bl = f0 - 18.0                                                     # blind corner pull-out, 18" door
    xs = split(1.0, bl, 4)
    filler(v, 0, 1.0)
    for a_, b_ in zip(xs, xs[1:]): drawers(v, a_, b_)
    base_doors(v, bl, f0, 1, hinge='L'); label(v, (bl + f0) / 2, 22, 'BLIND'); label(v, (bl + f0) / 2, 17, 'CORNER')
    filler(v, f0, front); counter(v, 0, front)
    window(v, 0, w1, SILL, HEAD, (wm,))
    base_profile(v, L, front); upper_profile(v, L, -UPD)
    outs = [20.0, 62.0, 104.0, 146.0]
    for ox in outs: outlet(v, ox)
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, 20, 20, 'WD-1'); tag(v, 40, 54, 'ST-1'); tag(v, 120, 117, 'PT-1')
    hp = [0] + [q(p) for p in xs + [f0, front, L]]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_h(0, L, v.Y(H) - 12, [0, q(wm), q(w1), q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, OUT_Y, SILL, HEAD, H]); v.dim_v(0, H, v.X(L) + 42, [0, H])
    return [f'STRIP WINDOW SILL {ftin(SILL)} (SCALED), HEAD SET AT {ftin(HEAD)} TO RUN WITH THE UPPERS\' 8\'-0" LINE (FOR\'S SKETCH SCALES 8\'-6"): ASK FOR.',
            f'ST-1 SPLASH FULL HEIGHT TO THE SILL, NO UPPERS; COUNTER AND SPLASH SEAM ON THE WINDOW MULLION. 4 SPLASH OUTLETS AT {ftin(OUT_Y)} CL.',
            f'BLIND CORNER BASE AT RIGHT: 18" DOOR WITH A CORNER PULL-OUT (LEMANS OR MAGIC CORNER TYPE, SIZE TO THE CABINET, VERIFY) SO THE CORNER IS USED; 3" FILLER, 1" SCRIBE AT THE PARTITION.',
            f'FOUR {ftin(xs[1] - xs[0])} DRAWER STACKS: SERVING PIECES, LINENS, BAKING. WEST RUN IN SECTION AT RIGHT. COLOR-MATCHED HORIZONTAL OUTLETS IN THE STONE.']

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
    filler(v, n0, n0 + 0.75); drawers(v, n0 + 0.75, cx0, 2); counter(v, n0, cx0); outlet(v, (n0 + cx0) / 2, 44.0)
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
    slab(v, g0, 61.75, g1, US); slab(v, g0, US, g1, H); swing(v, g0, 61.75, g1, US, 'R'); swing(v, g0, US, g1, H, 'R')
    kx = i(KN - 28.92); _rect(v, kx - 1.5, 46.0, kx + 1.5, 51.0, OUTLINE, fill=(1, 1, 1)); label(v, kx, 53.0, 'K1')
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
            f'POCKET DOOR IN THE WALL NORTH OF THE OPENING (VERIFY THE FRAME LENGTH WITH FOR): NOTHING ON IT. K1 KEYPAD (ID-244) ON SOLID WALL CLEAR OF THE FRAME, 4\'-0" AFF.',
            'FIRE EXTINGUISHER (NKBA 20) ON A DRAWER-MOUNT BRACKET IN THE UPPER BAR DRAWER, SMALL ETCHED MARK ON THE FRONT, ON THE WAY OUT. TRIMLESS JAMB AT THE OPENING.']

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
    return [f'BACK FACE (FACING THE BAR): FOUR {ftin(w)} DRAWER STACKS, NO STOOLS. SERVING PIECES, PLATTERS AND TABLE LINENS FOR THE TABLE. TOP DRAWERS SHORT UNDER THE POP-UPS.',
            f'{ftin(round((KE - ISL[2]) * 12))} FROM THE ISLAND TO THE EAST WALL; OPEN FLOOR EAST OF THE TABLE.']

# scullery, inches
SCL = dict(L=i(SC[2] - SC[0]))                                     # 104.25 east-west
SCL['pantry'] = split(1.5, SCL['L'] - TOWER_D - 3.0, 3)                     # three pantry bays, then a 3" filler, then the east run's corner
SCL['pf'] = SCL['L'] - TOWER_D                                     # pantry filler east edge = east run counter edge (79)
SN = dict(L=i(SC_N - SC[1]), pf=i(SC_N - SC[3]),                  # north-south from the north wall: 140.5, pantry front 24
          t0=i(SC_N - TOWER[1]), t1=i(SC_N - TOWER[0]), c1=i(SC_N - SC_SRUN))
SS = dict(corner=TOWER_D, tr=(TOWER_D + 3.0, TOWER_D + 21.0), dw=(TOWER_D + 21.0, TOWER_D + 45.0), sink=(TOWER_D + 45.0, TOWER_D + 78.0))   # sink wall from the east: filler, trash, DW, sink

def v_pantry(v):
    """1: scullery north, the pantry, looking north (west at left)."""
    L = SCL['L']; xs = SCL['pantry']; pf = SCL['pf']
    filler(v, 0, xs[0], tall=True)                                         # 1-1/2" at the west wall so the first door opens past 90
    for k, (a_, b_) in enumerate(zip(xs, xs[1:])): column(v, a_, b_, top=US, hinge='L')
    filler(v, xs[-1], pf, tall=True)
    # the east run in section, the north wall in the corner: stone splash, lift-up upper end panel
    stone(v, pf, CT, L, US); base_profile(v, L, pf)
    for sy in (66.0, 81.0): KC.floating_shelf(v, pf, L - pf, sy, 1.25, 'stone')           # 12" ST-1 shelves on the north wall across the nook
    _rect(v, L - UPD, US, L, H, OUTLINE, fill=SECT)                                       # fixed panel over, on the upper line
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, (xs[0] + xs[1]) / 2, 20, 'WD-1'); tag(v, (pf + L - UPD) / 2, 45, 'ST-1')
    hp = [q(p) for p in [0] + xs + [pf, L - UPD, L]]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, 66.0, 81.0, US, H])
    return [f'PANTRY {ftin(pf)} x 2\'-0": 1-1/2" FILLER, THREE WD-1 BAYS SPLIT AT 8\'-0" (THE UPPER LINE), ROLL-OUTS BELOW 4\'-0", ADJUSTABLE SHELVES OVER, LED ON DOOR SWITCHES, 3" FILLER. THE EAST RUN\'S COUNTER RUNS INTO THE CORNER TO THE NORTH WALL:',
            f'FOR\'S PANTRY FRONT THERE IS BLOCKED BY THE EAST RUN. NO DOOR CAN SWING IN THE NOOK BESIDE THE PANTRY: 12" ST-1 SHELVES ON THE NORTH WALL ACROSS THE 25" NOOK, FIXED PANEL ABOVE 8\'-0"; BASE BELOW DEAD. ALL PANTRY DOORS HINGE WEST SO NO TWO SHARE A PARTITION.']

def v_oven_wall(v):
    """2: scullery east, looking east (north at left), from the north wall to the south wall."""
    g = SN; L = g['L']; pf, t0, t1, c1 = g['pf'], g['t0'], g['t1'], g['c1']; f0 = c1 - 1.0    # one 3" filler per corner: it is on the sink run
    stone(v, pf, CT, t0, UB); stone(v, t1, CT, L, UB)
    tall_profile(v, 0, pf)                                                  # the pantry in section
    filler(v, pf, pf + 1.0); drawers(v, pf + 1.0, t0); drawer_door(v, t1, f0, hinge='L'); filler(v, f0, c1)
    _rect(v, pf + 5.0, 42.0, pf + 9.5, 47.0, OUTLINE, fill=(1, 1, 1)); label(v, pf + 7.25, 48.5, 'K2')
    label(v, (t1 + f0) / 2, 15, 'BLIND CORNER')
    base_profile(v, L, c1, UB)                                              # the south run in section (splash stops under the upper)
    counter(v, pf, t0); counter(v, t1, c1)
    ux = [t1, f0, L - 1.0]; uppers_at(v, [pf + 1.0, t0], hinges=['R']); uppers_at(v, ux, hinges=['L', 'R'])
    scribe(v, pf, pf + 1.0, UB, H, oak=False); scribe(v, L - 1.0, L, UB, H, oak=False)
    # oven tower: drawer, wall oven, steam oven, door to the 8'-0" line, door over
    toe(v, t0, t1); gola(v, t0, t1, 20.0); slab(v, t0, TOE, t1, 18.75)
    ox0, ox1 = (t0 + t1) / 2 - 15.0, (t0 + t1) / 2 + 15.0
    for y0, y1, lab in ((20.0, 49.0, 'A12'), (50.0, 68.0, 'A13')):
        _rect(v, t0, y0, t1, y1, MED, fill=(0.97, 0.97, 0.97)); _rect(v, ox0, y0 + 0.5, ox1, y1 - 0.5, OUTLINE, fill=(1, 1, 1))
        _rect(v, ox0 + 3, y0 + 3, ox1 - 3, y1 - 6, FINE, MIDG); _line(v, (ox0 + 4, y1 - 3), (ox1 - 4, y1 - 3), MED)
        tag(v, (t0 + t1) / 2, (y0 + y1) / 2 - 1.5, lab)
    slab(v, t0, 49.0, t1, 50.0)
    for a_, b_ in ((68.0, US), (US, H)): slab(v, t0, a_, t1, b_); swing(v, t0, a_, t1, b_, 'L')
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, (pf + t0) / 2, 18, 'WD-1'); tag(v, (t1 + f0) / 2, 92, 'PL-1'); tag(v, t1 + 14, 45, 'ST-1')
    hp = [q(p) for p in (0, pf, pf + 1.0, t0, t1, f0, c1, L)]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, 20.0, CT, UB, 68.0, US, H]); v.dim_v(0, H, v.X(L) + 42, [0, H])
    return [f'OVEN TOWER {ftin(t1 - t0)} (FOR): DRAWER, 30" WALL OVEN 1\'-8" TO 4\'-1" AFF, 30" STEAM OVEN 4\'-2" TO 5\'-8" (HOT LIQUIDS BELOW EYE LEVEL), DOOR TO THE 8\'-0" LINE, DOOR OVER.',
            'COUNTERS EACH SIDE OF THE TOWER FOR SMALL APPLIANCES, PLUG MOLD UNDER THE UPPERS. 1" FILLERS AT THE PANTRY AND THE WALL; THE UPPER BESIDE THE PANTRY HINGES SOUTH.',
            'SOUTH OF THE TOWER: BLIND CORNER BASE, TOP DRAWER, DOOR HINGED NORTH WITH SWING-OUT SHELVES, 1" FILLER (THE 3" FILLER IS ON THE SINK RUN).']

def v_sink_wall(v):
    """3: scullery south, the window wall, looking south (east at left)."""
    L = SCL['L']; w0 = i(SC[2] - SC_WIN[1]); c = SS['corner']; t0_, t1_ = SS['tr']; d0, d1 = SS['dw']; s0, s1 = SS['sink']; cl = (s0 + s1) / 2
    stone(v, 0, CT, L, SILL)
    base_profile(v, 0, c); upper_profile(v, 0, UPD)
    filler(v, c, t0_); panel_app(v, t0_, t1_); panel_app(v, d0, d1); base_doors(v, s0, s1, 2); filler(v, s1, L)
    counter(v, c, L)
    _rect(v, cl - 14.0, BT - 9.0, cl + 14.0, BT, FINE, MIDG, dashes='[2 1.5] 0'); KC.sink_undermount_front(v, cl - 14.0, 28.0)
    window(v, w0, L, SILL, HEAD)
    for ox in (14.0, 46.0, 81.0): outlet(v, ox)                              # every point within 24" incl. the wall end
    floor_ceiling(v, L, H); cut_end(v, 0, H, 'L'); cut_end(v, L, H, 'R')
    tag(v, (t0_ + t1_) / 2, 26, 'WD-1'); tag(v, (t0_ + t1_) / 2, 14, 'A8'); tag(v, 30, 56, 'ST-1'); tag(v, cl, 62.0, 'A14'); tag(v, (d0 + d1) / 2, 18, 'A15')
    hp = [q(p) for p in (0, c, t0_, t1_, d1, s1, L)]
    v.dim_h(0, L, v.Y(0) + 16, hp); v.dim_h(0, L, v.Y(0) + 28, [0, q(L)])
    v.dim_v(0, H, v.X(L) + 28, [0, TOE, CT, OUT_Y, SILL, HEAD, H])
    return [f'28" SINK IN A 33" BASE UNDER THE WINDOW, CL {ftin(cl)} FROM THE EAST WALL; DISHWASHER EAST OF IT, THEN AN 18" TRASH AND RECYCLING PULL-OUT AND THE 3" FILLER:',
            f'21" STANDING ROOM BESIDE THE OPEN DISHWASHER (NKBA 13), ITS DOOR {ftin(round((SC[2] - d1 / 12 - SC[0]) * 12))} CLEAR OF THE DOORWAY. {ftin(L - s1)} SCRIBE AT THE WALL, {ftin(L - cl - 14.0)} FROM THE BOWL TO THE WALL.',
            f'ST-1 SPLASH TO THE SILL, 3 SPLASH OUTLETS AT {ftin(OUT_Y)} CL. LEAK TRAY AND WATER SENSOR UNDER THE SINK AND DW. EAST RUN IN SECTION AT LEFT.']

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
    return [f'POCKET DOOR SLIDES NORTH INTO THIS WALL (VERIFY THE FRAME WITH FOR): NOTHING ON IT. THE OPEN WEST PANTRY DOOR COVERS THE REST OF THIS WALL, SO K2 IS IN THE EAST SPLASH BY THE PANTRY (2/ID-243).',
            f'TRIMLESS JAMB, {ftin(o0 - c1)} RETURN TO THE COUNTER END.',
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
        ('A1', 'FRIDGE COLUMN 30", PANEL READY, HINGED NORTH', 'THERMADOR FREEDOM T30IR905SP OR EQUAL', 'RANGE WALL, 120V 15A; DUAL KIT WITH A2; 90 DEG STOP (DINING CHAIR): CONFIRM BINS CLEAR'),
        ('A2', 'FREEZER COLUMN 18", PANEL READY, ICE MAKER, HINGED SOUTH', 'THERMADOR FREEDOM T18IF905SP OR EQUAL', 'RANGE WALL, 120V 15A, WATER'),
        ('A3', 'RANGE 36", INDUCTION', 'WOLF, THERMADOR OR MIELE, MODEL TBD', 'RANGE WALL, 240V 50A (VERIFY MFR)'),
        ('A4', 'HOOD LINER 36" (MATCH THE RANGE) IN A 42" ST-1 HOOD, 24" DEEP', 'MATCH A3, BLOWER TBD', '120V 15A; DUCT OUT THE WEST WALL, VERIFY; MAKE-UP AIR OVER 400 CFM'),
        ('A5', 'MICROWAVE DRAWER 30", STAINLESS (NOT PANEL READY)', 'WOLF OR EQUAL', 'RANGE WALL, 120V 20A'),
        ('A6', 'DISHWASHER 24", PANEL READY', 'MIELE OR EQUAL', 'ISLAND, 120V 20A GFCI, WATER, DRAIN'),
        ('A7', 'SINK 36" UNDERMOUNT WORKSTATION IN A 42" BASE, FAUCET WITH FILTERED COLD, DISPOSAL', 'TBD', 'ISLAND, ON THE RANGE CL'),
        ('A8', 'TRASH AND RECYCLING PULL-OUT 18", DOUBLE BIN', 'TBD', 'ISLAND NORTH OF THE SINK; SCULLERY EAST OF THE DW'),
        ('A9', 'POT FILLER, WALL MOUNT', 'MATCH A7 FAUCET', 'RANGE WALL, CL 4\'-10" AFF'),
        ('A10', 'WINE REFRIGERATOR 24", GLASS DOOR', 'TBD', 'BAR TOWER, 120V 15A ONLY'),
        ('A11', 'BUILT-IN COFFEE SYSTEM 24"', 'MIELE OR EQUAL', 'BAR TOWER, 120V 15A, WATER (PLUMBED)'),
        ('A12', 'WALL OVEN 30", BOTTOM AT 1\'-8" AFF', 'MATCH A3', 'SCULLERY TOWER, 240V 30A'),
        ('A13', 'STEAM OR SPEED OVEN 30"', 'MATCH A3', 'SCULLERY TOWER, 240V 30A (VERIFY), WATER IF PLUMBED'),
        ('A14', 'SINK 28" UNDERMOUNT IN A 33" BASE, FAUCET, DISPOSAL', 'TBD', 'SCULLERY, UNDER THE WINDOW; DISPOSALS 120V 20A'),
        ('A15', 'DISHWASHER 24", PANEL READY', 'MIELE OR EQUAL', 'SCULLERY, EAST OF THE SINK, 120V 20A GFCI, WATER, DRAIN')]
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
      ('Work triangle (fridge, sink, range)', '26\' MAX, LEGS 4\' TO 9\'', f'{ftin(sum(round(l_ * 2) / 2 for l_ in (_l1, _l2, _l3)))}: {ftin(round(_l1 * 2) / 2)}, {ftin(round(_l2 * 2) / 2)}, {ftin(round(_l3 * 2) / 2)}'),
      ('Landing beside the range', '12" AND 15"', f'{ftin(RWL["z0"] - RWL["r1"])} NORTH, {ftin(RWL["r0"] - RWL["corner"])} SOUTH'),
      ('Landing at the fridge', '15" BESIDE OR WITHIN 48" ACROSS', 'ISLAND ' + ftin((ISL[0] - 23.0) * 12) + ' ACROSS'),
      ('Landing at the sink', '24" AND 18"', f'{ftin((ISL_S_IN + 139.0) - (_sb0 + 36.0))} NORTH, {ftin(_sb0 - ISL_S_IN)} SOUTH'),
      ('Behind seated diners (table)', '36" CHAIRS, 44" TO WALK PAST', f'OPEN FLOOR EAST, {ftin(round((TBL[0] - KW) * 12))} WEST'),
      ('Scullery DW standing space', '21" BESIDE THE DW', '3" (CORNER): OWNER TO ACCEPT'),
      ('Counter outlets (NEC 2020 210.52(C))', 'NO POINT ON A WALL LINE OVER 24" FROM ONE; ISLAND 1 + 1 PER 18 SF OVER 9 SF', 'SPLASH OUTLETS + PLUG MOLD; ISLAND 46 SF: 4 POP-UPS')]
y = table('NKBA CHECK (SCALED FROM FOR\'S PDF, ABOUT 2"): ALL 31 GUIDELINES ON ID-245', [230, 170, 170], NK[:6], y)
NOTES = ['CHANGES FROM FOR 12.11.26 FOR DD: 36" INDUCTION RANGE (FOR 48"); 30" FRIDGE + 18" FREEZER COLUMNS (FOR ONE 36" UNIT) WITH AN END PANEL;',
         'ISLAND 4" EAST, LENGTHENED TO THE KITCHEN EDGE (11\'-7"), NO STOOLS; SINK ON THE RANGE CL; STONE TABLE OFF THE ISLAND',
         'REPLACES THE SEPARATE DINING TABLE; WINE NICHE BECOMES A COFFEE AND WINE BAR; STEAM OVEN OVER THE SCULLERY WALL OVEN;',
         'SCULLERY: SINK, DISHWASHER, TRASH FROM WEST TO EAST, DW CLEAR OF THE DOORWAY; PANTRY THREE BAYS, THE EAST RUN TURNS INTO THE CORNER; OVENS LOWERED 4".',
         'VERIFY WITH FOR: CEILING 11\'-0" (OWNER), STRIP WINDOW HEAD AT 8\'-0" (FOR\'S SKETCH 8\'-6"), DOOR HEADS 8\'-0",',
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
          'CORNERS: THE PERPENDICULAR RUN IS DRAWN IN SECTION (GREY); ONE 3" FILLER AT EACH CORNER, BESIDE THE BLIND DOOR OR PULL-OUT, 1" ON THE OTHER RUN; BLIND CORNER PULL-OUT IN THE KITCHEN SW CORNER.',
          'GRAIN: VERTICAL, SEQUENCE-MATCHED THROUGH EACH STACK. 1" SCRIBES AT WALLS. CABINET STANDARD AND ALL 31 NKBA GUIDELINES: ID-245. LIGHTING: ID-244.',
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

# ---- ID-244: lighting and controls (reflected ceiling) on the key plan, plan greyed
sh = S(doc); sh.frame2(['KITCHEN AND SCULLERY', 'LIGHTING AND CONTROLS'], 'ID-244', '3/8" = 1\'-0"')
gim = kim.convert('L').point(lambda p: 255 - int((255 - p) * 0.32)).convert('RGB')
from PIL import ImageDraw as _ID
_ID.Draw(gim).rectangle((int((27.6 - PX) * 36.98), int((PY0 - 40.75) * 36.98), int((30.5 - PX) * 36.98), int((PY0 - 39.85) * 36.98)), fill=(255, 255, 255))   # table label off the RCP
gp = os.path.join(LAY, 'kp_rcp.jpg'); gim.save(gp, quality=92)
sh.text(KX, KY - 12, 'LIGHTING PLAN (REFLECTED), PLAN GREYED FOR REFERENCE. CEILING 11\'-0" PT-1, VERIFY', 10.5, INK, bold=True, raw=True)
sh.p.insert_image(fitz.Rect(KX, KY, KX + kw, KY + kh), filename=gp)
sh.p.draw_rect(fitz.Rect(KX, KY, KX + kw, KY + kh), color=(0.6, 0.6, 0.6), width=0.5)
P_ = lambda x, y: fitz.Point(*kp(x, y))
def dl(x, y, adj=False):
    c = P_(x, y); sh.p.draw_circle(c, 5.0, color=INK, fill=(1, 1, 1), width=0.9)
    if adj: sh.p.draw_sector(c, fitz.Point(c.x + 5.0, c.y), 180, color=INK, fill=INK, width=0.4)
    else: sh.p.draw_circle(c, 1.4, color=INK, fill=INK, width=0.3)
def lin(x, y0, y1, w=0.30):
    r = fitz.Rect(kp(x - w / 2, y1)[0], kp(x, y1)[1], kp(x + w / 2, y0)[0], kp(x, y0)[1])
    sh.p.draw_rect(r, color=INK, fill=(1, 1, 1), width=1.0, radius=0.5)
    sh.p.draw_line(P_(x, y0 + 0.2), P_(x, y1 - 0.2), color=INK, width=0.5)
    for yy in (y0 + 0.5, y1 - 0.5): sh.p.draw_circle(P_(x, yy), 2.2, color=INK, fill=INK, width=0.3)
def tape(pts, dash='[4 2] 0', w=1.4):
    sh.p.draw_polyline([P_(*p) for p in pts], color=INK, width=w, dashes=dash)
def tg(x, y, t, dx=8, dy=3): sh.text(kp(x, y)[0] + dx, kp(x, y)[1] + dy, t, 7.0, INK, bold=True, raw=True)
def ctl(x, y, t):
    c = kp(x, y); sh.p.draw_rect(fitz.Rect(c[0] - 9, c[1] - 6, c[0] + 9, c[1] + 6), color=INK, fill=(1, 1, 1), width=0.8)
    sh.text(c[0], c[1] + 2.5, t, 7.0, INK, bold=True, align='c', raw=True)
# L1 downlights: task over the range wall counters (6" in front of the uppers), over the window wall counter, the east aisle; scullery
RNG = (KS + RWL['hood'][0] / 12, KS + RWL['hood'][1] / 12)
_ub = [1.0, RWL['fill1'], RWL['mw1'], RWL['hood'][0] - (RWL['z0'] - RWL['hood'][1])]
L1 = [(22.80, KS + (a_ + b_) / 24) for a_, b_ in zip(_ub[1:], _ub[2:])] + [(22.80, KS + (RWL['r1'] + RWL['z0']) / 24)]   # the corner bay is lit by the window row      # centered on the range wall upper bays and the landing
_wb = split(1.0, i(KE - KW) - WRUN_D - 3.0 - 18.0, 4)
L1 += [(KE - (a_ + b_) / 24, 20.15) for a_, b_ in zip(_wb, _wb[1:])] + [(KE - (_wb[-1] + i(KE - KW) - WRUN_D - 3.0) / 24, 20.15)]   # centered on the window wall bays
L1 += [(33.47, (ISL[1] + ISL[3]) / 2 + d) for d in (-4.0, 0.0, 4.0)]                                                       # east aisle, centered on the island
L1 += [(SC[2] - (SS['sink'][0] + SS['sink'][1]) / 24, 20.20), (SC[2] - (SS['dw'][0] + SS['dw'][1]) / 24, 20.20),
       (42.90, SC_N - (SN['pf'] + SN['t0']) / 24), (42.90, SC_N - (SN['t1'] + SN['c1']) / 24), (39.60, 25.40)]                # scullery: sink, DW, east counters, aisle
for x, y in L1: dl(x, y)
tg(22.80, L1[0][1], 'L1'); tg(L1[4][0], 20.15, 'L1'); tg(33.47, L1[-6][1], 'L1'); tg(39.60, 25.40, 'L1')
_by = KN - (i(KN - NICHE[3]) + i(KN - NICHE[1]) - 25.5) / 24           # centre of the bar counter, north of the tower
dl(36.75, _by, adj=True); tg(36.75, _by, 'L1A', dx=-30, dy=3)                                   # wall wash in the bar niche
lin(29.0, 30.21 - 4.0, 30.21 + 4.0); tg(29.0, 34.0, 'L2', dx=8)                           # island 8'-0"
lin(29.0, 37.0, 43.0); tg(29.0, 42.6, 'L3', dx=8)                                         # table 6'-0"
tape([(21.90, KS + 0.1), (21.90, KS + _ub[-1] / 12)]); tg(21.90, KS + 2.2, 'L4', dx=-22)                # under the range wall uppers
tape([(43.86, 28.25), (43.86, 26.15)]); tape([(43.86, 23.18), (43.86, 18.62)]); tg(43.86, 21.0, 'L4', dx=-22)
tape([(27.08, ISL[1] + 0.1), (27.08, ISL[3] - 0.1)], '[1 2] 0', 1.6); tape([(30.92, ISL[1] + 0.1), (30.92, ISL[3] - 0.1)], '[1 2] 0', 1.6)
tg(30.92, 25.4, 'L5')
for sy in (NICHE[1] + 2.4, NICHE[1] + 4.2): tape([(35.98, sy), (37.95, sy)], '[2 1] 0', 1.0)
tg(37.9, NICHE[1] + 4.6, 'L6', dx=-4, dy=-4)
tg(21.95, (RNG[0] + RNG[1]) / 2 - 0.2, 'L7', dx=-4)
tape([(36.40, 29.95), (42.70, 29.95)], '[2 1] 0', 1.0); tg(36.45, 29.95, 'L8', dx=2, dy=-4)
ctl(35.70, 28.92, 'K1'); ctl(44.55, SC_N - (SN['pf'] + 7.25) / 12, 'K2')
_os = kp(37.4, 22.6); sh.p.draw_circle(fitz.Point(*_os), 5.0, color=INK, fill=(1, 1, 1), width=0.8); sh.text(_os[0], _os[1] + 2.5, 'OS', 6.0, INK, bold=True, align='c', raw=True)
ax, ay = KX + 18, KY + kh + 14
sh.p.draw_line(fitz.Point(ax, ay + 30), fitz.Point(ax, ay + 10), color=INK, width=1.1)
sh.p.draw_polyline([fitz.Point(ax - 5, ay + 16), fitz.Point(ax, ay + 4), fitz.Point(ax + 5, ay + 16)], color=INK, fill=INK, width=0.7, closePath=True)
sh.text(ax + 10, ay + 22, 'N', 9.0, INK, bold=True, raw=True)
y = KY - 12
LT = [('TYPE', 'FIXTURE', 'LAMP', 'MOUNTING', 'CONTROL'),
      ('L1', '2" ROUND TRIMLESS DOWNLIGHT, ADJUSTABLE, 25 DEG BEAM, MATTE WHITE', 'LED 2700K, CRI 95, 10W', 'CENTERED ON THE CABINET BAYS, ABOUT 12" IN FRONT OF THE UPPERS (NO SCALLOPS ON THE LACQUER), AIMED AT THE COUNTER', 'K1-1, K2-1; DIM'),
      ('L1A', '2" ADJUSTABLE WALL WASH', 'LED 2700K, CRI 95', 'CEILING IN THE BAR NICHE, AIMED AT THE STONE', 'K1-4; DIM'),
      ('L2', 'LINEAR PENDANT 8\'-0", OWNER SELECT', 'LED 2700K, DIM TO WARM', 'BOTTOM 5\'-8" AFF (32" OVER THE ISLAND), CENTERED ON THE ISLAND', 'K1-3, K1-2; DIM'),
      ('L3', 'LINEAR PENDANT 6\'-0", SAME FAMILY AS L2', 'LED 2700K, DIM TO WARM', 'BOTTOM 5\'-2" AFF (32" OVER THE TABLE), ON THE ISLAND CL', 'K1-2; DIM'),
      ('L4', 'LED TAPE IN THE UPPERS\' LIGHT CHANNEL, DIFFUSED', '2700K, CRI 95, 4.4 W/FT', 'FRONT OF THE CHANNEL, AIMED AT THE SPLASH', 'K1-1, K1-5, K2-2; DIM'),
      ('L5', 'LED TAPE IN THE TOE KICK', '2700K, 2 W/FT', 'ISLAND BOTH FACES, 1" BACK FROM THE KICK FACE', 'K1-5; DIM'),
      ('L6', 'LED ROUTED INTO THE STONE SHELVES', '2700K, CRI 95', 'UNDER EACH BAR SHELF', 'K1-2, K1-4; DIM'),
      ('L7', 'HOOD LIGHTS', 'INTEGRAL TO A4', 'HOOD LINER', 'HOOD CONTROLS'),
      ('L8', 'LED TAPE ON THE PANTRY GABLES', '3000K', 'INSIDE EACH PANTRY BAY', 'DOOR JAMB SWITCHES')]
y = table('LIGHTING SCHEDULE', [34, 150, 106, 170, 100], LT, y)
CT_ = [('CONTROL', 'BUTTONS'),
       ('K1 KITCHEN KEYPAD (6 BUTTON + RAISE/LOWER), 4\'-0" AFF', '1 COOK (ALL L1 TASK ROWS, L4 100%), 2 DINE (L3 70%, L2 40%, L4 20%, L6), 3 ISLAND (L2), 4 BAR (L1A, L6), 5 NIGHT (L5, L4 10%), 6 ALL OFF (KITCHEN AND SCULLERY)'),
       ('K2 SCULLERY KEYPAD (2 BUTTON) IN THE EAST SPLASH BY THE PANTRY', '1 DOWNLIGHTS (L1), 2 UNDER-CABINET (L4); OS: CEILING OCCUPANCY SENSOR AT THE DOOR TURNS THE SCULLERY L1 ON, VACANCY OFF'),
       ('PANTRY', 'JAMB SWITCH AT EACH PANTRY DOOR (L8)')]
y = table('CONTROLS', [180, 350], CT_, y)
LN = ['LAYERS: AMBIENT (L1), TASK AT EVERY WORK SURFACE (L1 ROWS, L4, L7; NKBA 31), DECORATIVE (L2, L3), ACCENT (L1A, L5, L6). ALL 2700K EXCEPT THE PANTRY.',
      'DOWNLIGHTS CENTERED ON THE CABINET BAYS (RANGE WALL, WINDOW WALL, SCULLERY), AT THE ISLAND\'S CENTER AND 4\'-0" EACH SIDE IN THE EAST AISLE; NONE IN THE HOOD OR OVER THE PENDANTS. 2" APERTURES.',
      'L2 AND L3 ON ONE CL SO THE ISLAND AND TABLE READ AS ONE PIECE; BOTH 32" OVER THEIR TOPS, SO THE PENDANTS STEP WITH THE TABLE.',
      'COORDINATE WITH FOR\'S RCP AND THE ENGINEER: JOISTS, SUPPLY DIFFUSERS CLEAR OF THE ISLAND AND THE HOOD, PENDANT BLOCKING AND JUNCTION BOXES ON THE CL.',
      'FIRE EXTINGUISHER (NKBA 20): 5 LB ABC ON A DRAWER-MOUNT BRACKET IN THE UPPER BAR DRAWER (ETCHED MARK ON THE FRONT), ON THE WAY OUT OF THE KITCHEN.',
      'KEYPADS: K1 ON THE BAR WALL CLEAR OF THE POCKET FRAME (3/ID-241); K2 IN THE SCULLERY\'S EAST SPLASH (2/ID-243), WITH AN OCCUPANCY SENSOR AT THE DOOR. CONFIRM THE FRAME LENGTH WITH FOR.']
sh.text(RX, y + 2, 'NOTES', 10.0, INK, bold=True, raw=True); y += 18
for n in LN:
    for ln in wrap(n, RW, 7.4): sh.text(RX, y, ln, 7.4, INK, raw=True); y += 10.4
assert y < DY1, ('ID-244 overflows', y)

# ---- ID-245: kitchen design check (all 31 NKBA guidelines) and the cabinet standard
sh = S(doc); sh.frame2(['KITCHEN AND SCULLERY', 'DESIGN CHECK AND CABINET STANDARD'], 'ID-245', 'NONE')
# storage frontage, NKBA 27: width x shelves or drawers x depth in feet
D2, DU = 2.0, UPD / 12
st_w = ((_ub[-1] - 1.0) + (SN['t0'] - SN['pf'] - 1.0) + (SN['L'] - 1.0 - SN['t1'])) * 5 * DU
st_d = ((RWL['dr'] - RWL['mw1']) * 3   # range wall drawer stack
        + 4 * 33.25 * 3             # window wall
        + 41.25 * 3 + 4 * 33.75 * 3 # island front (north) and back face
        + 34.25 * 2 + 24 * 1        # bar drawers, cups drawer
        + (SN['t0'] - SN['pf'] - 1.0) * 3 + 35.75 * 1 + 26.75 * 1) * D2   # scullery stack, oven drawer, corner top drawer
st_b = ((18 + 26.5) * 2 + 26.75 * 1) * D2
st_p = (SCL['pantry'][-1] - SCL['pantry'][0]) * 8 * D2
st_m = (2 * 15.5 * 4 + 35.75 * 2 + 48 * 2) * D2      # two range pull-outs, tower doors, column doors
st_t = st_w + st_d + st_b + st_p + st_m
kit_sf = (KE - KW) * (KN - KS); win_sf = (WIN_S[1] - WIN_S[0]) * (HEAD - SILL) / 12
cf = (RWL['r0'] - RWL['corner']) + (RWL['z0'] - RWL['r1']) + i(KE - KW) + 139.0 + 34.25     # range wall, window wall, island, bar
NK = [('NO.', 'GUIDELINE (NKBA 2022)', 'REQUIRED', 'THIS KITCHEN', 'STATUS'),
 ('1', 'Entry door', '32" CLEAR', 'SCULLERY OPENING ' + ftin(i(SC_OPEN[1] - SC_OPEN[0])) + '; KITCHEN OPEN TO THE GREAT ROOM', 'MEETS'),
 ('2', 'Door interference', 'NO DOOR INTO AN APPLIANCE', 'POCKET DOOR; NO SWING DOORS IN THE KITCHEN', 'MEETS'),
 ('3', 'Work triangle', '26\' MAX, LEGS 4\' TO 9\'', f'{ftin(sum(round(l_ * 2) / 2 for l_ in (_l1, _l2, _l3)))} ({ftin(round(_l1 * 2) / 2)}, {ftin(round(_l2 * 2) / 2)}, {ftin(round(_l3 * 2) / 2)})', 'MEETS'),
 ('4', 'Tall unit between work centers', 'NONE', 'THE FREEZER SITS IN THE REFRIGERATION CENTER, AT THE END OF THE RUN', 'MEETS'),
 ('5', 'Traffic through the triangle', 'NONE', 'SCULLERY, BAR AND TABLE ROUTES USE THE EAST AISLE', 'MEETS'),
 ('6', 'Work aisle', '42" / 48" TWO COOKS', 'RANGE AISLE ' + ftin((ISL[0] - 23.0) * 12) + ' COUNTER TO COUNTER (ABOUT 45" AT THE OVEN HANDLE), SOUTH ' + ftin(round((ISL[1] - 20.85) * 48) / 4), 'MEETS'),
 ('7', 'Walkway', '36"', 'EAST AISLE ' + ftin(round((KE - ISL[2]) * 12)), 'MEETS'),
 ('8', 'Behind seated diners', '32" / 44" WITH TRAFFIC', 'OPEN FLOOR EAST, ' + ftin(round((TBL[0] - KW) * 12)) + ' WEST', 'MEETS'),
 ('9', 'Seating knee space at 30"', '24" WIDE, 18" DEEP', '32" PER SEAT, 21" DEEP, 26-1/2" CLEAR UNDER THE SUBFRAME', 'MEETS'),
 ('10', 'Cleanup sink location', 'ACROSS FROM COOKTOP AND FRIDGE', 'ISLAND SINK ON THE RANGE CL, FRIDGE 47" ACROSS', 'MEETS'),
 ('11', 'Sink landing', '24" AND 18"', f'{ftin((ISL_S_IN + 139.0) - (_sb0 + 36.0))} NORTH, {ftin(_sb0 - ISL_S_IN)} SOUTH', 'MEETS'),
 ('12', 'Prep area', '36" x 24" BESIDE A SINK', 'ISLAND NORTH OF THE SINK ' + ftin((ISL_S_IN + 139.0) - (_sb0 + 36.0)) + ' x 48"', 'MEETS'),
 ('13', 'Dishwasher', 'WITHIN 36" OF THE SINK; 21" STANDING SPACE', 'BOTH DWS BESIDE THEIR SINKS; SCULLERY: 21" (TRASH + FILLER) TO THE EAST RUN', 'MEETS'),
 ('14', 'Waste receptacles', 'TWO, ONE AT EACH CLEANUP SINK, ONE FOR RECYCLING', 'DOUBLE-BIN TRASH AND RECYCLING PULL-OUTS AT BOTH SINKS', 'MEETS'),
 ('15', 'Auxiliary sink', '3" FRONTAGE ONE SIDE, 18" THE OTHER', 'SCULLERY 28" BOWL: ' + ftin(SCL['L'] - (SS['sink'][0] + SS['sink'][1]) / 2 - 14.0) + ' WEST, ' + ftin((SS['sink'][0] + SS['sink'][1]) / 2 - 14.0 - SS['corner']) + ' EAST', 'MEETS'),
 ('16', 'Refrigerator landing', '15" OR WITHIN 48" ACROSS', 'ISLAND ABOUT 49" ACROSS FROM THE FRIDGE PANEL FACE', 'NEAR MISS (1"): ACCEPT, OR SET THE COLUMNS 1" PROUD'),
 ('17', 'Cooking surface landing', '12" AND 15"', f'{ftin(RWL["z0"] - RWL["r1"])} NORTH, {ftin(RWL["r0"] - RWL["corner"])} SOUTH', 'MEETS'),
 ('18', 'Clearance over the cooktop', '24" PROTECTED / 30"', '30" TO THE HOOD', 'MEETS'),
 ('19', 'Ventilation', 'DUCTED, 150 CFM; MAKE-UP AIR OVER 400', 'DUCTED HOOD, 42" OVER A 36" RANGE; MAKE-UP AIR IF OVER 400 CFM', 'MEETS; DUCT ROUTE TO VERIFY'),
 ('20', 'Cooking safety', 'NOT UNDER A WINDOW; EXTINGUISHER NEAR THE EXIT', 'SOLID WALL; EXTINGUISHER IN THE UPPER BAR DRAWER ON THE WAY OUT', 'MEETS'),
 ('21', 'Microwave', 'UNDER-COUNTER: BOTTOM 15" MIN', 'DRAWER BOTTOM AT 1\'-6"', 'MEETS'),
 ('22', 'Microwave landing', '15"', 'COUNTER ABOVE THE DRAWER', 'MEETS'),
 ('23', 'Oven landing', '15" BESIDE OR ACROSS', 'COUNTERS BOTH SIDES OF THE TOWER, ' + ftin(SN['t0'] - SN['pf'] - 1) + ' AND ' + ftin(SN['c1'] - SN['t1']) + ' (TO THE CORNER)', 'MEETS'),
 ('24', 'Combined landings', 'LONGER + 12"', 'MICROWAVE AND RANGE SHARE THE SOUTH COUNTER: 27" NEEDED, ' + ftin(RWL['r0'] - RWL['corner']) + ' THERE', 'MEETS'),
 ('25', 'Counter frontage', '158" x 24" DEEP', 'OVER ' + str(int(cf // 10 * 10)) + '" IN THE KITCHEN ALONE', 'MEETS'),
 ('26', 'Counter edges', 'EASED OR CLIPPED CORNERS', '1/8" EASED EDGES; MITERED ISLAND AND TABLE CORNERS EASED', 'MEETS'),
 ('27', 'Storage frontage (kitchen + scullery about 365 SF: large)', '2,000" (WALL 360, BASE 660, DRAWER 525, PANTRY 310, MISC 145); WIDTH x SHELVES x DEPTH IN FT', f'ABOUT {int(st_t // 100 * 100):,}": WALL {int(st_w)}, DRAWER {int(st_d)}, BASE {int(st_b)}, PANTRY {int(st_p)}, MISC {int(st_m)} (EST.)', 'TOTAL MEETS; BASE SHELVES BELOW 660" BY DESIGN (DRAWERS INSTEAD)'),
 ('28', 'Storage within 72" of the sink', '560"', 'ISLAND DRAWERS ALONE ABOUT 950" (EST.)', 'MEETS'),
 ('29', 'Corner storage', 'ONE FUNCTIONAL CORNER UNIT', 'KITCHEN SW: BLIND CORNER PULL-OUT; SCULLERY SE: SWING-OUT SHELVES', 'MEETS'),
 ('30', 'Receptacles', 'GFCI; NO FACE-UP OUTLETS IN COUNTERS', 'GFCI THROUGHOUT; ISLAND POP-UPS LISTED FOR COUNTERTOP USE (NEC 406.5(E)); NEC 2020 REQUIRES 4', 'MEETS CODE; NKBA PREFERS NONE IN THE TOP'),
 ('31', 'Lighting; window area', 'TASK AT EVERY SURFACE; WINDOWS 8% OF FLOOR', f'ID-244 LAYERS; WINDOW ABOUT {int(win_sf)} SF = {int(round(win_sf / kit_sf * 100))}% OF THE KITCHEN\'S {int(kit_sf)} SF (THE SCULLERY HAS ITS OWN WINDOW; HEAD AT 8\'-0")', 'MEETS')]
def btable(x, y, title, cols, rows, sz=8.6, pitch=11.8):
    sh.text(x, y, title, 10.0, INK, bold=True, raw=True); y += 15
    xs = [x]
    for w_ in cols[:-1]: xs.append(xs[-1] + w_)
    W = sum(cols)
    for r_i, r in enumerate(rows):
        lines = [wrap(c, cols[j] - 6, sz) for j, c in enumerate(r)]
        hgt = max(1, max(len(l) for l in lines))
        for j, l in enumerate(lines):
            for q_, t in enumerate(l): sh.text(xs[j], y + q_ * pitch, t, sz, INK, bold=(r_i == 0), raw=True)
        y += hgt * pitch + 2.5
        sh.p.draw_line(fitz.Point(x, y - 8), fitz.Point(x + W, y - 8), color=(0.75, 0.75, 0.75), width=0.3)
    return y + 6
CW = (DX1 - DX0 - 30) / 2
y1_ = btable(DX0 + 6, DY0 + 24, 'NKBA KITCHEN PLANNING GUIDELINES, ALL 31 (DIMENSIONS SCALED FROM FOR\'S PDF)', [26, 150, 190, 300, CW - 666], NK)
assert y1_ < DY1, ('ID-245 left overflows', y1_)
CB = [('ITEM', 'STANDARD FOR THIS HOUSE', 'WHERE'),
 ('Fronts', 'WD-1 RIFT WHITE OAK, 3/4" FLUSH SLAB, VERTICAL GRAIN SEQUENCE-MATCHED THROUGH EACH STACK; PL-1 MATTE LACQUER UPPERS; 1/8" REVEALS', 'ALL VIEWS'),
 ('Boxes', '3/4" PREFINISHED PLYWOOD, FRAMELESS, 1/2" BACKS, LEVELERS; SINK BASES WITH A LINER AND LEAK TRAY', 'ALL'),
 ('Drawers', 'FULL EXTENSION, SOFT CLOSE (BLUM LEGRABOX OR EQUAL), 70 KG RUNNERS ON POT AND DISH DRAWERS; NO DRAWER OVER 36" WIDE', 'ALL STACKS'),
 ('Handles', 'GOLA CHANNEL MT-1 ON BASES; FULL-HEIGHT EDGE CHANNEL ON TALL DOORS; TIP-ON BLUMOTION ON HINGED UPPER DOORS; THE 36" TOP ROW IS HINGED, REACHED FROM A STEP (A 36" LIFT-UP IS PAST THE HARDWARE LIMIT)', 'ALL'),
 ('Heights and lines', 'COUNTER 36"; TABLE 30"; UPPERS 18" OVER THE COUNTER, 42" ROW + 36" ROW, 1" SCRIBE AT THE CEILING; ONE 8\'-0" LINE THROUGH UPPERS, COLUMNS, PANTRY, TOWERS AND WINDOW HEADS', 'ID-241, ID-243'),
 ('Doors', 'SINGLE DOORS TO 25-1/2" WIDE, PAIRS OVER; HINGE SIDE SHOWN BY THE CHEVRON (POINT AT THE HINGE); PAIRS AND COLUMNS OPEN FROM THE MIDDLE; DOORS BESIDE TALL UNITS HINGE AWAY FROM THEM', 'ALL'),
 ('Fillers', 'ONE 3" FILLER PER BLIND CORNER, 1" ON THE OTHER RUN; 1" SCRIBE WHERE A RUN MEETS A WALL; 1-1/2" WHERE A DOOR MUST OPEN PAST 90; 1-1/2" END PANEL ON EXPOSED COLUMNS', 'ALL'),
 ('Depths', 'DRAWN ON FOR\'S LINES (25" TO 27-1/2", SCALED). SHOP DRAWINGS SET EVERY PERIMETER COUNTER AT 25-3/4"; THAT ONLY WIDENS THE AISLES, SO THE NUMBERS HERE ARE THE TIGHT CASE', 'ALL'),
 ('Toe kick', '4" HIGH, 3" DEEP, WD-1; LED (L5) AT THE ISLAND', 'ALL BASES'),
 ('Point of use', 'PULL-OUTS EACH SIDE OF THE RANGE (UTENSILS, OILS AND SPICES); POTS IN THE DRAWERS BESIDE THEM; EVERYDAY DISHES AND GLASSES IN THE UPPERS BEHIND THE ISLAND DW; SERVING PIECES ON THE ISLAND BACK FACE BY THE TABLE; TOWEL PULL-OUT; CUPS DRAWER UNDER THE COFFEE; TRASH AT BOTH SINKS', 'ID-241, 242, 243'),
 ('Appliances', 'PANEL READY WITH 1/8" REVEALS (MICROWAVE DRAWER STAINLESS); COLUMN PAIR OPENS FROM THE MIDDLE; FRIDGE 90 DEGREE STOP; CIRCUITS IN THE A-SCHEDULE', 'A1 TO A15'),
 ('Stone', 'ONE ST-1 SLAB FAMILY; 1-1/4" PERIMETER, 2" MITERED ISLAND AND TABLE; 1/8" EASED EDGES; SEAMS ON THE SINK CL AND THE MULLION; BOOK-MATCH THE HOOD AND THE BAR BACK', 'ALL'),
 ('Power', 'PLUG MOLD UNDER UPPERS; COLOR-MATCHED HORIZONTAL OUTLETS IN STONE WHERE THERE ARE NO UPPERS; LISTED POP-UPS IN THE ISLAND; DEDICATED CIRCUITS PER A-SCHEDULE', 'ELEVATIONS'),
 ('Water', 'FILTERED COLD AT THE ISLAND FAUCET; ICE MAKER AND COFFEE LINES WITH SHUT-OFFS; WATER SENSORS UNDER SINKS AND DWS', 'A2, A7, A11'),
 ('Lighting', 'LAYERED, 2700K CRI 95, DIMMED ON KEYPADS (ID-244)', 'ID-244'),
 ('Shop drawings', 'MILLWORKER FIELD-MEASURES AFTER DRYWALL; APPLIANCE SPECS IN HAND BEFORE SHOP DRAWINGS; SAMPLES OF OAK, LACQUER AND STONE APPROVED TOGETHER', 'BEFORE FABRICATION')]
y2_ = btable(DX0 + CW + 30, DY0 + 24, 'CABINET AND KITCHEN STANDARD', [90, 420, CW - 510], CB)
OPEN_ = ['OPEN FOR THE OWNER: FRIDGE LANDING 49" ACROSS (NKBA 16, 1" OVER); ISLAND POP-UPS VS. NKBA 30; PENDANT SELECTIONS (L2, L3); STONE SELECTION AND SLAB SIZE.',
         'OPEN FOR FOR: CEILING 11\'-0"; WINDOW HEAD AT 8\'-0"; HOOD DUCT ROUTE AND MAKE-UP AIR; POCKET FRAME LENGTH; PENDANT BLOCKING; ALL SCALED DIMENSIONS.',
         'NEXT, WITH THE MILLWORKER: NUMBERED CABINET PLAN AND SHOP DRAWINGS FROM FIELD DIMENSIONS; THE DETAILS ON ID-246 SET THE INTENT.']
y2_ += 6
for n in OPEN_:
    for ln in wrap(n, CW, 8.6): sh.text(DX0 + CW + 30, y2_, ln, 8.6, INK, raw=True); y2_ += 12.0
assert y2_ < DY1, ('ID-245 right overflows', y2_)


# ---- ID-246: details (design intent for the millworker and the engineer)
sh = S(doc); sh.frame2(['KITCHEN', 'CABINET AND HOOD DETAILS'], 'ID-246', 'AS NOTED')
_cw = 470
CELLS6 = [(DX0, DY0, DX0 + _cw, DY1), (DX0 + _cw, DY0, DX0 + 2 * _cw, DY1),
          (DX0 + 2 * _cw, DY0, DX1, DY0 + 600), (DX0 + 2 * _cw, DY0 + 600, DX1, DY1)]
class Sec:
    """A section drawn straight on the sheet: x, y in inches, y up, origin at (ox, oy) points, k points per inch."""
    def __init__(s_, ox, oy, k, cell): s_.ox, s_.oy, s_.k, s_.cell = ox, oy, k, cell
    def P(s_, x, y): return fitz.Point(s_.ox + x * s_.k, s_.oy - y * s_.k)
    def R(s_, x0, y0, x1, y1, w=0.6, fill=None, dash=None, col=INK):
        sh.p.draw_rect(fitz.Rect(s_.P(min(x0, x1), max(y0, y1)), s_.P(max(x0, x1), min(y0, y1))), color=col, fill=fill, width=w, dashes=dash)
    def L(s_, pts, w=0.6, dash=None, col=INK, close=False):
        sh.p.draw_polyline([s_.P(*p) for p in pts], color=col, width=w, dashes=dash, closePath=close)
    def note(s_, x, y, tx, ty, text, wid=190):
        a = s_.P(x, y); b = s_.P(tx, ty)
        sh.p.draw_line(a, b, color=INK, width=0.4); sh.p.draw_circle(a, 1.0, color=INK, fill=INK)
        lines = wrap(text, wid, 7.0)
        for n_, ln in enumerate(lines): sh.text(b.x + 3, b.y + 2.5 + n_ * 9.0, ln, 7.0, INK, raw=True)
        assert b.x + 3 + wid < s_.cell[2] and s_.cell[1] + 24 < b.y and b.y + 9 * len(lines) < s_.cell[3], ('detail note outside its cell', text)
    def dimv(s_, x, ys):
        for y in ys: sh.p.draw_line(s_.P(x, y) + (-3, 0), s_.P(x, y) + (3, 0), color=INK, width=0.5)
        sh.p.draw_line(s_.P(x, ys[0]), s_.P(x, ys[-1]), color=INK, width=0.4)
        for a_, b_ in zip(ys, ys[1:]):
            m = s_.P(x, (a_ + b_) / 2); sh.text(m.x - 4, m.y + 2.5, ftin(b_ - a_), 7.0, INK, align='r', raw=True)
    def dimh(s_, y, xs):
        for x in xs: sh.p.draw_line(s_.P(x, y) + (0, -3), s_.P(x, y) + (0, 3), color=INK, width=0.5)
        sh.p.draw_line(s_.P(xs[0], y), s_.P(xs[-1], y), color=INK, width=0.4)
        for a_, b_ in zip(xs, xs[1:]):
            m = s_.P((a_ + b_) / 2, y); sh.text(m.x, m.y + 10, ftin(b_ - a_), 7.0, INK, align='c', raw=True)
WALLF, OAK, ALU, STN, STL = (0.80, 0.80, 0.80), (0.93, 0.89, 0.82), (0.78, 0.78, 0.78), (0.97, 0.97, 0.97), (0.45, 0.45, 0.45)
def hatch(sec, x0, y0, x1, y1, step=3.0):
    sec.R(x0, y0, x1, y1, 0.6, WALLF)
    for k_ in range(int((y1 - y0) // step)): sec.L([(x0, y0 + k_ * step), (x1, min(y1, y0 + k_ * step + (x1 - x0)))], 0.3, col=(0.55, 0.55, 0.55))

# 1: typical wall section, base and uppers, 3/4" = 1'-0"
c = CELLS6[0]; E.title_bar(sh.p, sh.font, 'cg', c, '1', 'TYPICAL SECTION: BASE, SPLASH, UPPERS', '3/4" = 1\'-0"')
s1 = Sec(c[0] + 105, (c[1] + c[3]) / 2 + H * 4.5 / 2 + 10, 4.5, c)
hatch(s1, -6, -2, 0, H + 2); s1.L([(-6, 0), (30, 0)], 1.2); s1.L([(-6, H), (30, H)], 0.9)
s1.R(0.5, TOE, 24.0, BT, 0.6); s1.R(20.25, 0, 21.0, TOE, 0.6, OAK)
for a_, b_ in [(TOE, 13.0), (14.25, 24.5), (25.75, BT - 1.25)]: s1.R(24.0, a_, 24.75, b_, 0.6, OAK)
for y_ in (13.0, 24.5): s1.R(22.75, y_, 24.0, y_ + 1.25, 0.4, ALU)
s1.R(22.75, BT - 1.25, 24.0, BT, 0.4, ALU)
s1.R(0, BT, 25.75, CT, 0.9, STN); s1.R(0, CT, 0.75, UB, 0.6, STN)
s1.R(0.5, UB + 1.5, 12.25, H - 1.0, 0.6); s1.R(12.25, UB, 13.0, US, 0.6, (1, 1, 1)); s1.R(12.25, US + 0.125, 13.0, H - 1.0, 0.6, (1, 1, 1))
s1.R(0, H - 1.0, 13.0, H, 0.5, (0.9, 0.9, 0.9))
for y_ in (66.0, 80.0, 108.0, 120.0): s1.L([(1.0, y_), (12.0, y_)], 0.4, dash='[2 1.5] 0')
s1.R(9.0, UB + 0.75, 11.0, UB + 1.5, 0.4, ALU); s1.R(1.5, UB + 0.75, 4.0, UB + 1.5, 0.4, ALU)
s1.R(24.0, H - 1.5, 26.0, H, 0.6, (1, 1, 1)); s1.L([(25.0, H - 1.5), (21.5, CT + 1)], 0.4, dash='[3 2] 0'); s1.L([(25.0, H - 1.5), (28.5, CT + 1)], 0.4, dash='[3 2] 0')
TX = 31
s1.note(6.0, H - 0.5, TX, H + 3, '1" SCRIBE TO THE CEILING, NO DUST GAP')
s1.note(25.0, H - 1.5, TX, H - 10, 'L1 DOWNLIGHT ABOUT 12" IN FRONT OF THE UPPERS, 25 DEG, AIMED AT THE COUNTER')
s1.note(12.6, 114.0, TX, 112, 'PL-1 36" HINGED DOORS, TIP-ON BLUMOTION, SEASONAL STORAGE FROM A STEP')
s1.note(12.6, 75.0, TX, 76, 'PL-1 42" DOORS, PUSH LATCH, 3 SHELVES IN REACH')
s1.note(10.0, UB + 1.1, TX, 60, 'LED TAPE (L4) AND PLUG MOLD IN THE LIGHT CHANNEL, HIDDEN BY THE DOOR')
s1.note(0.4, 45.0, TX, 48, 'ST-1 SPLASH TO THE UPPERS')
s1.note(25.75, 35.4, TX, 41, 'ST-1 1-1/4" TOP, 1" OVERHANG, 1/8" EASED EDGE')
s1.note(23.4, BT - 0.6, TX, 33, 'GOLA CHANNEL MT-1: L AT THE TOP, C BETWEEN DRAWERS')
s1.note(12.0, 20.0, TX, 25, '3/4" PLYWOOD BOX, FULL-EXTENSION SOFT-CLOSE DRAWERS')
s1.note(24.4, 8.0, TX, 17, '3/4" WD-1 FRONTS, 1/8" REVEALS, VERTICAL GRAIN SEQUENCE-MATCHED')
s1.note(20.6, 2.0, TX, 7, 'TOE 4" x 3", WD-1')
s1.dimv(-12, [0, TOE, BT, CT, UB, US, H]); s1.dimh(-3, [0, 24.0, 25.75])

# 2: hood section, 3/4" = 1'-0"
c = CELLS6[1]; E.title_bar(sh.p, sh.font, 'cg', c, '2', 'SECTION: STONE-CLAD HOOD AT THE RANGE', '3/4" = 1\'-0"')
s3 = Sec(c[0] + 105, (c[1] + c[3]) / 2 + H * 4.5 / 2 + 10, 4.5, c)
hatch(s3, -6, -2, 0, H + 2); s3.L([(-6, 0), (30, 0)], 1.2); s3.L([(-6, H), (30, H)], 0.9)
s3.R(0, 0, 25.0, CT, 0.6); s3.R(0, CT - 1.0, 25.0, CT, 0.6, (0.85, 0.85, 0.85))
s3.R(0, CT, 0.75, HOOD_B, 0.6, STN)
s3.R(0.75, HOOD_B, 22.5, H, 0.4, dash='[2 1.5] 0')
s3.R(22.5, HOOD_B, 24.0, H, 0.6, STN); s3.R(0.75, HOOD_B, 24.0, HOOD_B + 0.75, 0.6, STN)
s3.R(3.0, HOOD_B + 0.75, 21.0, HOOD_B + 7.0, 0.6, ALU); s3.R(8.0, HOOD_B + 7.0, 16.0, HOOD_B + 14.0, 0.6, (0.7, 0.7, 0.7))
s3.L([(9.0, HOOD_B + 14.0), (9.0, H - 14.0), (0.0, H - 14.0)], 0.6); s3.L([(15.0, HOOD_B + 14.0), (15.0, H - 8.0), (0.0, H - 8.0)], 0.6)
s3.R(-6, H - 14.0, 0, H - 8.0, 0.6, (1, 1, 1))
s3.R(23.25, 96.0, 24.4, 118.0, 0.6, (1, 1, 1), dash='[2 1] 0')
s3.note(24.0, 110.0, TX, 126, 'REMOVABLE ST-1 ACCESS PANEL ON A CLEAT (BLOWER AND DAMPER)')
s3.note(4.0, H - 11.0, TX, 116, '10" DUCT OUT THE WEST WALL WITH A BACKDRAFT DAMPER: VERIFY THE ROUTE; MAKE-UP AIR OVER 400 CFM')
s3.note(23.2, 85.0, TX, 102, 'ST-1 3/4" ON 1/2" CEMENT BOARD ON METAL STUDS, MITERED CORNERS')
s3.note(-0.5, 92.0, TX, 93, 'BLOCKING IN THE WALL FOR THE HOOD FRAME')
s3.note(12.0, HOOD_B + 10.0, TX, 82, 'BLOWER, CFM PER THE RANGE MFR')
s3.note(12.0, HOOD_B + 3.5, TX, 72, 'LINER 36" (MATCH THE RANGE), BAFFLE FILTERS, LIGHTS (L7)')
s3.note(12.0, CT - 0.5, TX, 40, '36" INDUCTION RANGE (A3)')
s3.dimv(-12, [0, CT, HOOD_B, H]); s3.dimh(-3, [0, 24.0])

# 3: island end and table, 1" = 1'-0"
c = CELLS6[2]; E.title_bar(sh.p, sh.font, 'cg', c, '3', 'SECTION: ISLAND END AND TABLE (LOOKING EAST)', '1" = 1\'-0"')
s2 = Sec(c[0] + 175, c[3] - 150, 6.0, c)
for yy in range(-6, 0, 2): s2.L([(-18, yy), (46, yy)], 0.3, col=(0.6, 0.6, 0.6))
s2.L([(-18, 0), (46, 0)], 1.2)
s2.R(-18, TOE, -2.0, CT - IT, 0.6); s2.R(-17.5, 0, -2.75, TOE, 0.6, OAK)
s2.R(-2.0, 0, 0, CT, 0.9, STN); s2.R(-18, CT - IT, 0, CT, 0.9, STN); s2.L([(-2.0, CT - IT), (0, CT)], 0.4)
s2.R(0.25, TBL_H - IT, 44, TBL_H, 0.9, STN); s2.R(1.0, TBL_H - IT - 1.5, 44, TBL_H - IT, 0.6, STL)
LG = 32.0
s2.R(LG - 0.75, 0.5, LG + 0.75, TBL_H - IT - 1.5, 0.6, (0.6, 0.6, 0.6)); s2.R(LG - 4.5, 0, LG + 4.5, 0.5, 0.6, (0.6, 0.6, 0.6))
for bx in (LG - 3.5, LG + 3.5): s2.L([(bx, 0.5), (bx, -4.5)], 0.6, dash='[2 1] 0')
s2.L([(44, TBL_H + 2), (45, TBL_H - 0.5), (43.5, TBL_H - 2.5), (44.5, TBL_H - 5)], 0.5)
T2 = 45
s2.note(0.12, CT - 3, T2, 44, '1/4" REVEAL: THE TABLE STANDS ON ITS OWN, NOT TIED TO THE ISLAND', 170)
s2.note(-9.0, CT - 1.0, T2, 38.5, 'ISLAND: ST-1 2" MITERED TOP AND 2" WATERFALL', 170)
s2.note(20.0, TBL_H - 1.0, T2, 33, 'ST-1 TABLE TOP, 2" MITERED EDGE, BONDED TO THE SUBFRAME', 170)
s2.note(14.0, TBL_H - IT - 0.8, T2, 27.5, 'STEEL SUBFRAME, 2" x 1-1/2" TUBE, PERIMETER AND CROSS MEMBERS, CANTILEVERS 32" PAST EACH LEG: ENGINEER TO SIZE', 170)
s2.note(LG + 0.75, 14.0, T2, 18, 'MT-1 BRONZE PLATE LEG 1-1/2" x 36", WELDED TO THE SUBFRAME, 2\'-8" IN FROM EACH END (BETWEEN SEATS)', 170)
s2.note(LG + 3.5, -3.0, T2, 8, 'BASE PLATE ANCHORED THROUGH THE FLOOR FINISH TO THE SLAB: VERIFY', 170)
s2.dimv(-22, [0, TOE, CT - IT, CT]); s2.dimv(8, [0, TBL_H - IT - 1.5, TBL_H - IT, TBL_H]); s2.dimh(-8, [0, LG])

# 4: pull channel and light channel, 3" = 1'-0"
c = CELLS6[3]; E.title_bar(sh.p, sh.font, 'cg', c, '4', 'DETAILS: TOP PULL CHANNEL, UPPER LIGHT CHANNEL', '3" = 1\'-0"')
k4 = 18.0
s4 = Sec(c[0] + 30 - 14 * k4, c[1] + 60 + 10 * k4 + 26 * k4, k4, c)
s4.R(14, BT, 26, CT, 0.9, STN); s4.R(14, 26.0, 24.0, BT, 0.6)
s4.R(22.75, BT - 1.25, 24.0, BT, 0.5, ALU); s4.L([(22.75, BT), (22.75, BT - 1.25), (24.0, BT - 1.25)], 0.9)
s4.R(24.0, 26.0, 24.75, BT - 1.25 - 0.125, 0.6, OAK); s4.R(18.0, 27.0, 23.5, 32.5, 0.4, dash='[2 1.5] 0')
s4.note(25.6, CT - 0.6, 27, CT + 0.5, 'ST-1 1-1/4", 1" PAST THE FRONT')
s4.note(23.0, BT - 0.9, 27, BT - 1.5, 'MT-1 L CHANNEL: FINGERS PULL THE FRONT\'S TOP EDGE')
s4.note(24.4, 29.0, 27, 29.0, 'DRAWER FRONT 3/4" WD-1, TOP 1/8" UNDER THE CHANNEL')
s5 = Sec(c[0] + 30 + 1 * k4, c[3] - 40 + (UB - 3.0) * k4, k4, c)
s5.R(0, UB + 1.5, 12.25, UB + 6.0, 0.6); s5.R(12.25, UB, 13.0, UB + 6.0, 0.6, (1, 1, 1)); s5.R(-1.0, UB - 3.0, 0, UB + 6.0, 0.6, STN)
s5.R(9.0, UB + 0.75, 11.0, UB + 1.5, 0.5, ALU); s5.L([(10.0, UB + 0.75), (2.0, UB - 3.0)], 0.4, dash='[2 1] 0'); s5.R(1.0, UB + 0.75, 3.5, UB + 1.5, 0.5, ALU)
s5.note(12.6, UB + 4.0, 15, UB + 6.0, 'PL-1 DOOR DROPS 1-1/2" BELOW THE BOX TO HIDE BOTH')
s5.note(2.2, UB + 1.1, 15, UB + 3.0, 'PLUG MOLD, 20A GFCI, COLOR-MATCHED')
s5.note(10.0, UB + 0.9, 15, UB + 0.2, 'LED TAPE (L4) IN A DIFFUSED PROFILE, AIMED AT THE SPLASH')

fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF), len(doc))
