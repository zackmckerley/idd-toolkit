"""2191 SW 23rd St (HD103): owner's decisions of 12.13.26 on one set of plans, for the email to FOR.
    python3 hd103/combined_1213.py GM_A3.png FOR_P4.png OUTDIR   ->  cs_f1.png, cs_f1_m.png, cs_f2.png, cs_f2_m.png
GM_A3.png is garage_1213.py's scenario 3 (FOR's page 3 with the garage changes); FOR_P4.png is FOR's page 4 at 400 dpi.
First floor: garage scenario 3 (GM-2); pool court PL-2 A without the bar (grill and sink as an L by the living room, FOR's
guest side counter removed). Second floor: Bedroom 3 option C (SF-3) with pocket doors to the dressing hall and Bath 3, the bed
on the east wall (east window removed, owner 12.13.26: keep the south view open), laundry side by side under a counter;
Bedroom 4's reach-in becomes a walk-in."""
import sys, os
F1, F2, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, '/home/claude/flrwork'); sys.path.insert(0, '/home/claude/flrwork/hd103')
from idd_revise import BLACK, THIN, FURN, WHITE

# ---------------------------------------------------------------- first floor
sys.argv = [sys.argv[0], F1, OUT]
import pool_1213 as PC
p = PC.base()
PC.pool(p, *PC.P8); PC.kitchen_l(p)
p.white(58.24, PC.CS + 0.06, PC.CE - 0.06, PC.CF + 0.08)                         # FOR's guest side counter removed
PC.chaises8(p, (54.6, 58.6))
PC.dim_h(p, PC.CW, PC.P8[0] - 7.25, 63.4); PC.dim_h(p, PC.P8[1] + 7.25, PC.CE, 63.4)
PC.dim_v(p, 43.2, PC.CF, PC.CF + 4.0); PC.dim_v(p, 46.0, PC.CS, PC.COP_S)
p.change(1, (57.2, 15.9, 83.4, 39.4), 'Garage', at=(70.0, 38.0))
p.change(2, (PC.CW, PC.CS, 44.75, 49.35), 'Summer kitchen', at=(41.0, 50.6))
p.change(3, (PC.P8[0] - 1.2, 64.4, PC.P8[0] - 1.2, 64.4), 'Pool', at=(PC.P8[0] - 1.2, 64.4))       # bubble only: a tint turns the water green
p.change(4, (58.24, PC.CS, PC.CE, PC.CF), 'Counter removed', at=(62.4, 47.6))
p.save(os.path.join(OUT, 'cs_f1.png')); p.save_marked(os.path.join(OUT, 'cs_f1_m.png'), bubble_px=26)

# ---------------------------------------------------------------- second floor
sys.argv = [sys.argv[0], F2, OUT]
import options_sf_1212 as O
from revise_sf_1212 import (K, OX, OY, S_IN, E_IN, ROW, COR, W4, WL, LN, LE, BW, DOOR, DEN_D, BR_D, LAU_D)
GREY = (55, 55, 55)
q = O.Plan(F2, K, OX, OY); q.label_px = 18; O.clear(q)

def pocket_h(q, x0, x1, y, px0, px1):
    """Pocket door across a wall running east-west: leaf closed across (x0, x1), pocket (px0, px1) dashed."""
    q.line([(x0, y), (x1, y)], 4, BLACK); q.line([(px0, y), (px1, y)], 1, FURN, dash=(8, 6))

def pocket_v(q, y0, y1, x, py0, py1):
    q.line([(x, y0), (x, y1)], 4, BLACK); q.line([(x, py0), (x, py1)], 1, FURN, dash=(8, 6))

OP = (71.40, 73.40)                     # dressing hall: 2'-0" pocket door, pocket west into the bedroom wall (2'-5" of wall)
BD = (34.00, 36.33)                     # Bath 3: 2'-4" pocket door, pocket north (2'-4" of wall to the corridor wall)
new = [
    (W4[0], S_IN, W4[1], DEN_D[0]), (W4[0], DEN_D[1], W4[1], ROW[1]),
    (W4[1], LN[0], LAU_D[0], LN[1]), (LAU_D[1], LN[0], LE[1], LN[1]), (LE[0], S_IN, LE[1], LN[1]),
    (WL[0], LN[1], WL[1], BR_D[0]), (WL[0], BR_D[1], WL[1], COR[1]),
    (WL[1], ROW[0], OP[0], ROW[1]), (OP[1], ROW[0], BW[0], ROW[1]),
    (WL[0], COR[0], BW[1], COR[1]),
    (BW[0], ROW[0], BW[1], BD[0]), (BW[0], BD[1], BW[1], COR[1]),
    (BW[1], ROW[0], 77.35, ROW[1]),
]
q.walls(new, O.KEEP, w=3, color=GREY)
q.line([(W4[1], COR[0] + 0.02), (W4[1], COR[1] - 0.02)], 3, GREY)
q.door(hinge=(W4[0], DEN_D[1]), width=DOOR, along='S', swing='W', w=1)
q.door(hinge=(WL[1], BR_D[0]), width=DOOR, along='N', swing='E', w=1)
q.door(hinge=(LAU_D[0], LN[0]), width=DOOR, along='E', swing='S', w=1)
ym = (ROW[0] + ROW[1]) / 2; xm = (BW[0] + BW[1]) / 2
pocket_h(q, OP[0], OP[1], ym, OP[0] - 2.15, OP[0])
pocket_v(q, BD[0], BD[1], xm, BD[1], BD[1] + 2.3)
# dressing hall: double-hung rod on the west wall, shelves on the north wall
q.rect(WL[1] + 0.03, ROW[1] + 0.03, WL[1] + 2.0, COR[0] - 0.03, 1, THIN)
q.line([(WL[1] + 1.0, ROW[1] + 0.25), (WL[1] + 1.0, COR[0] - 0.25)], 1, THIN, dash=(10, 7))
q.rect(WL[1] + 2.0, COR[0] - 1.0, BW[0] - 0.03, COR[0] - 0.03, 1, THIN)
q.label(72.35, 36.25, 'DRESSING')
# laundry: washer and dryer side by side under a counter on the east wall, sink counter on the south wall
q.rect(W4[1] + 0.03, S_IN + 0.02, LE[0] - 0.03, S_IN + 2.0, 2, BLACK, fill=WHITE)
q.copy(73.85, 37.15, 75.32, 38.65, 66.72 - 0.735, S_IN + 0.2, flip='v')
q.rect(LE[0] - 2.75, S_IN + 2.0, LE[0] - 0.03, LN[0] - 0.08, 2, BLACK, fill=WHITE)
for y0, t in ((LN[0] - 0.08 - 4.6, 'W'), (LN[0] - 0.08 - 2.3, 'D')):
    q.rect(LE[0] - 2.6, y0 + 0.05, LE[0] - 0.2, y0 + 2.2, 1, THIN, dash=(8, 6))
    q.label(LE[0] - 1.4, y0 + 1.12, t, 15)
