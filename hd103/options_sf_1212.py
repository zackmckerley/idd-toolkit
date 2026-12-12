"""2191 SW 23rd St (HD103): Bedroom 3 / laundry / den, options B and C on FOR's 12.11.26 second floor (owner 12.12.26:
"give me a couple options", hold 3,521 SF). Option A is hd103/revise_sf_1212.py (s_rev.png).
    python3 hd103/options_sf_1212.py FOR_P4.png OUTDIR      -> opt_B.png, opt_C.png
B: bigger bedroom and den, compact laundry in FOR's landing, reach-in closet.
C: option A with a dressing hall: bedroom, walk-through closet, bath; bedroom north wall left solid for a dresser and TV."""
import sys, os
sys.path.insert(0, '/home/claude/flrwork'); sys.path.insert(0, '/home/claude/flrwork/hd103')
import revise_sf_1212 as R
from idd_revise import Plan, BLACK, THIN, FURN, WHITE
from revise_sf_1212 import (K, OX, OY, S_IN, E_IN, ROW, COR, W4, WL, SHOWER_W, LN, LE, BW, DOOR, DEN_D, BR_D, LAU_D, WIC_D,
                            BATH_D, TOILET_DX)
SRC, OUT = sys.argv[1], sys.argv[2]
GREY = (55, 55, 55)
KEEP = [
    (W4[0], ROW[1], W4[1], COR[1]), (55.99, ROW[0], W4[0], ROW[1]), (55.0, COR[0], W4[1], COR[1]),
    (77.35, ROW[0], E_IN, ROW[1]), (BW[1], COR[0], E_IN, COR[1]),
    (55.0, 21.87, 83.15, S_IN), (E_IN, 21.87, 83.15, 45.0), (55.67, S_IN, 55.99, ROW[1]),
]

def clear(p):
    p.white(56.03, S_IN + 0.04, E_IN - 0.04, ROW[0] - 0.04)
    p.white(W4[1] + 0.03, ROW[1] + 0.03, SHOWER_W - 0.09, COR[0] - 0.04)
    p.white(W4[1] + 0.03, COR[0] - 0.06, WL[0] - 0.04, COR[1] + 0.06)
    p.white(W4[1] + 0.03, ROW[0] - 0.06, WL[0] - 0.04, ROW[1] + 0.06)
    p.white(WL[1] + 0.03, ROW[0] - 0.07, 77.35, ROW[1] + 0.07)            # FOR's landing-to-bath wall ends and Bath 3 south face lines
    p.white(WL[0] - 0.05, COR[1] - 0.02, WL[1] + 0.25, COR[1] + 0.13)

def bath3(p, door_from_bedroom=True):
    """Bath 3 as in option A: 30" vanity on the north wall, FOR's sink, toilet 3" east, FOR's shower."""
    p.rect(BW[1] + 0.03, 37.05, 76.60, COR[0] - 0.02, 2, BLACK, fill=WHITE)
    p.copy(73.85, 37.15, 75.32, 38.65, (BW[1] + 76.60) / 2 - 0.735, 37.15)
    p.copy(76.95, 35.95, 78.60, COR[0] - 0.03, 76.95 + TOILET_DX, 35.95)
    if door_from_bedroom:
        p.door(hinge=(BATH_D[0], ROW[1]), width=BATH_D[1] - BATH_D[0], along='E', swing='N', w=1)
    p.label(78.4, 35.6, 'BATH\n#3')

def den(p, dx=-17.82):
    p.copy(74.75, 22.60, 80.95, 25.15, 74.75 + dx, 22.60)
    p.copy(76.55, 25.85, 79.25, 28.55, 76.55 + dx, 25.60)
    p.copy(78.45, 28.85, 80.95, 31.35, 78.45 + dx, 28.35)
    p.copy(78.45, 28.85, 80.95, 31.35, 74.90 + dx - 0.05, 28.35, flip='h')
    p.label(60.0, 32.15, 'DEN / OFFICE')

