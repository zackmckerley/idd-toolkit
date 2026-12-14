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
DOOR16 = (64.81, 80.82)    # FOR's 16'-0" overhead door, jambs as scanned
CLR = 0.5                  # test cars parked 6" off a jamb, mirrors folded
GY = 33.0                  # height of the gap strings, clear of the mirrors
SUV = (6.67, 17.0)
NODIMS = False             # owner 12.13.26: the sheet to FOR carries no dimensions; FOR uses its own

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
    if label and not NODIMS:
        p.label((x0 + x1) / 2, y0 + 8.4, 'SUV\n6\'-8" x 17\'-0"', 18, color=color)

def clear_cars(p, door, doors=None):
    p.white(GW[1] + 0.05, 18.62, E_IN - 0.05, 37.9)                                 # FOR's two cars and the door track box
    for d in (doors or [door]):
        p.rect(d[0], SW[1] + 0.02, d[1], 26.6, 2, (120, 120, 120), dash=(16, 10))  # overhead door, open position (FOR's convention)
    p.label(73.3, 37.2, 'GARAGE')

def widen_door(p, door):
    """Open the south wall to a wider overhead door: FOR's own opening graphic copied across, new jamb lines, old driveway line moved."""
    for a, b in ((door[0], DOOR16[0]), (DOOR16[1], door[1])):
        if b - a < 0.05: continue
        p.white(a, 16.55, b + 0.02, SW[1] + 0.06)
        x = a
        while x < b:
            w = min(1.0, b - x + 0.02); p.copy(70.0, 17.80, 70.0 + w, SW[1] + 0.06, x, 17.80); x += 1.0
    for x in DOOR16:
        if not (door[0] - 0.05 < x < door[0] + 0.05 or door[1] - 0.05 < x < door[1] + 0.05):
            p.white(x - 0.06, 16.55, x + 0.06, SW[1] + 0.07)
            p.copy(70.0, 17.80, 70.2, SW[1] + 0.06, x - 0.1, 17.80)
    for x in door:
        p.line([(x, 16.6), (x, SW[1])], 2, BLACK)

def gap(p, x0, x1, y, txt, color=RED):
    if NODIMS: return
    p.line([(x0, y), (x1, y)], 2, color)
    for x in (x0, x1): p.line([(x, y - 0.3), (x, y + 0.3)], 2, color)
    p.label((x0 + x1) / 2, y + 0.6, txt, 18, color=color, bg=True)

# ---------------------------------------------------------------- FOR as drawn, with the test SUVs
def for_test():
    p = Plan(SRC, K, OX, OY)
    L = (DOOR16[0] + CLR, 19.2); R = (DOOR16[1] - CLR - SUV[0], 19.2)                # 6" inside each jamb of the 16' door
    suv(p, *L, color=RED, dash=(14, 9)); suv(p, *R, color=RED, dash=(14, 9))
    gap(p, GW[1], L[0], GY, '2\'-2"'); gap(p, L[0] + SUV[0], R[0], GY, '1\'-8"'); gap(p, R[0] + SUV[0], E_IN, GY, '2\'-2"')
    p.label(L[0] + SUV[0] / 2, 21.6, 'CLOSET BIFOLDS\nSWING INTO\nTHIS SPACE', 17, color=RED, bg=True)
    p.save(os.path.join(OUT, 'gm_for.png')); return p