q.label(66.75, 25.55, 'LAUNDRY')
O.den(q); O.bath3(q, door_from_bedroom=False)
# Bedroom 3: east window removed, bed on the east wall, dresser and TV on the west wall on the bed's axis
q.white(E_IN - 0.05, 23.96, 83.22, 32.16)
q.walls([(E_IN, 23.96, 83.18, 32.16)], [(E_IN, 21.9, 83.18, 23.96), (E_IN, 32.16, 83.18, 34.0)], w=3, color=GREY)
BAX = 27.0                                                                         # bed axis: TV on the laundry wall, which ends at y 29.4
q.copy(57.70, 22.60, 66.45, 29.30, E_IN - 0.05 - 6.70, BAX - 4.375, rotate=90)   # FOR's bed and nightstands, turned
q.rect(LE[1] + 0.03, BAX - 2.25, LE[1] + 1.33, BAX + 2.25, 2, FURN, fill=WHITE)     # 16" media console, 4'-6" long
q.rect(LE[1] + 0.06, BAX - 1.6, LE[1] + 0.22, BAX + 1.6, 1, FURN, fill=(90, 90, 90)) # wall-mounted TV
q.label(76.6, 33.0 - 0.05 - 1.2, 'BEDROOM #3'); q.label(66.15, 35.2, 'HALL', rotate=90)
# Bedroom 4: the reach-in becomes a walk-in, 6'-0" x 4'-8", entered from the bedroom by a 2'-0" pocket door
B4W, B4E = 45.25, 51.31                                                             # bedroom west wall face, FOR's closet east wall (west face)
q.white(B4W + 0.05, 35.85, B4E - 0.02, 37.18)                                      # FOR's bifolds and closet front
q.walls([(B4W, 34.42, 51.64, 34.77), (B4E, 34.77, 51.64, 37.1)],
        [(B4E, 37.1, 51.64, 39.8), (44.9, 20.0, B4W, 40.0)], w=3, color=GREY)
WD = (48.95, 50.95)
q.white(WD[0], 34.40, WD[1], 34.79)
pocket_h(q, WD[0], WD[1], 34.595, WD[0] - 2.1, WD[0])
q.rect(B4W + 0.05, 34.82, B4W + 2.0, 37.35, 1, THIN)                                # hanging, west wall
q.line([(B4W + 1.0, 35.05), (B4W + 1.0, 37.2)], 1, THIN, dash=(10, 7))
q.line([(B4W + 0.25, 38.4), (B4E - 0.25, 38.4)], 1, THIN, dash=(10, 7))              # FOR's rod, north wall
q.line([(B4W + 0.05, 37.4), (B4E - 0.05, 37.4)], 1, THIN)
q.white(46.6, 37.6, 50.2, 39.25); q.label(48.3, 38.4 + 0.0, 'WALK-IN', 16, bg=True)
q.change(5, (WL[1], S_IN, E_IN, ROW[0]), 'Bedroom 3', at=(81.2, 22.0 + 1.7))
q.change(6, (OP[0] - 0.1, ROW[0] - 0.4, OP[1] + 0.1, ROW[1] + 0.4), 'Pocket', at=(72.4, 32.4))
q.change(7, (BW[0] - 0.4, BD[0], BW[1] + 0.4, BD[1]), 'Pocket', at=(74.9, 35.0))
q.change(8, (W4[1], S_IN, LE[0], LN[0]), 'Laundry', at=(66.4, 28.6))
q.change(9, (B4W, 34.42, 51.64, 39.4), 'Walk-in', at=(46.3, 35.6))
q.save(os.path.join(OUT, 'cs_f2.png')); q.save_marked(os.path.join(OUT, 'cs_f2_m.png'), bubble_px=26)
print('saved', OUT)