def option_b():
    p = Plan(SRC, K, OX, OY); p.label_px = 18; clear(p)
    LD = (34.20, 36.70)                     # laundry door, 2'-6", in the hall's east wall
    CL = (71.00, 71.35)                     # bedroom 3 closet front (FOR's closet strip, now opening east)
    new = [
        (W4[0], LN[0], W4[1], ROW[1]),                                                       # den / hall wall
        (W4[1], LN[0], LAU_D[0], LN[1]), (LAU_D[1], LN[0], CL[1], LN[1]),                    # den door wall at the hall end, closet top
        (WL[0], S_IN, WL[1], LN[1]),                                                         # den / closet wall (FOR's line)
        (WL[0], LN[1], WL[1], BR_D[0]), (WL[0], BR_D[1], WL[1], LD[0]), (WL[0], LD[1], WL[1], COR[1]),   # hall east wall
        (WL[1], ROW[0], BW[0], ROW[1]),                                                      # laundry south wall
        (WL[0], COR[0], BW[1], COR[1]), (BW[0], ROW[0], BW[1], COR[1]),                      # laundry north wall, Bath 3 west wall
        (BW[1], ROW[0], BATH_D[0], ROW[1]), (BATH_D[1], ROW[0], 77.35, ROW[1]),              # Bath 3 south wall, door from the bedroom
    ]
    p.walls(new, KEEP, w=3, color=GREY)
    p.line([(W4[1], COR[0] + 0.02), (W4[1], COR[1] - 0.02)], 3, GREY)
    p.door(hinge=(LAU_D[0], LN[1]), width=DOOR, along='E', swing='N', w=1)                  # den, at the end of the hall, swings into the hall clear of the desk chair
    p.door(hinge=(WL[1], BR_D[0]), width=DOOR, along='N', swing='E', w=1)                   # bedroom 3
    xm = sum(WL) / 2
    p.line([(xm, LD[0]), (xm, LD[1])], 3, BLACK)                                             # laundry pocket door, closed
    p.line([(xm, LD[1]), (xm, COR[0] - 0.1)], 1, FURN, dash=(8, 6))                          # pocket
    # bedroom 3 reach-in: FOR's closet strip turned to face the bedroom, sliding doors
    p.line([(CL[0] - 1.0, S_IN + 0.25), (CL[0] - 1.0, LN[0] - 0.25)], 1, THIN, dash=(10, 7))
    for x_, a, b in ((CL[0] + 0.06, S_IN + 0.1, 26.3), (CL[0] + 0.22, 25.6, LN[0] - 0.1)):
        p.line([(x_, a), (x_, b)], 3, BLACK)
    p.label(69.5, 26.0, 'CLOSET', rotate=90)
    # laundry: stacked washer / dryer, counter and sink
    WD0 = BW[0] - 2.06                                                                    # 24" compact stack, 25" deep, 4" off the wall for the vent
    p.rect(WD0, COR[0] - 0.33 - 2.08, BW[0] - 0.06, COR[0] - 0.33, 2, BLACK, fill=WHITE)
    p.ellipse(WD0 + 0.35, COR[0] - 0.33 - 1.75, BW[0] - 0.41, COR[0] - 0.33 - 0.45, 1, THIN)
    p.label((WD0 + BW[0]) / 2, COR[0] - 0.33 - 1.9, 'W/D STACK', 11)
    p.rect(WL[1] + 0.03, 37.05, WD0 - 0.08, COR[0] - 0.03, 2, BLACK, fill=WHITE)
    p.copy(73.85, 37.15, 75.32, 38.65, (WL[1] + WD0 - 0.08) / 2 - 0.735, 37.15)
    p.label(71.9, 35.0, 'LAUNDRY')
    # den with a desk nook under the south window
    den(p)
    p.rect(W4[1] + 0.03, S_IN + 0.02, WL[0] - 0.03, S_IN + 1.9, 2, BLACK, fill=WHITE)
    p.label((W4[1] + WL[0]) / 2, S_IN + 0.95, 'DESK', 13)
    bath3(p)
    p.copy(57.70, 22.60, 66.45, 29.30, 57.70 + (77.4 - 62.05), 22.60)                       # bed, centred on the wider room
    p.label(80.15, 31.6, 'BEDROOM #3'); p.label(66.15, 35.2, 'HALL', rotate=90)
    p.save(os.path.join(OUT, 'opt_B.png')); return p

