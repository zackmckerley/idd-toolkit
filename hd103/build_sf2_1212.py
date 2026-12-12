"""2191 SW 23rd St (HD103): SF-2, Bedroom 3 with its own bath, a laundry room, den kept, on FOR's 12.11.26 second floor.
    python3 hd103/revise_sf_1212.py FOR_P4.png LAYDIR      (makes the plan images)
    python3 hd103/build_sf2_1212.py LAYDIR OUT.pdf"""
import sys, os
sys.path.insert(0, '/home/claude/flrwork')
src = open('/home/claude/flrwork/hd103/build_first_floor.py').read()
src = src[:src.index("FOR_PNG = ")]
src = src.replace("DATE = '11.25.26'", "DATE = '12.12.26'").replace("[('1', DATE, 'FIRST FLOOR, SIDE BY SIDE')]", "[('1', DATE, 'BEDROOM 3 SUITE, LAUNDRY')]")
src = src.replace("'PRESENTATION, 11.24.26'", "'PRESENTATION, 12.11.26'")
exec(src)
P = 37.04; Y0 = 3465; X0PX = 1459            # FOR's 12.11.26 page 4 at 400 dpi (hd103/revise_sf_1212.py)
BLUE, ORANGE, GREEN = (25 / 255, 95 / 255, 200 / 255), (225 / 255, 120 / 255, 0), (20 / 255, 140 / 255, 70 / 255)

sh = S(doc); sh.frame2(['SECOND FLOOR', 'BEDROOM 3 SUITE AND LAUNDRY'], 'SF-2', 'NOT TO SCALE')
sh.text(X, TOP, 'SECOND FLOOR: BEDROOM 3 WITH ITS OWN BATH, A LAUNDRY ROOM, DEN / OFFICE KEPT', 15, INK, serif=True, raw=True)
y = sh.para(X, TOP + 18, 'Drawn on FOR Architecture\'s presentation plan of 12.11.26, east end of the second floor, north up. Only the area '
            'east of Bedroom 4 changes. Sizes are measured off FOR\'s drawing (calibrated on the 95.00\' and 74.50\' lot lines) '
            'and are good to about 2". FOR to redraw.', 1500, 9.6)
R = (44.6, 20.6, 84.4, 47.4); GAP = 30
K = (RIGHT - X - GAP) / 2 / (R[2] - R[0]); ph = (R[3] - R[1]) * K
py = y + 26
pw, _ = sh.panel('s_for_routes.png', X0PX, R, K, X, py, 'FOR ARCHITECTURE, PRESENTATION 12.11.26')
sh.panel('s_rev_routes.png', X0PX, R, K, X + pw + GAP, py, 'OWNER\'S CHANGES ON FOR\'S PLAN', 'PROPOSED')
for px in (X + (50.0 - R[0]) * K, X + pw + GAP + (50.0 - R[0]) * K):           # north arrow in the court, clear of the walls
    sh.p.draw_line(fitz.Point(px, py + 36), fitz.Point(px, py + 18), color=INK, width=1.2)
    sh.p.draw_polyline([fitz.Point(px - 5, py + 26), fitz.Point(px, py + 14), fitz.Point(px + 5, py + 26)], color=INK, fill=INK, width=0.8, closePath=True)
    sh.text(px + 9, py + 31, 'N', 9, INK, bold=True, raw=True)

ty = py + ph + 26; CW = (RIGHT - X - 2 * 36) / 3
c1 = X; c2 = X + CW + 36; c3 = X + 2 * (CW + 36)
e1 = sh.items(c1, ty, [
    '#What changes (numbers on the proposed plan)',
    (1, RED, 'Hall, 3\'-5" wide and 9\'-7" long, from the corridor where FOR drew the laundry closet. It serves the den, Bedroom 3 and the laundry and ends at the laundry door.'),
    (2, RED, 'Bedroom 3 moves into the den\'s room: 10\'-7" x 10\'-11" plus a 2\'-10" x 3\'-8" entry. It keeps FOR\'s south and east windows and FOR\'s door opening, now swinging into the bedroom.'),
    (3, RED, 'Walk-in closet, 4\'-8" x 5\'-1", where FOR drew the landing. 2\'-0" pocket door. 5\'-1" of double-hung rod on the west wall (about 10\'-0" of hanging) and shelves on the north wall.'),
    (4, RED, 'Bath 3 belongs to Bedroom 3. Its door moves to the bedroom side (2\'-6"). Bath 8\'-5" x 5\'-1" (FOR: 9\'-5"): 30" vanity (FOR: 3\'-0"), toilet 3" east, FOR\'s shower as drawn. Toilet clearances about 17" to the vanity and 15" to the shower.'),
    (5, RED, 'Laundry room, 6\'-3" x 6\'-10", at the end of the hall. Side-by-side washer and dryer (drawn 33" deep) on the east wall, a counter wall to wall with a sink under FOR\'s south window, about 3\'-6" clear in front of the machines.'),
    (6, RED, 'Den / office in FOR\'s Bedroom 3 room: 8\'-11" x 10\'-11" (FOR\'s den: 9\'-5" x 10\'-11"). FOR\'s den furniture moves with it.'),
], CW, 9.6)
e2 = sh.items(c2, ty, [
    '#What it costs',
    'Bedroom 3 is about 126 SF with its entry, down from about 138 SF, in exchange for a private bath and a walk-in. In FOR\'s plan it had a 6\'-10" reach-in and reached Bath 3 across the landing the den also used.',
    'The den is 6" narrower and loses FOR\'s built-in shelf wall. Built-ins can go on its west wall.',
    'Bath 3 is 1\'-0" shorter and its vanity drops to 30".',
    'No shared bath upstairs. Every second-floor bath is now inside a suite (Bath 2, 3 and 4). Someone working in the den uses the powder room downstairs; the stair is a few steps from the den door.',
    'The washer and dryer share a wall with Bedroom 3.',
    'The laundry is about 36 ft from the primary bedroom door, against about 31 ft to FOR\'s laundry closet (scaled, estimate).',
    'The new den wall lands in the east pane of FOR\'s south window.',
    '#Not changed',
    'Exterior walls and windows (except that pane), stair, corridor, primary suite, Bedroom 4 and Bath 4, junior master. The second floor stays 1,720 SF under air and the house 3,521 SF (FOR\'s figures).',
], CW, 9.6)
e3 = sh.items(c3, ty, [
    '#For FOR to confirm',
    'Re-space the south window so a mullion sits on the den / laundry wall.',
    'Dryer vent: through the south wall beside the window, or up through the roof.',
    'Laundry drain and pan over the garage ceiling; washer box on the east wall.',
    'Bath 3 vanity drain moves about 9" east; the toilet flange 3". The toilet\'s 15" to the shower is the code minimum.',
    'Bedroom 3 now uses the den\'s windows: one must meet emergency escape (opening size and sill height).',
    'Sound insulation in the laundry walls and a pan under the washer.',
    'New partitions are non-bearing (check against the roof framing).',
    '#Routes on both plans',
], CW, 9.6)
e3 = sh.legend(c3, e3 + 4, [(BLUE, 'Bedroom 3 to its bath and closet'), (GREEN, 'Corridor to the den / office'), (ORANGE, 'Bedroom 3 to the laundry')])
assert max(e1, e2, e3) < FR.y1 - 10, (e1, e2, e3, FR.y1)
fix_soft_hyphen(doc); doc.save(OUTPDF, garbage=3, deflate=True); print('saved', OUTPDF, os.path.getsize(OUTPDF))
