"""2191 SW 23rd St (HD103): pool court study on FOR Architecture's first floor, presentation 12.11.26 (owner 12.13.26: "okay with
making it larger, but people can navigate around the pool without falling in, plenty of room around the summer kitchen, plenty of
room for furniture").
    python3 hd103/pool_1213.py FOR_P3.png OUTDIR   ->  pc_for.png, pc_1.png, pc_2.png
FOR_P3.png is page 3 at 400 dpi, 36.98 px/ft, origin at the southwest lot corner.

FOR, as scanned: court clear 29'-8" (x 36.78 living room glass to 66.47 guest wing) by 22'-8" (y 44.24 foyer wall to FOR's 7'-6"
line at 67.0); deck carried 2'-6" past the wings to y 69.5 (5'-0" off the north line). Pool coping x 47.60 to 55.62, y 49.95 to 66.9
(6" coping): water 7'-0" x 16'-0". Counters 2'-0" deep (front y 46.27): grill x 36.78 to 44.70, sink x 58.30 to 66.47.
Foyer doors x 48.45 to 54.60, bifolds swinging out. Walls solid from y 44.24 to 49.6 on both sides of the court; sliders above.

Rules used: 3'-0" clear along glass (a route); 4'-0" clear between the pool coping and any route, chair or counter work zone;
4'-0" in front of a counter; a dining set for 6 is a 3'-6" x 7'-0" table in a 7'-6" x 11'-0" seated zone."""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
from idd_revise import Plan, BLACK, THIN, FURN, WHITE

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
K, OX, OY = 36.98, 1459, 3474
RED = (200, 30, 45); GREY = (55, 55, 55); WATER = (200, 228, 245); DASH = (110, 110, 110)
CW, CE, CS, CF = 36.78, 66.47, 44.24, 46.27     # court west and east faces, foyer wall, counter fronts
SB, DN = 67.0, 69.5                                # FOR's 7'-6" line, deck edge
COP_S = 49.95                                      # FOR's south coping: 5'-9" landing at the foyer doors
DOORS = (48.45, 54.60)

