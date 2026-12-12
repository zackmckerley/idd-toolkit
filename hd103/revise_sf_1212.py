"""2191 SW 23rd St (HD103): FOR Architecture's second floor, presentation 12.11.26, edited in place (owner 12.12.26):
Bedroom 3 gets its own bath, the laundry closet becomes a laundry room, the den / office stays.

    python3 hd103/revise_sf_1212.py FOR_P4.png OUTDIR
FOR_P4.png is page 4 of 'Villa Shenandoah Presentation_12.11.2026.pdf' rendered at 400 dpi (pdftoppm -r 400 -f 4 -l 4).
Feet from the southwest lot corner, x east, y north. Calibrated on FOR's lot lines (95.00' and 74.50'): 37.04 px/ft both ways,
checked on FOR's 20'-0" west setback dimension (20.0'). Every wall position below was scanned off FOR's drawing."""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
from idd_revise import Plan, BLACK, THIN, FURN, WHITE

SRC, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
K, OX, OY = 37.04, 1459, 3465

# ---- FOR's walls in the east block, as scanned (ft)
S_IN = 22.54            # south exterior wall, inside face
E_IN = 82.45            # east exterior wall, inside face
ROW = (33.42, 33.77)    # partition between the bedroom row and the bath row
COR = (38.82, 39.36)    # partition between the bath row and the corridor
W4 = (64.87, 65.22)     # Bath 4 east wall (FOR's laundry closet west wall)
WL = (68.66, 69.01)     # FOR's laundry closet east wall / bedroom 3 east wall
SHOWER_W = 79.29        # Bath 3 shower, west edge

# ---- the revision
T = 0.35                # partition, as FOR draws them (scanned 0.32 to 0.35)
LN = (29.40, 29.75)     # laundry north wall: on FOR's landing south wall line
LE = (71.50, 71.85)     # laundry east wall
BW = (73.70, 74.05)     # Bath 3 west wall, 0'-11-1/2" east of FOR's
DOOR = 2.67             # 2'-8" doors
DEN_D = (30.25, 30.25 + DOOR)            # den door in the hall's west wall
BR_D = (30.35, 30.35 + DOOR)             # bedroom 3 door in the hall's east wall (FOR's opening, 30.2 to 33.1)
LAU_D = (65.60, 65.60 + DOOR)            # laundry door at the end of the hall
WIC_D = (71.40, 73.40)                   # walk-in closet, 2'-0" pocket door
BATH_D = (74.35, 76.85)                  # Bath 3 door, 2'-6", from the bedroom
TOILET_DX = 0.25                         # toilet 3" east so it clears the narrower vanity

