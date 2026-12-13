"""2191 SW 23rd St (HD103): garage and mudroom study on FOR Architecture's first floor, presentation 12.11.26 (owner 12.13.26:
"how can we make the mudroom in the garage better ... concerned the garage won't fit 2 cars").
    python3 hd103/garage_1213.py FOR_P3.png OUTDIR   ->  gm_for.png, gm_B.png, gm_A.png
FOR_P3.png is page 3 of the presentation at 400 dpi. Calibrated on FOR's lot lines: 36.98 px/ft, origin at the southwest lot corner.

FOR, as scanned: garage clear 19'-4" (x 63.13 to 82.45) x 20'-0" (y 18.55 to 38.53), 16'-0" door (x 64.7 to 80.9); mud strip clear
4'-4" (x 58.14 to 62.47) from the garage front to the hall (y 36.1): water heater and panel closet opening into the garage on bifolds,
cubbies, the garage door into the house. FOR's 7'-6" east setback line is at x 87.5, 4'-4" east of the garage wall.

Test vehicle: a full-size SUV, 6'-8" x 17'-0" body (Range Rover, Escalade class)."""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
from idd_revise import Plan, BLACK, THIN, FURN, WHITE

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
K, OX, OY = 36.98, 1459, 3474
RED = (200, 30, 45); GREY = (55, 55, 55)

# FOR's walls (scanned)
SW = (17.87, 18.55)        # south wall
NW = (38.53, 39.22)        # garage north wall
WX = (57.46, 58.14)        # strip west wall (faces the covered entry)
SW_CE = (35.40, 36.10)     # covered entry north wall, meeting it from the west
GW = (62.47, 63.13)        # garage west wall
E_IN = 82.45               # garage east wall, inside face
DOOR16 = (64.70, 80.90)    # FOR's 16'-0" overhead door
SUV = (6.67, 17.0)

def suv(p, x0, y0, color=(110, 110, 110), dash=None, label=True):
    w, l = SUV; x1, y1 = x0 + w, y0 + l
    if dash:
        p.rect(x0, y0, x1, y1, 3, color, dash=dash)
    else:
        p.rrect(x0, y0, x1, y1, 0.9, 2, color, fill=WHITE)
        p.rrect(x0 + 0.55, y0 + 4.2, x1 - 0.55, y0 + 12.6, 0.6, 1, color)          # roof
        p.line([(x0 + 0.5, y0 + 12.6), (x1 - 0.5, y0 + 12.6)], 1, color)
        for xm in (x0 - 0.35, x1):                                                   # mirrors
            p.rect(xm, y0 + 11.9, xm + 0.35, y0 + 12.3, 1, color)
    if label:
        p.label((x0 + x1) / 2, y0 + 8.4, 'SUV\n6\'-8" x 17\'-0"', 18, color=color)

def clear_cars(p):
    p.white(GW[1] + 0.05, 19.3, E_IN - 0.05, 37.9)                                  # FOR's two cars and the door track box
    p.label(73.3, 37.2, 'GARAGE')

def gap(p, x0, x1, y, txt, color=RED):
    p.line([(x0, y), (x1, y)], 2, color)
    for x in (x0, x1): p.line([(x, y - 0.3), (x, y + 0.3)], 2, color)
    p.label((x0 + x1) / 2, y + 0.6, txt, 18, color=color, bg=True)

# ---------------------------------------------------------------- FOR as drawn, with the test SUVs
def for_test():
    p = Plan(SRC, K, OX, OY)
    L = (DOOR16[0] + 0.05, 19.2); R = (DOOR16[1] - 0.05 - SUV[0], 19.2)              # both inside the 16' door
    suv(p, *L, color=RED, dash=(14, 9)); suv(p, *R, color=RED, dash=(14, 9))
    y = 31.0
    gap(p, GW[1], L[0], y, '1\'-7"'); gap(p, L[0] + SUV[0], R[0], y, '2\'-9"'); gap(p, R[0] + SUV[0], E_IN, y, '1\'-7"')
    p.label(L[0] - 0.75, 22.4, 'BIFOLDS\nINTO CAR', 17, color=RED, bg=True)
    p.save(os.path.join(OUT, 'gm_for.png')); return p