def ft(v):
    i = round(v * 12); return '%d\'-%d"' % (i // 12, i % 12)

def base(note=True):
    p = Plan(SRC, K, OX, OY); p.label_px = 17
    p.white(CW + 0.06, CF + 0.06, CE - 0.06, DN - 0.05)                         # court floor: FOR's pool, chaises
    p.line([(CW, 48.2), (CE, 48.2)], 1, DASH, dash=(14, 9))                    # FOR's dashed line (floor above), redrawn
    p.line([(CW, SB), (CE, SB)], 2, DASH, dash=(18, 10))                       # FOR's 7'-6" line, redrawn
    if note:
        p.copy(CW + 0.06, 65.0, 41.6, 66.85, CW + 0.06, 65.0)                  # FOR's outdoor shower and its note
    else:
        p.copy(CW + 0.06, 64.95, 37.75, 65.75, CW + 0.06, 64.95)               # the shower only; note moved to the deck
        p.label(38.95, 65.7, 'OUTDOOR\nSHOWER', 13)
    return p

def pool(p, x0, x1, y0=COP_S, y1=SB - 0.05, label=True):
    p.rect(x0, y0, x1, y1, 2, BLACK, fill=WHITE)
    p.rect(x0 + 0.5, y0 + 0.5, x1 - 0.5, y1 - 0.5, 2, BLACK, fill=WATER)
    if label:
        p.label((x0 + x1) / 2, (y0 + y1) / 2, 'POOL\n%s x %s' % (ft(x1 - x0 - 1), ft(y1 - y0 - 1)), 19, bold=True)

def chaise(p, x0, y0, along='N', color=FURN):
    """2'-6" x 6'-6" chaise; along = direction the head points."""
    if along in 'NS':
        x1, y1 = x0 + 2.5, y0 + 6.5
        p.rrect(x0, y0, x1, y1, 0.4, 2, color, fill=WHITE)
        yb = y1 - 2.2 if along == 'N' else y0 + 2.2
        p.line([(x0 + 0.15, yb), (x1 - 0.15, yb)], 1, color)
    else:
        x1, y1 = x0 + 6.5, y0 + 2.5
        p.rrect(x0, y0, x1, y1, 0.4, 2, color, fill=WHITE)
        xb = x1 - 2.2 if along == 'E' else x0 + 2.2
        p.line([(xb, y0 + 0.15), (xb, y1 - 0.15)], 1, color)

def dining(p, x0, y0, color=FURN, dash=None):
    """Dining for 6, table running north-south: seated zone 7'-6" x 11'-0" with its lower-left corner at (x0, y0)."""
    tx0, ty0 = x0 + 2.0, y0 + 2.0; tx1, ty1 = tx0 + 3.5, ty0 + 7.0
    if dash:
        p.rect(x0, y0, x0 + 7.5, y0 + 11.0, 2, color, dash=dash)
    p.rect(tx0, ty0, tx1, ty1, 2, color, fill=WHITE)
    for yc in (ty0 + 1.75, ty0 + 5.25):
        p.rrect(tx0 - 1.6, yc - 0.75, tx0 - 0.1, yc + 0.75, 0.25, 1, color, fill=WHITE)
        p.rrect(tx1 + 0.1, yc - 0.75, tx1 + 1.6, yc + 0.75, 0.25, 1, color, fill=WHITE)
    xc = (tx0 + tx1) / 2
    p.rrect(xc - 0.75, ty0 - 1.6, xc + 0.75, ty0 - 0.1, 0.25, 1, color, fill=WHITE)
    p.rrect(xc - 0.75, ty1 + 0.1, xc + 0.75, ty1 + 1.6, 0.25, 1, color, fill=WHITE)

def dim_h(p, x0, x1, y, txt=None, color=GREY):
    p.line([(x0, y), (x1, y)], 2, color)
    for x in (x0, x1): p.line([(x, y - 0.3), (x, y + 0.3)], 2, color)
    p.label((x0 + x1) / 2, y + 0.55, txt or ft(x1 - x0), 16, color=color, bg=True)

def dim_v(p, x, y0, y1, txt=None, color=GREY):
    p.line([(x, y0), (x, y1)], 2, color)
    for y in (y0, y1): p.line([(x - 0.3, y), (x + 0.3, y)], 2, color)
    p.label(x + 0.15, (y0 + y1) / 2, txt or ft(y1 - y0), 16, color=color, bg=True, rotate=90)

# ---------------------------------------------------------------- FOR as drawn, tested with a dining set for 6
def for_test():
    p = Plan(SRC, K, OX, OY); p.label_px = 17
    dining(p, CW + 3.0, 51.0, color=RED, dash=(14, 9))                        # 3'-0" off the living room glass
    dim_h(p, CW + 3.0 + 7.1, 47.60, 58.25 + 1.0, color=RED)
    p.label(CW + 6.75, 62.7, 'DINING FOR 6', 16, color=RED, bg=True)
    dim_h(p, CW, 47.60, 49.0); dim_h(p, 55.62, CE, 49.0)
    dim_v(p, 51.0, CS, COP_S, color=GREY)
    p.save(os.path.join(OUT, 'pc_for.png')); return p

# ---------------------------------------------------------------- 1: pool 10' wide on FOR's axis, chaises both sides, no dining
def scheme_1():
    p = base()
    c = (DOORS[0] + DOORS[1]) / 2; P = (c - 5.5, c + 5.5)
    pool(p, *P)
    for x in (CW + 3.0, CW + 5.6): chaise(p, x, 55.0, 'N')
    for x in (P[1] + 0.75, P[1] + 3.35): chaise(p, x, 55.0, 'N')
    dim_h(p, CW, CW + 3.0, 63.4); dim_h(p, P[1] + 5.85, CE, 63.4)
    dim_h(p, CW, P[0], 52.0); dim_h(p, P[1], CE, 52.0)
    dim_v(p, c - 2.2, CS, COP_S)
    dim_v(p, 40.7, CF, CF + 4.0)
    p.save(os.path.join(OUT, 'pc_1.png')); return p

# ---------------------------------------------------------------- 2: pool 10' wide on the guest side, dining and chaises off the living room
def scheme_2():
    p = base(note=False)
    p.white(58.26, CS + 0.05, CE - 0.06, CF + 0.1)                             # FOR's sink counter comes out
    p.rect(CW + 0.02, CF, CW + 2.0, 49.3, 2, BLACK, fill=WHITE)                # summer kitchen return on the solid wall
    p.label(CW + 1.0, 47.8, 'SINK', 14, rotate=90)
    P = (CE - 4.0 - 11.0, CE - 4.0)                                            # 4'-0" walk along the guest wing glass
    pool(p, *P)
    dining(p, CW + 3.0, 51.0)
    chaise(p, CW + 3.8, 61.9, 'W'); chaise(p, CW + 3.8, 64.6, 'W')              # heads to the living room, facing the pool
    dim_h(p, CW, CW + 3.4, 56.2); dim_h(p, CW + 3.0 + 7.1, P[0], 56.2)
    dim_h(p, P[1], CE, 56.2)
    dim_v(p, 41.2, CF, CF + 4.0)
    dim_v(p, (DOORS[0] + P[0]) / 2 + 0.6, CS, COP_S)
    p.label(CW + 6.75, 50.4, 'DINING FOR 6', 15, bg=True)
    p.save(os.path.join(OUT, 'pc_2.png')); return p

# ---------------------------------------------------------------- 3: symmetric, 9' pool on FOR's axis, chaises facing the pool
def scheme_3():
    p = base()
    c = (DOORS[0] + DOORS[1]) / 2; P = (c - 5.0, c + 5.0)                       # 9'-0" water, 6" coping
    pool(p, *P)
    for y in (54.6, 58.6):                                                     # two each side, heads to the glass, feet 3" off the coping
        chaise(p, P[0] - 0.25 - 6.5, y, 'W'); chaise(p, P[1] + 0.25, y, 'E')
    for x in (P[0] - 6.75 + 0.8, P[1] + 6.75 - 0.8):                           # side tables between the heads, clear of the walks
        p.ellipse(x - 0.6, 57.25, x + 0.6, 58.45, 1, FURN, fill=WHITE)
    dim_h(p, CW, P[0] - 6.75, 63.4); dim_h(p, P[1] + 6.75, CE, 63.4)
    dim_h(p, CW, P[0], 52.2); dim_h(p, P[1], CE, 52.2)
    dim_v(p, c - 2.2, CS, COP_S)
    dim_v(p, 40.7, CF, CF + 4.0); dim_v(p, 62.4, CF, CF + 4.0)
    p.save(os.path.join(OUT, 'pc_3.png')); return p

# ---------------------------------------------------------------- owner 12.13.26: 8' pool; grill and sink together; dining near the grill?
P8 = ((DOORS[0] + DOORS[1]) / 2 - 4.5, (DOORS[0] + DOORS[1]) / 2 + 4.5)      # 8'-0" water on FOR's axis, 6" coping
LR_IN = 36.10                                                                   # living room east wall, room face (8" wall)

def kitchen_l(p):
    """FOR's grill counter on the foyer wall plus a 3'-0" sink return on the solid part of the living room wall (y 44.24 to 49.6)."""
    p.rect(CW + 0.02, CF, CW + 2.0, 49.3, 2, BLACK, fill=WHITE)
    p.rrect(CW + 0.4, 47.05, CW + 1.6, 48.55, 0.2, 1, THIN, fill=WHITE)         # sink bowl
    p.ellipse(CW + 0.92, 47.72, CW + 1.08, 47.88, 1, THIN)
    p.label(CW + 2.45, 47.8, 'SINK', 13, rotate=90)
    p.label(40.9, 46.75, 'GRILL', 13)

def bar(p):
    """FOR's east counter kept for the symmetry, as a dry bar with a beverage fridge; its sink comes out."""
    p.white(58.38, CS + 0.07, CE - 0.08, CF - 0.07)
    p.label(62.4, 45.25, 'BAR, BEVERAGE FRIDGE', 13)

def chaises8(p, ys):
    for y in ys:
        chaise(p, P8[0] - 0.75 - 6.5, y, 'W'); chaise(p, P8[1] + 0.75, y, 'E')
    yt = (ys[0] + 2.5 + ys[1]) / 2
    for x in (P8[0] - 0.75 - 6.5 + 0.8, P8[1] + 0.75 + 6.5 - 0.8):
        p.ellipse(x - 0.6, yt - 0.6, x + 0.6, yt + 0.6, 1, FURN, fill=WHITE)

def scheme_k1():
    """8' pool, L summer kitchen in the southwest corner, living room glass as FOR drew it."""
    p = base()
    pool(p, *P8); kitchen_l(p); bar(p)
    chaises8(p, (54.6, 58.6))
    dim_h(p, CW, P8[0] - 7.25, 63.4); dim_h(p, P8[1] + 7.25, CE, 63.4)
    dim_h(p, CW, P8[0], 52.4); dim_h(p, P8[1], CE, 52.4)
    dim_v(p, 43.2, CF, CF + 4.0); dim_v(p, 46.0, CS, COP_S)
    dim_v(p, 35.2, 49.6, 63.6, color=RED)                                        # living room glass, kept
    p.save(os.path.join(OUT, 'pk_1.png')); return p

BQ = (50.4, 58.0)                                                               # banquette along the living room wall

def scheme_k2():
    """8' pool, the same L, and a banquette table for 6 on 8'-5" of living room wall that was glass."""
    p = base()
    pool(p, *P8); kitchen_l(p); bar(p)
    p.white(35.85, 49.62, 36.88, BQ[1])                                          # FOR's sliders, south 8'-5"
    p.copy(36.02, 45.0, 36.86, 49.4, 36.02, 49.62); p.copy(36.02, 45.0, 36.86, 45.0 + BQ[1] - 54.02, 36.02, 54.02)
    p.line([(35.91, BQ[1]), (CW, BQ[1])], 2, BLACK)
    p.rect(CW + 0.02, BQ[0], CW + 1.5, BQ[1], 2, FURN, fill=WHITE)                # built-in bench, 1'-6" deep
    tx0, tx1, ty0, ty1 = CW + 1.62, CW + 4.62, BQ[0] + 0.3, BQ[0] + 7.3            # table 3'-0" x 7'-0"
    p.rect(tx0, ty0, tx1, ty1, 2, FURN, fill=WHITE)
    for yc in (ty0 + 1.17, ty0 + 3.5, ty0 + 5.83):
        p.rrect(tx1 + 0.1, yc - 0.75, tx1 + 1.6, yc + 0.75, 0.25, 1, FURN, fill=WHITE)
    p.label(CW + 0.75, (BQ[0] + BQ[1]) / 2, 'BENCH', 13, rotate=90)
    chaises8(p, (59.0, 63.0))
    dim_h(p, tx1 + 1.6, P8[0], 54.0); dim_h(p, P8[1], CE, 54.0)
    dim_h(p, CW, P8[0] - 7.25, 62.25); dim_h(p, P8[1] + 7.25, CE, 62.25)
    dim_v(p, 43.2, CF, CF + 4.0); dim_v(p, 46.0, CS, COP_S)
    dim_v(p, 35.2, BQ[1], 63.6, color=RED)                                        # living room glass left
    p.save(os.path.join(OUT, 'pk_2.png')); return p

def scheme_k3():
    """C: B mirrored to the guest wing. Grill on a 3'-0" return on the guest wing's solid wall, FOR's sink counter kept, table for 6 on
    8'-5" of new guest wing wall; FOR's grill counter becomes the dry bar; the living room keeps its 14'-0" of glass."""
    p = base()
    pool(p, *P8)
    p.white(CW + 0.08, CS + 0.07, 44.62, CF - 0.07)                               # FOR's grill counter, now the bar
    p.label(40.75, 45.25, 'BAR, BEVERAGE FRIDGE', 13)
    p.rect(CE - 2.0, CF, CE - 0.02, 49.3, 2, BLACK, fill=WHITE)                    # grill return on the guest wing's solid wall
    p.rect(CE - 1.65, 46.85, CE - 0.35, 48.75, 1, THIN, fill=WHITE)
    for yy in (47.3, 47.8, 48.3): p.line([(CE - 1.5, yy), (CE - 0.5, yy)], 1, THIN)
    p.label(CE - 2.7, 47.8, 'GRILL', 13, rotate=90)
    p.label(62.4, 46.75, 'SINK', 13)
    p.white(66.40, 49.62, 67.25, BQ[1])                                           # guest sliders, south 8'-5"
    p.copy(66.40, 45.0, 67.24, 49.4, 66.40, 49.62); p.copy(66.40, 45.0, 67.24, 45.0 + BQ[1] - 54.02, 66.40, 54.02)
    p.line([(CE, BQ[1]), (67.17, BQ[1])], 2, BLACK)
    p.rect(CE - 1.5, BQ[0], CE - 0.02, BQ[1], 2, FURN, fill=WHITE)                  # built-in bench
    tx1, tx0, ty0, ty1 = CE - 1.62, CE - 4.62, BQ[0] + 0.3, BQ[0] + 7.3
    p.rect(tx0, ty0, tx1, ty1, 2, FURN, fill=WHITE)
    for yc in (ty0 + 1.17, ty0 + 3.5, ty0 + 5.83):
        p.rrect(tx0 - 1.6, yc - 0.75, tx0 - 0.1, yc + 0.75, 0.25, 1, FURN, fill=WHITE)
    p.label(CE - 0.75, (BQ[0] + BQ[1]) / 2, 'BENCH', 13, rotate=90)
    chaises8(p, (59.0, 63.0))
    dim_h(p, P8[1], tx0 - 1.6, 54.0); dim_h(p, CW, P8[0], 54.0)
    dim_h(p, CW, P8[0] - 7.25, 62.25); dim_h(p, P8[1] + 7.25, CE, 62.25)
    dim_v(p, 60.0, CF, CF + 4.0); dim_v(p, 46.0, CS, COP_S)
    dim_v(p, 35.2, 49.6, 63.6, color=RED)                                         # living room glass, kept
    p.save(os.path.join(OUT, 'pk_3.png')); return p

if __name__ == '__main__':
    for_test(); scheme_1(); scheme_2(); scheme_3(); scheme_k1(); scheme_k2(); scheme_k3(); print('saved', OUT)