def build():
    p = Plan(SRC, K, OX, OY); p.label_px = 18

    # clear what is replanned (insets keep FOR's wall faces)
    p.white(56.03, S_IN + 0.04, E_IN - 0.04, ROW[0] - 0.04)          # bedroom 3, closet, shelves, den
    p.white(W4[1] + 0.03, ROW[1] + 0.03, SHOWER_W - 0.09, COR[0] - 0.04)   # laundry closet, landing, Bath 3 west of the shower
    p.white(W4[1] + 0.03, COR[0] - 0.06, WL[0] - 0.04, COR[1] + 0.06)      # corridor wall at the head of the new hall
    p.white(W4[1] + 0.03, ROW[0] - 0.06, WL[0] - 0.04, ROW[1] + 0.06)      # bath-row wall at the hall
    p.white(WIC_D[0], ROW[0] - 0.06, WIC_D[1], ROW[1] + 0.06)              # FOR's Bath 3 west wall end, in the closet opening
    p.white(BATH_D[0], ROW[0] - 0.06, BATH_D[1], ROW[1] + 0.06)            # new Bath 3 door
    p.white(73.38, ROW[0] - 0.07, BATH_D[1] + 0.5, ROW[1] + 0.07)         # FOR's face lines under the new Bath 3 wall pieces
    p.white(WL[0] - 0.05, COR[1] - 0.02, WL[1] + 0.25, COR[1] + 0.13)      # FOR's stub at the old landing head

    new = [
        (W4[0], S_IN, W4[1], DEN_D[0]), (W4[0], DEN_D[1], W4[1], ROW[1]),                    # den east wall
        (W4[1], LN[0], LAU_D[0], LN[1]), (LAU_D[1], LN[0], LE[1], LN[1]),                    # laundry north wall
        (LE[0], S_IN, LE[1], LN[1]),                                                         # laundry east wall
        (WL[0], LN[1], WL[1], BR_D[0]), (WL[0], BR_D[1], WL[1], COR[1]),                     # hall east wall
        (WL[1], ROW[0], WIC_D[0], ROW[1]), (WIC_D[1], ROW[0], BW[0], ROW[1]),                # closet south wall
        (WL[0], COR[0], BW[1], COR[1]),                                                      # closet north wall
        (BW[0], ROW[0], BW[1], COR[1]),                                                      # Bath 3 west wall
        (BW[1], ROW[0], BATH_D[0], ROW[1]), (BATH_D[1], ROW[0], BATH_D[1] + 0.5, ROW[1]),    # Bath 3 south wall at the new door
    ]
    keep = [
        (W4[0], ROW[1], W4[1], COR[1]),                  # Bath 4 east wall
        (55.99, ROW[0], W4[0], ROW[1]),                  # Bath 4 / den wall
        (55.0, COR[0], W4[1], COR[1]),                   # corridor wall west of the hall
        (BATH_D[1] + 0.5, ROW[0], E_IN, ROW[1]),         # Bath 3 south wall
        (BW[1], COR[0], E_IN, COR[1]),                   # Bath 3 north wall
        (55.0, 21.87, 83.15, S_IN), (E_IN, 21.87, 83.15, 45.0), (55.67, S_IN, 55.99, ROW[1]),
    ]
    p.walls(new, keep, w=3, color=(55, 55, 55))
    p.line([(W4[1], COR[0] + 0.02), (W4[1], COR[1] - 0.02)], 3, (55, 55, 55))     # end of the corridor wall at the hall head

    # doors
    p.door(hinge=(W4[0], DEN_D[1]), width=DOOR, along='S', swing='W', w=1)
    p.door(hinge=(WL[1], BR_D[0]), width=DOOR, along='N', swing='E', w=1)
    p.door(hinge=(LAU_D[0], LN[0]), width=DOOR, along='E', swing='S', w=1)
    p.door(hinge=(BATH_D[0], ROW[1]), width=BATH_D[1] - BATH_D[0], along='E', swing='N', w=1)
    p.line([(WIC_D[0], sum(ROW) / 2), (WIC_D[1], sum(ROW) / 2)], 3, BLACK)          # pocket door, closed
    p.line([(WL[1] + 0.1, sum(ROW) / 2), (WIC_D[0], sum(ROW) / 2)], 1, FURN, dash=(8, 6))   # pocket in the wall

    # Bath 3: vanity 30" against the closet wall side, FOR's sink and toilet
    p.rect(BW[1] + 0.03, 37.05, 76.60, COR[0] - 0.02, 2, BLACK, fill=WHITE)
    p.copy(73.85, 37.15, 75.32, 38.65, (BW[1] + 76.60) / 2 - 0.735, 37.15)
    p.copy(76.95, 35.95, 78.60, COR[0] - 0.03, 76.95 + TOILET_DX, 35.95)

    # walk-in closet: rod and shelf on the west wall, shelf on the north wall
    p.rect(WL[1] + 0.03, ROW[1] + 0.03, WL[1] + 2.0, COR[0] - 0.03, 1, THIN)
    p.line([(WL[1] + 1.0, ROW[1] + 0.25), (WL[1] + 1.0, COR[0] - 0.25)], 1, THIN, dash=(10, 7))
    p.rect(WL[1] + 2.0, COR[0] - 1.0, BW[0] - 0.03, COR[0] - 0.03, 1, THIN)

    # laundry: side-by-side washer and dryer on the east wall, counter with a sink under the south window
    for y0 in (LN[0] - 0.08 - 4.6, LN[0] - 0.08 - 2.25):                     # 27" wide, 33" deep, side by side
        p.rect(LE[0] - 2.75, y0, LE[0] - 0.05, y0 + 2.25, 2, BLACK, fill=WHITE)
        p.rrect(LE[0] - 2.1, y0 + 0.35, LE[0] - 0.55, y0 + 1.9, 0.2, 1, THIN)
    p.rect(W4[1] + 0.03, S_IN + 0.02, LE[0] - 0.03, S_IN + 2.0, 2, BLACK, fill=WHITE)
    p.copy(73.85, 37.15, 75.32, 38.65, 66.72 - 0.735, S_IN + 0.2, flip='v')

    # furniture: FOR's own pieces moved with their rooms
    p.copy(57.70, 22.60, 66.45, 29.30, 72.80, 22.60)                     # bed and nightstands to the new bedroom 3
    DX = -17.82                                                           # den pieces west, 0'-5" west of centre for the door
    p.copy(74.75, 22.60, 80.95, 25.15, 74.75 + DX, 22.60)                 # sofa
    p.copy(76.55, 25.85, 79.25, 28.55, 76.55 + DX, 25.60)                 # table
    p.copy(78.45, 28.85, 80.95, 31.35, 78.45 + DX, 28.35)                 # chair
    p.copy(78.45, 28.85, 80.95, 31.35, 74.90 + DX - 0.05, 28.35, flip='h')   # chair, mirrored

    # room names, FOR's style
    p.label(60.0, 32.15, 'DEN / OFFICE')
    p.label(80.15, 31.6, 'BEDROOM #3')
    p.label(66.75, 25.3, 'LAUNDRY')
    p.label(66.15, 35.2, 'HALL', rotate=90)
    p.label(72.35, 36.25, 'W.I.C.')
    p.label(78.4, 35.6, 'BATH\n#3')

    # the record
    p.change(1, (W4[1], LN[1], WL[0], COR[1]), 'Hall from the corridor in FOR\'s laundry closet', at=(66.15, 38.35))
    p.change(2, [(LE[1], S_IN, E_IN, ROW[0]), (WL[1], LN[1], LE[1], ROW[0])], 'Bedroom 3 in the den\'s room', at=(81.6, 26.5))
    p.change(3, (WL[1], ROW[1], BW[0], COR[0]), 'Walk-in closet in FOR\'s landing', at=(72.45, 37.15))
    p.change(4, (BW[0], ROW[0], SHOWER_W, COR[0]), 'Bath 3 private to bedroom 3', at=(77.65, 34.55))
    p.change(5, (W4[1], S_IN, LE[1], LN[1]), 'Laundry room', at=(67.95, 26.05))
    p.change(6, (55.99, S_IN, W4[0], ROW[0]), 'Den / office in FOR\'s bedroom 3', at=(56.8, 32.6))
    p.save(os.path.join(OUT, 's_rev.png')); p.save_marked(os.path.join(OUT, 's_rev_marked.png'), bubble_px=22)
    return p