# ---------------------------------------------------------------- B: FOR's walls, mudroom re-planned, closet turned to the mudroom
def option_b():
    p = Plan(SRC, K, OX, OY); p.label_px = 17
    p.white(WX[1] + 0.04, 25.30, GW[0] - 0.04, 34.0)                              # cubbies and FOR's door swing
    p.white(GW[0] - 0.02, 18.9, GW[1] + 1.6, 25.05)                                # bifolds and the opening into the garage
    p.copy(GW[0] - 0.05, 31.6, GW[1] + 0.05, 37.6, GW[0] - 0.05, 19.05)           # garage wall made solid (FOR's own wall piece)
    p.copy(GW[0] - 0.05, 33.2, GW[1] + 0.05, 34.3, GW[0] - 0.05, 18.55)
    p.copy(GW[0] - 0.05, 33.2, GW[1] + 0.05, 34.3, GW[0] - 0.05, 24.6)               # close the seam at the old opening head
    clear_cars(p)
    # closet now opens to the mudroom: louvered bifolds in its north side
    p.white(WX[1] + 0.3, 25.25, GW[0] - 0.3, 25.80)
    p.bifold(WX[1] + 0.3, GW[0] - 0.3, 25.5, side='N', w=1)
    p.label(60.3, 24.95, 'LOUVERED', 16)
    # garage door into the house: FOR's opening, 2'-10" leaf so it clears the lockers
    p.door(hinge=(GW[0], 28.1), width=2.83, along='N', swing='W', w=1)
    # lockers with a bench, 16" deep, on the west wall opposite the garage door
    LK = (WX[1] + 0.02, WX[1] + 1.33)
    p.rect(LK[0], 26.5, LK[1], 33.0, 2, BLACK, fill=WHITE)
    for i in range(1, 4): p.line([(LK[0], 26.5 + i * 1.625), (LK[1], 26.5 + i * 1.625)], 1, THIN)
    p.label((LK[0] + LK[1]) / 2, 29.75, 'LOCKERS / BENCH', 17, rotate=90)
    p.label(61.0, 33.4, 'MUDROOM', 18)
    # test SUVs, parked for the driver doors (an 18'-0" door is needed to drive both in)
    suv(p, GW[1] + 2.5, 19.2); suv(p, GW[1] + 2.5 + SUV[0] + 2.5, 19.2)
    xr = GW[1] + 2.5 + 2 * SUV[0] + 2.5
    gap(p, GW[1], GW[1] + 2.5, 31.0, '2\'-6"', GREY); gap(p, GW[1] + 2.5 + SUV[0], GW[1] + 5.0 + SUV[0], 31.0, '2\'-6"', GREY)
    gap(p, xr, E_IN, 31.0, '1\'-0"', GREY)
    p.label(72.8, 17.25, 'NEEDS AN 18\'-0" DOOR', 18, color=GREY, bg=True)
    p.save(os.path.join(OUT, 'gm_B.png')); return p

