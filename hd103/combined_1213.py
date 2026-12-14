"""2191 SW 23rd St (HD103): owner's decisions of 12.13.26 on one set of plans, for the email to FOR.
    python3 hd103/combined_1213.py GM_A3.png FOR_P4.png OUTDIR   ->  cs_f1.png, cs_f1_m.png, cs_f2.png, cs_f2_m.png
GM_A3.png is garage_1213.py's scenario 3 (FOR's page 3 with the garage changes); FOR_P4.png is FOR's page 4 at 400 dpi.
First floor: garage scenario 3 (GM-2); pool court PL-2 A without the bar (grill and sink as an L by the living room, FOR's
guest side counter removed). Second floor: Bedroom 3 option C (SF-3) with pocket doors to the dressing hall and Bath 3, the bed
headboard on the Bath 3 wall facing the south windows (owner 12.13.26: keep the south view open), cased opening to the dressing
hall, laundry side by side under a counter;
Bedroom 4's reach-in becomes a walk-in."""
import sys, os
FOR3, F2, OUT = sys.argv[1], sys.argv[2], sys.argv[3]          # FOR's page 3 and page 4 at 400 dpi
os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, '/home/claude/flrwork'); sys.path.insert(0, '/home/claude/flrwork/hd103')
from idd_revise import BLACK, THIN, FURN, WHITE

def tinted(pl, path, tint=(255, 236, 170), alpha=0.55):
    """The plan with the changed areas tinted, no numbers."""
    from PIL import Image, ImageDraw, ImageChops
    im = pl.im.copy(); mask = Image.new('L', im.size, 0); md = ImageDraw.Draw(mask)
    for c in pl.changes:
        if abs(c['rect'][2] - c['rect'][0]) > 0.01: md.rectangle(pl.box(*c['rect']), fill=255)
    t = ImageChops.multiply(im, Image.new('RGB', im.size, tint))
    Image.composite(Image.blend(im, t, min(alpha * 1.6, 1.0)), im, mask).save(path)


# ---------------------------------------------------------------- first floor
sys.argv = [sys.argv[0], FOR3, OUT]
import garage_1213 as G
G.NODIMS = True; G.option_a('gm_A3_nd.png', millwork=True)                         # scenario 3 with no dimensions or sizes
F1 = os.path.join(OUT, 'gm_A3_nd.png')
sys.argv = [sys.argv[0], F1, OUT]
import pool_1213 as PC
p = PC.base()
PC.pool(p, *PC.P8, label=False); p.label((PC.P8[0] + PC.P8[1]) / 2, (PC.COP_S + PC.SB) / 2, 'POOL', 19, bold=True); PC.kitchen_l(p)
p.white(58.24, PC.CS + 0.06, PC.CE - 0.06, PC.CF + 0.08)                         # FOR's guest side counter removed
PC.chaises8(p, (54.6, 58.6))
p.change(1, (57.2, 15.9, 83.4, 39.4), 'Garage', at=(70.0, 38.0))
p.change(2, (PC.CW, PC.CS, 44.75, 49.35), 'Summer kitchen', at=(41.0, 50.6))
for r in ((PC.P8[0], PC.COP_S, PC.P8[0] + 0.5, PC.SB), (PC.P8[1] - 0.5, PC.COP_S, PC.P8[1], PC.SB),
          (PC.P8[0], PC.COP_S, PC.P8[1], PC.COP_S + 0.5), (PC.P8[0], PC.SB - 0.55, PC.P8[1], PC.SB)):
    p.change(3, r, 'Pool coping')                                                  # tint the coping ring only: a tint turns the water green
p.change(3, (PC.CW + 3.0, 54.4, PC.P8[0], 61.4), 'Chaises'); p.change(3, (PC.P8[1], 54.4, PC.CE - 3.0, 61.4), 'Chaises')
p.change(4, (58.24, PC.CS, PC.CE, PC.CF), 'Counter removed', at=(62.4, 47.6))
p.save(os.path.join(OUT, 'cs_f1.png')); tinted(p, os.path.join(OUT, 'cs_f1_m.png'))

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