BLUE, ORANGE, GREEN = (25, 95, 200), (225, 120, 0), (20, 140, 70)
CORR_Y = 41.45          # centre line of FOR's corridor

def routes(p):
    """FOR's plan and the revision with the same journeys walked on each."""
    f = Plan(SRC, K, OX, OY)
    f.routes([
        (BLUE, [(64.9, 29.7), (66.4, 31.65), (70.86, 31.65), (70.86, 35.7), (74.2, 35.7)]),     # bedroom 3 to Bath 3, across the shared landing
        (GREEN, [(56.5, CORR_Y), (70.86, CORR_Y), (70.86, 31.45), (75.0, 31.45)]),              # corridor to the den, past both doors
        (ORANGE, [(66.0, 31.2), (70.6, 31.2), (70.6, 36.3), (69.4, 36.3)]),                     # bedroom 3 to the laundry closet
    ], width=9).save(os.path.join(OUT, 's_for_routes.png'))
    p.im = p.marked(bubble_px=22)
    p.routes([
        (BLUE, [(77.2, 29.85), (75.6, 32.1), (75.6, 35.7)]),                                     # bed to bath
        (BLUE, [(76.6, 29.85), (72.4, 32.3), (72.4, 35.2)]),                                     # bed to closet
        (GREEN, [(56.5, CORR_Y), (67.7, CORR_Y), (67.7, 31.5), (61.7, 31.5)]),                 # corridor to the den
        (ORANGE, [(72.6, 30.95), (67.05, 30.95), (67.05, 27.0)]),                                  # bedroom 3 to the laundry
    ], width=9).save(os.path.join(OUT, 's_rev_routes.png'))

if __name__ == '__main__':
    p = build(); routes(p); print('saved', OUT)