# ---------------------------------------------------------------- A: the garage takes the strip; mudroom wall in the garage, drop zone in the hall
def option_a():
    p = Plan(SRC, K, OX, OY); p.label_px = 17
    p.white(WX[1] + 0.04, SW[1] + 0.04, GW[1] + 1.6, NW[0] - 0.02)                # strip, garage west wall, bifolds, door
    p.white(WX[1] + 0.04, NW[0] - 0.05, GW[1] + 0.1, NW[1] + 0.35)                # FOR's pivot door, threshold and the old wall corner
    p.white(WX[0], 36.05, WX[1] + 0.1, NW[1] + 0.35)                               # top of the strip's west wall, rebuilt to the garage corner
    clear_cars(p)
    # walls: FOR's own wall pieces copied, so the hatch matches
    p.white(WX[0] + 0.02, 35.36, WX[1] + 0.1, 36.2)                               # FOR's old corner mitre: the wall now runs on
    for y0 in (35.3, 36.2):
        p.copy(WX[0], 28.0, WX[1], 31.1, WX[0], y0)
    p.copy(55.30, SW_CE[0] - 0.02, 57.30, SW_CE[1] + 0.02, 55.52, SW_CE[0] - 0.02)   # covered entry wall carried into the new wall: no face line across
    for x0 in (WX[0], 61.4):
        p.copy(66.0, NW[0] - 0.03, 71.0, NW[1] + 0.03, x0, NW[0] - 0.03)          # north wall carried west
    p.white(WX[0] - 0.02, NW[1] + 0.04, WX[1] + 0.05, NW[1] + 0.35)
    p.line([(WX[0], NW[1]), (WX[1], NW[0])], 2, BLACK)                             # mitre at the new corner, FOR's way
    p.line([(WX[0] + 0.01, SW_CE[1]), (WX[0] + 0.01, NW[1])], 2, BLACK)                # west face of the carried-up wall
    p.line([(WX[0], NW[1]), (WX[1] + 0.2, NW[1])], 2, BLACK)
    # garage door into the house, in the north wall, swinging into the hall
    D = (63.20, 66.03)
    p.white(D[0], NW[0] - 0.05, D[1], NW[1] + 0.05)
    for x in D: p.line([(x, NW[0]), (x, NW[1])], 2, BLACK)
    p.door(hinge=(D[1], NW[1]), width=D[1] - D[0], along='W', swing='N', w=1)
    # equipment and lockers on the west wall (2'-2" zone)
    ZW = WX[1] + 2.2
    for yc in (19.75, 22.25):
        p.ellipse(WX[1] + 0.12, yc - 1.0, WX[1] + 2.12, yc + 1.0, 2, BLACK, fill=WHITE)
        p.label(WX[1] + 1.12, yc, 'HPWH', 17)
    p.rect(WX[1] + 0.02, 23.7, WX[1] + 0.35, 25.9, 1, BLACK, fill=(170, 170, 170))
    p.label(WX[1] + 1.45, 24.8, 'PANEL', 17)
    p.rect(WX[1] + 0.02, 26.4, ZW - 0.2, 33.9, 2, BLACK, fill=WHITE)
    for i in range(1, 5): p.line([(WX[1] + 0.02, 26.4 + i * 1.5), (ZW - 0.2, 26.4 + i * 1.5)], 1, THIN)
    p.label(WX[1] + 1.0, 30.15, 'LOCKERS / BENCH', 17, rotate=90)
    p.rect(WX[1] + 0.02, 34.2, WX[1] + 1.52, NW[0] - 0.05, 1, THIN)
    p.label(WX[1] + 0.77, 36.3, 'SHELVES', 17, rotate=90)
    # drop zone in the hall beside the door
    p.rect(D[1] + 0.25, NW[1] + 0.03, 70.35, NW[1] + 1.36, 2, BLACK, fill=WHITE)
    p.label((D[1] + 70.35) / 2, NW[1] + 0.7, 'DROP ZONE', 17)
    # test SUVs inside FOR's 16'-0" door
    L = DOOR16[0] + 0.2; R = DOOR16[1] - 0.05 - SUV[0]
    suv(p, L, 19.2); suv(p, R, 19.2)
    gap(p, ZW - 0.2, L, 31.0, '4\'-9"', GREY); gap(p, L + SUV[0], R, 31.0, '2\'-7"', GREY); gap(p, R + SUV[0], E_IN, 31.0, '1\'-7"', GREY)
    p.label(72.6, 36.55, '24\'-4" x 20\'-0" CLEAR', 18)
    p.save(os.path.join(OUT, 'gm_A.png')); return p

if __name__ == '__main__':
    for_test(); option_b(); option_a(); print('saved', OUT)