# ---------------------------------------------------------------- B: FOR's walls, mudroom re-planned, closet turned to the mudroom
def option_b():
    p = Plan(SRC, K, OX, OY); p.label_px = 17
    DB = (72.79 - 9.0, 72.79 + 9.0)                                                   # 18'-0" door, centred on the garage
    p.white(WX[1] + 0.04, 18.62, GW[0] - 0.04, 34.0)                              # closet, cubbies and FOR's door swing
    p.white(GW[0] - 0.02, 18.9, GW[1] + 1.6, 25.05)                                # bifolds and the opening into the garage
    p.copy(GW[0] - 0.05, 31.6, GW[1] + 0.05, 37.6, GW[0] - 0.05, 19.05)           # garage wall made solid (FOR's own wall piece)
    p.copy(GW[0] - 0.05, 33.2, GW[1] + 0.05, 34.3, GW[0] - 0.05, 18.55)
    p.copy(GW[0] - 0.05, 33.2, GW[1] + 0.05, 34.3, GW[0] - 0.05, 24.6)
    clear_cars(p, DB); widen_door(p, DB)
    # sealed equipment closet: panel at the door end, water heater ducted to the garage in steel, solid gasketed door
    p.partition(WX[1] + 0.02, 25.40, GW[0] - 0.02, 25.72, 2)
    p.white(WX[1] + 1.0, 25.38, WX[1] + 3.5, 25.74)
    p.door(hinge=(WX[1] + 1.0, 25.72), width=2.5, along='E', swing='N', w=1)
    p.ellipse(WX[1] + 0.25, 19.0, WX[1] + 2.25, 21.0, 2, BLACK, fill=WHITE); p.label(WX[1] + 1.25, 20.0, 'HPWH', 17)
    p.rect(WX[1] + 0.02, 22.6, WX[1] + 0.35, 24.9, 1, BLACK, fill=(170, 170, 170)); p.label(WX[1] + 1.6, 23.75, 'PANEL', 17)
    p.line([(WX[1] + 2.3, 20.0), (GW[0] - 0.05, 20.0)], 2, (120, 120, 120), dash=(10, 6))
    p.label(WX[1] + 3.15, 21.0, 'DUCTS', 14)
    # garage door into the house: FOR's opening, 2'-10" leaf, parks against the closet wall side
    p.door(hinge=(GW[0], 28.1), width=2.83, along='N', swing='W', w=1)
    # lockers with a bench, 16" deep, north of the door swing
    LK = (WX[1] + 0.02, WX[1] + 1.33)
    p.rect(LK[0], 31.3, LK[1], 35.8, 2, BLACK, fill=WHITE)
    for i in range(1, 3): p.line([(LK[0], 31.3 + i * 1.5), (LK[1], 31.3 + i * 1.5)], 1, THIN)
    p.label((LK[0] + LK[1]) / 2, 33.55, 'LOCKERS', 17, rotate=90, bg=True)
    p.label(61.0, 33.4, 'MUDROOM', 18)
    # test SUVs centred in the 18' door
    xl = GW[1] + 1.75; xr = xl + SUV[0] + 2.5
    suv(p, xl, 19.2); suv(p, xr, 19.2)
    gap(p, GW[1], xl, GY, '1\'-9"', GREY); gap(p, xl + SUV[0], xr, GY, '2\'-6"', GREY); gap(p, xr + SUV[0], E_IN, GY, '1\'-9"', GREY)
    p.label(72.79, 17.25, '18\'-0" DOOR', 18, color=GREY, bg=True)
    p.save(os.path.join(OUT, 'gm_B.png')); return p