OP = (71.05, 73.38)                     # dressing hall: 2'-4" pocket door, pocket west; needs about 5" more wall than FOR's hall leaves (owner: shift the rooms to the west to suit)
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
pocket_h(q, OP[0], OP[1], ym, OP[0] - 2.41, OP[0])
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
# Bedroom 3: queen bed with its headboard on the Bath 3 wall, facing the south windows; 18" nightstands; east window kept
def bed(q, xc, ytop, w=5.0, L=6.67, ns=1.5):
    q.rect(xc - w / 2 - 0.15 - ns, ytop - ns, xc - w / 2 - 0.15, ytop - 0.02, 2, FURN, fill=WHITE)
    q.rect(xc + w / 2 + 0.15, ytop - ns, xc + w / 2 + 0.15 + ns, ytop - 0.02, 2, FURN, fill=WHITE)
    q.rect(xc - w / 2 - 0.1, ytop - 0.3, xc + w / 2 + 0.1, ytop - 0.02, 2, FURN, fill=WHITE)          # headboard
    q.rect(xc - w / 2, ytop - 0.3 - L, xc + w / 2, ytop - 0.3, 2, FURN, fill=WHITE)
    for dx in (-1.25, 1.25):
        q.rrect(xc + dx - 1.0, ytop - 1.75, xc + dx + 1.0, ytop - 0.55, 0.3, 1, FURN, fill=WHITE)
    q.line([(xc - w / 2, ytop - 2.4), (xc + w / 2, ytop - 2.4)], 1, FURN)
BX = OP[1] + 0.07 + 1.65 + 2.5                                                     # west nightstand clear of the dressing door: bed 0'-5" east of the room's centre
bed(q, BX, ROW[0])
q.label(77.15, 24.6, 'BEDROOM #3'); q.label(66.15, 35.2, 'HALL', rotate=90)
# Bedroom 4: the reach-in becomes a walk-in, 6'-0" x 5'-8"; its south face lines up with Bath 4's south wall (y 33.40), owner 12.13.26
B4W, B4E, B4S = 45.25, 51.31, (33.40, 33.77)                                        # bedroom west wall face, FOR's closet east wall, new south wall
DY = (22.73 + B4S[0]) / 2 - 29.60                                                   # FOR's bed and TV dresser onto the room's new centre line
q.white(45.32, 25.20, 51.95, 34.05); q.copy(45.32, 25.20, 51.95, 34.05, 45.32, 25.20 + DY)
q.white(54.25, 26.85, 55.55, 32.35); q.copy(54.25, 26.85, 55.55, 32.35, 54.25, 26.85 + DY)
q.white(B4W + 0.05, 35.85, B4E - 0.02, 37.18)                                      # FOR's bifolds and closet front
q.walls([(B4W, B4S[0], 51.64, B4S[1]), (B4E, B4S[1], 51.64, 37.1)],
        [(B4E, 37.1, 51.64, 39.8), (44.9, 20.0, B4W, 40.0)], w=3, color=GREY)
WD = (48.60, 51.10)                                                                # 2'-6" door, swings into the walk-in clear of the rods
q.white(WD[0], B4S[0] - 0.02, WD[1], B4S[1] + 0.02)
q.line([(WD[0], B4S[0]), (WD[0], B4S[1])], 2, GREY); q.line([(WD[1], B4S[0]), (WD[1], B4S[1])], 2, GREY)
q.door(hinge=(WD[1], B4S[1]), width=WD[1] - WD[0], along='W', swing='N', w=1)
q.rect(B4W + 0.05, B4S[1] + 0.05, B4W + 2.0, 37.35, 1, THIN)                        # hanging, west wall
q.line([(B4W + 1.0, B4S[1] + 0.3), (B4W + 1.0, 37.2)], 1, THIN, dash=(10, 7))
q.line([(B4W + 0.25, 38.4), (B4E - 0.25, 38.4)], 1, THIN, dash=(10, 7))              # FOR's rod, north wall
q.line([(B4W + 0.05, 37.4), (B4E - 0.05, 37.4)], 1, THIN)
q.white(46.6, 37.6, 50.2, 39.25); q.label(48.3, 38.4 + 0.0, 'WALK-IN', 16, bg=True)
q.change(5, (WL[1], S_IN, E_IN, ROW[0]), 'Bedroom 3', at=(81.2, 27.6))
q.change(6, (OP[0] - 0.1, ROW[0] - 0.4, OP[1] + 0.1, ROW[1] + 0.4), 'Opening', at=(70.2, 32.0))
q.change(7, (BW[0] - 0.4, BD[0], BW[1] + 0.4, BD[1]), 'Pocket', at=(74.9, 35.0))
q.change(8, (W4[1], S_IN, LE[0], LN[0]), 'Laundry', at=(66.4, 28.6))
q.change(9, (B4W, B4S[0], 51.64, 39.4), 'Walk-in', at=(46.3, 35.6))
q.save(os.path.join(OUT, 'cs_f2.png')); tinted(q, os.path.join(OUT, 'cs_f2_m.png'))
print('saved', OUT)