def option_c():
    p = Plan(SRC, K, OX, OY); p.label_px = 18; clear(p)
    OP = (71.15, 73.45)                     # cased opening, bedroom to the dressing hall, 2'-4"
    BD = (34.20, 36.70)                     # Bath 3 door from the dressing hall, 2'-6" (where FOR had it, off the landing)
    new = [
        (W4[0], S_IN, W4[1], DEN_D[0]), (W4[0], DEN_D[1], W4[1], ROW[1]),
        (W4[1], LN[0], LAU_D[0], LN[1]), (LAU_D[1], LN[0], LE[1], LN[1]), (LE[0], S_IN, LE[1], LN[1]),
        (WL[0], LN[1], WL[1], BR_D[0]), (WL[0], BR_D[1], WL[1], COR[1]),
        (WL[1], ROW[0], OP[0], ROW[1]), (OP[1], ROW[0], BW[0], ROW[1]),
        (WL[0], COR[0], BW[1], COR[1]),
        (BW[0], ROW[0], BW[1], BD[0]), (BW[0], BD[1], BW[1], COR[1]),
        (BW[1], ROW[0], 77.35, ROW[1]),                                                      # Bath 3 south wall solid
    ]
    p.walls(new, KEEP, w=3, color=GREY)
    p.line([(W4[1], COR[0] + 0.02), (W4[1], COR[1] - 0.02)], 3, GREY)
    p.door(hinge=(W4[0], DEN_D[1]), width=DOOR, along='S', swing='W', w=1)
    p.door(hinge=(WL[1], BR_D[0]), width=DOOR, along='N', swing='E', w=1)
    p.door(hinge=(LAU_D[0], LN[0]), width=DOOR, along='E', swing='S', w=1)
    p.door(hinge=(BW[1], BD[0]), width=BD[1] - BD[0], along='N', swing='E', w=1)
    # dressing hall: double-hung rod on the west wall, shelves on the north wall
    p.rect(WL[1] + 0.03, ROW[1] + 0.03, WL[1] + 2.0, COR[0] - 0.03, 1, THIN)
    p.line([(WL[1] + 1.0, ROW[1] + 0.25), (WL[1] + 1.0, COR[0] - 0.25)], 1, THIN, dash=(10, 7))
    p.rect(WL[1] + 2.0, COR[0] - 1.0, BW[0] - 0.03, COR[0] - 0.03, 1, THIN)
    p.label(72.35, 36.25, 'DRESSING')
    # laundry as option A
    for y0 in (LN[0] - 0.08 - 4.6, LN[0] - 0.08 - 2.25):
        p.rect(LE[0] - 2.75, y0, LE[0] - 0.05, y0 + 2.25, 2, BLACK, fill=WHITE)
        p.rrect(LE[0] - 2.1, y0 + 0.35, LE[0] - 0.55, y0 + 1.9, 0.2, 1, THIN)
    p.rect(W4[1] + 0.03, S_IN + 0.02, LE[0] - 0.03, S_IN + 2.0, 2, BLACK, fill=WHITE)
    p.copy(73.85, 37.15, 75.32, 38.65, 66.72 - 0.735, S_IN + 0.2, flip='v')
    p.label(66.75, 25.3, 'LAUNDRY')
    den(p); bath3(p, door_from_bedroom=False)
    p.copy(57.70, 22.60, 66.45, 29.30, 72.80, 22.60)                                       # bed as option A
    p.copy(59.65, 32.00, 64.80, 33.38, 59.65 + 14.975, 32.00)                              # FOR's dresser / TV on the solid north wall, on the bed's axis
    p.label(80.15, 30.7, 'BEDROOM #3'); p.label(66.15, 35.2, 'HALL', rotate=90)
    p.save(os.path.join(OUT, 'opt_C.png')); return p

if __name__ == '__main__':
    option_b(); option_c(); print('saved', OUT)