# ---------------------------------------------------------------- A: the garage takes the strip; mudroom wall in the garage, drop zone in the hall
def option_a(fn='gm_A.png', two_doors=False, millwork=False):
    """two_doors: two 9'-0" doors either side of a 1'-4" pier, FOR's east jamb kept. millwork: the west wall as one built-in run with doors."""
    p = Plan(SRC, K, OX, OY); p.label_px = 17
    p.white(WX[1] + 0.04, SW[1] + 0.04, GW[1] + 1.6, NW[0] - 0.02)                # strip, garage west wall, bifolds, door
    p.white(WX[1] + 0.04, NW[0] - 0.05, GW[1] + 0.1, NW[1] + 0.35)                # FOR's pivot door, threshold and the old wall corner
    p.white(WX[0], 36.05, WX[1] + 0.1, NW[1] + 0.35)                               # top of the strip's west wall, rebuilt to the garage corner
    DA = (DOOR16[1] - 18.0, DOOR16[1])                                               # 18'-0" door: FOR's east jamb kept, 2'-0" wider to the west
    D2 = (DOOR16[1] - 9.0, DOOR16[1]); PIER = (D2[0] - 1.33, D2[0]); D1 = (PIER[0] - 9.0, PIER[0])
    if two_doors:
        clear_cars(p, None, [D1, D2]); widen_door(p, (D1[0], D2[1]))
        p.white(PIER[0] - 0.02, 16.5, PIER[1] + 0.02, SW[1] + 0.08)
        p.copy(81.0, 17.80, 81.0 + PIER[1] - PIER[0], SW[1] + 0.06, PIER[0], 17.80)  # FOR's own wall piece for the pier
        for x in PIER: p.line([(x, SW[0]), (x, SW[1])], 2, BLACK)
    else:
        clear_cars(p, DA); widen_door(p, DA)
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
    if millwork: p.label(WX[1] + 1.25, 24.8, 'PANEL', 16, rotate=90)
    else: p.label(WX[1] + 1.45, 24.8, 'PANEL', 17)
    if millwork:                                                                    # one built-in run, 2'-0" deep, the full west wall
        FX = ZW                                                                     # 2'-2" deep: the 2'-0" heaters fit behind doors
        p.line([(FX, SW[1] + 0.2), (FX, NW[0] - 0.05)], 3, BLACK)
        p.line([(WX[1] + 0.02, SW[1] + 0.2), (FX, SW[1] + 0.2)], 2, BLACK)
        for y in (23.45, 26.2, 34.0): p.line([(WX[1] + 0.02, y), (FX, y)], 2, BLACK)
        p.label(FX + 0.55, 21.1, 'LOUVERED\nDOORS', 14, rotate=90, bg=True)
        p.line([(WX[1] + 0.02, 26.2 + 0.05), (WX[1] + 0.02, 34.0)], 1, BLACK)
        p.line([(FX - 0.95, 26.2), (FX - 0.95, 34.0)], 1, THIN, dash=(8, 6))     # bench front under the lockers
        for i in range(1, 5): p.line([(WX[1] + 0.02, 26.2 + i * 1.56), (FX - 0.95, 26.2 + i * 1.56)], 1, THIN)
        p.label(FX - 0.47, 30.1, 'LOCKERS / BENCH', 16, rotate=90, bg=True)
        p.label(WX[1] + 1.0, 36.2, 'TALL STORAGE', 15, rotate=90, bg=True)
    else:
        p.rect(WX[1] + 0.02, 26.4, ZW - 0.2, 33.9, 2, BLACK, fill=WHITE)
        for i in range(1, 5): p.line([(WX[1] + 0.02, 26.4 + i * 1.5), (ZW - 0.2, 26.4 + i * 1.5)], 1, THIN)
        p.label(WX[1] + 1.0, 30.15, 'LOCKERS / BENCH', 17, rotate=90, bg=True)
        p.rect(WX[1] + 0.02, 34.2, WX[1] + 1.52, NW[0] - 0.05, 1, THIN)
        p.label(WX[1] + 0.77, 36.3, 'SHELVES', 17, rotate=90)
    # drop-zone bench in the hall, west of the house door (clear of the stair landing)
    p.rect(WX[1] + 0.1, NW[1] + 0.03, D[0] - 0.3, NW[1] + 1.03, 2, BLACK, fill=WHITE)
    p.label((WX[1] + D[0] - 0.2) / 2, NW[1] + 0.53, 'DROP ZONE BENCH', 16)
    # test SUVs, 6" inside each jamb of the 18' door
    if two_doors:                                                                    # each SUV centred in its own 9' door
        L = (D1[0] + D1[1] - SUV[0]) / 2; R = (D2[0] + D2[1] - SUV[0]) / 2
    else:
        L = DA[0] + CLR; R = DA[1] - CLR - SUV[0]
    suv(p, L, 19.2); suv(p, R, 19.2)
    def ft(v):
        i = round(v * 12); return '%d\'-%d"' % (i // 12, i % 12)
    FACE = ZW if millwork else ZW - 0.2
    gap(p, FACE, L, GY, ft(L - FACE), GREY); gap(p, L + SUV[0], R, GY, ft(R - L - SUV[0]), GREY); gap(p, R + SUV[0], E_IN, GY, ft(E_IN - R - SUV[0]), GREY)
    if two_doors:
        for d in (D1, D2): p.label((d[0] + d[1]) / 2, 17.25, '9\'-0" DOOR', 18, color=GREY, bg=True)
    else:
        if not NODIMS: p.label((DA[0] + DA[1]) / 2, 17.25, '18\'-0" DOOR', 18, color=GREY, bg=True)
    if not NODIMS: p.label(72.6, 36.55, '24\'-4" x 20\'-0" CLEAR', 18)
    p.save(os.path.join(OUT, fn)); return p

if __name__ == '__main__':
    for_test(); option_b(); option_a()
    option_a('gm_A2.png', two_doors=True); option_a('gm_A3.png', millwork=True)
    print('saved', OUT)
