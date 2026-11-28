"""2191 SW 23rd St (HD103): guest suite / junior master with closet and bath combined, drawn on the owner's first floor (g_FINAL.png).
    python3 hd103/suites.py LAYDIR   ->  g_SA.png (walk-through closet, walls as drawn), g_SB.png (dressing hall, wing 3'-0" shorter)"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork'); sys.path.insert(0, '/home/claude/flrwork/hd103')
from idd_revise import Plan, BLACK, THIN, FURN, WHITE
from layouts import grab, put, sink_sym
LAY = sys.argv[1]
def load(): return Plan(os.path.join(LAY, 'g_FINAL.png'), 37.40, 1115, 3020)

def option_a():
    p = load()
    # bath: door to the bedroom closed, vanity to the north wall, pocket door from the closet
    p.white(81.78, 52.95, 86.66, 56.9)
    p.white(81.2, 56.0, 83.4, 56.9); p.partition(81.13, 56.2, 86.71, 56.58, 2)
    p.rect(82.5, 54.25, 86.62, 56.1, 2, BLACK, fill=WHITE); sink_sym(p, 83.95, 54.65, 85.15, 55.6, faucet='N')
    p.white(81.02, 53.15, 81.76, 55.75)
    for y in (53.15, 55.75): p.line([(81.09, y), (81.7, y)], 3, BLACK)
    p.pocket((81.4, 55.75), (81.4, 53.15))
    # closet: a passage, hanging on the west and south
    p.white(75.8, 47.2, 81.02, 56.05)
    p.line([(75.85, 53.3), (77.85, 53.3), (77.85, 49.3), (80.95, 49.3)], 1, THIN, dash=(10, 7))
    p.door((75.8, 56.36), 2.6, 'E', 'S')
    p.label(79.45, 52.1, 'WALK-\nTHROUGH\nCLOSET')
    p.save(os.path.join(LAY, 'g_SA.png'))

def option_b():
    p = load()
    wc = grab(p, 81.76, 50.8, 84.05, 52.8)
    p.slide(68.0, 63.0, 70.72, 65.8, 0, -2.2)                        # outdoor shower stays on the pier
    p.slide(70.72, 59.78, 87.62, 67.3, 0, -3.0)                      # north wall and bed 3'-0" south
    p.line([(70.72, 67.085), (87.62, 67.085)], 2, BLACK, dash=(24, 14))  # setback line shows again past the wall
    p.white(71.72, 47.16, 86.66, 56.7)                               # the closet and bath band, replanned
    p.partition(75.35, 53.3, 86.71, 53.72, 2)                        # band north wall
    p.partition(77.35, 47.14, 77.78, 53.3, 2)                        # closet back / bath west wall
    p.rect(75.4, 47.18, 77.35, 53.3, 2, THIN); p.line([(76.38, 47.3), (76.38, 53.2)], 1, THIN, dash=(10, 7))
    p.label(76.38, 50.2, 'CLOSET', rotate=90)
    p.door((72.12, 47.2), 3.1, 'E', 'N')
    # bath: shower west, vanity facing the door, toilet at the window end
    p.rect(77.84, 47.2, 81.3, 53.26, 1, FURN); p.line([(77.84, 47.2), (81.3, 53.26)], 1, FURN); p.line([(77.84, 53.26), (81.3, 47.2)], 1, FURN)
    p.ellipse(79.47, 50.13, 79.67, 50.33, 1, FURN, fill=WHITE); p.line([(81.3, 47.2), (81.3, 53.26)], 3, BLACK)
    p.rect(81.55, 47.2, 84.35, 49.1, 2, BLACK, fill=WHITE); sink_sym(p, 82.35, 47.55, 83.55, 48.5, faucet='S')
    put(p, wc, 84.6, 47.22, rotate=90)
    p.white(81.9, 53.24, 84.4, 53.78)
    for x in (81.9, 84.4): p.line([(x, 53.3), (x, 53.72)], 3, BLACK)
    p.pocket((84.4, 53.51), (81.9, 53.51))
    p.label(73.5, 50.6, 'DRESSING HALL', rotate=90); p.label(84.3, 51.4, 'GUEST\nBATH'); p.label(79.2, 55.2, 'GUEST BEDROOM')
    p.save(os.path.join(LAY, 'g_SB.png'))

def junior_master():
    """Second floor, over the guest suite: option B's hall, closet and bath, plus a wardrobe wall on the solid east wall."""
    p = Plan(os.path.join(LAY, 's_follow.png'), 37.40, 1126, 3020)
    wc = grab(p, 81.76, 50.8, 84.05, 52.8)
    p.slide(70.72, 59.74, 87.62, 67.3, 0, -3.0)
    p.line([(70.72, 67.085), (87.62, 67.085)], 2, BLACK, dash=(24, 14))
    p.white(83.9, 64.12, 85.3, 64.8)                                 # leader that rode down with the wall
    p.white(71.72, 47.16, 86.66, 56.7)
    p.white(74.6, 47.3, 75.5, 50.6)                                  # air handler closet doors
    p.slide(74.3, 56.72, 83.9, 63.2, -0.9, 0)                        # bed centred on the narrower room
    p.partition(75.35, 53.3, 86.71, 53.72, 2); p.partition(77.35, 47.14, 77.78, 53.3, 2)
    p.partition(75.35, 47.02, 86.71, 47.14, 1)
    p.rect(75.4, 47.18, 77.35, 53.3, 2, THIN); p.line([(76.38, 47.3), (76.38, 53.2)], 1, THIN, dash=(10, 7))
    p.label(76.38, 50.2, 'CLOSET', rotate=90)
    p.partition(71.67, 47.0, 72.12, 47.4, 2); p.door((72.12, 47.2), 3.1, 'E', 'N')
    p.rect(77.84, 47.2, 81.3, 53.26, 1, FURN); p.line([(77.84, 47.2), (81.3, 53.26)], 1, FURN); p.line([(77.84, 53.26), (81.3, 47.2)], 1, FURN)
    p.ellipse(79.47, 50.13, 79.67, 50.33, 1, FURN, fill=WHITE); p.line([(81.3, 47.2), (81.3, 53.26)], 3, BLACK)
    p.rect(81.55, 47.2, 84.35, 49.1, 2, BLACK, fill=WHITE); sink_sym(p, 82.35, 47.55, 83.55, 48.5, faucet='S')
    put(p, wc, 84.6, 47.22, rotate=90)
    p.white(81.9, 53.24, 84.4, 53.78)
    for x in (81.9, 84.4): p.line([(x, 53.3), (x, 53.72)], 3, BLACK)
    p.pocket((84.4, 53.51), (81.9, 53.51))
    # wardrobe wall, 2'-0" deep, on the east wall
    p.rect(84.68, 53.76, 86.64, 63.24, 2, BLACK, fill=WHITE); p.line([(85.66, 53.9), (85.66, 63.1)], 1, THIN, dash=(10, 7))
    for i in range(1, 4): p.line([(84.68, 53.76 + i * 2.37), (84.9, 53.76 + i * 2.37)], 2, BLACK)
    p.label(85.9, 58.5, 'WARDROBE', rotate=90)
    p.label(73.5, 50.6, 'DRESSING HALL', rotate=90); p.label(84.3, 51.4, 'BATH\n#2'); p.label(78.2, 55.2, 'JUNIOR MASTER')
    p.save(os.path.join(LAY, 's_JM.png'))

option_a(); option_b(); junior_master()
